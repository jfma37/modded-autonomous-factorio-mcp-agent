#!/usr/bin/env python3
"""Extract a compact Factorio registry (recipes/items/fluids/machines/logistics)
for ONE target item from a `factorio --dump-data` file (data-raw-dump.json).

Usage examples: see README.md
"""
import argparse, json, math, os, re, subprocess, sys, platform
from collections import defaultdict

DEFAULT_TARGET = "bob-robot-brain-4"
# Patterns for items supplied at the factory boundary (EDIT via --boundary / --boundary-regex).
DEFAULT_BOUNDARY_REGEX = [r"-plate$", r"wafer"]
DEFAULT_MACHINES = ["bob-electronics-machine-3", "bob-assembling-machine-6"]
LOGISTIC_TYPES = ["transport-belt", "underground-belt", "splitter", "inserter",
                  "pipe", "pipe-to-ground", "electric-pole"]
CRAFTING_TYPES = ["assembling-machine", "furnace"]

def parse_power_kw(s):
    if s is None: return None
    if isinstance(s, (int, float)): return float(s)
    m = re.fullmatch(r"\s*([\d.]+)\s*([kMGm]?)W\s*", str(s))
    if not m: return None
    return float(m.group(1)) * {"": 1e-3, "k": 1, "M": 1e3, "G": 1e6, "m": 1e-6}[m.group(2)]

def norm_amount(x):
    """ingredient/result -> dict(type,name,amount)."""
    if isinstance(x, list):
        return {"type": "item", "name": x[0], "amount": x[1]}
    d = {"type": x.get("type", "item"), "name": x["name"]}
    if "amount" in x: d["amount"] = x["amount"]
    elif "amount_min" in x:
        d["amount"] = (x["amount_min"] + x.get("amount_max", x["amount_min"])) / 2
    else: d["amount"] = 1
    if x.get("probability", 1) != 1:
        d["probability"] = x["probability"]
    return d

def recipe_data(r):
    r = r.get("normal") if isinstance(r.get("normal"), dict) else r  # old difficulty format
    ing = [norm_amount(i) for i in r.get("ingredients", [])]
    res = r.get("results")
    if res is None and "result" in r:
        res = [{"name": r["result"], "amount": r.get("result_count", 1)}]
    return ing, [norm_amount(i) for i in (res or [])]

def rcats(r):
    """recipe categories (2.1 'categories' list, or legacy single 'category')."""
    c = list(r.get("categories") or [r.get("category", "crafting")])
    return c + list(r.get("additional_categories") or [])

def eff_out(res, name):
    return sum(x["amount"] * x.get("probability", 1) for x in res if x["name"] == name)

def size_of(p):
    w, h = p.get("tile_width"), p.get("tile_height")
    if w and h: return [w, h]
    cb = p.get("collision_box") or [[-0.5, -0.5], [0.5, 0.5]]
    return [math.ceil(cb[1][0] - cb[0][0] - 0.05), math.ceil(cb[1][1] - cb[0][1] - 0.05)]

def run_dump(factorio_bin, mods_dir, out_dir):
    cmd = [factorio_bin, "--dump-data"]
    if mods_dir: cmd += ["--mod-directory", mods_dir]
    print("Running:", " ".join(cmd), file=sys.stderr)
    subprocess.run(cmd, check=True)
    # --dump-data writes <write-data>/script-output/data-raw-dump.json
    cands = [os.path.join(os.path.expanduser(p), "script-output", "data-raw-dump.json") for p in
             ["~/.factorio", "~/Library/Application Support/factorio", os.path.expandvars("%APPDATA%/Factorio")]]
    cands += [os.path.join(os.path.dirname(os.path.dirname(factorio_bin)), "script-output", "data-raw-dump.json")]
    for c in cands:
        if os.path.exists(c): return c
    sys.exit("Dump finished but data-raw-dump.json not found; pass it with --dump.")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dump", help="path to data-raw-dump.json (modded run)")
    ap.add_argument("--factorio", help="path to factorio binary: runs --dump-data for you")
    ap.add_argument("--mods", help="mods directory (with --factorio)")
    ap.add_argument("--vanilla-dump", help="optional dump from a no-mods run: marks vanilla vs modded exactly")
    ap.add_argument("--target", default=DEFAULT_TARGET)
    ap.add_argument("--rate", type=float, default=1.0, help="target items/s")
    ap.add_argument("--boundary", nargs="*", default=[], help="exact item names supplied at the boundary")
    ap.add_argument("--boundary-regex", nargs="*", default=DEFAULT_BOUNDARY_REGEX)
    ap.add_argument("--expand-fluids", action="store_true", help="expand fluid recipes (default: fluids are boundary)")
    ap.add_argument("--machines", nargs="*", default=DEFAULT_MACHINES, help="allowed crafting machines")
    ap.add_argument("--all-machines", action="store_true", help="treat every capable machine as allowed (counts per machine)")
    ap.add_argument("--raw", nargs="*", default=["water", "crude-oil"], help="items treated as raw resources (leaves)")
    ap.add_argument("--skip-recipe-regex", default=r"^(creative-mod_|empty-.*-barrel$|fill-.*-barrel$)|incineration|void",
                    help="recipes never used as producers (barrels, creative, voiding)")
    ap.add_argument("--mod-prefix", nargs="*", default=["bob-"], help="fallback modded flag if no --vanilla-dump")
    ap.add_argument("--out", default="registry.json")
    ap.add_argument("--pretty", action="store_true")
    a = ap.parse_args()

    dump = a.dump or (run_dump(a.factorio, a.mods, None) if a.factorio else None)
    if not dump: sys.exit("Need --dump or --factorio")
    raw = json.load(open(dump, encoding="utf-8"))
    if "recipe" not in raw and "raw" in raw: raw = raw["raw"]
    vanilla = None
    if a.vanilla_dump:
        v = json.load(open(a.vanilla_dump, encoding="utf-8"))
        vanilla = {t: set(d) for t, d in v.items() if isinstance(d, dict)}
    def flag(ptype, name):
        if vanilla is not None: return "vanilla" if name in vanilla.get(ptype, ()) else "modded"
        return "modded" if any(name.startswith(p) for p in a.mod_prefix) else "vanilla?"

    # indexes
    items, fluids = {}, dict(raw.get("fluid", {}))
    for t, d in raw.items():
        if isinstance(d, dict) and t != "fluid":
            for n, p in d.items():
                if isinstance(p, dict) and "stack_size" in p: items[n] = (t, p)
    producers = defaultdict(list)
    for rn, r in raw.get("recipe", {}).items():
        _, res = recipe_data(r)
        for x in res: producers[x["name"]].append(rn)
    rx = [re.compile(p) for p in a.boundary_regex]
    def is_boundary(n):
        return n in a.boundary or any(p.search(n) for p in rx) or (n in fluids and not a.expand_fluids)

    if a.target not in items and a.target not in fluids:
        close = [n for n in list(items) if a.target.split("-")[0] in n][:15]
        sys.exit(f"Target '{a.target}' not in dump. Similar: {close}")

    # walk graph backwards
    need_recipes, boundary_flow, alt = {}, defaultdict(float), defaultdict(list)
    crafts = defaultdict(float); warnings = set()
    skip = re.compile(a.skip_recipe_regex)
    def pick(n):
        if n in a.raw: return None, []
        rs = [r for r in producers.get(n, []) if not skip.search(r) and not raw["recipe"][r].get("hidden") and
              "recycling" not in rcats(raw["recipe"][r])]
        if not rs: return None, []
        main = n if n in rs else rs[0]
        return main, [r for r in rs if r != main]
    def walk(n, rate, stack=()):
        if n in stack: warnings.add(f"cycle at {n}"); return
        main, others = pick(n)
        if is_boundary(n) and n != a.target or main is None:
            boundary_flow[n] += rate; return
        if others: alt[n] = others
        ing, res = recipe_data(raw["recipe"][main])
        need_recipes[main] = (ing, res)
        c = rate / eff_out(res, n)
        crafts[main] += c
        for i in ing: walk(i["name"], c * i["amount"], stack + (n,))
    walk(a.target, a.rate)

    # machines
    cats = {c for r in need_recipes for c in rcats(raw["recipe"][r])}
    machines = {}
    for t in CRAFTING_TYPES:
        for n, p in raw.get(t, {}).items():
            cc = set(p.get("crafting_categories", []))
            if n in a.machines or (cc & cats and not p.get("hidden")):
                machines[n] = {"type": t, "allowed": a.all_machines or n in a.machines, "flag": flag(t, n),
                               "speed": p.get("crafting_speed"), "size": size_of(p),
                               "power_kw": parse_power_kw(p.get("energy_usage")),
                               "drain_kw": parse_power_kw(p.get("energy_source", {}).get("drain")),
                               "module_slots": p.get("module_slots", p.get("module_specification", {}).get("module_slots", 0)),
                               "max_ingredients": p.get("ingredient_count"),
                               "categories_needed_supported": sorted(cc & cats)}
    missing = [m for m in a.machines if m not in machines]
    if missing: warnings.add(f"allowed machines not in dump: {missing}")

    recipes_out = {}
    for rn, (ing, res) in need_recipes.items():
        r = raw["recipe"][rn]
        cat = rcats(r)
        e = r.get("energy_required", 0.5)
        row = {"category": cat, "time": e, "in": ing, "out": res, "flag": flag("recipe", rn),
               "crafts_per_s": round(crafts[rn], 6), "machines": {}}
        for mn, m in machines.items():
            if m["allowed"] and set(cat) & set(raw[m["type"]][mn].get("crafting_categories", [])):
                row["machines"][mn] = round(crafts[rn] * e / m["speed"], 4)
        recipes_out[rn] = row

    used = {i["name"] for ing, res in need_recipes.values() for i in ing + res} | {a.target}
    def item_row(n):
        if n in fluids:
            f = fluids[n]; return {"kind": "fluid", "flag": flag("fluid", n),
                                   "temp": f.get("default_temperature")}
        t, p = items[n]
        return {"kind": "item", "type": t, "stack": p["stack_size"], "flag": flag(t, n)}
    items_out = {n: item_row(n) for n in sorted(used) if n in items or n in fluids}

    logistics = {}
    for t in LOGISTIC_TYPES:
        for n, p in raw.get(t, {}).items():
            if p.get("hidden"): continue
            row = {"type": t, "flag": flag(t, n), "size": size_of(p)}
            if "speed" in p: row["speed_tiles_tick"] = p["speed"]; row["items_per_s_per_lane_x2"] = round(p["speed"] * 480, 3)
            if t == "inserter":
                row.update(rotation_speed=p.get("rotation_speed"), power_kw=parse_power_kw(p.get("energy_usage")),
                           pickup_position=p.get("pickup_position"), insert_position=p.get("insert_position"),
                           stack_bonus=p.get("stack_size_bonus"), filter=p.get("filter_count"))
            if t.startswith("pipe"): row["fluid_capacity"] = (p.get("fluid_box") or {}).get("volume")
            if t == "electric-pole":
                row.update(wire_reach=p.get("maximum_wire_distance"), supply_area=p.get("supply_area_distance"))
            logistics[n] = row

    out = {"meta": {"target": a.target, "rate_per_s": a.rate, "source_dump": os.path.basename(dump),
                    "flag_method": "vanilla-dump" if vanilla else f"prefix {a.mod_prefix} ('vanilla?' = unverified)",
                    "belt_note": "items_per_s_per_lane_x2 = speed*480 = total items/s on a full belt (both lanes)"},
           "boundary_flows_per_s": {k: round(v, 6) for k, v in sorted(boundary_flow.items())},
           "recipes": recipes_out,
           "recipes_without_allowed_machine": sorted(r for r, x in recipes_out.items() if not x["machines"]),
           "alternative_recipes_not_expanded": dict(alt),
           "items": items_out, "machines": machines, "logistics": logistics,
           "warnings": sorted(warnings)}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1 if a.pretty else None, separators=None if a.pretty else (",", ":"))
    print(f"Wrote {a.out} ({os.path.getsize(a.out)/1024:.1f} KB): {len(recipes_out)} recipes, "
          f"{len(items_out)} items/fluids, {len(machines)} machines, {len(logistics)} logistics")
    print("Boundary items reached (CHECK these are what you really supply):")
    for k, v in sorted(boundary_flow.items()): print(f"  {k}: {v:.4f}/s")
    for w in sorted(warnings): print("WARNING:", w)

if __name__ == "__main__":
    main()
