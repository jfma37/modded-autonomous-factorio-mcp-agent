"""RCON client and local safety (issue #10): a fake server on localhost."""
import os, socket, struct, sys, threading
from pathlib import Path

import pytest

from mcp_server import rcon
from tesi import blueprint, saves

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import testworld  # noqa: E402


class Server:
    """Speaks the protocol; reply(command) -> body, or None to drop the connection without answering."""

    def __init__(self, reply=lambda c: "ok", answer_id=lambda rid: rid):
        self.reply, self.answer_id, self.commands, self.conns = reply, answer_id, [], []
        self.listener = socket.create_server(("127.0.0.1", 0))
        self.port = self.listener.getsockname()[1]
        threading.Thread(target=self._accept, daemon=True).start()

    def _accept(self):
        while True:
            try:
                conn, _ = self.listener.accept()
            except OSError:
                return
            self.conns.append(conn)
            threading.Thread(target=self._serve, args=(conn,), daemon=True).start()

    def _serve(self, conn):
        with conn, conn.makefile("rb") as f:
            while head := f.read(4):
                data = f.read(struct.unpack("<i", head)[0])
                rid, ptype = struct.unpack("<ii", data[:8])
                body = data[8:-2].decode()
                if ptype == rcon.AUTH:
                    out, rid = "", rid if body == "pw" else -1
                else:
                    self.commands.append(body)
                    out, rid = self.reply(body), self.answer_id(rid)
                    if out is None:
                        conn.shutdown(socket.SHUT_RDWR)
                        return
                packet = struct.pack("<ii", rid, 2 if ptype == rcon.AUTH else 0) + out.encode() + b"\x00\x00"
                conn.sendall(struct.pack("<i", len(packet)) + packet)

    def restart(self):
        for c in self.conns:
            try:
                c.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

    def client(self, password="pw"):
        return rcon.Rcon("127.0.0.1", self.port, password, timeout=5)


def test_a_long_reply_arrives_whole_and_the_stream_stays_in_step():
    s = Server(lambda c: c * 50_000)
    r = s.client()
    assert r.run("abcdefgh") == "abcdefgh" * 50_000 and r.run("x") == "x" * 50_000


def test_wrong_password_and_foreign_reply_id_are_refused():
    with pytest.raises(PermissionError):
        Server().client("nope")
    r = Server(answer_id=lambda rid: rid + 7).client()
    with pytest.raises(ConnectionError, match="expected"):
        r.run("x")


def test_reconnects_after_a_restart_but_never_repeats_a_command():
    seen = []
    s = Server(lambda c: None if c == "drop" else "ok")
    r = s.client()
    r.on_reconnect = lambda client: seen.append(client.run("who"))
    r.run("one")
    s.restart()
    assert r.run("two") == "ok" and seen == ["ok"]
    with pytest.raises(ConnectionError):
        r.run("drop")
    assert r.run("three") == "ok"
    assert s.commands.count("drop") == 1 and s.commands.count("two") == 1


def test_long_arguments_are_uploaded_in_pieces():
    text = "0eN" + "A" * 9000
    s = Server(lambda c: str(len(text)) if c.startswith("/sc rcon.print(#") else "")
    s.client().call("import_blueprint", text, 1, 2.5)
    assert max(map(len, s.commands)) < rcon.CHUNK + 200
    assert "".join(c.split('"')[1] for c in s.commands if "]=" in c) == text
    assert s.commands[-1].startswith('/sc rcon.print(remote.call("tesi","import_blueprint",table.concat(storage.tesi_upload_0),1,2.5))')


def test_threads_share_one_client_without_crossing_replies():
    r = Server(lambda c: c).client()
    wrong = []
    def work(n):
        wrong.extend(i for i in range(50) if r.run(f"{n}-{i}") != f"{n}-{i}")
    threads = [threading.Thread(target=work, args=(n,)) for n in range(8)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    assert not wrong


def test_lua_literals_cannot_be_broken_out_of():
    assert rcon.lua_str('a"b\\c\nd\r\x00é') == '"a\\"b\\\\c\\nd\\r\\000é"'
    with pytest.raises(ValueError):
        rcon._lua(float("nan"))


def test_default_port_follows_the_world():
    assert rcon.RCON_PORT == saves.RCON_PORT


def test_oversized_blueprint_is_refused(monkeypatch):
    text = blueprint.encode({"blueprint": {"entities": [], "label": "x" * 5000}})
    assert blueprint.decode(text)
    with pytest.raises(ValueError, match="cut off"):
        blueprint.decode(text[:len(text) // 2 // 4 * 4 + 1])
    monkeypatch.setattr(blueprint, "MAX_BYTES", 1000)
    with pytest.raises(ValueError, match="larger"):
        blueprint.decode(text)


def test_password_file_is_private_and_players_are_limited(monkeypatch, tmp_path):
    monkeypatch.setattr(testworld, "ROOT", tmp_path)
    f = tmp_path / ".rcon-password"
    first = testworld.password()
    f.chmod(0o644)
    assert testworld.password() == first and len(first) > 20
    if os.name != "nt":
        assert f.stat().st_mode & 0o777 == 0o600
    monkeypatch.setattr(testworld, "player_name", lambda: "Owner One")
    assert testworld.players_to_set_up(["Owner One", "Other"], set()) == ["Owner One"]
    monkeypatch.setattr(testworld, "player_name", lambda: "")
    assert testworld.players_to_set_up(["A B", "A B", "C"], {"C"}) == ["A B"]
