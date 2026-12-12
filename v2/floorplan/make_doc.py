#!/usr/bin/env python3
"""Builds ../plan/floorplan-blocks-v2.md from floorplan-v2.json, ../gen/wall_report.json, wall_ports.json, plant_feed_report.json."""
import json, collections
F = json.load(open('floorplan-v2.json')); WR = json.load(open('../gen/wall_report.json')); WP = json.load(open('../gen/wall_ports.json')); PR = json.load(open('../gen/plant_feed_report.json'))
pos = {b: (o['x'] + o['w'] / 2, o['y'] + o['h'] / 2) for b, o in F['blocks'].items()}
edges = []
for e in F['edges']:
    s, t = e['src'], e['dst']; dist = abs(pos[s][0] - pos[t][0]) + abs(pos[s][1] - pos[t][1]); edges.append((e['belts'] * dist, e['belts'], round(dist), s, t, e['items']))
edges.sort(reverse=True); tot = sum(x[0] for x in edges)
L = []
w = L.append
w('# Floorplan and boundary wall, world v2 (offline design)\n')
w('> Superseded the same day by floorplan-reconciled-v3.md (block sizes from the strip construction, wall with measured pipe lines). This file keeps the first estimate (area = 7.2 x machine tiles, placeholder pipe cap 1000 /s).\n')
w('Status: designed offline, validated with the connection checker, NOT yet placed in any world. Every size below is an estimate until real slice outlines replace it, and the fluid line counts use a placeholder pipe capacity until the pipe calibration returns.\n')
w('## 1. What came out\n')
w(f"- **Layout:** {len(F['columns'])} columns of blocks, about {F['width']:.0f} x {F['height']} tiles ({F['bbox_tiles']:,.0f} tiles in the bounding box). Machines cover {F['machine_tiles']:,} tiles of that, which is {F['machine_tiles'] / F['bbox_tiles']:.0%}. The rest is belts, inserters and corridors, so belts and not machines decide the footprint.")
w(f"- **Belts:** {sum(e['belts'] for e in F['edges'])} item belts run between the 18 blocks (about {F['belt_tiles_between_blocks']:,} belt tiles) and {WR['item_belts']} item belts plus {WR['fluid_lines']} fluid lines come from the wall.")
w(f"- **Wall:** a vertical strip in the middle of the layout (x = {F['wall_x']} in plan coordinates), supply leaves it to the west ({WR['rows']['west']} item belts) and to the east ({WR['rows']['east']} item belts). It is {WR['width']:.0f} x {WR['height']:.0f} tiles with {WR['entities']} entities and passes the connection checker with 0 errors and 0 warnings.")
w(f"- **Power plant:** Joseph's fixed 810 MW array ({PR['width']:.0f} x {PR['height']:.0f} tiles with its feeds): 3 coal feeds at the bottom edge, 2 water feeds at the top edge, 0 errors on collisions, power coverage and connections. At full load it burns {PR['coal_per_s_full_load']} coal/s and takes {PR['water_per_s_full_load']} water/s. The chain's machines need 464 MW, so it runs at about 57% of full load before inserter and pole losses.\n")
w('## 2. How the floorplan was made\n')
w('1. **Flows.** `flows.py` reads the registry and finds who makes and who uses every item. Each recipe belongs to one of 18 blocks, grouped by consumer (for example the three tinned-cable users get the cable slice next to them). The result is a block-to-block table of item belts (rate / 75 per belt) and a boundary table.')
w('2. **Block size.** Machine tiles times 7.2. The factor is the mean of the two generated slices (slice 1a 6.6, slice 1b 8.5). It is the weakest number in this plan: with 6.6 the box is about 91,000 tiles, with 8.5 about 113,000.')
w('3. **Search.** `floorplan.py` places blocks in columns and anneals three things: which column and order, the shape of each block, and which gap holds the wall. The cost is belts x Manhattan distance between block centres, plus the same for wall supply, plus the bounding box area. A gap between columns is 8 tiles plus one tile per belt that crosses it, so corridors grow with the traffic they carry.')
w(f"4. **Result.** Cost {F['cost']:,} against {F['naive_cost']:,} for the naive order (slice order, three blocks per column), {1 - F['cost'] / F['naive_cost']:.0%} lower. Six seeds land within 3% of each other, so the cost surface is flat and the exact column order is not meaningful; the wall in the middle and the grouping of big flows are.\n")
w('## 3. Blocks (plan coordinates, top left corner, x grows east, y south)\n')
w('| Block | Contents | Machines | MW | Size w x h | x, y |'); w('|---|---|---|---|---|---|')
CONT = {'CAB-T': 'tinned cable + its cable (slice 1a)', 'CAB-P': 'plain + gilded cable (slice 1b)', 'SOL': 'solder, solder alloy', 'WAF': 'silicon powder, wafers', 'PLA': 'plastic', 'WOOD': 'synthetic wood, resin', 'GLS': 'glass, fibreglass board', 'NIT': 'silicon nitride', 'CRB': 'carbon', 'BEC': 'basic electronic components', 'EC': 'electronic components', 'IE': 'integrated electronics', 'PE': 'processing electronics', 'BRD-E': 'wooden, basic, cp-electronic boards, electronic circuit', 'BRD-A': 'phenolic, circuit, cp-advanced boards, advanced circuit', 'BRD-P': 'superior, cp-processing boards, processing unit', 'BRD-X': 'multi-layer, cp-adv-processing boards, adv processing unit', 'FIN': 'robot brain 4, module case'}
for ci, c in enumerate(F['columns']):
    for b in c:
        o = F['blocks'][b]; w(f"| {b} (col {ci + 1}) | {CONT[b]} | {o['machines']} | {o['mw']} | {o['w']} x {o['h']} | {o['x']}, {o['y']} |")
w('\nMachine total in this plan is 1,241 (the 1,237 of the line sheet, plus 4 because slices 1a and 1b were built with whole cells: 54 + 33 cable machines instead of 84, 36 tinned instead of 35).\n')
w('## 4. Where the belts go\n')
w(f"The ten longest block-to-block flows are {sum(x[0] for x in edges[:10]) / tot:.0%} of the {round(tot):,} belt tiles between blocks:\n")
w('| Flow | Belts | Distance | Share |'); w('|---|---|---|---|')
for c, b, d, s, t, it in edges[:10]: w(f"| {s} to {t} ({'; '.join(i.replace('bob-', '') for i, _ in it[:2])}) | {b} | {d} | {c / tot:.0%} |")
w('\nThree things follow for the next stage (compaction):')
w('- The components that go to the boards are the heaviest trunk: 28 belts if the four items are counted as one stream, 30 once they are split by consumer as follows: 4 + 6 + 2 + 2 (basic), 4 + 4 + 2 (electronic), 3 + 2 (integrated), 1 (processing electronics). Putting each component maker beside the board maker it feeds most, and using direct insertion where one side is small, removes whole belts.')
w('- Tinned cable (11 belts) feeds three component makers. BEC sits 300 tiles from it in this plan; moving the cable slice between BEC, EC and IE is the first thing to try once real outlines exist.')
w('- Solder (5 belts) goes to five consumers and sits far from two of them (BRD-E 222 tiles, BRD-A 331). Its only input from another block is resin (1 belt), so solder is the block to place centrally.\n')
w('## 5. Boundary wall\n')
w(f"**Parts.** Item port: one Editor Extensions infinity loader (type output, coal or plate on both lanes, filter per lane) followed by {8} belt tiles. It needs no chest and no power and fills a whole ultimate belt (measured 74/s on the PC, both lanes full). One belt per port. Fluid port: one infinity pipe at 100% followed by {8} pipes; fluid rows are 2 tiles apart so two fluids can never touch. Alternative `--feed mdrn`: an infinity chest plus a powered `mdrn-ultimate-loader` (measured 75.6/s) with 5 medium poles; it draws about 7 MW at full boundary flow that would have to be left out of the MW metering.\n")
w('**Counts.** ' + ', '.join(f'{v} {k}' for k, v in WR['counts'].items()) + f". Rows: {WR['rows']['east']} item rows east, {WR['rows']['west']} west.\n")
w('| Fluid | Rate /s | Destination | Lines (cap 1000/s placeholder) |'); w('|---|---|---|---|')
fl = collections.defaultdict(lambda: [0, 0.0])
for b in F['boundary']:
    if b['type'] == 'fluid': fl[(b['item'], b['dst'])][1] += b['rate']
for p in WP:
    if p['kind'] == 'fluid': fl[(p['item'], p['dst'])][0] += 1
for (it, dst), (n, r) in sorted(fl.items()): w(f"| {it} | {r:.0f} | {dst} | {n} |")
w('\n| Item | Belts | Destinations |'); w('|---|---|---|')
it = collections.defaultdict(lambda: collections.Counter())
for p in WP:
    if p['kind'] == 'item': it[p['item']][p['dst']] += 1
for k, v in sorted(it.items(), key=lambda kv: -sum(kv[1].values())): w(f"| {k} | {sum(v.values())} | {', '.join(f'{d} x{n}' for d, n in sorted(v.items()))} |")
w('\n**Loader finding (PC, 2026-12-12).** A script test first moved no items. The cause is that `mdrn-ultimate-loader` is electric (2 kW drain + 4 kJ per item) and the EE infinity loader only creates its hidden chest when the build event is raised; a blueprint import raises it. Both now work in the PC test. Infinity chest filters, infinity pipe settings, loader type and direction and both lane filters survive a blueprint import.\n')
w('**Fallback.** `wall_sources.json` lists every source as a call for the existing `place_source` tool, in case infinity settings do not survive the blueprint import (the import test in the calibration run will say).\n')
w('## 6. Power plant block\n')
w(f"The plant is Joseph's fixed array (90 boilers 9 MW, 90 turbines, 12 substations, 135 ultimate belts, 6 undergrounds, 90 fast inserters) moved to start at (1, 0), plus {PR['added']} entities: three EE infinity loaders under the coal entrances (x = {', '.join(str(x) for x in PR['coal_feed_x'])}) and two infinity pipes on top of the water inlets (x = {', '.join(str(x) for x in PR['water_inlet_x'])}). The three coal feeds are EE infinity loaders (coal on both lanes, no chest, no power). Each coal belt carries up to 67.5/s at 810 MW, a loader gives 75/s. Each water inlet has to pass 2,700/s at full load; on the PC one infinity pipe per inlet supplied it and the plant served 100, 543 and 810 MW (it saturates at 810). Coal was fed there by script, so the belts and loaders are still to be run.\n")
w('## 7. What is estimated and what will replace it\n')
w('| Estimate | Replaced by |'); w('|---|---|')
w('| Block footprint = 7.2 x machine tiles | outlines of the generated slices 2 to 8, then the compaction pass |')
w('| Inserter hand size 8, derate 0.8 | MEASURED on the PC: fast 17.8 chest to chest, 12.4 from a belt, 12.5 onto a belt; express 52.9 / 30.4 / 26.1; line sheet, budget and validator still to be updated |')
w('| Pipe cap 1000/s, fluid line counts | the PC test joined tanks and saw no length limit, but that is not a flow rate; a rate test was asked |')
w('| EE loader blueprint field names for lane filters (index, name) | import of wall.txt on the PC (not yet done) |')
w('| Single infinity pipe feeds a 2,700/s plant inlet | MEASURED on the PC: one infinity pipe on each of the two inlets supplied the 5,400/s and the plant held 810 MW (coal was topped up by script there, the coal belts are still to test) |')
w('| Distances as centre-to-centre Manhattan | the routed layout |\n')
w('## 8. Regenerate\n')
w('```\ncd v2/floorplan && python3 flows.py && python3 floorplan.py --lam 0.3 --seed 11 --iters 400000 && python3 make_doc.py\ncd ../gen && python3 gen_wall.py --floorplan ../floorplan/floorplan-v2.json --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wall --pipecap <measured>\npython3 gen_plant.py --plant "../../blueprints/power/810MW steam turbines (fixed).txt" --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out plant_feed\n```\n')
open('../plan/floorplan-blocks-v2.md', 'w').write('\n'.join(L) + '\n')
print(len('\n'.join(L)))
