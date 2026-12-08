"""Minimal Source-RCON client (what Factorio speaks)."""
import socket, struct


class Rcon:
    def __init__(self, host="127.0.0.1", port=27015, password=""):
        self.sock = socket.create_connection((host, port), timeout=30)
        self._id = 0
        self._send(3, password)
        if self._recv()[0] == -1:
            raise PermissionError("RCON auth failed")

    def _send(self, ptype, body):
        self._id += 1
        data = struct.pack("<ii", self._id, ptype) + body.encode() + b"\x00\x00"
        self.sock.sendall(struct.pack("<i", len(data)) + data)

    def _recvn(self, n):
        buf = b""
        while len(buf) < n:
            chunk = self.sock.recv(n - len(buf))
            if not chunk:
                raise ConnectionError("RCON closed")
            buf += chunk
        return buf

    def _recv(self):
        (size,) = struct.unpack("<i", self._recvn(4))
        data = self._recvn(size)
        rid, ptype = struct.unpack("<ii", data[:8])
        return rid, data[8:-2].decode(errors="replace")

    def run(self, command: str) -> str:
        self._send(2, command)
        return self._recv()[1]

    def call(self, fn: str, *args) -> str:
        """Call remote.call('tesi', fn, ...) and return the printed reply."""
        lua_args = ",".join(_lua(a) for a in args)
        sep = "," if lua_args else ""
        return self.run(f'/sc rcon.print(remote.call("tesi","{fn}"{sep}{lua_args}))')


def _lua(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    return '"' + str(v).replace("\\", "\\\\").replace('"', '\\"') + '"'
