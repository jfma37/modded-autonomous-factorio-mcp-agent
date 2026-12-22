"""Builds v2/gallery: thumbs, per-step pages, slider index.html, README block. Run from repo root: build_gallery.py [folder with explained/, milestones/, originals/ to copy in]
M13 and M14 come from improvement_pictures.py."""
import os, re, sys, shutil
from PIL import Image
SRC = sys.argv[1] if len(sys.argv) > 1 else None  # png-final; without it the pictures already in the gallery are used
G = 'v2/gallery'
M = [
("M01","2026-12-09","Tidy lanes in the first test world","First world (0.2/s module). Step: connection entities (9,662) rebuilt as straight lanes with splitter taps, so the owner's blueprints feed each other without crossings.","M01_2026-12-09_connection-lanes.png"),
("M02","2026-12-12","Floorplan v2","Start of the 1.0/s test world. Step: first plan of block areas, boundary wall and power plant, sized from the machine counts of the line sheet.","M02_2026-12-12_floorplan-v2.png"),
("M03","2026-12-12","Floorplan v3","Step: strip-based block sizes and a wall with measured pipe lines. Replaces the v2 numbers and fixes the footprint the generators build into.","M03_2026-12-12_floorplan-v3.png"),
("M04","2026-12-12","First full factory","Step: all slices assembled into one factory, 311 x 388 tiles, 0 validator errors. First game run reached 0.696/s, limited by the resin distributor.","M04_2026-12-12_first-full-factory.png"),
("M05","2026-12-13","Boundary-fed factory","Step: distributor and packer fixes. Game runs improved 0.923, 0.947 and 0.963/s with all inputs supplied at the boundary.","M05_2026-12-13_boundary-fed-factory.png"),
("M06","2026-12-13","Run 5: 1.000/s","Step: packer lane-mirror fix. Target reached: 1.000 robot brain 4/s, 1,306 machines, 525 MW, 5.8% idle, every recipe at or above need.","M06_2026-12-13_run5-1.000-per-s.png"),
("M07","2026-12-13","Stage 2 on the run 5 factory","Step: mining, smelting, chemistry and oil added north and west of the factory so it runs from ore, water and crude oil. 1,993 machines, about 1,840 MW.","M07_2026-12-13_stage2-on-run5-factory.png"),
("M08","2026-12-17","Factory with balancers","Step: belt balancer rework. Splitters 967 to 302, belt tiles 150,855 to 134,583.","M08_2026-12-17_factory-with-balancers.png"),
("M09","2026-12-17","Stage 2 with balancers","Step: same balancer rework applied to stage 2, 564 x 797 tiles. Underground ends 5,088 to 1,734.","M09_2026-12-17_stage2-with-balancers.png"),
("M10","2026-12-17","Stage 2 after solder lane fix","Step: solder and lane fix. Factory run 0.9961/s passed; stage 2 steady 1.005/s but with a 75 minute start-up stall.","M10_2026-12-17_stage2-after-solder-lane-fix.png"),
("M11","2026-12-18","Main factory picture","Current factory on main. Same family as M08; it does not show the 12-17 lane fix.","M11_2026-12-18_main-factory.png"),
("M12","2026-12-18","Main stage 2","Step: sodium hydroxide overflow into electric incinerators removes the start-up stall. Steady 0.98/s from minute 46 instead of 91.","M12_2026-12-18_main-stage2.png"),
("M13","2026-12-22","Factory with regrouped distributors","Step: four splitter distributors grouped again so that no group runs with almost no spare supply. 1.0007/s, every gate passed, 12 recipes under need before and none now.","M13_2026-12-22_factory-regrouped-distributors.png"),
("M14","2026-12-22","Whole network with a faster start","Step: silicon plates behind one balancer and more oxygen, with the M13 factory inside. 1.0003/s from a cold start, lowest ten minutes 0.972 instead of 0.930 (gate 0.98 still missed).","M14_2026-12-22_stage2-faster-start.png"),
]
for d in ('explained','milestones','originals','thumbs','steps'): os.makedirs(f'{G}/{d}',exist_ok=True)
for d in ('explained','milestones','originals') if SRC else ():
    for f in os.listdir(f'{SRC}/{d}'):
        if f.endswith('.png'): shutil.copy(f'{SRC}/{d}/{f}',f'{G}/{d}/{f}')
def thumb(src,dst,w=240,h=320):
    im=Image.open(src).convert('RGB'); im.thumbnail((w*2,h*8)); 
    # crop top-aligned box with the picture's aspect, then fit
    im=im.crop((0,0,im.width,min(im.height,int(im.width*h/w)))); im.thumbnail((w,h)); im.save(dst,optimize=False)
for i,(k,d,t,e,f) in enumerate(M):
    thumb(f'{G}/milestones/{f}',f'{G}/thumbs/{k}.png')
    prev=f'[Previous](./{M[i-1][0]}.md)' if i else ''; nxt=f'[Next](./{M[i+1][0]}.md)' if i<len(M)-1 else ''
    open(f'{G}/steps/{k}.md','w',encoding='utf-8').write(f"# {k} ({d}): {t}\n\n{e}\n\n![{k}](../explained/{k}_explained.png)\n\n[Plain picture](../milestones/{f}) | {prev} {nxt} | [All steps](../../../README.md#project-steps-in-pictures)\n")
# slider html
cards=''.join(f'<figure data-i="{i}"><img loading="lazy" src="thumbs/{k}.png" alt="{k}"><figcaption><b>{k}</b> {d}<br>{t}</figcaption></figure>' for i,(k,d,t,e,f) in enumerate(M))
import json
data=json.dumps([{"k":k,"d":d,"t":t,"e":e,"img":f"explained/{k}_explained.png"} for k,d,t,e,f in M])
open(f'{G}/index.html','w',encoding='utf-8').write(f'''<!doctype html><meta charset=utf-8><title>Project steps</title>
<style>body{{font:15px system-ui;margin:0;background:#111;color:#eee}}h1{{padding:12px 20px;margin:0;font-size:20px}}
#strip{{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:10px 20px}}
figure{{margin:0;flex:0 0 240px;scroll-snap-align:start;cursor:pointer;background:#1c1c1c;padding:8px;border-radius:6px}}
figure img{{width:240px;height:320px;object-fit:contain;background:#fff}}figcaption{{font-size:13px;margin-top:6px}}
#sl{{width:calc(100% - 40px);margin:6px 20px}}#box{{display:none;position:fixed;inset:0;background:#000d;overflow:auto;padding:20px}}
#box .in{{max-width:1100px;margin:auto;background:#1c1c1c;padding:16px;border-radius:8px}}#box img{{width:100%;background:#fff}}
button{{font-size:15px;margin:4px 6px 8px 0}}</style>
<h1>Project steps: from first lanes to the 1.0/s network</h1><div id=strip>{cards}</div>
<input id=sl type=range min=0 max=1 value=0 step=any>
<div id=box><div class=in><button id=x>Close</button><button id=p>Previous</button><button id=n>Next</button>
<h2 id=h></h2><p id=e></p><img id=im></div></div>
<script>const D={data};let c=0;const s=document.getElementById('strip'),sl=document.getElementById('sl'),b=document.getElementById('box');
function sync(){{sl.value=s.scrollLeft/Math.max(1,s.scrollWidth-s.clientWidth)}}s.onscroll=sync;
sl.oninput=()=>{{s.scrollLeft=sl.value*(s.scrollWidth-s.clientWidth)}};
function open(i){{c=(i+D.length)%D.length;const o=D[c];h.textContent=o.k+' ('+o.d+'): '+o.t;e.textContent=o.e;im.src=o.img;b.style.display='block';b.scrollTop=0}}
s.onclick=ev=>{{const f=ev.target.closest('figure');if(f)open(+f.dataset.i)}};
x.onclick=()=>b.style.display='none';p.onclick=()=>open(c-1);n.onclick=()=>open(c+1);
onkeydown=ev=>{{if(ev.key=='Escape')b.style.display='none';if(ev.key=='ArrowLeft')open(c-1);if(ev.key=='ArrowRight')open(c+1)}}</script>''')
# README block
row=''.join(f'<td align="center" valign="top"><a href="v2/gallery/steps/{k}.md"><img src="v2/gallery/thumbs/{k}.png" width="160" alt="{k}"></a><br><sub><b>{k}</b> {d}<br>{t}</sub></td>' for k,d,t,e,f in M)
blk=f'''<!-- gallery:start -->
## Project steps in pictures

Swipe the strip sideways (the table scrolls on narrow screens) and click a picture to open it with a short explanation of the project step at that time. A real slider with a pop-up viewer is in [v2/gallery/index.html](v2/gallery/index.html) (open it locally or through GitHub Pages). All 32 original pictures are in [v2/gallery/originals](v2/gallery/originals).

<table><tr>{row}</tr></table>

<!-- gallery:end -->
'''
r=open('README.md',encoding='utf-8').read()
if '<!-- gallery:start -->' in r: r=re.sub(r'<!-- gallery:start -->.*?<!-- gallery:end -->\n',lambda m:blk,r,flags=re.S)
else: r=r.replace('\n---\n\n## 1. Project overview',f'\n---\n\n{blk}\n---\n\n## 1. Project overview',1)
open('README.md','w',encoding='utf-8').write(r)
