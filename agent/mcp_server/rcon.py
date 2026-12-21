"""Minimal Source-RCON client (what Factorio speaks).

Factorio sends every reply as ONE packet however long it is: it does not split at 4096 bytes as Source games do and sends no
end-of-reply marker. A reply is therefore one length-prefixed packet, read to its full size and matched by its request id."""
import math, select, socket, struct, threading

from tesi.saves import RCON_PORT

AUTH, EXEC, AUTH_RESPONSE = 3, 2, 2
MAX_PACKET = 64 * 1024 * 1024  # far above any real reply: a larger size means the stream is broken
CHUNK = 3500                   # longer string arguments are sent in pieces of this many characters


class Rcon:
    def __init__(self, host="127.0.0.1", port=None, password="", timeout=30):
        self.address, self.password, self.timeout = (host, port or RCON_PORT), password, timeout
        self.lock = threading.RLock()  # one request and its reply at a time
        self.on_reconnect = None       # called with this client after a new connection has logged in
        self.sock, self._id = None, 0
        self._connect()

    def _connect(self):
        self.sock = socket.create_connection(self.address, timeout=self.timeout)
        try:
            sent = self._send(AUTH, self.password)
            while True:
                rid, ptype, _ = self._recv()
                if ptype == AUTH_RESPONSE:
                    break
            if rid == -1:
                raise PermissionError("RCON auth failed")
            if rid != sent:
                raise ConnectionError("RCON answered the login with another request id")
        except BaseException:
            self.close()
            raise

    def close(self):
        if self.sock is not None:
            self.sock.close()
            self.sock = None

    def _closed_by_server(self) -> bool:
        """Between requests nothing should be readable: if something is, the server has closed (restart) or the stream is off."""
        try:
            return bool(select.select([self.sock], [], [], 0)[0])
        except (OSError, ValueError):
            return True

    def _send(self, ptype, body) -> int:
        self._id = self._id % 0x7FFFFFFE + 1
        data = struct.pack("<ii", self._id, ptype) + body.encode() + b"\x00\x00"
        self.sock.sendall(struct.pack("<i", len(data)) + data)
        return self._id

    def _recvn(self, n):
        buf = bytearray()
        while len(buf) < n:
            chunk = self.sock.recv(min(n - len(buf), 65536))
            if not chunk:
                raise ConnectionError("RCON closed")
            buf += chunk
        return bytes(buf)

    def _recv(self):
        (size,) = struct.unpack("<i", self._recvn(4))
        if not 10 <= size <= MAX_PACKET:
            raise ConnectionError(f"RCON packet size {size} is not valid")
        data = self._recvn(size)
        if data[-2:] != b"\x00\x00":
            raise ConnectionError("RCON packet is not terminated")
        rid, ptype = struct.unpack("<ii", data[:8])
        return rid, ptype, data[8:-2].decode(errors="replace")

    def run(self, command: str, timeout: float = None) -> str:
        """Send one command and return its reply. A connection the server has closed is reopened before sending. A command
        that was sent and got no valid reply raises and is NOT repeated: it may already have run."""
        with self.lock:
            if self.sock is None or self._closed_by_server():
                self.close()
                self._connect()
                if self.on_reconnect:
                    self.on_reconnect(self)
            previous = self.sock.gettimeout()
            try:
                if timeout:
                    self.sock.settimeout(timeout)
                sent = self._send(EXEC, command)
                rid, _, body = self._recv()
                if rid != sent:
                    raise ConnectionError(f"RCON reply for request {rid}, expected {sent}")
                if timeout:
                    self.sock.settimeout(previous)
                return body
            except OSError:
                self.close()
                raise

    def call(self, fn: str, *args, timeout: float = None) -> str:
        """Call remote.call('tesi', fn, ...) and return the printed reply. Long strings (blueprints) are uploaded in pieces first."""
        with self.lock:
            values, slots = [], []
            for i, a in enumerate(args):
                if isinstance(a, str) and len(a) > CHUNK:
                    slots.append(f"storage.tesi_upload_{i}")
                    values.append(self._upload(slots[-1], a))
                else:
                    values.append(_lua(a))
            sep = "," if values else ""
            done = "".join(f" {s}=nil" for s in slots)
            return self.run(f'/sc rcon.print(remote.call("tesi",{lua_str(fn)}{sep}{",".join(values)})){done}', timeout)

    def _upload(self, slot: str, text: str) -> str:
        """Collect text in the game, piece by piece; returns the Lua expression that yields it."""
        self.run(f"/sc {slot}={{}}")
        for i in range(0, len(text), CHUNK):
            self.run(f"/sc {slot}[#{slot}+1]={lua_str(text[i:i + CHUNK])}")
        got = self.run(f"/sc rcon.print(#table.concat({slot}))").strip()
        if got != str(len(text.encode())):
            raise ConnectionError(f"upload incomplete: the game holds {got[:80]} of {len(text.encode())} bytes")
        return f"table.concat({slot})"


def lua_str(value) -> str:
    """value as a Lua string literal: quotes, backslashes and control characters cannot end or break it."""
    special = {"\\": "\\\\", '"': '\\"', "\n": "\\n", "\r": "\\r"}
    return '"' + "".join(special.get(c) or (f"\\{ord(c):03d}" if ord(c) < 32 or ord(c) == 127 else c) for c in str(value)) + '"'


def _lua(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        if not math.isfinite(v):
            raise ValueError(f"not a finite number: {v}")
        return repr(v)
    return lua_str(v)
