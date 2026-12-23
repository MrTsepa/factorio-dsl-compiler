
=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
es=[];wires=[]
N,E,S,W=0,4,8,12
def add(n,x,y,**k):
    e=dict(entity_number=len(es)+1,name=n,position=dict(x=x,y=y),**k);es.append(e);return e['entity_number']
def am(r,x,y): add('assembling-machine-2',x+1.5,y+1.5,recipe=r)
def ins(x,y,d,k=''): add({'':'inserter','f':'fast-inserter','l':'long-handed-inserter'}[k],x+.5,y+.5,direction=d)
def b(x,y,d): add('transport-belt',x+.5,y+.5,direction=d)
def u(x,y,d,t): add('underground-belt',x+.5,y+.5,direction=d,type=t)
def pole(x,y): return add('medium-electric-pole',x+.5,y+.5)
def src(x,y,n): add('infinity-chest',x+.5,y+.5,infinity_settings=dict(remove_unfiltered_items=True,filters=[dict(index=1,name=n,count=1000,mode='exactly')]))
gs,rs='logistic-science-pack','automation-science-pack'
for x in(0,3):
    for y in(0,6): am(gs,x,y)
for x in(15,18):
    for y in(0,6): am(rs,x,y)
am('inserter',6,0);am('electronic-circuit',9,0);am('copper-cable',12,0)
am('transport-belt',6,6);am('iron-gear-wheel',9,6)
# green
u(6,4,W,'input');u(3,4,W,'output');b(2,4,W and N) # end tile (faces an inserter)
es[-1]['direction']=N
b(1,4,W);b(0,4,W)
for x in(2,3): ins(x,3,S);ins(x,5,N)
ins(1,3,N);ins(1,5,S)
ins(5,3,N,'l');u(5,5,W,'input');u(0,5,W,'output')
ins(4,5,S);b(4,4,E);b(5,4,S)
# mall
ins(6,3,N);ins(6,5,S);ins(7,3,S,'f');ins(7,5,N,'f')
ins(8,3,S,'l');b(9,5,W);b(8,5,W);ins(9,3,N,'l')
u(13,4,W,'input');u(10,4,W,'output');b(9,4,W);b(8,4,W);b(7,4,N)
ins(10,3,S);ins(10,5,S,'f')
ins(12,3,N,'f');b(12,4,W);b(11,4,N);ins(11,3,S,'f')
ins(14,3,S,'f')
for y in(5,6,7,8): b(13,y,N)
ins(12,7,E,'f');ins(12,8,E,'f');ins(12,6,W,'l')
ins(14,8,S,'f')
for y in(5,6,7): b(14,y,N)
b(14,4,E)
# red
u(15,4,E,'input');u(18,4,E,'output');b(19,4,E);b(20,4,E)
# separate ingredient end from output belt: see below
E
echo; fsim --help | head -20; python3 -c "
import json;d=json.load(open('gamedata.json'));print(d.keys())"

=== RESULT
usage: score.py [-h] [--json] task blueprint

positional arguments:
  task
  blueprint

options:
  -h, --help  show this help message and exit
  --json
dict_keys(['factorio_version', 'entity', 'recipe'])

=== CALL Bash
cd /work; sed -i 's/^u(15,4,E,.*/u(15,4,E,"input");u(18,4,E,"output");u(19,4,E,"output");b(20,4,E)/' gen.py; cat >> gen.py <<'E'
for x in(15,18): ins(x,3,S);ins(x,5,N)
ins(19,3,N);ins(19,5,S)
ins(16,3,N,'l');u(16,5,E,'input');u(20,5,E,'output')
ins(17,5,S);b(17,4,W);b(16,4,S)
p=[pole(0,3),pole(4,3),pole(11,5),pole(17,3)]
for a,c in zip(p,p[1:]): wires.append([a,5,c,5])
# scaffolding
add('loader',13.5,10,direction=N,type='output');src(13,11,'iron-plate')
src(14,9,'copper-plate')
for y in(4,5):
    add('loader',-1,y+.5,direction=W,type='input');add('steel-chest',-2.5,y+.5) if 0 else add('steel-chest',-2.5,y+.5)
    add('loader',22,y+.5,direction=E,type='input');add('steel-chest',23.5,y+.5)
add('electric-energy-interface',-1,3)
s='0'+base64.b64encode(zlib.compress(json.dumps(dict(blueprint=dict(item='blueprint',version=562949954207746,entities=es,wires=wires))).encode())).decode()
open('blueprint.txt','w').write(s)
E
python3 gen.py && fsim blueprint.txt

=== RESULT
Exit code 1
FAIL  two_sciences
  automation-science-pack: 0.0/s delivered, target 0.5/s (first arrival 17 s)
  logistic-science-pack: 0.5/s delivered, target 0.5/s (first arrival 26 s)
  machines assembling-machine-2 / automation-science-pack: {'item_ingredient_shortage': 4}
  machines assembling-machine-2 / copper-cable: {'working': 1}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / inserter: {'full_output': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  machines assembling-machine-2 / logistic-science-pack: {'working': 4}
  machines assembling-machine-2 / transport-belt: {'full_output': 1}
  footprint 21x9 = 189 tiles, 13 machines, 94 entities

=== CALL Bash
cd /work; sed -i "s/^for y in(5,6,7,8): b(13,y,N)/b(13,8,N);u(13,7,N,'input');u(13,5,N,'output');b(13,6,E)/; s/ins(12,6,W,'l')/ins(12,6,W)/" gen.py
python3 gen.py && fsim blueprint.txt

=== RESULT
PASS  two_sciences
  automation-science-pack: 0.6/s delivered, target 0.5/s (first arrival 17 s)
  logistic-science-pack: 0.5/s delivered, target 0.5/s (first arrival 26 s)
  machines assembling-machine-2 / automation-science-pack: {'working': 4}
  machines assembling-machine-2 / copper-cable: {'working': 1}
  machines assembling-machine-2 / electronic-circuit: {'full_output': 1}
  machines assembling-machine-2 / inserter: {'full_output': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  machines assembling-machine-2 / logistic-science-pack: {'working': 4}
  machines assembling-machine-2 / transport-belt: {'full_output': 1}
  footprint 21x9 = 189 tiles, 13 machines, 94 entities

=== TEXT
The design passes the official judge, and the blueprint string is saved in `/work/blueprint.txt`.

| Product | Delivered | Target |
|---|---|---|
| automation-science-pack | 0.6/s | 0.5/s |
| logistic-science-pack | 0.5/s | 0.5/s |

- **Footprint:** 21×9, which is 189 tiles, and the judge reported no violations.
- **Machines:** there are 13 assembling-machine-2. Four make automation science and four make logistic science. The other five make gears, copper cable, circuits, inserters and belts, one machine each.
- **Limiting factor:** logistic science has no spare capacity. Four assembling-machine-2 make exactly 0.5/s, and all four were working at the end of the run.
- **Layout:** the machines sit in two rows on either side of a three-tile strip that holds the belts, inserters and poles. Iron enters by loader and copper by inserter, both through the one empty 3×3 slot in the bottom row. Finished packs leave at the left and right ends.
- **Going smaller:** I stopped here. Thirteen 3×3 machines in two rows need at least 21 tiles of width, and the three-tile strip sets the height at 9. A smaller block would need a different arrangement, and I didn't try one.

I built the blueprint with `/work/gen.py`, so you can rerun or edit that script to change the design.
