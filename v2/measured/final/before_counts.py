"""setup.json 'before' counts: the first import attempt cleared the surface and failed before writing them, so
they are read back from the backup save in a throwaway headless server (own write folder and ports)."""
import secrets, shutil, subprocess, sys, tempfile
from common import *

game = os.path.join(ROOT, "factorio-test")
tmp = tempfile.mkdtemp()
save = os.path.join(tmp, "copy.zip")
shutil.copy2(os.path.join(game, "saves", "backup-2026-12-13-before-final-assembly.zip"), save)
cfg = os.path.join(tmp, "config.ini")
open(cfg, "w").write(f"[path]\nread-data={game}/data\nwrite-data={tmp}/write\n".replace("\\", "/"))
pw = secrets.token_urlsafe(16)
p = subprocess.Popen([os.path.join(game, "bin", "x64", "factorio.exe"), "-c", cfg, "--mod-directory", os.path.join(game, "mods"),
                      "--start-server", save, "--server-settings", os.path.join(game, "config", "server-settings-v2.json"),
                      "--bind", "127.0.0.1:34250", "--rcon-bind", "127.0.0.1:27250", "--rcon-password", pw],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(180):
        try:
            r = Rcon("127.0.0.1", 27250, pw)
            break
        except OSError:
            time.sleep(1)
    r.run("/sc local x=1"); r.run("/sc local x=1")
    before = luaj(r, """local t={} for _,s in pairs(game.surfaces) do local c={} for _,e in pairs(s.find_entities()) do c[e.name]=(c[e.name] or 0)+1 end t[s.name]=c end
rcon.print(helpers.table_to_json(t))""")
    r.run("/quit")
    p.wait(timeout=120)
finally:
    if p.poll() is None:
        p.kill()
rec = json.load(open(os.path.join(HERE, "setup.json")))
rec["before"] = before
rec["before_source"] = "read from backup-2026-12-13-before-final-assembly.zip after the run"
rec["notes"] = ["The first clear removed everything; the import then stopped on import_stack = -1 (infinity pipe temperatures, see fix_bp.py) before anything was built. The recorded clear is the second, on the already empty surface."]
dump("setup.json", rec)
print({s: sum(c.values()) for s, c in before.items()}, "after", sum(rec["after"]["nauvis"].values()))
