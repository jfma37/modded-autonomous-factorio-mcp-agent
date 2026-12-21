#!/usr/bin/env python3
"""Dump ONLY the prototypes added/changed by your mods (Bob's) from Factorio.

How: Factorio's data dump has no "which mod owns this" field, so we dump twice:
  A) your real modded setup, B) same game with only the core mods (base/quality/...) enabled
and keep everything in A that is missing from B (= mod-added) or different (= mod-modified vanilla).
Graphics keys are stripped so the file stays small.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile

CORE = {"base", "elevated-rails", "quality", "space-age"}
GFX = {"picture", "pictures", "animation", "animations", "icon", "icons", "icon_size", "icon_mipmaps",
       "sprite", "sprites", "graphics_set", "working_visualisations", "idle_animation", "belt_animation_set",
       "structure", "base_picture", "connection_sprites", "pipe_covers", "pipe_picture", "light",
       "water_reflection", "shadow", "integration_patch", "pictures_variation", "frozen_patch",
       "wire_connection_point", "radius_visualisation_specification", "drawing_box", "selection_box",
       "hand_size", "hand_base_picture", "hand_closed_picture", "hand_open_picture", "platform_picture",
       "circuit_connector", "circuit_wire_connection_points", "random_animation_offset",
       "sound", "open_sound", "close_sound", "working_sound", "mining_sound", "drop_sound", "pick_sound",
       "inventory_move_sound", "minable_sound", "vehicle_impact_sound", "fast_replaceable_group_visual",
       "corpse", "dying_explosion", "damaged_trigger_effect", "created_effect", "flags_visual"}

NOISE = {"sprite", "sound", "ambient-sound", "font", "gui-style", "utility-sprites", "utility-sounds",
         "utility-constants", "map-gen-presets", "noise-expression", "noise-function", "tips-and-tricks-item",
         "tips-and-tricks-item-category", "tutorial", "custom-input", "shortcut", "map-settings", "mouse-cursor",
         "optimized-particle", "particle-source", "tile-effect", "trivial-smoke", "explosion", "fire", "stream",
         "projectile", "smoke-with-trigger", "sticker", "tree", "optimized-decorative", "autoplace-control",
         "tile", "cliff", "fish", "unit", "unit-spawner", "turret", "combat-robot", "capsule-damage-or-so",
         "arrow", "beam", "highlight-box", "leaf-particle", "virtual-signal", "equipment-grid", "damage-type",
         "ammo-category", "fuel-category", "resource-category", "module-category", "item-subgroup", "item-group"}

def strip(o):
    if isinstance(o, dict): return {k: strip(v) for k, v in o.items() if k not in GFX}
    if isinstance(o, list): return [strip(v) for v in o]
    return o

def find_dump(extra):
    c = ([os.path.join(extra, "data-raw-dump.json")] if extra else []) + [os.path.join(os.path.expanduser(p), "script-output", "data-raw-dump.json")
         for p in ["~/.factorio", "~/Library/Application Support/factorio", os.path.expandvars("%APPDATA%/Factorio")]]
    ok = [p for p in c if os.path.exists(p)]
    if not ok: sys.exit("data-raw-dump.json not found; pass --script-output <dir>")
    return max(ok, key=os.path.getmtime)

def run(factorio, mods_dir, script_out, dest):
    subprocess.run([factorio, "--dump-data", "--mod-directory", mods_dir], check=True)
    shutil.copy(find_dump(script_out), dest)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--factorio", help="factorio binary (runs both dumps for you)")
    ap.add_argument("--mods", help="your real mods directory (contains mod-list.json)")
    ap.add_argument("--script-output", help="dir containing the written data-raw-dump.json, if not default")
    ap.add_argument("--modded-dump"); ap.add_argument("--vanilla-dump", help="skip running; use existing dumps")
    ap.add_argument("--out", default="bobs-dump.json")
    ap.add_argument("--no-modified-vanilla", action="store_true", help="skip vanilla prototypes changed by mods")
    ap.add_argument("--keep-graphics", action="store_true")
    ap.add_argument("--include-vanilla", action="store_true", help="also output unchanged vanilla prototypes (section 'vanilla')")
    ap.add_argument("--keep-noise-types", action="store_true", help="do not drop sprite/sound/enemy/decorative types")
    ap.add_argument("--keep-space-age", action="store_true", help="do not force-disable space-age in the run")
    a = ap.parse_args()
    tmp = tempfile.mkdtemp(prefix="fdump_")
    mdump, vdump = a.modded_dump, a.vanilla_dump
    if not (mdump and vdump):
        if not (a.factorio and a.mods): sys.exit("Need --factorio and --mods (or both dumps)")
        mdump, vdump = os.path.join(tmp, "modded.json"), os.path.join(tmp, "vanilla.json")
        ml = json.load(open(os.path.join(a.mods, "mod-list.json")))
        if not a.keep_space_age:
            for m in ml["mods"]:
                if m["name"] == "space-age": m["enabled"] = False
        enabled = {m["name"] for m in ml["mods"] if m.get("enabled")} & CORE
        on = {m["name"] for m in ml["mods"] if m.get("enabled")}
        mm = os.path.join(tmp, "modded_mods"); os.makedirs(mm)
        for e in os.listdir(a.mods):  # temp mods dir = your mods, with space-age switched off
            if e == "mod-list.json": continue
            base = e[:-4] if e.endswith(".zip") else e
            if not any(base == n or base.startswith(n + "_") for n in on): continue  # only enabled mods (saves copying GBs)
            src, dst = os.path.join(a.mods, e), os.path.join(mm, e)
            try: os.symlink(src, dst, target_is_directory=os.path.isdir(src))
            except OSError: shutil.copytree(src, dst) if os.path.isdir(src) else shutil.copy(src, dst)
        json.dump(ml, open(os.path.join(mm, "mod-list.json"), "w"))
        settings = os.path.join(a.mods, "mod-settings.dat")  # startup settings change prototypes
        if os.path.exists(settings): shutil.copy(settings, mm)
        run(a.factorio, mm, a.script_output, mdump)
        vm = os.path.join(tmp, "vanilla_mods")
        os.makedirs(vm)
        json.dump({"mods": [{"name": n, "enabled": True} for n in sorted(enabled | {"base"})]},
                  open(os.path.join(vm, "mod-list.json"), "w"))
        run(a.factorio, vm, a.script_output, vdump)
        print("Vanilla baseline mods:", sorted(enabled | {"base"}))
    M = json.load(open(mdump, encoding="utf-8")); V = json.load(open(vdump, encoding="utf-8"))
    added, modified, index, vanilla_same = {}, {}, {}, {}
    for t, d in M.items():
        if not isinstance(d, dict) or (t in NOISE and not a.keep_noise_types): continue
        vd = V.get(t, {}) if isinstance(V.get(t), dict) else {}
        for n, p in d.items():
            q = p if a.keep_graphics else strip(p)
            if n not in vd: added.setdefault(t, {})[n] = q
            elif p != vd[n]:
                if not a.no_modified_vanilla: modified.setdefault(t, {})[n] = q
            elif a.include_vanilla: vanilla_same.setdefault(t, {})[n] = q
    for sect in (added, modified, vanilla_same):
        for t, d in sect.items(): index.setdefault(t, []).extend(d)
    out = {"meta": {"modded_dump": os.path.basename(mdump), "note": "added = not in vanilla; modified_vanilla = vanilla name, changed by mods"},
           "added": added, "modified_vanilla": modified}
    if a.include_vanilla: out["vanilla"] = vanilla_same
    json.dump(out, open(a.out, "w", encoding="utf-8"), separators=(",", ":"))
    json.dump({t: sorted(n) for t, n in index.items()}, open(a.out.replace(".json", "-index.json"), "w"), indent=0)
    print(f"{a.out}: {os.path.getsize(a.out)/1e6:.1f} MB | added {sum(map(len, added.values()))} prototypes "
          f"in {len(added)} types, modified vanilla {sum(map(len, modified.values()))}")
    for t in sorted(added, key=lambda t: -len(added[t]))[:12]: print(f"  {t}: {len(added[t])}")

if __name__ == "__main__":
    main()
