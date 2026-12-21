import json
d=json.load(open('lbt.json'))
names={'copper-cable':'copper cable','bob-tinned-copper-cable':'tinned copper cable','bob-gilded-copper-cable':'gilded copper cable','bob-silicon-wafer':'silicon wafer','bob-solder':'solder','bob-basic-electronic-components':'basic electronic components','bob-electronic-components':'electronic components','bob-integrated-electronics':'integrated electronics','bob-processing-electronics':'processing electronics','bob-advanced-processing-unit':'advanced processing unit','cp-advanced-processing-board':'advanced processing board','cp-processing-board':'processing board','cp-advanced-circuit-board':'advanced circuit board','cp-electronic-circuit-board':'electronic circuit board','bob-multi-layer-circuit-board':'multi-layer circuit board','bob-superior-circuit-board':'superior circuit board','bob-circuit-board':'circuit board','bob-basic-circuit-board':'basic circuit board','bob-fibreglass-board':'fibreglass board','bob-phenolic-board':'phenolic board','bob-wooden-board':'wooden board','electronic-circuit':'electronic circuit','advanced-circuit':'advanced circuit','processing-unit':'processing unit','bob-module-case':'module case'}
def table(measured):
    rows=['| Item | Need /s | Machines | Machine cap /s | Inserter cap /s | Belt delivers /s (model) | Measured /s |','|---|---|---|---|---|---|---|']
    for k,v in d.items():
        b,a=v['before'],v['after']
        bi=min(b['cin'],b['cout']); ai=min(a['cin'],a['cout'])
        def ch(x,y,f='%.1f'): return (f%x) if abs(x-y)<0.05 else (f%x)+' → '+(f%y)
        rows.append('| %s | %.1f | %s | %s | %s | %s | %s |'%(names.get(k,k),a['need'],ch(b['n'],a['n'],'%d'),ch(b['mach'],a['mach']),ch(bi,ai),ch(b['deliver'],a['deliver']),measured.get(k,'')))
    return '\n'.join(rows)
