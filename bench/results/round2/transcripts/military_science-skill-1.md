
=== CALL Skill
{"skill": "factorio-blueprint"}

=== RESULT
Launching skill: factorio-blueprint

=== CALL Bash
cd /work; ls -la; python3 -c "
import json;d=json.load(open('gamedata.json'));print(d.keys())
for k,v in d.items():
  s=json.dumps(v); print(k,len(s),s[:600])
r=d.get('recipes',{})
for n in ['military-science-pack','piercing-rounds-magazine','firearm-magazine','grenade','stone-wall']: print(n,r.get(n) if isinstance(r,dict) else [x for x in r if x.get('name')==n])"

=== RESULT
total 84
drwxr-xr-x  3 root root  4096 Dec 23 00:06 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
drwxr-xr-x  3 root root  4096 Dec 23 00:06 .claude
-rw-r--r--  1 root root 72932 Dec 23 00:06 gamedata.json
dict_keys(['factorio_version', 'entity', 'recipe'])
factorio_version 8 "2.0.76"
entity 5026 {"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assemblin
recipe 67847 {"accumulator": {"energy_required": 10, "ingredients": [{"amount": 2, "name": "iron-plate", "type": "item"}, {"amount": 5, "name": "battery", "type": "item"}], "name": "accumulator", "results": [{"amount": 1, "name": "accumulator", "type": "item"}], "type": "recipe"}, "active-provider-chest": {"ingredients": [{"amount": 1, "name": "steel-chest", "type": "item"}, {"amount": 3, "name": "electronic-circuit", "type": "item"}, {"amount": 1, "name": "advanced-circuit", "type": "item"}], "name": "active-provider-chest", "results": [{"amount": 1, "name": "active-provider-chest", "type": 
[... shortened]

=== CALL Bash
cd /work; python3 -c "
import json;d=json.load(open('gamedata.json'))['recipe']
for n in ['military-science-pack','piercing-rounds-magazine','firearm-magazine','grenade','stone-wall']: print(json.dumps(d[n]))"
cat > line.fgr <<E
input iron : iron-plate
input copper : copper-plate
input steel : steel-plate
input coal : coal
input brick : stone-brick
assembler mag : firearm-magazine
assembler prc : piercing-rounds-magazine
assembler gren : grenade
assembler wall : stone-wall
assembler sci : military-science-pack
output out @ 0.5/s
iron -> mag, gren
mag -> prc
copper -> prc
steel -> prc
coal -> gren
brick -> wall
prc -> sci
gren -> sci
wall -> sci
sci -> out
E
fgr corridor --help
for s in 1 2 3; do (fgr corridor line.fgr --seed $s --seconds 60 --bp-out b$s.txt > l$s 2>&1)& done; wait; tail -n 30 l1 l2 l3
cp b1.txt blueprint.txt; fsim blueprint.txt

=== RESULT
{"energy_required": 10, "ingredients": [{"amount": 1, "name": "piercing-rounds-magazine", "type": "item"}, {"amount": 1, "name": "grenade", "type": "item"}, {"amount": 2, "name": "stone-wall", "type": "item"}], "name": "military-science-pack", "results": [{"amount": 2, "name": "military-science-pack", "type": "item"}], "type": "recipe"}
{"energy_required": 6, "ingredients": [{"amount": 2, "name": "firearm-magazine", "type": "item"}, {"amount": 1, "name": "steel-plate", "type": "item"}, {"amount": 2, "name": "copper-plate", "type": "item"}], "name": "piercing-rounds-magazine", "results": [{"amount": 2, "name": "piercing-rounds-magazine", "type": "item"}], "type": "recipe"}
{"energy_required": 1, "ingredients": [{"amount": 4, "name": "iron-plate", "type": "item"}], "name": "firearm-magazine", "results": [{"amount": 1, "name": "firearm-magazine", "type": "item"}], "type": "recipe"}
{"energy_required": 8, "ingredients": [{"amount": 5, "name": "iron-plate", "type": "item"}, {"amount": 10, "name": "coal", "type": "item"}], "name": "grenade", "results": [{"amount": 1, "name": "grenade", "type": "item"}], "type": "recipe"}
{"ingredients": [{"amount": 5, "name": "stone-brick", "type": "item"}], "name": "stone-wall", "results": [{"amount": 1, "name": "stone-wall", "type": "item"}], "type": "recipe"}
usage: fgr corridor [-h] [--bp-out BP_OUT] [--seconds SECONDS] [--seed SEED]
                    source

positional arguments:
  source

options:
  -h, --help         show this help message
[... shortened]

=== TEXT
fgr's baseline passes at 504 tiles, using 14 machines where 10 are enough. I'll hand-build a 15x10 block: supplies come in through edge inserters, and there's a two-row weaving belt in the middle.

=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
E=[];W=[]
def add(n,x,y,**k):
    e=dict(entity_number=len(E)+1,name=n,position=dict(x=x,y=y),**k);E.append(e);return e['entity_number']
def t(n,x,y,**k): return add(n,x+.5,y+.5,**k)
N,EA,S,WE=0,4,8,12
def m(r,x,y,n='assembling-machine-2'): add(n,x+1.5,y+1.5,recipe=r)
G='grenade';M='military-science-pack';P='piercing-rounds-magazine'
m(G,0,1);m(P,3,1);m(G,6,1);m(G,9,1,'assembling-machine-1');m(M,12,1)
m('stone-wall',0,6);m('firearm-magazine',3,6);m(M,6,6);m(M,9,6);m(M,12,6)
def belt(x,y,d): t('transport-belt',x,y,direction=d)
belt(0,4,EA);belt(1,4,S)
for x in range(1,7): belt(x,5,EA)
belt(7,5,N)
for x in range(7,13): belt(x,4,EA)
belt(13,4,S);belt(13,5,EA);belt(14,5,EA)
def ins(x,y,d,n='fast-inserter',**k): t(n,x,y,direction=d,**k)
ins(0,5,S)                       # wall -> north lane
for x in (2,4,6): ins(x,4,N)     # grenade, piercing, grenade -> south lane
ins(5,4,S,'long-handed-inserter')   # firearm mag -> piercing, direct
ins(10,5,N,'long-handed-inserter')  # grenade -> science, direct
ins(8,5,N);ins(12,5,N);ins(14,4,S)
ins(9,5,N,use_filters=True,filters=[dict(index=i+1,name=n,quality='normal',comparator='=') for i,n in enumerate(['stone-wall',P])])
def src(x,top,item):
    ins(x,0 if top else 9,N if top else S)
    t('infinity-chest',x,-1 if top else 10,infinity_settings=dict(remove_unfiltered_items=True,filters=[dict(index=1,name=item,count=1000,mode='exactly')]))
def out(x,top):
    ins(x,0 if top else 9,S if top else N); t('steel-chest',x,-1 if top else 10)
for x,i in [(1,'iron-plate'),(2,'coal'),(4,'copper-plate'),(5,'steel-plate'),(6,'iron-plate'),(7,'coal'),(9,'iron-plate'),(11,'coal')]: src(x,1,i)
for x,i in [(1,'stone-brick'),(2,'stone-brick'),(4,'iron-plate')]: src(x,0,i)
out(12,1)
for x in (7,9,12): out(x,0)
p=[t('medium-electric-pole',x,y) for x,y in [(3,0),(3,4),(3,9),(10,0),(11,5),(10,9)]]
for a,b in [(0,1),(1,2),(1,4),(3,4),(4,5)]: W.append([p[a],5,p[b],5])
add('electric-energy-interface',13,-2)
s=json.dumps(dict(blueprint=dict(item='blueprint',version=562949954207746,entities=E,wires=W)))
open('hand.txt','w').write('0'+base64.b64encode(zlib.compress(s.encode(),9)).decode())
E
python3 gen.py; fsim hand.txt

=== RESULT
PASS  military_science
  military-science-pack: 0.5/s delivered, target 0.5/s (first arrival 30 s)
  machines assembling-machine-1 / grenade: {'working': 1}
  machines assembling-machine-2 / firearm-magazine: {'full_output': 1}
  machines assembling-machine-2 / grenade: {'working': 2}
  machines assembling-machine-2 / military-science-pack: {'working': 3, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / piercing-rounds-magazine: {'working': 1}
  machines assembling-machine-2 / stone-wall: {'working': 1}
  footprint 15x10 = 150 tiles, 10 machines, 75 entities

=== CALL Bash
cd /work; cp hand.txt blueprint.txt; fsim blueprint.txt | sed -n '1,2p;$p'

=== RESULT
PASS  military_science
  military-science-pack: 0.5/s delivered, target 0.5/s (first arrival 30 s)
  footprint 15x10 = 150 tiles, 10 machines, 75 entities

=== TEXT
`/work/blueprint.txt` now holds a design that passes the in-game judge. It delivers **0.5 military science packs per second**, exactly on target, in a **15×10 footprint (150 tiles)**. The compiler's version was 504 tiles.

- **Machines:** there are 10, the fewest that reach the rate:

| Product | Machines |
|---|---|
| Military science | 4 |
| Grenades | 3 (one is an assembling-machine-1) |
| Piercing rounds | 1 |
| Firearm magazines | 1 |
| Stone walls | 1 |

- **Raw materials and output:** fast inserters along the top and bottom edges move items straight between the outside chests and the machines, so no belts are needed for supplies or finished packs.
- **Middle corridor:** one belt weaves through a two-row gap. Walls ride on one lane, and piercing rounds and grenades share the other. Long-handed inserters pass magazines to piercing rounds, and one grenade machine's output to a science machine, without using the belt.
- **Shared lane:** grenades and piercing rounds are both made at exactly 0.25/s, so neither should build up and block the lane. That is why one grenade machine is the slower model; don't upgrade it.
- **No spare capacity:** the piercing rounds machine runs at 100%, so this block can't go above 0.5/s.

I tested it only with the judge's standard run (600 s warm-up plus 300 s of counting), not for longer. I stopped at 150 tiles and didn't look for a smaller layout. The script that generates the blueprint is `/work/gen.py`; it writes to `hand.txt`, so copy that over `blueprint.txt` if you change anything.
