#!/usr/bin/env python3
"""Builds ../plan/floorplan-reconciled-v3.md from floorplan-v3.json, areas-v3.json + areas-v3-calibration.json, ../gen/wall_v3_report.json,
wall_v3_ports.json and the sensitivity runs in sens-v3/. Run from v2/floorplan after areas.py and floorplan.py --areas areas-v3.json ... --out floorplan-v3."""
import json, collections, pathlib
H = pathlib.Path(__file__).resolve().parent
F = json.load(open(H / 'floorplan-v3.json'))
WR = json.load(open(H.parent / 'gen/wall_v3_report.json')); WP = json.load(open(H.parent / 'gen/wall_v3_ports.json'))
AR = json.load(open(H / 'areas-v3.json')); CAL = json.load(open(H / 'areas-v3-calibration.json')); KU = CAL['kappa_used']; RB = CAL['real']
NAMES = {'CAB-T': 'slice 1a', 'CAB-P': 'slice 1b', 'SOL': 'slice 2', 'WAF': 'slice 3', 'PLA': 'slice 4', 'WOOD': 'slice 4', 'NIT': 'slice 4', 'CRB': 'slice 4', 'GLS': 'slices 4 + 6',
         'BEC': 'slice 5', 'EC': 'slice 5', 'IE': 'slice 5', 'PE': 'slice 5', 'BRD-E': 'slices 6 + 7', 'BRD-A': 'slices 6 + 7', 'BRD-P': 'slices 6 + 7', 'BRD-X': 'slices 6 + 7', 'FIN': 'slice 8'}
HO = json.load(open(H.parent / 'handover/handover.json'))
ho_tiles = sum(d['width'] * d['height'] for d in HO['distributors'].values())
box = lambda d: format(int(d['bbox_tiles']), ',')
ratios = ', '.join(f"{RB[b]['ratio']:.2f} ({NAMES[b]}, {RB[b]['built_bbox']:,} vs {RB[b]['strip_area']:,})" for b in RB)
blocks_total = sum(AR.values())
w = []
w += ['# Floorplan v3: the two floorplans reconciled, wall with measured pipe lines (2026-12-12)', '',
      'Offline design, nothing is placed in the game. Rebuild from the repo root: `python3 v2/tools/build_merged.py data/all-items.json v2/merged.json` (merged.json is not committed), then `cd v2/floorplan && python3 areas.py && python3 floorplan.py --areas areas-v3.json --pipecap 2172 --lam 0.3 --seed 11 --iters 400000 --agg --out floorplan-v3 && python3 make_doc_v3.py`, then `cd ../gen && python3 gen_wall.py --floorplan ../floorplan/floorplan-v3.json --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent --out wall_v3 --pipecap 2172`. All 18 blocks are built (slices 1a to 8, final assembly not yet placed): every block size below is a real generated bounding box, no estimate.', '',
      '## 1. Result', '',
      f"- Bounding box **{F['width']:.0f} x {F['height']} = {F['bbox_tiles']:,.0f} tiles** ({F['bbox_tiles'] / 97528 - 1:+.0%} against my first estimate of 97,528 and {F['bbox_tiles'] / 118104 - 1:+.0%} against the PC session's strip floorplan of 118,104). The power plant (67 x 54) comes on top of all three.",
      f"- Machines cover {F['machine_tiles'] / F['bbox_tiles']:.0%} of the box, block outlines {sum(o['w'] * o['h'] for o in F['blocks'].values()) / F['bbox_tiles']:.0%}; the rest is corridors for {sum(e['belts'] for e in F['edges'])} item belts between blocks ({F['belt_tiles_between_blocks']:,} belt tiles) plus {F['belt_tiles_from_wall']:,} belt tiles from the wall to the blocks (straight-line estimates).",
      f"- Wall: {WR['item_belts']} item belts + {WR['fluid_lines']} fluid lines (was 35 + 15), {WR['entities']} entities, {WR['width']:.0f} x {WR['height']:.0f} tiles, 0 validator errors. It sits in gap {F['wall_gap']} of {len(F['columns']) + 1} (gap 0 = west edge, x = {F['wall_x']}), an inner gap as in every search so far.", '',
      '## 2. How the two floorplans were reconciled', '',
      '| | PC session v0 | My first estimate | v3 (this) |', '|---|---|---|---|',
      '| Block size from | 76 strips, each 2 machine rows around a centre of at most 3 belts | machine tiles x 7.2 | the real bounding boxes of the generated slices 1a to 8 |',
      '| Global arrangement | 9 dependency bands side by side, strips stacked in one column per band | 18 blocks in 3 columns, annealed, wall as an inner gap | the same annealing on the v3 sizes |',
      f"| Bounding box | 266 x 444 = 118,104 | 334 x 292 = 97,528 | {F['width']:.0f} x {F['height']} = {box(F)} |",
      '| Pipes | one pipe per fluid (from a tank test that cannot measure flow) | 15 lines at a placeholder 1000 /s | 12 lines at the tested 2,172 /s, long runs as pipe-to-ground chains |', '',
      'Findings:', '',
      '- The PC strip construction is reproduced exactly by `strips.py` (76 strips, 20,526 strip tiles, 6,568 machine tiles).',
      f"- **Built outline over strip area** is {ratios}; together {CAL['kappa_together']:.2f}. The strips leave out poles, crossing belts and cell gaps, but they also assume a wide centre and two output belts per side, so the factor depends on the cell design: columns with one input belt or one pipe per machine come in below the strip estimate (wafers, slice 4, basic components 0.66), cells with 3 input belts and a fluid trunk need 1.5 to 2.4 times.",
      f"- The blocks add up to {blocks_total:,} tiles ({CAL['per_machine_tile']} per machine tile) instead of 47,376 (7.2 per machine tile) in my first estimate.",
      f"- Not in the box yet: the hand-over modules between slices ({len(HO['distributors'])} splitter distributors, about {ho_tiles:,} tiles, and the lane packers, see `v2/handover/handover-plan.md`). They sit in the corridors, which are straight-line estimates here; placing them is final assembly.",
      "- The big difference between the two floorplans is the arrangement, not the blocks: the PC bands leave 83% of the box empty because each band is one tall column (up to 444 tiles), while the annealed arrangement packs the same blocks into 3 columns.",
      '- Inserter counts differ by method, not by design: the PC counts 3,131 (two items sharing a belt share one inserter), my budget 4,220 (one set per port). Power at the design duty 500.4 MW exact / 561.8 MW worst case is the PC figure and is used for the plant.', '',
      '## 3. Blocks', '', '| Block | Machines | Footprint (tiles) | w x h | x, y | Basis |', '|---|---|---|---|---|---|']
for ci, c in enumerate(F['columns']):
    for b in c:
        o = F['blocks'][b]
        w.append(f"| {b} (col {ci + 1}) | {o['machines']} | {AR[b]:,} | {o['w']} x {o['h']} | {o['x']}, {o['y']} | {'built ' + NAMES[b] if b in RB else f'strip x {KU}'} |")
w += ['', '## 4. Boundary wall (measured pipe lines)', '',
      'Fluid line capacity 2,172 /s is a **tested value, not a measured maximum**: 32 bob-chemical-plant-4 on plastic-bar ran at full rate with 2,172 petroleum gas + 1,086 chlorine /s through one supply line of up to 185 pipes. Segments with about 400 or more fluid boxes stopped every plant: most likely the game segment limit (`max_pipeline_extent`, 320 tiles in Factorio 2, shown as overextended), which a pump resets (see the table below). Rule used here: every wall fluid line is one infinity pipe; runs longer than the tested 185 boxes are built as copper-tungsten pipe-to-ground chains (27 tiles per pair, 2 fluid boxes).', '']
cnt = collections.Counter((p['item'], p['kind']) for p in WP)
w += ['| Item | Wall lines | Kind |', '|---|---|---|']
for (it, k), n in sorted(cnt.items(), key=lambda kv: (kv[0][1], -kv[1], kv[0][0])): w.append(f"| {it} | {n} | {k} |")
nitem = sum(n for (it, k), n in cnt.items() if k == 'item')
w += ['', f"Item belts are {nitem} where the minimum from the totals is 31: each consumer block gets its own belt per item, so copper plate takes {cnt[('copper-plate', 'item')]} instead of 11 and silver plate {cnt[('bob-silver-plate', 'item')]} instead of 1. A splitter chain at the wall could save about {nitem - 31} belts; not done yet.", '',
      '### Fluid runs from the wall (straight-line estimate)', '',
      "Segment extent = wall height + run + block height, an upper bound for one fluid segment from the wall's infinity pipe to the last machine. The game marks a segment longer than 320 tiles (`max_pipeline_extent`) as overextended; Joseph's rule (2026-12-12): there, put a 4,800 /s pump (`bob-pump-4`, 80 per tick, 75 kW) in the line, which starts a new segment. The validator (`connect.py`) warns on any segment over the limit.", '',
      '| Fluid | Block | Rate /s | Tiles | Plain pipe (tested up to 185 boxes) | Pipe-to-ground boxes | Segment extent | Pumps |', '|---|---|---|---|---|---|---|---|']
import math
for f in F['fluid_runs']:
    ext = round(WR['height']) + f['est_tiles'] + F['blocks'][f['block']]['h']; npump = max(0, math.ceil(ext / 320) - 1)
    w.append(f"| {f['item']} | {f['block']} | {f['rate']:.0f} | {f['est_tiles']} | {'too long' if f['plain_pipe_over_tested'] else 'ok'} | {f['boxes_pipe_to_ground']} | {ext} | {npump} |")
w += ['', 'Petroleum gas is at exactly the tested rate (2,172 /s), so it has no margin; the first real plastic block should be watched.', '',
      '## 5. Power plant', '',
      '- Fixed 810 MW blueprint, fed by three `ee-infinity-loader` coal belts and two infinity water pipes (see `gen_plant.py`).',
      '- Measured with belt-fed coal: it holds 100 to 805 MW with every boiler fuelled, and **drops to 0 MW at exactly 810 MW** (cause unknown). The factory needs 500.4 MW (561.8 worst case), 62% to 70% of 805, so one plant is enough and the 810 MW edge is never reached.',
      '- Cold start needs a one-time 20 coal per boiler. Plant coal 124.6 /s plus 45.4 /s process coal = 3 coal belts.', '',
      '## 6. Still estimate or open', '',
      f"- Block sizes: all {len(RB)} of 18 blocks are real generated outlines; none is tested in the game yet except slice 3 (wafers, passed).",
      '- Belt tiles are straight-line distances between block centres, not routed.',
      '- Wall to plant connection and the plant position next to the wall are not placed in this plan.',
      '- Pipe throughput has no real maximum yet; part C of `slices-game-test.md` measures the overextended limit and the flow through a pump-split line.']
open(H.parent / 'plan/floorplan-reconciled-v3.md', 'w').write('\n'.join(w) + '\n')
print('\n'.join(w[:14]))
