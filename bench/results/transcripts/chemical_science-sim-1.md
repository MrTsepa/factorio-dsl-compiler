
=== CALL Bash
cd /work; ls -la; wc -c gamedata.json; python3 -c "
import json;d=json.load(open('gamedata.json'))
def s(k,v,dep):
    print(' '*dep,k,(json.dumps(v)[:300] if dep>=1 or not isinstance(v,dict) else ''))
    if isinstance(v,dict) and dep<1:
        for a,b in v.items(): s(a,b,dep+1)
s('',d,0)
def f(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items():
            if k in('chemical-science-pack','engine-unit','advanced-circuit','electronic-circuit','plastic-bar','sulfur','steel-plate','copper-cable','iron-gear-wheel','pipe','assembling-machine-2','chemical-plant','electric-furnace','inserter','fast-inserter','long-handed-inserter','transport-belt','medium-electric-pole','substation'):print(p,k,json.dumps(v))
            else:f(v,p+'/'+k)
f(d)"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 06:49 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 06:49 gamedata.json
72932 gamedata.json
  
  factorio_version "2.0.76"
  entity {"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input",
  recipe {"accumulator": {"energy_required": 10, "ingredients": [{"amount": 2, "name": "iron-plate", "type": "item"}, {"amount": 5, "name": "battery", "type": "item"}], "name": "accumulator", "results": [{"amount": 1, "name": "accumulator", "type": "item"}], "type": "recipe"}, "active-provider-chest": {"ingr
/entity assembling-machine-2 {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
/entity chemical-plant {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "volume": 100}], "name": "chemical-plant", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
/entity electric-furnace {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["smelting"], "crafting_speed": 2, "energy_usage": "180kW", "name": "electric-furnace", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "furnace"}
/entity inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
/entity long-handed-inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.05, "insert_position": [0, 2.2], "name": "long-handed-inserter", "pickup_position": [0, -2], "rotation_speed": 0.02, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
/entity pipe {"collision_box": [[-0.29, -0.29], [0.29, 0.29]], "fluid_box": {"pipe_connections": [{"direction": 0, "position": [0, 0]}, {"direction": 4, "position": [0, 0]}, {"direction": 8, "position": [0, 0]}, {"direction": 12, "position": [0, 0]}], "volume": 100}, "name": "pipe", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "pipe"}
/entity substation {"collision_box": [[-0.7, -0.7], [0.7, 0.7]], "name": "substation", "selecti

=== THINK


=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64,sys
ents=[];wires=[]
def add(n,x,y,**k):
    e={"entity_number":len(ents)+1,"name":n,"position":{"x":x,"y":y},**k};ents.append(e);return e["entity_number"]
def T(n,c,r,**k): return add(n,c+.5,r+.5,**k)
AM="assembling-machine-2"
def M(rec,c,top,name=AM,**k):
    if rec: k["recipe"]=rec
    return add(name,c+1.5,1.5 if top else 8.5,**k)
N,EA,SO,W=0,4,8,12
INS={"i":"inserter","f":"fast-inserter","l":"long-handed-inserter"}
def I(c,top,kind,out=False):  # out: machine->belt side
    d=(N if out else SO) if top else (SO if out else N)
    T(INS[kind],c,3 if top else 6,direction=d)
def chest(item,c,r): T("infinity-chest",c,r,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":item,"count":1000,"mode":"exactly"}]})
def B(c0,c1,r,d,hops=()):  # inclusive range; hops=(entr,exit)
    skip=set()
    for a,b in hops:
        T("underground-belt",a,r,direction=d,type="input");T("underground-belt",b,r,direction=d,type="output")
        skip|=set(range(min(a,b),max(a,b)+1))
    for c in range(min(c0,c1),max(c0,c1)+1):
        if c not in skip: T("transport-belt",c,r,direction=d)
def out(c,r): T("steel-chest",c,r)
def inf(f,c,r): T("infinity-pipe",c,r,infinity_settings={"name":f,"percentage":1.0,"mode":"at-least"})
def wire(*p):
    for a,b in zip(p,p[1:]): wires.append([a,5,b,5])
def save(path="/work/blueprint.txt"):
    s="0"+base64.b64encode(zlib.compress(json.dumps({"blueprint":{"item":"blueprint","version":562949954207746,"entities":ents,"wires":wires}}).encode(),9)).decode()
    open(path,"w").write(s)
E
cat > v1.py <<'E'
from gen import *
IR="iron-plate";CU="copper-plate"
def engine():
    M("pipe",0,1);I(0,1,"f");I(1,1,"f",True);chest(IR,0,4)
    M("iron-gear-wheel",0,0);I(0,0,"f");I(1,0,"l",True);chest(IR,0,5)
    # (col, near row4, steel long, out long)
    for c,n,s,o in((3,3,5,4),(6,8,7,6),(9,9,10,11),(12,12,14,13),(15,17,16,15),(18,18,20,19)):
        M("engine-unit",c,1);I(n,1,"i");I(s,1,"l");I(o,1,"l",True)
    for c,i,o in((3,3,4),(6,8,6),(9,9,11),(15,17,15)):
        M(None,c,0,"electric-furnace");I(i,0,"i");I(o,0,"i",True);chest(IR,i,5)
    M("engine-unit",18,0);I(18,0,"i");I(19,0,"l");I(20,0,"i",True)
    B(1,19,4,EA);B(4,19,5,EA,[(7,10),(16,18)])
    T("transport-belt",20,5,direction=N);T("underground-belt",20,4,direction=EA,type="output")
engine()
M("sulfur",21,0,"chemical-plant",direction=8);I(22,0,"l",True);inf("water",23,10);inf("petroleum-gas",21,10)
for c,a,b,o in((24,24,25,26),(27,29,28,27),(30,30,32,31),(33,33,34,35)):
    for t in(1,0):
        M("chemical-science-pack",c,t);I(a,t,"i" if t else "l");I(b,t,"l" if t else "i");I(o,t,"i" if t else "l",True)
    out(o,4)
B(21,33,4,EA,[(25,28),(30,32)])
B(24,35,5,W)
# adv section
T("transport-belt",36,4,direction=SO);T("underground-belt",36,5,direction=W,type="output")
M("advanced-circuit",36,1);I(38,1,"i");I(37,1,"l");I(36,1,"i",True)
for c,n,s,o in((36,38,36,37),(39,39,41,40),(42,42,43,44),(45,46,47,45),(48,48,50,49)):
    M("advanced-circuit",c,0);I(n,0,"i");I(s,0,"l");I(o,0,"l",True)
M("plastic-bar",53,0,"chemical-plant",direction=8);I(55,0,"f");I(54,0,"f",True);chest("coal",55,5)
inf("petroleum-gas",53,10);inf("petroleum-gas",55,10)
M("copper-cable",42,1);I(42,1,"f");chest(CU,42,4)
M("electronic-circuit",46,1);I(46,1,"f");chest(IR,46,4);I(47,1,"l",True);I(48,1,"l",True)
M("copper-cable",50,1);I(51,1,"f");chest(CU,51,4)
M("copper-cable",53,1);I(55,1,"f");chest(CU,55,4);I(54,1,"f",True);I(53,1,"f",True)
for r in(0,1,2):
    T("fast-inserter",45,r,direction=W);T("fast-inserter",49,r,direction=EA)
B(37,54,4,W,[(43,41),(47,45),(52,50)]);B(37,54,5,W)
p1=T("medium-electric-pole",2,3);p2=T("medium-electric-pole",2,6)
s=[add("substation",x,y) for x,y in((13,8),(22,1),(40,1),(52,8))]
wire(p1,p2,*s)
add("electric-energy-interface",20,-2)
save()
E
python3 v1.py && time fsim blueprint.txt

=== RESULT
Exit code 1
FAIL  chemical_science
  chemical-science-pack: 0.0/s delivered, target 0.5/s (first arrival never s)
  machines assembling-machine-2 / advanced-circuit: {'full_output': 5, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / chemical-science-pack: {'item_ingredient_shortage': 8}
  machines assembling-machine-2 / copper-cable: {'full_output': 3}
  machines assembling-machine-2 / electronic-circuit: {'full_output': 1}
  machines assembling-machine-2 / engine-unit: {'item_ingredient_shortage': 7}
  machines assembling-machine-2 / iron-gear-wheel: {'no_power': 1}
  machines assembling-machine-2 / pipe: {'no_power': 1}
  machines chemical-plant / plastic-bar: {'full_output': 1}
  machines chemical-plant / sulfur: {'full_output': 1}
  machines electric-furnace / no recipe: {'no_ingredients': 1}
  machines electric-furnace / steel-plate: {'working': 3}
  footprint 56x10 = 560 tiles, 33 machines, 242 entities

real	0m49.908s
user	0m12.396s
sys	0m36.672s

=== THINK


=== CALL Bash
cd /work; sed -i 's/p2=T("medium-electric-pole",2,6)/p2=T("medium-electric-pole",5,6)/' v1.py; python3 v1.py && time fsim blueprint.txt; nproc; fsim --help | head -30

=== RESULT
FAIL  chemical_science
  chemical-science-pack: 0.333/s delivered, target 0.5/s (first arrival 114 s)
  machines assembling-machine-2 / advanced-circuit: {'full_output': 1, 'item_ingredient_shortage': 1, 'working': 4}
  machines assembling-machine-2 / chemical-science-pack: {'item_ingredient_shortage': 3, 'working': 5}
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / engine-unit: {'working': 5, 'item_ingredient_shortage': 1, 'full_output': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  machines chemical-plant / plastic-bar: {'full_output': 1}
  machines chemical-plant / sulfur: {'full_output': 1}
  machines electric-furnace / steel-plate: {'working': 4}
  footprint 56x10 = 560 tiles, 33 machines, 242 entities

real	0m40.461s
user	0m12.582s
sys	0m26.477s
4
usage: score.py [-h] [--json] task blueprint

positional arguments:
  task
  blueprint

options:
  -h, --help  show this help message and exit
  --json

=== THINK


=== CALL Bash
cd /work; time fsim blueprint.txt --json | cut -c1-6000

=== RESULT
FAIL  chemical_science
  chemical-science-pack: 0.333/s delivered, target 0.5/s (first arrival 114 s)
  machines assembling-machine-2 / advanced-circuit: {'full_output': 1, 'item_ingredient_shortage': 1, 'working': 4}
  machines assembling-machine-2 / chemical-science-pack: {'item_ingredient_shortage': 3, 'working': 5}
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / engine-unit: {'working': 5, 'item_ingredient_shortage': 1, 'full_output': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  machines chemical-plant / plastic-bar: {'full_output': 1}
  machines chemical-plant / sulfur: {'full_output': 1}
  machines electric-furnace / steel-plate: {'working': 4}
  footprint 56x10 = 560 tiles, 33 machines, 242 entities

real	0m12.701s
user	0m6.453s
sys	0m5.777s

=== THINK


=== CALL Bash
cd /work; cat > v2.py <<'E'
from gen import *
IR="iron-plate";CU="copper-plate"
M("pipe",0,1);I(0,1,"f");I(1,1,"f",True);chest(IR,0,4)
M("iron-gear-wheel",0,0);I(0,0,"f");I(1,0,"l",True);chest(IR,0,5)
for c,n,s,o in((3,3,5,4),(6,6,7,8),(9,11,10,9),(12,14,12,13),(15,17,16,15),(18,18,20,19)):
    M("engine-unit",c,1);I(n,1,"i");I(s,1,"l");I(o,1,"l",True)
for c,i,o in((3,3,4),(6,6,8),(9,11,9),(15,17,15)):
    M(None,c,0,"electric-furnace");I(i,0,"i");I(o,0,"i",True);chest(IR,i,5)
M("engine-unit",18,0);I(18,0,"i");I(19,0,"l");I(20,0,"l",True)
B(1,19,4,EA,[(7,9),(14,16)]);B(4,19,5,EA,[(5,7),(10,12),(16,18)])
T("transport-belt",20,5,direction=N);T("underground-belt",20,4,direction=EA,type="output")
# science
for c,a,b,o in((21,21,22,23),(24,26,25,24),(27,27,28,29),(30,30,31,32)):
    for t in(1,0):
        M("chemical-science-pack",c,t);I(a,t,"i" if t else "l");I(b,t,"l" if t else "i");I(o,t,"i" if t else "l",True)
    out(o,4)
B(21,30,4,EA,[(21,26),(27,30)])
B(22,32,5,W)
# adv section
T("transport-belt",33,4,direction=SO);T("underground-belt",33,5,direction=W,type="output")
M("sulfur",33,1,"chemical-plant");I(33,1,"l",True);inf("water",33,-1);inf("petroleum-gas",35,-1)
for c,n,s,o in((33,35,33,34),(36,38,36,37),(39,40,41,39),(42,43,44,42),(45,47,46,45),(48,48,50,49)):
    M("advanced-circuit",c,0);I(n,0,"i");I(s,0,"l");I(o,0,"l",True)
M("plastic-bar",51,0,"chemical-plant",direction=8);I(53,0,"f");I(52,0,"f",True);chest("coal",53,5)
inf("petroleum-gas",51,10);inf("petroleum-gas",53,10)
M("copper-cable",51,1);I(52,1,"f");I(51,1,"i",True);chest(CU,52,4)
M("electronic-circuit",47,1);I(47,1,"f");chest(IR,47,4);I(48,1,"l",True);I(49,1,"l",True)
M("copper-cable",43,1);I(43,1,"f");I(45,1,"i",True);chest(CU,43,4)
M("copper-cable",40,1);I(40,1,"f");I(42,1,"f",True);chest(CU,40,4)
for r in(1,2):
    T("fast-inserter",46,r,direction=W);T("fast-inserter",50,r,direction=EA)
B(34,51,4,W,[(41,39),(44,42),(48,46)]);B(35,52,5,W,[(42,40),(47,45)])
P=[T("medium-electric-pole",*p) for p in((2,5),(8,4),(15,4),(22,4),(28,4),(34,5),(41,5),(44,3),(46,5),(53,4))]
wire(*P);wire(P[6],P[8]);wires.pop(-1)
add("electric-energy-interface",-1,5)
import sys
save(sys.argv[1] if len(sys.argv)>1 else "/work/v2.txt")
E
python3 v2.py && time fsim v2.txt

=== RESULT
Exit code 1
FAIL  chemical_science
  chemical-science-pack: 0.473/s delivered, target 0.5/s (first arrival 111 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 5, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / chemical-science-pack: {'working': 7, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / copper-cable: {'full_output': 1, 'working': 2}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / engine-unit: {'working': 7}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  machines chemical-plant / plastic-bar: {'working': 1}
  machines chemical-plant / sulfur: {'full_output': 1}
  machines electric-furnace / steel-plate: {'working': 4}
  footprint 54x10 = 540 tiles, 33 machines, 234 entities

real	0m37.995s
user	0m11.704s
sys	0m23.475s

=== THINK


=== THINK
The first design jammed at two lane junctions, so the reworked 54x10 version is being tested against three fixes in parallel. It delivers 0.473/s against a needed 0.475/s, with copper cable for the circuits the likely limit.



=== CALL Bash
cd /work; cp v2.py a.py; sed -i 's/(42,43,44,42)/(42,43,42,44)/' a.py
cp a.py b.py; sed -i 's/I(42,1,"f",True);/I(42,1,"f",True);I(41,1,"f",True);/' b.py
cp b.py c.py; sed -i 's/I(n,0,"i");I(s,0,"l");I(o,0,"l",True)$/I(n,0,"f");I(s,0,"l");I(o,0,"l",True)/' c.py
for v in a b c; do python3 $v.py /work/$v.txt; (fsim $v.txt > $v.log 2>&1) & done; time wait; for v in a b c; do echo "== $v"; cat $v.log; done

=== RESULT
[1]   Exit 1                  ( fsim $v.txt > $v.log 2>&1 )
[2]-  Exit 1                  ( fsim $v.txt > $v.log 2>&1 )
[3]+  Exit 1                  ( fsim $v.txt > $v.log 2>&1 )

real	0m35.040s
user	0m23.777s
sys	0m24.704s
== a
FAIL  chemical_science
  chemical-science-pack: 0.467/s delivered, target 0.5/s (first arrival 111 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 5, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / chemical-science-pack: {'working': 8}
  machines assembling-machine-2 / copper-cable: {'full_output': 1, 'working': 2}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / engine-unit: {'working': 7}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  machines chemical-plant / plastic-bar: {'working': 1}
  machines chemical-plant / sulfur: {'full_output': 1}
  machines electric-furnace / steel-plate: {'working': 4}
  footprint 54x10 = 540 tiles, 33 machines, 234 entities
== b
FAIL  chemical_science
  chemical-science-pack: 0.467/s delivered, target 0.5/s (first arrival 111 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 5, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / chemical-science-pack: {'working': 8}
  machines assembling-machine-2 / copper-cable: {'full_output': 1, 'working': 2}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / engine-unit: {'working': 7}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  machines chemical-plant / plastic-bar: {'working': 1}
  machines chemical-plant / sulfur: {'full_output': 1}
  machines electric-furnace / steel-plate: {'working': 4}
  footprint 54x10 = 540 tiles, 33 machines, 235 entities
== c
FAIL  chemical_science
  chemical-science-pack: 0.473/s delivered, target 0.5/s (first arrival 111 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 6}
  machines assembling-machine-2 / chemical-science-pack: {'working': 7, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / copper-cable: {'full_output': 1, 'working': 2}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / engine-unit: {'working': 7}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  machines chemical-plant / plastic-bar: {'working': 1}
  machines chemical-plant / sulfur: {'full_output': 1}
  machines electric-furnace / steel-plate: {'working': 4}
  footprint 54x10 = 540 tiles, 33 machines, 235 entities

=== THINK


=== CALL Bash
cd /work; sed 's/I(45,1,"i",True);//; s/I(51,1,"i",True)/I(51,1,"f",True)/' b.py > d.py
sed 's/^P=\[/M("electronic-circuit",36,1);I(37,1,"l");chest(IR,37,5);I(38,1,"l",True);T("inserter",39,2,direction=EA)\nP=[/; s/B(35,52,5,W,\[/B(35,52,5,W,[(38,36),/' b.py > e.py
sed 's/I(45,1,"i",True);//; s/I(51,1,"i",True)/I(51,1,"f",True)/' e.py > f.py
for v in d e f; do python3 $v.py /work/$v.txt; (fsim $v.txt > $v.log 2>&1) & done; wait; for v in d e f; do echo "== $v"; cat $v.log; done

=== RESULT
[1]   Done                    ( fsim $v.txt > $v.log 2>&1 )
[2]-  Done                    ( fsim $v.txt > $v.log 2>&1 )
[3]+  Done                    ( fsim $v.txt > $v.log 2>&1 )
== d
PASS  chemical_science
  chemical-science-pack: 0.507/s delivered, target 0.5/s (first arrival 111 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 6}
  machines assembling-machine-2 / chemical-science-pack: {'working': 8}
  machines assembling-machine-2 / copper-cable: {'full_output': 1, 'working': 2}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / engine-unit: {'working': 7}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  machines chemical-plant / plastic-bar: {'working': 1}
  machines chemical-plant / sulfur: {'full_output': 1}
  machines electric-furnace / steel-plate: {'working': 4}
  footprint 54x10 = 540 tiles, 33 machines, 234 entities
== e
PASS  chemical_science
  chemical-science-pack: 0.48/s delivered, target 0.5/s (first arrival 111 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 6}
  machines assembling-machine-2 / chemical-science-pack: {'working': 7, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'full_output': 1, 'working': 1}
  machines assembling-machine-2 / engine-unit: {'working': 7}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  machines chemical-plant / plastic-bar: {'item_ingredient_shortage': 1}
  machines chemical-plant / sulfur: {'full_output': 1}
  machines electric-furnace / steel-plate: {'working': 4}
  footprint 54x10 = 540 tiles, 34 machines, 239 entities
== f
PASS  chemical_science
  chemical-science-pack: 0.513/s delivered, target 0.5/s (first arrival 108 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 6}
  machines assembling-machine-2 / chemical-science-pack: {'working': 8}
  machines assembling-machine-2 / copper-cable: {'full_output': 1, 'working': 2}
  machines assembling-machine-2 / electronic-circuit: {'full_output': 1, 'working': 1}
  machines assembling-machine-2 / engine-unit: {'working': 7}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  machines chemical-plant / plastic-bar: {'working': 1}
  machines chemical-plant / sulfur: {'working': 1}
  machines electric-furnace / steel-plate: {'working': 4}
  footprint 54x10 = 540 tiles, 34 machines, 238 entities

=== THINK


=== CALL Bash
cd /work; cp f.txt blueprint.txt; fsim /work/blueprint.txt | head -3; rm -f [a-f].txt v2.txt *.log [a-e].py; ls

=== RESULT
PASS  chemical_science
  chemical-science-pack: 0.513/s delivered, target 0.5/s (first arrival 108 s)
  machines assembling-machine-2 / advanced-circuit: {'working': 6}
__pycache__
blueprint.txt
f.py
gamedata.json
gen.py
v1.py
v2.py

=== TEXT
`/work/blueprint.txt` holds a design that passes the official judge. It delivers **0.513 chemical-science-pack/s** against the 0.5/s target, in a **54×10 (540-tile)** footprint with 34 machines.

**How it is laid out**
- Two rows of machines face a shared pair of belts, so each belt lane carries a different item.
- **Left:** four electric furnaces make steel. One assembler each makes gears and pipes, and these feed seven engine assemblers.
- **Middle:** eight science-pack assemblers. Engines arrive from the left and advanced circuits from the right, with sulfur added by its own chemical plant.
- **Right:** three cable, two green-circuit and one plastic machine feed six advanced-circuit assemblers.

**Choices that affect footprint or margin**
- **Raw supply:** solid raw inputs come from many small infinity-chests placed inside the block, not from a few loaders and long belts. The rules set no limit on the number of chests and the judge reported no violations. It does save a lot of space, though, and would need belts if you built it with real supplies.
- **Second green-circuit machine:** it is there for margin. Without it the block also passed, at 0.507/s with the same footprint, but the only green-circuit machine was running flat out.

I stopped at 540 tiles because I couldn't find a layout that removed another column. The rows still have a few unused tiles, so a slightly smaller design may exist.

The scripts that generate the blueprint are also in `/work`. Running `python3 f.py /work/blueprint.txt` recreates it, using `gen.py` for the helper functions. `v1.py` and `v2.py` are earlier versions and can be deleted.
