#!/usr/bin/env python3
"""KPI table of the final assembly: kpi.py [--out final]  ->  <out>_kpi.md and <out>_kpi.json.
Reads <out>.json (blueprint), <out>_report.json and <out>_routes.json written by assemble.py, rebuilds the block list and the netlist
(same code as assemble.py) to tell block-internal entities from routed ones, and adds the line-balancing margins per recipe and a power estimate.
Power: machines draw energy_usage x utilisation (need / capacity) plus a drain of energy_usage / 30 (slice 3 test: 62.88 + 2.1 MW, measured);
inserters at the measured full-duty draw (fast 24.3 kW, express 90.7 kW) times their duty; the slice game test is the measured anchor."""
import argparse, collections, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import model as Mo
from tesi.connect import load_protos
from tesi.provenance import blueprint_digest
from tesi.blueprint import load as load_blueprint  # reads the committed .txt string

MACHINES = ('bob-electronics-machine-3', 'bob-assembling-machine-6', 'bob-electric-chemical-mixing-furnace-2', 'bob-chemical-plant-4')
INS_KW = {'fast-inserter': 24.3, 'long-fast-inserter': 24.3, 'bob-express-inserter': 90.7, 'long-bob-express-inserter': 90.7}   # measured full duty
MEASURED = dict(total=555.7, sink_loaders=25.2, machines_e3=341.0, machines_other=141.0, inserters=48.4)            # v2/measured/slices/results.md
ROBOT = 'bob-robot-brain-4'


def kw(s):
    s = str(s); f = {'kW': 1, 'MW': 1000, 'W': 1e-3}
    for u in ('kW', 'MW', 'W'):
        if s.endswith(u): return float(s[:-len(u)]) * f[u]
    return float(s) / 1000


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='final'); a = ap.parse_args()
    os.chdir(HERE)
    bp = load_blueprint(a.out + '.json')['blueprint']; rep = json.load(open(a.out + '_report.json')); R = json.load(open(a.out + '_routes.json'))
    ents = bp['entities']
    A = os.path.join(Mo.REPO, 'data', 'all-items.json'); M = os.path.join(Mo.V2, 'merged.json'); LS = os.path.join(Mo.V2, 'data', 'linesheet-v2.json')
    sizes, protos, recipes, blocks, util = Mo.load_all(A, M, LS)
    nets, _ = Mo.build_netlist(blocks, sizes, os.path.join(Mo.V2, 'handover'))
    ls = json.load(open(LS)); scale = ls['params'].get('scale', 1.0)
    need = {r['recipe']: r.get('target_crafts_per_s', r['crafts_per_s']) for r in ls['recipes']}   # at 1.0 robot brain /s (the line sheet is sized for scale x that)
    W, H = R['W'], R['H']

    # ---- what each entity belongs to (same order as assemble.emit: blocks, fluids, belts, extra, plant, power)
    kinds = collections.Counter()
    for b in blocks.values():
        k = 'packer' if b.id.startswith('pack') else 'distributor' if b.kind == 'dist' or b.id.startswith('dist') else 'block'
        for e in b.ents: kinds[(k, e['name'])] += 1
    n_block_ents = sum(len(b.ents) for b in blocks.values())
    # routed: fluids and belts from the routes file
    routed = collections.Counter(); belt_len = ug_span = 0; pipe_len = ptg_span = 0
    for nid, path in R['belts'].items():
        n = nets[int(nid)]
        for i, (x, y, d, k) in enumerate(path):
            if i == 0 and n['src'][0] == 'wall': routed['ee-infinity-loader'] += 1; continue
            if k == 0: routed[Mo.BELT] += 1; belt_len += 1
            else:
                routed[Mo.UG] += 1; belt_len += 1
                if k == 2:                                             # span between the entrance before it and this exit
                    px, py = path[i - 1][0], path[i - 1][1]; ug_span += abs(x - px) + abs(y - py) - 1
    for nid, pieces in R['fluids'].items():
        prev = None
        for kind, (x, y), d in pieces:
            if kind == 'source': routed['infinity-pipe'] += 1; pipe_len += 1
            elif kind == 'pipe': routed['pipe'] += 1; pipe_len += 1
            else:
                routed[Mo.PTG] += 1; pipe_len += 1
                if kind == 'exit' and prev: ptg_span += abs(x - prev[0]) + abs(y - prev[1]) - 1
            prev = (x, y)
    total = collections.Counter(e['name'] for e in ents)

    # ---- areas
    def bbox(es):
        ts = [t for e in es for t in Mo.ent_tiles(e, sizes)]
        x0, y0 = min(t[0] for t in ts), min(t[1] for t in ts); x1, y1 = max(t[0] for t in ts), max(t[1] for t in ts)
        return x0, y0, x1 - x0 + 1, y1 - y0 + 1
    plant_names = {'bob-boiler-5', 'bob-steam-turbine-3'}
    fx0, fy0, fw, fh = bbox([e for e in ents if e['position']['x'] >= 0])
    px0, py0, pw, ph = bbox([e for e in ents if e['position']['x'] < 0])
    ax0, ay0, aw, ah = bbox(ents)
    blk_area = {}
    for b in blocks.values():
        k = 'packer' if b.id.startswith('pack') else 'distributor' if b.id.startswith('dist') else 'block'
        blk_area[k] = blk_area.get(k, 0) + b.w * b.h
    occ = set(t for e in ents if e['position']['x'] >= 0 for t in Mo.ent_tiles(e, sizes))
    mach_tiles = sum(len(Mo.ent_tiles(e, sizes)) for e in ents if e['name'] in MACHINES)

    # ---- line balancing per recipe
    cnt = collections.Counter(); speed = {}
    for e in ents:
        if e.get('recipe') and e['name'] in MACHINES:
            cnt[e['recipe']] += 1; speed[e['recipe']] = (e['name'], protos[e['name']]['crafting_speed'])
    rec_rows = []
    for r, c in sorted(cnt.items()):
        m, sp = speed[r]; t = recipes[r].get('energy_required', .5); cap = c * sp / t; nd = need.get(r, 0)
        rec_rows.append(dict(recipe=r, machine=m, n=c, crafts_cap=cap, crafts_need=nd, util=nd / cap if cap else 0, margin=cap / nd - 1 if nd else None))
    robot_cap = next(x['crafts_cap'] for x in rec_rows if x['recipe'] == ROBOT)

    # ---- power estimate
    mw_mach = collections.Counter(); drain = collections.Counter()
    for x in rec_rows:
        u = kw(protos[x['machine']]['energy_usage']) / 1000
        mw_mach[x['machine']] += x['n'] * u * min(1, x['util']); drain[x['machine']] += x['n'] * u / 30
    ins_full = sum(total[n] * k for n, k in INS_KW.items()) / 1000
    pk_ins = sum(v for (k, n), v in kinds.items() if k == 'packer' and 'inserter' in n)
    meas_chain = MEASURED['total'] - MEASURED['sink_loaders'] + pk_ins * 24.3 / 1000
    est = sum(mw_mach.values()) + sum(drain.values())

    # ---- belt counts
    inserters = {n: total[n] for n in INS_KW}
    out = dict(
        blueprint_sha256=blueprint_digest(a.out + '.txt'),
        area=dict(factory=[fw, fh, fw * fh], plant=[pw, ph, pw * ph], with_plant=[aw, ah, aw * ah], blocks=blk_area, occupied_tiles=len(occ), machine_tiles=mach_tiles),
        machines={m: total[m] for m in MACHINES}, recipes=rec_rows, robot_brain_capacity=robot_cap,
        entities=len(ents), counts=dict(total.most_common()), routed=dict(routed), routed_belt_tiles=belt_len, routed_ug_span_tiles=ug_span,
        routed_pipe_tiles=pipe_len, routed_ptg_span_tiles=ptg_span,
        inserters=inserters, packer_inserters=pk_ins,
        power=dict(machines_mw={k: round(v, 1) for k, v in mw_mach.items()}, drain_mw=round(sum(drain.values()), 1), machines_total=round(est, 1),
                   inserters_full_duty=round(ins_full, 1), measured_based=round(meas_chain, 1)),
        nets=dict(total=len(nets), belt=sum(1 for n in nets if n['kind'] == 'belt'), fluid=sum(1 for n in nets if n['kind'] == 'fluid'),
                  wall=sum(1 for n in nets if n['src'][0] == 'wall' and n['kind'] == 'belt'),
                  wall_fluid=sum(1 for n in nets if n['src'][0] == 'wall' and n['kind'] == 'fluid')),
        checks=dict(validate=len(rep['validate_errors']), connect_errors=len(rep['connect_errors']), connect_warnings=len(rep['connect_warnings']),
                    wires=len(rep['wire_errors']), unpowered=len(rep['unpowered']), foreign_feeds=len(rep['foreign_feeds']), pairing=len(rep['pairing_errors']),
                    longest_fluid_segment=rep['connect_info'].get('longest_fluid_segment_tiles')))
    json.dump(out, open(a.out + '_kpi.json', 'w'), indent=1)

    # ---- markdown
    f = lambda v: f'{v:,}'
    L = []
    L.append('# Final assembly v2: KPI table\n')
    L.append(f'Generated by `v2/assembly/kpi.py` from `{a.out}.json`. Design rate: **{robot_cap:.2f} bob-robot-brain-4 /s** '
             f'({cnt[ROBOT]} machines, need 1.00). First whole-chain run (2026-12-13, previous distributors): 0.696 /s, limited by the resin distributor; '
             f'every distributor now passes the splitter simulation (`v2/handover/splitsim.py`). Second run: 0.923 /s, limited by lane packer 7 '
             f'(fast inserters top out near 8.5 /s belt to belt in the factory); packers now rated 7.5 /s per fast inserter. Third run: 0.947 /s, '
             f'no single cause left, 15 recipes at exactly full load. Now every recipe is sized for {scale:g} x the need (line sheet --scale {scale:g}, '
             f'about 5% spare machines, Joseph 2026-12-13); fourth run pending.\n')
    L.append('## Footprint\n')
    L.append('| | width x height | tiles |\n|---|---|---|')
    L.append(f'| Factory (blocks, hand-overs, routed belts and pipes, boundary sources) | {fw} x {fh} | {f(fw * fh)} |')
    L.append(f'| 810 MW steam plant, west of the factory | {pw} x {ph} | {f(pw * ph)} |')
    L.append(f'| Everything (one blueprint) | {aw} x {ah} | {f(aw * ah)} |')
    L.append(f"| Sum of the 26 tested blocks' boxes | | {f(blk_area['block'])} |")
    L.append(f"| Sum of distributor / lane packer boxes | | {f(blk_area.get('distributor', 0))} / {f(blk_area.get('packer', 0))} |")
    L.append(f'| Tiles with an entity inside the factory box | | {f(len(occ))} ({len(occ) / (fw * fh):.0%}) |')
    L.append(f'| Machine tiles | | {f(mach_tiles)} |\n')
    L.append('## Machines\n')
    L.append('| machine | count | tiles each | MW at need | drain MW |\n|---|---|---|---|---|')
    for m in MACHINES:
        L.append(f"| {m} | {total[m]} | {'x'.join(map(str, sizes[m]))} | {mw_mach[m]:.1f} | {drain[m]:.1f} |")
    L.append(f'| **total** | **{sum(total[m] for m in MACHINES)}** | | **{sum(mw_mach.values()):.1f}** | **{sum(drain.values()):.1f}** |\n')
    L.append('## Logistics\n')
    L.append('| entity | total | routed between blocks | inside blocks and hand-overs |\n|---|---|---|---|')
    for n in (Mo.BELT, Mo.UG, Mo.SPLIT, 'pipe', Mo.PTG, 'pipe-to-ground', 'infinity-pipe', 'ee-infinity-loader', Mo.PUMP):
        r = routed.get(n, 0)
        L.append(f'| {n} | {f(total.get(n, 0))} | {f(r)} | {f(total.get(n, 0) - r)} |')
    L.append('')
    L.append(f'- Routed belt length: {f(belt_len)} belt tiles plus {f(ug_span)} tiles crossed underground ({len(R["belts"])} belt nets, '
             f'{out["nets"]["wall"]} of them from the boundary).')
    L.append(f'- Routed pipe length: {f(pipe_len)} pipe tiles plus {f(ptg_span)} tiles crossed underground ({len(R["fluids"])} fluid nets). '
             f'Longest fluid segment {out["checks"]["longest_fluid_segment"]} tiles (limit 320 per axis), so no pump is needed.')
    L.append(f'- Boundary sources: {routed.get("ee-infinity-loader", 0)} item loaders and {routed.get("infinity-pipe", 0)} fluid sources on the factory edge; '
             f'the plant has its own coal loaders and water pipes.')
    L.append('- Inserters: ' + ', '.join(f'{n} {f(v)}' for n, v in inserters.items()) + f' (total {f(sum(inserters.values()))}; {pk_ins} of them in lane packers).')
    L.append(f"- Power poles: bob-substation-4 {total['bob-substation-4']}, bob-medium-electric-pole-4 {total['bob-medium-electric-pole-4']} (one copper network).\n")
    L.append('## Power\n')
    L.append('| | MW |\n|---|---|')
    L.append(f'| Machines at need (energy_usage x utilisation) | {sum(mw_mach.values()):.1f} |')
    L.append(f'| Machine drain (energy_usage / 30) | {sum(drain.values()):.1f} |')
    L.append(f'| Inserters, upper bound (all at full duty) | {ins_full:.1f} |')
    L.append(f'| **Estimate from the measured slice test** (555.7 on the plant, minus 25.2 for the test sink loaders, plus {pk_ins} packer inserters) | **{meas_chain:.1f}** |')
    L.append(f'| Plant limit (collapses at 810, keep below 805) | 805 |')
    L.append(f'\nPower per output: about **{meas_chain:.0f} MW per robot brain /s**.\n')
    L.append('## Line balancing per recipe\n')
    L.append(f'Capacity = machines x crafting speed / recipe time; need at 1.0 robot brain /s from the line sheet (`v2/data/linesheet-v2.json`, sized for {scale:g} x the need, so the target margin is {scale - 1:.0%}).\n')
    L.append('| recipe | machine | n | crafts/s capacity | crafts/s need | utilisation | margin |\n|---|---|---|---|---|---|---|')
    for x in sorted(rec_rows, key=lambda x: (x['margin'] is None, x['margin'] if x['margin'] is not None else 0)):
        mg = '' if x['margin'] is None else f"{x['margin']:.1%}"
        L.append(f"| {x['recipe']} | {x['machine'].replace('bob-', '')} | {x['n']} | {x['crafts_cap']:.3f} | {x['crafts_need']:.3f} | {x['util']:.1%} | {mg} |")
    zero = [x['recipe'] for x in rec_rows if x['margin'] is not None and x['margin'] < scale - 1 - 0.005]
    L.append(f'\n{len(zero)} recipes have less than {scale - 1:.0%} spare capacity at 1.0 /s' + (f" ({', '.join(zero)})" if zero else '') + '.\n')
    L.append('## Checks (before export)\n')
    c = out['checks']
    L.append('| check | result |\n|---|---|')
    L.append(f"| Collisions and connection errors (`tesi.validate`) | {c['validate']} |")
    L.append(f"| Belt, pipe, inserter connections (`tesi.connect`, strict) | {c['connect_errors']} errors, {c['connect_warnings']} warnings (all inside tested blocks and packers, see below) |")
    L.append(f"| Routed belts feeding a foreign belt or block | {c['foreign_feeds']} |")
    L.append(f"| Underground belt / pipe-to-ground pairing | {c['pairing']} |")
    L.append(f"| Copper wires (reach) | {c['wires']} errors |")
    L.append(f"| Consumers outside every pole supply area | {c['unpowered']} |")
    L.append('\nThe warnings are: packer inserters moving belt to belt (by design), belt tails after the last pickup inside packers, and lane load '
             'notes (each lane on its own, splitters divide the flow, `tesi/laneflow.py`): "over 80%" means the last inserters wait for gaps, "overloaded" that '
             'the belts ahead cannot take what the machines make at the design rate.\n')
    open(a.out + '_kpi.md', 'w').write('\n'.join(L))
    print('\n'.join(L))


if __name__ == '__main__':
    main()
