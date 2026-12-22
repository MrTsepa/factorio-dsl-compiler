
=== CALL Bash
cd /work; ls -la; python3 -c "
import json
d=json.load(open('gamedata.json'))
print(d.keys())
def s(k,v,dep=0):
  print(k, json.dumps(v)[:3000] if not isinstance(v,dict) else list(v.keys())[:80])
for k,v in d.items(): s(k,v)
"; grep -o '.\{0,10\}"advanced-circuit".\{0,600\}' gamedata.json | head -c 1500; fsim --help | head -40

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 06:32 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 06:32 gamedata.json
dict_keys(['factorio_version', 'entity', 'recipe'])
factorio_version "2.0.76"
entity ['assembling-machine-2', 'chemical-plant', 'electric-energy-interface', 'electric-furnace', 'infinity-chest', 'infinity-pipe', 'inserter', 'loader', 'long-handed-inserter', 'pipe', 'pipe-to-ground', 'splitter', 'steel-chest', 'storage-tank', 'substation', 'transport-belt', 'underground-belt']
recipe ['accumulator', 'active-provider-chest', 'advanced-circuit', 'advanced-oil-processing', 'arithmetic-combinator', 'artillery-shell', 'artillery-turret', 'artillery-wagon', 'assembling-machine-1', 'assembling-machine-2', 'assembling-machine-3', 'atomic-bomb', 'automation-science-pack', 'barrel', 'basic-oil-processing', 'battery', 'battery-equipment', 'battery-mk2-equipment', 'beacon', 'belt-immunity-equipment', 'big-electric-pole', 'boiler', 'buffer-chest', 'bulk-inserter', 'burner-inserter', 'burner-mining-drill', 'cannon-shell', 'car', 'cargo-landing-pad', 'cargo-wagon', 'centrifuge', 'chemical-plant', 'chemical-science-pack', 'cliff-explosives', 'cluster-grenade', 'coal-liquefaction', 'combat-shotgun', 'concrete', 'constant-combinator', 'construction-robot', 'copper-cable', 'copper-plate', 'crude-oil-barrel', 'decider-combinator', 'defender-capsule', 'destroyer-capsule', 'discharge-defense-equipment', 'display-panel', 'distractor-capsule', 'efficiency-module', 'efficiency-module-2', 'efficiency-module-3', 'electric-engine-unit', 'electric-furnace', 'electric-mining-drill', 'electronic-circuit', 'empty-crude-oil-barrel', 'empty-heavy-oil-barrel', 'empty-light-oil-barrel', 'empty-lubricant-barrel', 'empty-petroleum-gas-barrel', 'empty-sulfuric-acid-barrel', 'empty-water-barrel', 'energy-shield-equipment', 'energy-shield-mk2-equipment', 'engine-unit', 'exoskeleton-equipment', 'explosive-cannon-shell', 'explosive-rocket', 'explosive-uranium-cannon-shell', 'explosives', 'express-splitter', 'express-transport-belt', 'express-underground-belt', 'fast-inserter', 'fast-splitter', 'fast-transport-belt', 'fast-underground-belt', 'firearm-magazine', 'fission-reactor-equipment']
, "name": "advanced-circuit", "type": "item"}], "name": "active-provider-chest", "results": [{"amount": 1, "name": "active-provider-chest", "type": "item"}], "type": "recipe"},
"advanced-circuit": {"energy_required": 6, "ingredients": [{"amount": 2, "name": "electronic-circuit", "type": "item"}, {"amount": 2, "name": "plastic-bar", "type": "item"}, {"amount": 4, "name": "copper-cable", "type": "item"}], "name": "advanced-circuit", "results": [{"amount": 1, "name": "advanced-circuit", "type": "item"}], "type": "recipe"},
, "name": "advanced-circuit", "type": "item"}], "name": "artillery-turret", "results": [{"amount": 1, "name": "artillery-turret", "type": "item"}], "type": "recipe"},
, "name": "advanced-circuit", "type": "item"}], "name": "artillery-wagon", "results": [{"amount": 1, "name": "artillery-wagon", "type": "item"}], "type": "recipe"},
, "name": "advanced-circuit", "type": "item"}, {"amount": 10, "name": "steel-plate", "type": "item"}, {"amount": 10, "name": "copper-cable", "type": "item"}], "name": "beacon", "results": [{"amount": 1, "name": "beacon", "type": "item"}], "type": "recipe"},
, "name": "advanced-circuit", "type": "item"}, {"amount": 10, "name": "steel-plate", "type": "item"}], "name": "belt-immunity-equipment", "result

=== CALL Bash
cd /work; python3 -c "
import json
d=json.load(open('gamedata.json'))
for k,v in d['entity'].items(): print(k, json.dumps(v)[:900])
for r in ['advanced-circuit','electronic-circuit','copper-cable','plastic-bar']: print(d['recipe'][r])
"; file $(which fsim); head -c 1500 $(which fsim)

=== RESULT
assembling-machine-2 {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
chemical-plant {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "volume": 100}], "name": "chemical-plant", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
electric-energy-interface {"collision_box": [[-0.9, -0.9], [0.9, 0.9]], "energy_usage": "0kW", "name": "electric-energy-interface", "selection_box": [[-1, -1], [1, 1]], "type": "electric-energy-interface"}
electric-furnace {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["smelting"], "crafting_speed": 2, "energy_usage": "180kW", "name": "electric-furnace", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "furnace"}
infinity-chest {"collision_box": [[-0.35, -0.35], [0.35, 0.35]], "name": "infinity-chest", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "infinity-container"}
infinity-pipe {"collision_box": [[-0.29, -0.29], [0.29, 0.29]], "fluid_box": {"pipe_connections": [{"direction": 0, "position": [0, 0]}, {"direction": 4, "position": [0, 0]}, {"direction": 8, "position": [0, 0]}, {"direction": 12, "position": [0, 0]}], "volume": 100}, "name": "infinity-pipe", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "infinity-pipe"}
inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
loader {"collision_box": [[-0.4, -0.9], [0.4, 0.9]], "name": "loader", "selection_box": [[-0.5, -1], [0.5, 1]], "speed": 0.03125, "type": "loader"}
long-handed-inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.05, "insert_position": [0, 2.2], "name": "long-handed-inserter", "pickup_position": [0, -2], "rotation_speed": 0.02, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
pipe {"collision_box": [[-0.29, -0.29], [0.29, 0.29]], "fluid_box": {"pipe_connections": [{"direction": 0, "position": [0, 0]}, {"direction": 4, "position": [0, 0]}, {"direction": 8, "position": [0, 0]}, {"direction": 12, "position": [0, 0]}], "volume": 100}, "name": "pipe", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "pipe"}
pipe-to-ground {"collision_box": [[-0.29, -0.29], [0.29, 0.2]], "fluid_box": {"pipe_con

=== THINK


=== CALL Bash
cd /work; cat > enc.py <<'E'
import json,zlib,base64
def write(ents,wires,path):
    for i,e in enumerate(ents,1): e['entity_number']=i
    b={"blueprint":{"item":"blueprint","version":562949954207746,"entities":ents,"wires":wires}}
    open(path,'w').write("0"+base64.b64encode(zlib.compress(json.dumps(b).encode(),9)).decode())
E
python3 -c "
from enc import *
E=[{'name':'transport-belt','position':{'x':.5,'y':.5},'direction':4},{'name':'transport-belt','position':{'x':10.5,'y':8.5},'direction':4},
{'name':'steel-chest','position':{'x':20.5,'y':.5}},
{'name':'assembling-machine-2','position':{'x':5.5,'y':3.5},'recipe':'advanced-circuit'}]
write(E,[],'t.txt')"
fsim t.txt

=== RESULT
Exit code 1
FAIL  advanced_circuit
  advanced-circuit: 0.0/s delivered, target 2/s (first arrival never s)
  machines assembling-machine-2 / advanced-circuit: {'no_power': 1}
  footprint 11x9 = 99 tiles, 1 machines, 4 entities

=== THINK


=== CALL Bash
cd /work; cat > gen.py <<'E'
import sys
from enc import write
N,Ea,S,W=0,4,8,12
ents=[];occ={}
SC={'infinity-chest','infinity-pipe','steel-chest','loader','electric-energy-interface'}
def add(name,x,y,w=1,h=1,**k):
    for i in range(w):
        for j in range(h):
            assert (x+i,y+j) not in occ,(name,x+i,y+j,occ[(x+i,y+j)])
            occ[(x+i,y+j)]=name
    e={'name':name,'position':{'x':x+w/2,'y':y+h/2},**k}; ents.append(e); e['_b']=(x,y,w,h); return e
belt=lambda x,y,d: add('transport-belt',x,y,direction=d)
def ug(x,y,d,t): add('underground-belt',x,y,direction=d,type=t)
def ins(x,y,d,k='fast-inserter'): add(k,x,y,direction=d)
def am(x,y,r): add('assembling-machine-2',x,y,3,3,recipe=r)
pole=lambda x,y: add('medium-electric-pole',x,y)
def chest(x,y,item):
    add('infinity-chest',x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":item,"count":1000,"mode":"exactly"}]})
D={N:(0,-1),Ea:(1,0),S:(0,1),W:(-1,0)}
def loader(x,y,d,item=None):
    "x,y = loader tile touching the block; item => supply, else output"
    dx,dy=D[d]
    s=-1 if item else 1
    x2,y2=x+s*dx,y+s*dy
    w,h=(1,2) if dx==0 else (2,1)
    add('loader',min(x,x2),min(y,y2),w,h,direction=d,type='output' if item else 'input')
    cx,cy=x2+s*dx,y2+s*dy
    chest(cx,cy,item) if item else add('steel-chest',cx,cy)
# --- west block: 4 cable -> 3 EC
loader(-1,0,Ea,'copper-plate')
for x in range(0,11): belt(x,0,Ea)
for i in range(4):
    am(3*i,2,'copper-cable'); ins(3*i+1,1,N)
for x in (1,4,8): am(x,6,'electronic-circuit'); ins(x,9,S); ins(x+1,9,N)
for x in (1,2,3,4,5,6,8,9,10): ins(x,5,N)
loader(-1,9,Ea,'iron-plate'); belt(0,9,S); ug(0,10,Ea,'output')
for x in range(1,12): belt(x,10,Ea)
for y in range(6,11): belt(12,y,N)
ug(12,5,Ea,'output')
for p in ((3,1),(9,1),(0,6),(7,7),(11,7)): pole(*p)
# --- chem
belt(12,4,S)
for x in range(13,18): belt(x,4,W)
ug(18,4,W,'output')
for y in range(4): belt(18,y,S)
loader(18,-1,S,'coal')
for x in (12,15):
    add('chemical-plant',x,0,3,3,recipe='plastic-bar',direction=N)
    add('infinity-pipe',x,-1,infinity_settings={"name":"petroleum-gas","percentage":1.0,"mode":"at-least"})
ins(12,3,N);ins(13,3,N);ins(14,3,S);pole(15,3);ins(16,3,N);ins(17,3,S)
# outputs
ug(19,4,N,'input');ug(19,3,N,'output')
for y in range(3): belt(19,y,N)
loader(19,-1,N)
ug(13,6,S,'input');ug(13,10,S,'output');loader(13,11,S)
# --- AC strip
PX=(16,23,30,37)
for x in range(13,40):
    if x in PX: pole(x,5)
    elif x+1 in PX: ug(x,5,Ea,'input')
    elif x-1 in PX: ug(x,5,Ea,'output')
    else: belt(x,5,Ea)
for x in range(20,41): belt(x,4,W)
for x in range(14,41): belt(x,6,W)
for north,xs in ((1,range(20,41,3)),(0,range(14,41,3))):
    for x in xs:
        am(x,0 if north else 8,'advanced-circuit')
        y=3 if north else 7
        inn,out=(S,N) if north else (N,S)
        sl=[x,x+1,x+2]
        L=[s for s in sl if s not in PX and s<40][0]; sl.remove(L)
        ins(L,y,inn,'long-handed-inserter'); ins(sl[0],y,inn); ins(sl[1],y,out,'inserter')
# --- east cable section
for y in range(0,4): belt(41,y,S)
ug(41,4,W,'output')
for y in range(6,11): belt(41,y,N)
belt(41,5,W); ug(40,5,S,'output')
for y in (1,4,7): am(43,y,'copper-cable')
ins(42,1,Ea);ins(42,2,Ea);pole(42,3)
ins(43,0,N);chest(43,-1,'copper-plate')
ins(42,4,Ea);ins(42,5,W);ins(42,6,Ea)
ins(42,7,W);ins(42,8,Ea);ins(42,9,Ea)
# bottom: copper onto the east lane only -> side-load at (41,10)
E2=[e for e in ents if e['_b'][:2]==(41,10)][0]; E2['name']='underground-belt'; E2['type']='output'
belt(42,10,W); loader(42,11,N,'copper-plate'); pole(43,10)
add('electric-energy-interface',-3,5,2,2)
# --- wires, coverage
P=[(i,e) for i,e in enumerate(ents,1) if 'pole' in e['name']]
d=lambda a,b:((a['position']['x']-b['position']['x'])**2+(a['position']['y']-b['position']['y'])**2)**.5
con=[P[0]];rest=P[1:];wires=[]
while rest:
    q,a,b=min(((d(a[1],b[1]),a,b) for a in con for b in rest),key=lambda t:t[0])
    assert q<=9,(q,b); wires.append([a[0],5,b[0],5]);con.append(b);rest.remove(b)
for e in ents:
    if any(t in e['name'] for t in('inserter','assembl','chem','energy')):
        x,y,w,h=e['_b']
        if not any(x<p['position']['x']+3.5 and x+w>p['position']['x']-3.5 and y<p['position']['y']+3.5 and y+h>p['position']['y']-3.5 for _,p in P): print('UNPOWERED',e)
for e in ents: del e['_b']
write(ents,wires,sys.argv[1] if len(sys.argv)>1 else 'cand.txt')
E
python3 gen.py cand.txt && fsim cand.txt

=== RESULT
PASS  advanced_circuit
  advanced-circuit: 2.0/s delivered, target 2/s (first arrival 38 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 16}
  machines assembling-machine-2 / copper-cable: {'working': 7}
  machines assembling-machine-2 / electronic-circuit: {'working': 2, 'item_ingredient_shortage': 1}
  machines chemical-plant / plastic-bar: {'working': 2}
  footprint 46x11 = 506 tiles, 28 machines, 269 entities

=== THINK


=== CALL Bash
cd /work; cp cand.txt blueprint.txt; rm t.txt; fsim /work/blueprint.txt --json | head -c 1200

=== RESULT
PASS  advanced_circuit
  advanced-circuit: 2.0/s delivered, target 2/s (first arrival 38 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 16}
  machines assembling-machine-2 / copper-cable: {'working': 7}
  machines assembling-machine-2 / electronic-circuit: {'working': 2, 'item_ingredient_shortage': 1}
  machines chemical-plant / plastic-bar: {'working': 2}
  footprint 46x11 = 506 tiles, 28 machines, 269 entities

=== TEXT
The design passes the in-game judge and is saved in `/work/blueprint.txt`. It delivers the full 2.0 advanced circuits per second against the 2/s target, and gave the same result on two runs.

- **Footprint:** 46×11, or 506 tiles, with 28 machines. All raw inputs, output chests and the power source sit outside that rectangle.
- **Machines:**

| Machine | Product | Count |
|---|---|---|
| assembling-machine-2 | advanced circuits | 16 |
| assembling-machine-2 | copper cable | 7 |
| assembling-machine-2 | electronic circuits | 3 |
| chemical-plant | plastic | 2 |

- **Layout:**
  - On the west side, four cable machines insert directly into the three circuit machines, with the plastic plants beside them.
  - The advanced-circuit machines sit in two rows, seven north and nine south, around a three-belt corridor.
  - On the east side, three cable machines feed that corridor.
- **Shared belts:** several belts carry a different item on each lane. Underground belt pieces block the unwanted lane, so only finished circuits reach the output chests.
- **Direct chest feed:** one east-side cable machine takes copper straight from a supply chest at the block's edge, using an inserter instead of a belt. The rules you gave allow this. In a real factory you would need to bring a copper belt to that spot.

There isn't much spare capacity. At full rate, the advanced-circuit machines and plastic plants run at 100%, and cable at about 95%.

I looked for a way to remove one more column (about 2% smaller) but didn't find a workable routing, so 506 tiles may not be the minimum. The layout script is `/work/gen.py` (it needs `enc.py`) if you want to change it.
