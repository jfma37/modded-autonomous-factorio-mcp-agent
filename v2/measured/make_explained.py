import json, pathlib, html
H = pathlib.Path(__file__).parent; V2 = H.parent
f = json.load(open(H / "floorplan-v2.json")); ls = json.load(open(V2 / "data" / "linesheet-v2.json"))
AC = {"bob-robot-brain-4":"RB4","processing-unit":"PU","advanced-circuit":"AC","electronic-circuit":"EC","cp-electronic-circuit-board":"EC-B",
"bob-basic-electronic-components":"BEC","bob-tinned-copper-cable":"TCC","copper-cable":"CC","carbon":"CAR","bob-solder":"SOL","bob-solder-alloy":"SAL",
"bob-resin-wood":"RES","bob-synthetic-wood":"SWD","bob-basic-circuit-board":"BCB","bob-wooden-board":"WDB","cp-advanced-circuit-board":"AC-B",
"bob-circuit-board":"CB","bob-phenolic-board":"PHB","bob-electronic-components":"ECO","plastic-bar":"PLA","bob-silicon-wafer":"WAF",
"cp-processing-board":"PU-B","bob-superior-circuit-board":"SCB","bob-fibreglass-board":"FGB","bob-glass":"GLS","bob-integrated-electronics":"IE",
"bob-advanced-processing-unit":"APU","cp-advanced-processing-board":"APU-B","bob-multi-layer-circuit-board":"MLB","bob-processing-electronics":"PEL",
"bob-gilded-copper-cable":"GCC","bob-silicon-nitride":"SIN","bob-silicon-powder":"SIP","bob-module-case":"MCS"}
assert set(AC) == {r["recipe"] for r in ls["recipes"]}, set(r["recipe"] for r in ls["recipes"]) ^ set(AC)
mach = {r["recipe"]: r for r in ls["recipes"]}
COL = {"bob-electronics-machine-3":"#cfe3ff","bob-assembling-machine-6":"#d9f2d0","bob-electric-chemical-mixing-furnace-2":"#ffe6b8","bob-chemical-plant-4":"#f0d4f0"}
SY = 1.5; CW = 118; GAPX = 34; TOP = 92
bands = f["bands"]; maxh = max(b["height"] for b in bands)
W = 150 + len(bands) * (CW + GAPX); Hh = TOP + maxh * SY + 40
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}" font-family="Segoe UI,Arial,sans-serif">']
s.append(f'<rect width="{W}" height="{Hh}" fill="#fff"/>')
# wall
wy = TOP; s.append(f'<text x="10" y="{TOP-40}" fill="#c00000" font-size="15" font-weight="700">BOUNDARY WALL</text><text x="10" y="{TOP-22}" fill="#555" font-size="10">supplied items and fluids</text>')
for w in f["wall"]:
    hh = max(26, w["h"] * 3.2); lbl = w["item"].replace("bob-", "")
    s.append(f'<rect x="8" y="{wy}" width="132" height="{hh-2}" fill="{"#e8f0ff" if w["type"]=="pipe" else "#f4f4f4"}" stroke="#888"/>'
             f'<text x="12" y="{wy+10}" font-size="9">{html.escape(lbl)}</text><text x="12" y="{wy+hh-6}" font-size="8" fill="#555">{w["rate"]:.0f}/s · {w["ports"]} {w["type"]}{"s" if w["ports"]>1 else ""}</text>')
    wy += hh
for i, b in enumerate(bands):
    x0 = 150 + i * (CW + GAPX)
    s.append(f'<text x="{x0}" y="{TOP-40}" fill="#c00000" font-size="15" font-weight="700">BAND {i+1} (depth {b["depth"]})</text>')
    s.append(f'<text x="{x0}" y="{TOP-18}" fill="#555" font-size="10">{b["strips"]} strips · {b["width"]} wide · {b["height"]} tall · {b["trunk_belts"]} belts leave</text>')
    s.append(f'<rect x="{x0-4}" y="{TOP-6}" width="{CW+8}" height="{b["height"]*SY+12}" fill="none" stroke="#c00000" stroke-dasharray="4 3"/>')
    for st in [t for t in f["strips"] if t["depth"] == b["depth"]]:
        y = TOP + st["y"] * SY; h = st["L"] * SY - 2
        a = AC[st["recipe"]]
        s.append(f'<rect x="{x0}" y="{y}" width="{CW}" height="{h}" fill="{COL[st["machine"]]}" stroke="#335" rx="3"/>')
        txt = f'{a} ×{st["machines"]}' if h > 14 else a
        s.append(f'<text x="{x0+CW/2}" y="{y+min(h-3,12)}" text-anchor="middle" font-size="{11 if h>14 else 8}" font-weight="700">{txt}</text>')
        if h > 28: s.append(f'<text x="{x0+CW/2}" y="{y+24}" text-anchor="middle" font-size="8" fill="#444">{st["W"]}×{st["L"]} tiles</text>')
s.append('</svg>')
svg = "\n".join(s)
rows = "".join(f'<tr><td><b>{AC[n]}</b></td><td>{html.escape(n)}</td><td>{mach[n]["machine"].replace("bob-","")}</td><td>{mach[n]["n"]}</td></tr>' for n in sorted(AC, key=lambda k: AC[k]))
k = f["kpi"]
page = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Floorplan v2 explained</title>
<style>body{{font-family:Segoe UI,Arial,sans-serif;margin:24px;max-width:1500px;color:#222}}h1,h2{{color:#c00000}}td,th{{border:1px solid #ccc;padding:3px 8px;font-size:13px}}table{{border-collapse:collapse}}.k td{{font-size:14px}}.sw{{display:inline-block;width:14px;height:14px;border:1px solid #335;vertical-align:middle;margin:0 4px 0 12px}}</style></head><body>
<h1>Floorplan v2 for 1.0 bob-robot-brain-4/s, explained</h1>
<p>Computed layout, not built in the game yet. All rates come from measurements in the v2 world. Each box is a <b>strip</b>: two rows of machines facing a short centre lane of belts or pipes. The acronym is the recipe it makes and <b>×N</b> is how many machines. Box heights are to scale (1 tile = 1.5 px); box widths are drawn the same for readability. Red titles name each band; items flow west to east, deepest ingredient first, robot brain 4 last.</p>
<p><span class="sw" style="background:#cfe3ff"></span>electronics-machine-3 (2×2)<span class="sw" style="background:#d9f2d0"></span>assembling-machine-6 (3×3)<span class="sw" style="background:#ffe6b8"></span>electric-chemical-mixing-furnace-2<span class="sw" style="background:#f0d4f0"></span>chemical-plant-4</p>
<div style="overflow:auto;border:1px solid #ddd">{svg}</div>
<h2>How to read it</h2>
<ul><li><b>Boundary wall</b>: where plates and fluids enter. Belts carry 75 items/s each, one pipe per fluid is enough (pipe flow was not length-limited in tests).</li>
<li><b>Band</b>: all strips at the same dependency depth. Band 1 holds the earliest products (wafers, glass, wood, powders); band 9 holds only the robot brain 4 machines.</li>
<li><b>Strip rule</b>: out belts | inserter | machine | inserter | centre (max 3 belts or pipes, the reach of an adjustable inserter) | inserter | machine | inserter | out belts. Strips are at most 60 tiles long, so big recipes split into several boxes.</li>
<li><b>Inserters</b> use measured belt rates: fast 12.4/s in and 12.5/s out, express 30.4/26.1, express-bulk 38.2/32.0. Two items share a belt, one per lane.</li></ul>
<h2>Numbers</h2>
<table class="k"><tr><td>Machines</td><td>{k["machines"]} (6,568 machine tiles)</td></tr><tr><td>Strips / bands</td><td>{k["strips"]} / {len(bands)}</td></tr>
<tr><td>Bounding box</td><td>{k["bbox_tiles"][0]} × {k["bbox_tiles"][1]} tiles = {k["bbox_area"]:,} tiles²</td></tr>
<tr><td>Strip footprint</td><td>{k["strip_area"]:,} tiles²</td></tr><tr><td>Belts inside strips / trunks (est.)</td><td>{k["internal_belt_tiles"]:,} / {k["trunk_belt_tiles_est"]:,} tiles</td></tr>
<tr><td>Inserters</td><td>{k["inserters"]["fast-inserter"]:,} fast + {k["inserters"]["bob-express-inserter"]} express + {k["inserters"]["bob-express-bulk-inserter"]} express-bulk</td></tr>
<tr><td>Power</td><td>{k["total_mw"]} MW exact load, 1 steam plant of 810 MW (measured), about 125 coal/s</td></tr>
<tr><td>Wall</td><td>33 belts + 9 pipes, 78 tiles tall</td></tr></table>
<h2>Acronyms</h2><table><tr><th>Box</th><th>Recipe</th><th>Machine</th><th>Count</th></tr>{rows}</table>
<p style="color:#666">Checked by check_floorplan.py: 0 overlaps, every recipe has exactly its machine count. Not yet checked: individual belt, pipe and inserter connections and trunk routing.</p></body></html>'''
out = V2 / "plan" / "floorplan-v2-explained.html"; out.write_text(page, encoding="utf-8"); print(out, len(page))
