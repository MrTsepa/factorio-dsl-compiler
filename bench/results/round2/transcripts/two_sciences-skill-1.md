
=== CALL Skill
{"skill": "factorio-blueprint"}

=== RESULT
Launching skill: factorio-blueprint

=== CALL Bash
cd /work; ls -la; head -c 1500 gamedata.json; which fsim fgr

=== RESULT
total 84
drwxr-xr-x  3 root root  4096 Dec 22 23:18 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
drwxr-xr-x  3 root root  4096 Dec 22 23:18 .claude
-rw-r--r--  1 root root 72932 Dec 22 23:18 gamedata.json
{"factorio_version": "2.0.76",
"entity": {
"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"},
"chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "p
[... shortened]

=== CALL Bash
cd /work; cat > line.fgr <<E
input iron : iron-plate
input copper : copper-plate
assembler gear : iron-gear-wheel
assembler cable : copper-cable
assembler chip : electronic-circuit
assembler ins : inserter
assembler belt : transport-belt
assembler red : automation-science-pack
assembler green : logistic-science-pack
output outr @ 0.5/s
output outg @ 0.5/s
iron -> gear, chip, ins, belt
copper -> cable, red
cable -> chip
gear -> ins, belt, red
chip -> ins
ins -> green
belt -> green
red -> outr
green -> outg
E
fgr corridor --help | head -40; nproc
for s in 1 2 3; do (timeout 280 fgr corridor line.fgr --seed $s --seconds 60 --bp-out b$s.txt >l$s 2>&1)& done; wait; tail -n 25 l?
for s in 1 2 3; do [ -f b$s.txt ] && fsim b$s.txt; done

=== RESULT
usage: fgr corridor [-h] [--bp-out BP_OUT] [--seconds SECONDS] [--seed SEED]
                    source

positional arguments:
  source

options:
  -h, --help         show this help message and exit
  --bp-out BP_OUT    write the blueprint string to this file, not stdout
  --seconds SECONDS  search time per attempt
  --seed SEED
4
[1]   Done                    ( timeout 280 fgr corridor line.fgr --seed $s --seconds 60 --bp-out b$s.txt > l$s 2>&1 )
[2]-  Done                    ( timeout 280 fgr corridor line.fgr --seed $s --seconds 60 --bp-out b$s.txt > l$s 2>&1 )
[3]+  Done                    ( timeout 280 fgr corridor line.fgr --seed $s --seconds 60 --bp-out b$s.txt > l$s 2>&1 )
==> l1 <==
# 2 block(s) of 308 tiles; searches solved: 1/10
# passes its own lane and capacity checks; not yet run in the game
blueprint string written to b1.txt

==> l2 <==
# 2 block(s) of 286 tiles; searches solved: 1/14
# passes its own lane and capacity checks; not yet run in the game
blueprint string written to b2.txt

==> l3 <==
# 2 block(s) of 308 tiles; searches solved: 2/10
# passes its own lane and capacity checks; not yet run in the game
blueprint string written to b3.txt
PASS  two_sciences
  automation-science-pack: 0.9/s delivered, target 0.5/s (first arrival 15 s)
  logistic-science-pack: 0.753/s delivered, target 0.5/s (first arrival 52 s)
  machines assembling-machine-2 / automation-science-pack: {'working': 6}
  machines assembling-machine-2 / copper-cable: {'full_output': 2}
  mach
[... shortened]

=== CALL Bash
cd /work; cp b2.txt blueprint.txt; cat > hand.py <<'E'
import json,zlib,base64
E=[];P={}
def add(n,x,y,**k):
    E.append(dict(entity_number=len(E)+1,name=n,position={"x":x,"y":y},**k));return len(E)
def t(n,x,y,**k): return add(n,x+.5,y+.5,**k)
def asm(r,x,y): add("assembling-machine-2",x+1.5,y+1.5,recipe=r)
S={'i':"inserter",'l':"long-handed-inserter",'f':"fast-inserter"}
def ins(k,x,y,d,**kw): t(S[k],x,y,direction=d,**kw)
def pole(x,y): P[x,y]=t("medium-electric-pole",x,y)
def belt(x,y,d=12): t("transport-belt",x,y,direction=d)
def inf(i,x,y): t("infinity-chest",x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":i,"count":1000,"mode":"exactly"}]})
R,G="automation-science-pack","logistic-science-pack"
for x in (18,15,12,9): asm(R,x,0)
asm("transport-belt",6,0)
for x in (0,3): asm(G,x,0);asm(G,x,7)
asm("inserter",6,7);asm("electronic-circuit",10,7);asm("copper-cable",14,7);asm("iron-gear-wheel",17,7)
# row4: iron(N)|red packs(S); row5: copper(S)|gears(N)
inf("iron-plate",21,4);ins('f',20,4,4)
for x in range(7,20): belt(x,4)
ins('f',6,4,4,use_filters=True,filters=[{"index":1,"name":R,"quality":"normal","comparator":"="}])
for x in range(6): belt(x,4)
t("underground-belt",20,5,direction=12,type="input");t("underground-belt",19,5,direction=12,type="output")
for x in range(8,19): belt(x,5)
for x in range(1,7): belt(x,5)
belt(20,6,0);add("loader",22,6.5,direction=12,type="output");inf("copper-plate",23,6)
for x,o in((18,19),(15,16),(12,13),(9,10)): ins('l',x,3,8);ins('i',o,3,0)
ins('l',8,3,8);ins('i',7,3,8);ins('l',6,3,0)
ins('i',8,6,0);ins('l',7,6,0);ins('i',6,6,8)
for x in (1,4): ins('l',x,3,8);ins('i',x+1,3,0);ins('i',x,6,0);ins('l',x+1,6,8)
ins('i',9,8,4);ins('f',13,8,4);ins('l',11,6,0);ins('f',15,6,0);ins('f',19,6,8)
for y in(7,8): ins('f',20,y,4);inf("iron-plate",21,y)
add("loader",-1,4.5,direction=12,type="input");t("steel-chest",-3,4)
L=[(0,5),(7,5),(11,3),(17,3)];
for p in L+[(13,9),(20,9)]: pole(*p)
ei=add("electric-energy-interface",22,10)
W=[[P[a],5,P[b],5] for a,b in list(zip(L,L[1:]))+[((11,3),(13,9)),((13,9),(20,9))]]
json.dump(E,open("e.json","w"))
s="0"+base64.b64encode(zlib.compress(json.dumps({"blueprint":{"item":"blueprint","version":562949954207746,"entities":E,"wires":W}}).encode(),9)).decode()
open("h.txt","w").write(s)
E
python3 hand.py; fsim h.txt
python3 - <<'E'
import json,zlib,base64
b=json.loads(zlib.decompress(base64.b64decode(open('/work/b2.txt').read()[1:])))
for e in b['blueprint']['entities']:
  if e['name'] in('loader','electric-energy-interface','steel-chest'):print(e)
E

=== RESULT
PASS  two_sciences
  automation-science-pack: 0.6/s delivered, target 0.5/s (first arrival 21 s)
  logistic-science-pack: 0.5/s delivered, target 0.5/s (first arrival 35 s)
  machines assembling-machine-2 / automation-science-pack: {'working': 4}
  machines assembling-machine-2 / copper-cable: {'working': 1}
  machines assembling-machine-2 / electronic-circuit: {'full_output': 1}
  machines assembling-machine-2 / inserter: {'full_output': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  machines assembling-machine-2 / logistic-science-pack: {'working': 4}
  machines assembling-machine-2 / transport-belt: {'full_output': 1}
  footprint 21x10 = 210 tiles, 13 machines, 97 entities
{'entity_number': 88, 'name': 'steel-chest', 'position': {'x': -1.5, 'y': 4.5}}
{'direction': 12, 'entity_number': 89, 'name': 'loader', 'position': {'x': -2.0, 'y': 6.5}, 'type': 'input'}
{'entity_number': 90, 'name': 'steel-chest', 'position': {'x': -3.5, 'y': 6.5}}
{'direction': 12, 'entity_number': 102, 'name': 'loader', 'position': {'x': 26.0, 'y': 3.5}, 'type': 'output'}
{'direction': 12, 'entity_number': 106, 'name': 'loader', 'position': {'x': 26.0, 'y': 6.5}, 'type': 'output'}
{'direction': 12, 'entity_number': 111, 'name': 'loader', 'position': {'x': 26.0, 'y': 7.5}, 'type': 'output'}
{'entity_number': 120, 'name': 'electric-energy-interface', 'position': {'x': -3.0, 'y': 2.0}}
{'entity_number': 208, 'name': 'steel-chest', 'position': {'x': -1.5, 'y': 15.5}}
{'direction'
[... shortened]

=== CALL Bash
cd /work; cp h.txt blueprint.txt; fsim blueprint.txt | sed -n '1,3p;$p'

=== RESULT
PASS  two_sciences
  automation-science-pack: 0.6/s delivered, target 0.5/s (first arrival 21 s)
  logistic-science-pack: 0.5/s delivered, target 0.5/s (first arrival 35 s)
  footprint 21x10 = 210 tiles, 13 machines, 97 entities

=== TEXT
`/work/blueprint.txt` holds a design that passes the official judge at 21×10 = 210 tiles, with 13 machines and 97 entities.

| Product | Delivered | Target |
|---|---|---|
| automation-science-pack | 0.6/s | 0.5/s |
| logistic-science-pack | 0.5/s | 0.5/s |

- **Layout:** two rows of assembling-machine-2 share two belts running through the middle. It uses four assemblers for each science pack and one for each intermediate (gears, cable, circuits, inserters, belts).
- **Supplies:** iron and copper plates come in from infinity-chests on the right edge.
- **Output:** both packs leave together on one belt at the left edge and go into a single chest.
- **Size comparison:** the best layout from the `fgr` compiler was 572 tiles, so I laid this one out by hand.

The logistic pack rate is exactly on target because its four assemblers run at full speed, so there is no spare capacity there. I stopped at this size because 13 machines is the minimum for these rates, and I didn't see a way to make the two-row layout smaller.
