#!/usr/bin/env python3
"""Layout generator, slices 5 to 8 (components, boards, circuits and units, robot brain 4): 760 bob-electronics-machine-3 in 21 blocks.

Every block is built from the shared cell in celllib.py (pair blocks of two mirrored machine columns, all belts run south, inputs at the top,
products at the bottom, fluid trunks fed at their top tile). The plan below gives, per block: recipe, inner belts A and B, outer belt C, fluid,
and the pair blocks (machines in the west and east column). A belt is one item on both lanes, or (item 1, item 2) = one item per lane.
Machines per block = ceil(need / crafts per machine) from the line sheet; columns are cut so that no belt and no inserter is over its limit
(see celllib.flows). Outputs per slice: <slice>.json/.txt (all blocks side by side, bottoms aligned), <slice>_<block>.json/.txt,
<slice>_report.json, <slice>_kpi.md, <slice>_harness.json/.txt (sources, sinks and poles for a game test).
Usage: gen_slices.py --all-items ../../data/all-items.json --merged ../merged.json --tesi-path ../../agent [--only slice5] [--selftest]"""
import argparse, json, math, sys, copy
ap = argparse.ArgumentParser(); ap.add_argument('--all-items', required=True); ap.add_argument('--merged', required=True)
ap.add_argument('--tesi-path', required=True); ap.add_argument('--linesheet', default='../data/linesheet-v2.json')
ap.add_argument('--only', default=''); ap.add_argument('--selftest', action='store_true'); a = ap.parse_args()
sys.path.insert(0, a.tesi_path)
from tesi.validate import load_sizes, validate, load_power, validate_power
from tesi.blueprint import encode
from tesi.connect import check, load_protos
from tesi.wires import load_wire_reach, wire_poles, validate_wires
import celllib as L
import harnesslib as HL

T, CU, WAF, PL = 'bob-tinned-copper-cable', 'copper-cable', 'bob-silicon-wafer', 'plastic-bar'
BEC, EC, IE, PE = 'bob-basic-electronic-components', 'bob-electronic-components', 'bob-integrated-electronics', 'bob-processing-electronics'
SOL = 'bob-solder'
SLICES = {
    'slice5': ('components', {
        'basic_components': dict(recipe=BEC, A=T, B='carbon', pairs=[(6, 6)] * 8),
        'electronic_components': dict(recipe=EC, A=T, B=WAF, C=PL, pairs=[(10, 10)] * 3 + [(9, 9)] * 3),
        'integrated_electronics': dict(recipe=IE, A=T, B=WAF, C=PL, fluid='sulfuric-acid', pairs=[(11, 11)] * 3 + [(12, 11)]),
        'processing_electronics': dict(recipe=PE, A=WAF, B='bob-gilded-copper-cable', C='bob-silicon-nitride', fluid='sulfuric-acid', pairs=[(7, 7), (7, 6)]),
    }),
    'slice6': ('boards', {
        'wooden_board': dict(recipe='bob-wooden-board', A='wood', pairs=[(2, 2), (2, 1)]),
        'phenolic_board': dict(recipe='bob-phenolic-board', A='wood', B='bob-resin', pairs=[(2, 2), (1, 1)]),
        'fibreglass_board': dict(recipe='bob-fibreglass-board', A=PL, B='bob-glass', pairs=[(2, 2)]),
        'basic_circuit_board': dict(recipe='bob-basic-circuit-board', A=CU, B='bob-wooden-board', pairs=[(3, 3)] * 4 + [(2, 2)]),
        'circuit_board': dict(recipe='bob-circuit-board', A='copper-plate', B='bob-tin-plate', C='bob-phenolic-board', fluid='bob-ferric-chloride-solution', pairs=[(21, 21)] * 2),
        'superior_board': dict(recipe='bob-superior-circuit-board', A='copper-plate', B='bob-silver-plate', C='bob-fibreglass-board', fluid='bob-ferric-chloride-solution', pairs=[(21, 21)]),
        'multi_layer_board': dict(recipe='bob-multi-layer-circuit-board', A='copper-plate', B='bob-gold-plate', C='bob-fibreglass-board', fluid='bob-ferric-chloride-solution', pairs=[(12, 12)]),
        'cp_electronic_board': dict(recipe='cp-electronic-circuit-board', A=BEC, B=SOL, C='bob-basic-circuit-board', pairs=[(2, 2)] * 7),
        'cp_advanced_board': dict(recipe='cp-advanced-circuit-board', A=BEC, B=EC, C=('bob-circuit-board', SOL), pairs=[(11, 10)] * 4),
        'cp_processing_board': dict(recipe='cp-processing-board', A=EC, B=('bob-superior-circuit-board', SOL), C=(IE, BEC), pairs=[(6, 5)] * 2 + [(5, 5)] * 2),
        'cp_advanced_processing_board': dict(recipe='cp-advanced-processing-board', A=(BEC, EC), B=('bob-multi-layer-circuit-board', SOL), C=(IE, PE), pairs=[(3, 3)] * 4),
    }),
    'slice7': ('circuits and processing units', {
        'electronic_circuit': dict(recipe='electronic-circuit', A='cp-electronic-circuit-board', B='iron-plate', pairs=[(4, 4), (3, 3)]),
        'advanced_circuit': dict(recipe='advanced-circuit', A=CU, B='electronic-circuit', C=('cp-advanced-circuit-board', 'bob-aluminium-plate'), pairs=[(13, 13), (13, 12)]),
        'processing_unit': dict(recipe='processing-unit', A='advanced-circuit', B='cp-processing-board', C='bob-titanium-plate', fluid='sulfuric-acid', pairs=[(11, 10)]),
        'advanced_processing_unit': dict(recipe='bob-advanced-processing-unit', A='electronic-circuit', B=('cp-advanced-processing-board', 'bob-gold-plate'), C='processing-unit', fluid='bob-nitric-acid', pairs=[(4, 4)]),
    }),
    'slice8': ('robot brain 4 and module case', {
        'robot_brain_4': dict(recipe='bob-robot-brain-4', A=SOL, B=('processing-unit', 'bob-advanced-processing-unit'), C='bob-module-case', pairs=[(3, 3)]),
        'module_case': dict(recipe='bob-module-case', A=PL, B='steel-plate', pairs=[(2, 1)]),
    }),
}
sizes = load_sizes(a.all_items); protos, recipes = load_protos(a.merged); supply, consumers = load_power(a.all_items); reach = load_wire_reach(a.all_items)
sheet = {r['recipe']: r for r in json.load(open(a.linesheet))['recipes']}
EELOADER, LOADER, VOID, IPIPE = 'ee-infinity-loader', 'mdrn-ultimate-loader', 'void-chest', 'infinity-pipe'
INS = (L.FAST, L.LFAST, L.EXP, L.LEXP)
KW = {L.FAST: 24.3, L.LFAST: 24.3, L.EXP: 90.7, L.LEXP: 90.7}         # measured kW at full duty


def cps_of(recipe): return protos[L.EM3]['crafting_speed'] / recipes[recipe].get('energy_required', .5)


def check_block(bp, recipe, feeds):
    bp['blueprint']['wires'] = bp['blueprint'].get('wires', []) + wire_poles(bp, reach)
    e3 = validate_wires(bp, reach)
    e1 = validate(bp, sizes); e2 = validate_power(bp, sizes, supply, consumers, substation=L.POLE) + e3
    r = check(bp, protos, sizes, recipes, {recipe: cps_of(recipe)} if isinstance(recipe, str) else recipe)
    ff = L.fluid_feed_check(bp['blueprint']['entities'], feeds, protos, recipes) if feeds else ([], 0)
    return e1, e2, r, ff


def run_slice(sname):
    title, plan = SLICES[sname]
    report, blocks = {}, []
    for bname, cfg in plan.items():
        cps = cps_of(cfg['recipe']); n = sum(x + y for x, y in cfg['pairs'])
        ents, ports, need, out_item, out_rate, H, Wd = L.build_block(cfg, recipes, cps)
        rows, ferr = L.flows(dict(cfg, out_item=out_item), need, out_rate, ports)
        feeds = [((p['x'], 0), p['items'][0]) for p in ports if p['kind'] == 'pipe']
        bp = L.pack(ents, f'tesi v2 {sname} {bname}')
        e1, e2, r, ff = check_block(bp, cfg['recipe'], feeds)
        sc = L.slot_check(ents, ports, protos, recipes, {cfg['recipe']: cps}); ferr = ferr + sc
        cnt = {}
        for e in ents: cnt[e['name']] = cnt.get(e['name'], 0) + 1
        x0, y0, x1, y1 = L.bbox(ents, sizes); w, h = round(x1 - x0), round(y1 - y0)
        crafts_need = sheet[cfg['recipe']]['crafts_per_s']; crafts = n * cps
        ins_kw = sum(cnt.get(k, 0) * KW[k] for k in INS)
        rep = dict(recipe=cfg['recipe'], machines=n, pairs=cfg['pairs'], belts_in=dict(A=cfg.get('A'), B=cfg.get('B'), C=cfg.get('C')), fluid=cfg.get('fluid'),
                   crafts_per_machine=round(cps, 4), crafts_per_s=round(crafts, 3), crafts_needed=crafts_need, margin=round(crafts / crafts_need - 1, 4) if crafts_need else None,
                   product=out_item, product_per_s_full=round(n * out_rate, 2), product_per_s_need=round(crafts_need * out_rate / cps, 2),
                   inputs_per_s_full={i: round(n * v, 2) for i, v in need.items()}, bbox=[w, h], bbox_tiles=w * h, machine_tiles=4 * n, tiles_per_machine=round(w * h / n, 2),
                   belts=cnt.get(L.BELT, 0), fast=cnt.get(L.FAST, 0), long_fast=cnt.get(L.LFAST, 0), express=cnt.get(L.EXP, 0), long_express=cnt.get(L.LEXP, 0),
                   poles=cnt.get(L.POLE, 0), wires=len(bp['blueprint']['wires']), pipes=cnt.get(L.PIPE, 0), pipe_to_ground=cnt.get(L.PTG, 0),
                   machine_mw=round(n * 0.36, 2), inserter_mw_full_duty=round(ins_kw / 1000, 2),
                   flows=[dict(r_, load={k: round(v, 2) for k, v in r_['load'].items()}) for r_ in rows], flow_errors=ferr,
                   fluid_feed_errors=ff[0], fluid_ports=ff[1], validate_errors=e1, power_errors=e2, connect_errors=r['errors'], connect_warnings=r['warnings'], info=r['info'],
                   ports=ports)
        report[bname] = rep
        json.dump(bp, open(f'{sname}_{bname}.json', 'w')); open(f'{sname}_{bname}.txt', 'w').write(encode(bp))
        blocks.append((bname, ents, ports, x0, y0, w, h))
        nerr = len(e1) + len(e2) + len(r['errors']) + len(ff[0]) + len(ferr)
        print(f"{sname} {bname:30s} {n:3d} m  {w:3d}x{h:<3d}={w * h:5d}  crafts {crafts:7.2f}/{crafts_need:<7} errors {len(e1)}/{len(e2)}/{len(r['errors'])}/fluid {len(ff[0])} ({ff[1]})/flow+slots {len(ferr)}  warn {len(r['warnings'])}")
        for m_ in (e1 + e2 + r['errors'] + ff[0] + ferr + r['warnings'])[:8]: print('     ', m_)
    # combined: blocks side by side, 2 tile gap, bottoms aligned
    hmax = max(b[6] for b in blocks); allents, allports, xoff = [], [], 0
    for bname, ents, ports, x0, y0, w, h in blocks:
        dx, dy = xoff - x0, hmax - h - y0
        for e in ents:
            e2_ = copy.deepcopy(e); e2_['position']['x'] += dx; e2_['position']['y'] += dy; allents.append(e2_)
        for p in ports: allports.append(dict(p, x=p['x'] + dx, y=p['y'] + dy, block=bname))
        xoff += w + 2
    whole = L.pack(allents, f'tesi v2 {sname} {title}')
    rates = {c['recipe']: cps_of(c['recipe']) for c in plan.values()}
    feeds = [((math.floor(p['x']), math.floor(p['y'])), p['items'][0]) for p in allports if p['kind'] == 'pipe']
    e1, e2, r, ff = check_block(whole, rates, feeds)
    nets = [m for m in e2 if 'separate networks' in m]; e2 = [m for m in e2 if m not in nets]
    tot = dict(machines=sum(v['machines'] for v in report.values()), bbox_tiles_sum=sum(v['bbox_tiles'] for v in report.values()), machine_tiles=sum(v['machine_tiles'] for v in report.values()),
               machine_mw=round(sum(v['machine_mw'] for v in report.values()), 2), inserter_mw_full_duty=round(sum(v['inserter_mw_full_duty'] for v in report.values()), 2),
               belts=sum(v['belts'] for v in report.values()), inserters=sum(v['fast'] + v['long_fast'] + v['express'] + v['long_express'] for v in report.values()),
               poles=sum(v['poles'] for v in report.values()), pipes=sum(v['pipes'] + v['pipe_to_ground'] for v in report.values()), wires=len(whole['blueprint']['wires']),
               whole_bbox=[xoff - 2, hmax], whole_pole_networks=nets[0] if nets else 'one network',
               whole_errors=dict(validate=e1, power=e2, connect=r['errors'], fluid=ff[0]), whole_warnings=r['warnings'])
    report['_total'] = tot
    json.dump(whole, open(sname + '.json', 'w')); open(sname + '.txt', 'w').write(encode(whole))
    print(f"{sname} total {tot['machines']} machines, sum of block boxes {tot['bbox_tiles_sum']} tiles, whole {tot['whole_bbox']}, errors {len(e1)}/{len(e2)}/{len(r['errors'])}/{len(ff[0])}, warnings {len(r['warnings'])}, {tot['whole_pole_networks']}")
    for m_ in (e1 + e2 + r['errors'] + ff[0] + r['warnings'])[:8]: print('     ', m_)
    h = harness(whole, allports, rates, f'tesi v2 {sname} test harness')
    report['_harness'] = h
    json.dump(report, open(sname + '_report.json', 'w'), indent=1)
    open(sname + '_kpi.md', 'w').write(kpi_md(sname, title, plan, report))
    return report


def harness(whole, ports, rates, label):
    """Sources, sinks, poles and wires for a game test (harnesslib.py). The ports recorded by the builder are compared with the ports that
    harnesslib.infer_ports reads from the blueprint alone: both must name the same belts, pipes and items."""
    ctx = dict(sizes=sizes, protos=protos, recipes=recipes, supply=supply, consumers=consumers, reach=reach, rates=rates, validate=validate,
               validate_power=validate_power, check=check, wire_poles=wire_poles, validate_wires=validate_wires)
    key = lambda p: (p['dir'], p['kind'], math.floor(p['x']), tuple(sorted(p['items'])) if p['dir'] == 'out' or p['kind'] == 'pipe' else ())   # input belts of a pair are interchangeable by recipe alone, so only their place is compared
    inferred, notes = HL.infer_ports(whole, sizes, protos, recipes)
    a_, b_ = sorted(key(p) for p in ports if p['kind'] == 'belt'), sorted(key(p) for p in inferred if p['kind'] == 'belt')
    mismatch = [k for k in a_ if k not in b_] + [k for k in b_ if k not in a_]
    fl_a, fl_b = {p['items'][0] for p in ports if p['kind'] == 'pipe'}, {p['items'][0] for p in inferred if p['kind'] == 'pipe'}
    if fl_a != fl_b: mismatch.append(('fluids', sorted(fl_a), sorted(fl_b)))      # neighbouring trunks of one fluid join, so pipes are compared by fluid
    bp, rep = HL.build_harness(whole, ports, label, ctx)
    name = label.split()[2]
    json.dump(bp, open(name + '_harness.json', 'w')); open(name + '_harness.txt', 'w').write(encode(bp))
    rep.update(ports_recorded=len(a_), ports_inferred=len(b_), port_mismatch=mismatch, infer_notes=notes)
    print(f"  harness: {rep['entities']} entities, {rep['sources']} sources, {rep['sinks']} sinks, errors {len(rep['validate_errors'])}/{len(rep['power_errors'])}/{len(rep['connect_errors'])}, "
          f"ports recorded {len(a_)} / read back {len(b_)}, mismatches {len(mismatch)}")
    for m_ in (rep['validate_errors'] + rep['power_errors'] + rep['connect_errors'] + mismatch)[:6]: print('     ', m_)
    return rep


def kpi_md(sname, title, plan, rep):
    t = rep['_total']; hz = rep['_harness']
    nm = lambda s: s.replace('bob-', '')
    lane = lambda spec: (nm(spec) if isinstance(spec, str) else ' / '.join(nm(x) for x in spec)) if spec else '-'
    out = [f'# {sname.capitalize()} KPI: {title}', '', 'Generated by `gen_slices.py` (cells from `celllib.py`, do not edit by hand). Offline design; game test pending.', '',
           '## Line balance', '', '| Block | Recipe | Machines | Crafts/s each | Crafts/s total | Need (line sheet) | Margin | Product /s at need |', '|---|---|---|---|---|---|---|---|']
    for b in plan:
        r = rep[b]; out.append(f"| {b} | {r['recipe']} | {r['machines']} | {r['crafts_per_machine']:g} | {r['crafts_per_s']:g} | {r['crafts_needed']:g} | {r['margin']:+.1%} | {r['product_per_s_need']:g} |")
    out += ['', 'Crafts/s each = crafting speed 4 / recipe time. Machines = ceil(need / crafts each).', '',
            '## Belts and cells', '', 'A, B = shared inner belts of a pair block, C = outer input belt of each column; "x / y" = one item per lane. Fluid = pipe trunk on each outer edge.', '',
            '| Block | A | B | C | Fluid | Pair blocks (west+east) | w x h | Tiles | Tiles/machine |', '|---|---|---|---|---|---|---|---|---|']
    for b, cfg in plan.items():
        r = rep[b]
        out.append(f"| {b} | {lane(cfg.get('A'))} | {lane(cfg.get('B'))} | {lane(cfg.get('C'))} | {nm(cfg['fluid']) if cfg.get('fluid') else '-'} | {' / '.join(f'{x}+{y}' for x, y in cfg['pairs'])} | {r['bbox'][0]} x {r['bbox'][1]} | {r['bbox_tiles']} | {r['tiles_per_machine']} |")
    out += [f"| **total** | | | | | | | {t['bbox_tiles_sum']} | {t['bbox_tiles_sum'] / t['machines']:.1f} |", '',
            '## Parts and power', '', '| Block | Belts | Fast | Long fast | Express | Long express | Poles | Wires | Pipes | Pipe-to-ground | Machine MW | Inserter MW (full duty) |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for b in plan:
        r = rep[b]; out.append(f"| {b} | {r['belts']} | {r['fast']} | {r['long_fast']} | {r['express']} | {r['long_express']} | {r['poles']} | {r['wires']} | {r['pipes']} | {r['pipe_to_ground']} | {r['machine_mw']} | {r['inserter_mw_full_duty']} |")
    out += [f"| **total** | {t['belts']} | | | | | {t['poles']} | | {t['pipes']} | | {t['machine_mw']} | {t['inserter_mw_full_duty']} |", '',
            f"{t['machines']} machines, {t['machine_tiles']} machine tiles, {t['bbox_tiles_sum']} tiles in the block boxes ({t['bbox_tiles_sum'] / t['machine_tiles']:.2f} per machine tile). "
            f"Machine power is the full-load figure (360 kW each, plus about 16 kW idle drain measured in slice 3); inserters at full duty are an upper bound.", '',
            '## Belt loads at full machine speed', '', 'Limits: input belt 75 /s (one item) or 37.5 /s per lane (split belt); output lanes at most 30 /s (80%, slice 3 lesson); inserters at most 80% of the measured rate.', '',
            '| Block | Belt | Items | Machines on it | Load /s (max over the pair blocks) |', '|---|---|---|---|---|']
    for b in plan:
        best = {}
        for f in rep[b]['flows']:
            k = f['belt']; tot_ = max(f['load'].values()) if (k == 'O' or len(f['items']) > 1) else sum(f['load'].values())
            if k not in best or tot_ > best[k][0]: best[k] = (tot_, f)
        for k, (v, f) in best.items():
            out.append(f"| {b} | {k} | {' / '.join(nm(i) for i in f['items'])} | {f['machines']} | {', '.join(f'{nm(i)} {x:g}' for i, x in f['load'].items())} |")
    nerr = sum(len(rep[b][k]) for b in plan for k in ('validate_errors', 'power_errors', 'connect_errors', 'fluid_feed_errors', 'flow_errors')) + sum(len(v) for v in t['whole_errors'].values())
    nwarn = sum(len(rep[b]['connect_warnings']) for b in plan) + len(t['whole_warnings'])
    out += ['', '## Checks', '',
            f"- `validate` (collisions, inserter ends, duplicate numbers), `validate_power` + `validate_wires` (supply areas, copper wires in the blueprint), `connect.check` (belts, pipes, ports, inserter rates), the fluid feed check in `celllib.py` "
            f"({sum(rep[b]['fluid_ports'] for b in plan)} fluid ports) and the belt load check: **{nerr} errors, {nwarn} warnings** on the {len(plan)} blocks and the combined blueprint.",
            f"- Combined test layout {t['whole_bbox'][0]} x {t['whole_bbox'][1]}: blocks 2 tiles apart, pole networks: {t['whole_pole_networks']}.",
            f"- Test harness (`{sname}_harness.txt`): {hz['entities']} entities, {hz['sources']} sources (`ee-infinity-loader` with one filter per lane, infinity pipes), {hz['sinks']} sinks (`mdrn-ultimate-loader` into `void-chest`), "
            f"errors {len(hz['validate_errors'])}/{len(hz['power_errors'])}/{len(hz['connect_errors'])}. The ports read back from the blueprint alone (`harnesslib.infer_ports`: place of every input and output belt, every product, every fluid) match the ports the builder recorded: {len(hz['port_mismatch'])} mismatches.", '']
    return '\n'.join(out) + '\n'


def selftest():
    """Seeded defects on real blocks: each one must be reported by one of the checks."""
    def blk(sname, bname):
        cfg = SLICES[sname][1][bname]; cps = cps_of(cfg['recipe'])
        ents, ports, need, out_item, out_rate, H, Wd = L.build_block(cfg, recipes, cps)
        return cfg, ents, ([((p['x'], 0), p['items'][0]) for p in ports if p['kind'] == 'pipe'], ports)
    def errors(cfg, ents, fp):
        feeds, ports = fp
        bp = L.pack(copy.deepcopy(ents), 'selftest'); e1, e2, r, ff = check_block(bp, cfg['recipe'], feeds)
        return e1 + e2 + r['errors'] + ff[0] + r['warnings'] + L.slot_check(bp['blueprint']['entities'], ports, protos, recipes, {cfg['recipe']: cps_of(cfg['recipe'])})
    at = lambda e, x, y: math.floor(e['position']['x']) == x and math.floor(e['position']['y']) == y
    cases = [
        ('express inserter for 16 basic components/s replaced by a fast one', 'slice6', 'cp_electronic_board', lambda es: [dict(e, name=L.FAST) if e['name'] == L.EXP and at(e, 5, 0) else e for e in es]),
        ('port pipe of a fluid machine removed', 'slice5', 'integrated_electronics', lambda es: [e for e in es if not (e['name'] == L.PIPE and at(e, 5, 2))]),
        ('pipe-to-ground at a port turned the wrong way', 'slice5', 'integrated_electronics', lambda es: [dict(e, direction=L.W) if e['name'] == L.PTG and at(e, 4, 2) else e for e in es]),
        ('trunk pipe gap', 'slice6', 'circuit_board', lambda es: [e for e in es if not (e['name'] == L.PIPE and at(e, 0, 1))]),
        ('pole removed', 'slice5', 'basic_components', lambda es: [e for e in es if not (e['name'] == L.POLE and at(e, 1, 5))]),
        ('inserter moved onto a belt tile', 'slice5', 'electronic_components', lambda es: [dict(e, position=dict(x=e['position']['x'] + 1, y=e['position']['y'])) if e['name'] == L.FAST and at(e, 5, 0) else e for e in es]),
        ('input belt tile missing', 'slice5', 'electronic_components', lambda es: [e for e in es if not (e['name'] == L.BELT and at(e, 6, 3))]),
        ('long inserter replaced by a short one (reaches an inserter, not the far belt)', 'slice6', 'cp_advanced_board', lambda es: [dict(e, name=L.FAST) if e['name'] == L.LFAST and at(e, 5, 1) else e for e in es]),
    ]
    ok = 0
    cfg0, ents0, f0 = blk('slice5', 'integrated_electronics'); base = errors(cfg0, ents0, f0)
    print('baseline (integrated electronics):', len(base), 'findings')
    for label, sname, bname, mut in cases:
        cfg, ents, feeds = blk(sname, bname); before = len(errors(cfg, ents, feeds)); found = errors(cfg, mut(copy.deepcopy(ents)), feeds)
        hit = len(found) > before; ok += hit
        print(f"  {'caught' if hit else 'MISSED'}: {label} ({sname} {bname}): {found[0] if found else '-'}")
    lane = dict(SLICES['slice5'][1]['basic_components'], pairs=[(8, 8)])
    need, oi, orate = L.per_machine(lane, recipes, cps_of(lane['recipe'])); fe = L.flows(dict(lane, out_item=oi), need, orate, [])[1]
    ok += bool(fe); print(f"  {'caught' if fe else 'MISSED'}: 8 basic component machines on one output belt: {fe[0] if fe else '-'}")
    passed = ok == len(cases) + 1
    print('selftest', 'passed' if passed else f'FAILED ({ok} of {len(cases) + 1})')
    return passed


def error_count(rep):
    """Every check error in one slice report: the blocks, the combined blueprint and the test harness."""
    blocks = sum(len(v[k]) for n, v in rep.items() if not n.startswith('_') for k in ('validate_errors', 'power_errors', 'connect_errors', 'fluid_feed_errors', 'flow_errors'))
    whole = sum(len(v) for v in rep['_total']['whole_errors'].values())
    harn = sum(len(rep['_harness'][k]) for k in ('validate_errors', 'power_errors', 'connect_errors', 'port_mismatch'))
    return blocks + whole + harn


if a.selftest:
    sys.exit(0 if selftest() else 1)
failed = {}
for s in SLICES:
    if a.only and s not in a.only.split(','): continue
    n = error_count(run_slice(s))
    if n: failed[s] = n
if failed: print('FAILED: check errors', failed); sys.exit(1)
