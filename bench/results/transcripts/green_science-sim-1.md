
=== THINK


=== CALL Bash
cd /work; ls -la; file $(which fsim); head -c 3000 $(which fsim); python3 -c "
import json;d=json.load(open('gamedata.json'));print(d.keys())
for k,v in d.items(): print(k,str(v)[:1500])"; fsim --help

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 06:17 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 06:17 gamedata.json
/opt/bench/bin/fsim: POSIX shell script, ASCII text executable
#!/bin/sh
FACTORIO_DIR=/opt/bench/game exec python3 /opt/bench/score.py green_science "${1:-/work/blueprint.txt}"
dict_keys(['factorio_version', 'entity', 'recipe'])
factorio_version 2.0.76
entity {'assembling-machine-2': {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_categories': ['basic-crafting', 'crafting', 'advanced-crafting', 'crafting-with-fluid'], 'crafting_speed': 0.75, 'energy_usage': '150kW', 'fluid_boxes': [{'pipe_connections': [{'direction': 0, 'flow_direction': 'input', 'position': [0, -1]}], 'production_type': 'input', 'volume': 1000}, {'pipe_connections': [{'direction': 8, 'flow_direction': 'output', 'position': [0, 1]}], 'production_type': 'output', 'volume': 1000}], 'name': 'assembling-machine-2', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'assembling-machine'}, 'chemical-plant': {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_categories': ['chemistry'], 'crafting_speed': 1, 'energy_usage': '210kW', 'fluid_boxes': [{'pipe_connections': [{'direction': 0, 'flow_direction': 'input', 'position': [-1, -1]}], 'production_type': 'input', 'volume': 1000}, {'pipe_connections': [{'direction': 0, 'flow_direction': 'input', 'position': [1, -1]}], 'production_type': 'input', 'volume': 1000}, {'pipe_connections': [{'direction': 8, 'flow_direction': 'output', 'position': [-1, 1]}], 'production_type': 'output', 'volume': 100}, {'pipe_connections': [{'direction': 8, 'flow_direction': 'output', 'position': [1, 1]}], 'production_type': 'output', 'volume': 100}], 'name': 'chemical-plant', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'assembling-machine'}, 'electric-energy-interface': {'collision_box': [[-0.9, -0.9], [0.9, 0.9]], 'energy
recipe {'accumulator': {'energy_required': 10, 'ingredients': [{'amount': 2, 'name': 'iron-plate', 'type': 'item'}, {'amount': 5, 'name': 'battery', 'type': 'item'}], 'name': 'accumulator', 'results': [{'amount': 1, 'name': 'accumulator', 'type': 'item'}], 'type': 'recipe'}, 'active-provider-chest': {'ingredients': [{'amount': 1, 'name': 'steel-chest', 'type': 'item'}, {'amount': 3, 'name': 'electronic-circuit', 'type': 'item'}, {'amount': 1, 'name': 'advanced-circuit', 'type': 'item'}], 'name': 'active-provider-chest', 'results': [{'amount': 1, 'name': 'active-provider-chest', 'type': 'item'}], 'type': 'recipe'}, 'advanced-circuit': {'energy_required': 6, 'ingredients': [{'amount': 2, 'name': 'electronic-circuit', 'type': 'item'}, {'amount': 2, 'name': 'plastic-bar', 'type': 'item'}, {'amount': 4, 'name': 'copper-cable', 'type': 'item'}], 'name': 'advanced-circuit', 'results': [{'amount': 1, 'name': 'advanced-circuit', 'type': 'item'}], 'type': 'recipe'}, 'advanced-oil-processing': {'category': 'oil-processing', 'energy_required': 5, 'ingredients': [{'amount': 50, 'name': 'water', 'type': 'fluid'}, {'amount': 100, 'name': 'crude-oil', 'type': 'fluid'}], 'name': 'advanced-oil-processing', 'results': [{'amount': 25, 'name': 'heavy-oil', 'type': 'fluid'}, {'amount': 45, 'name': 'light-oil', 'type': 'fluid'}, {'amount': 55, 'name': 'petroleum-gas', 'type': 'fluid'}], 'type': 'recipe'}, 'arithmetic-combinator': {'ingredients': [{'amount': 5, 'name': 'copper-cable', 'type': 'item'}, {'am
usage: score.py [-h] [--json] task blueprint

positional arguments:
  task

=== THINK


=== CALL Bash
cd /work; cat > bp.py <<'E'
import json,zlib,base64
class B:
    def __init__(s): s.e=[];s.w=[]
    def add(s,name,x,y,**k):
        s.e.append(dict(entity_number=len(s.e)+1,name=name,position={'x':x,'y':y},**k)); return len(s.e)
    def inf(s,x,y,item): return s.add('infinity-chest',x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":item,"count":1000,"mode":"exactly"}]})
    def save(s,p):
        j={"blueprint":{"item":"blueprint","version":562949954207746,"entities":s.e,"wires":s.w}}
        open(p,'w').write('0'+base64.b64encode(zlib.compress(json.dumps(j).encode(),9)).decode())
E
cat > t.py <<'E'
from bp import B
b=B()
b.add('assembling-machine-2',1.5,1.5,recipe='iron-gear-wheel')
b.add('assembling-machine-2',11.5,1.5,recipe='iron-gear-wheel')
b.inf(5.5,5.5,'iron-plate'); b.add('steel-chest',5.5,1.5); b.add('fast-inserter',3.5,1.5,direction=4)
b.save('/work/t.txt')
E
python3 t.py; time fsim /work/t.txt

=== RESULT
Exit code 1
FAIL  green_science
  logistic-science-pack: 0.0/s delivered, target 1/s (first arrival never s)
  machines assembling-machine-2 / iron-gear-wheel: {'no_power': 2}
  footprint 13x3 = 39 tiles, 2 machines, 5 entities

real	0m23.768s
user	0m7.557s
sys	0m9.302s

=== THINK


=== CALL Bash
cd /work; cat > d1.py <<'E'
from bp import B
import sys
N,E,S,W=0,4,8,12
b=B()
def m(x,y,r): return b.add('assembling-machine-2',x+1.5,y+1.5,recipe=r)
def i(x,y,d,k='fast-inserter'): return b.add(k,x+.5,y+.5,direction=d)
def belt(x,y,d): return b.add('transport-belt',x+.5,y+.5,direction=d)
def ug(x,y,d,t): return b.add('underground-belt',x+.5,y+.5,direction=d,type=t)
def fe(x,y): return b.inf(x+.5,y+.5,'iron-plate')
P={}
def pole(x,y): P[x,y]=b.add('medium-electric-pole',x+.5,y+.5)
L='long-handed-inserter'; R='inserter'
m(1,0,'copper-cable'); m(5,0,'electronic-circuit'); m(0,3,'inserter'); m(0,6,'iron-gear-wheel'); m(6,6,'transport-belt')
b.inf(-.5,.5,'copper-plate'); i(0,0,W); fe(0,-1); i(0,1,N,L)
i(4,0,W); i(4,1,W)
i(3,7,E); i(3,8,E); fe(4,7); fe(4,8); i(3,6,W); belt(4,6,N); belt(4,5,N); i(3,5,E)
i(5,6,W); i(5,7,W)
i(5,3,N); belt(5,4,W); i(3,4,E,L); i(6,3,S); fe(6,4)
i(3,3,W); ug(4,3,E,'input'); ug(7,3,E,'output'); belt(8,3,S); belt(8,4,E); i(8,5,S)
for k in range(4):
    x=9+3*k
    m(x,0,'logistic-science-pack'); m(x,6,'logistic-science-pack')
    if k==0: belt(x,4,E)
    else: ug(x,4,E,'output')
    if k<3: ug(x+1,4,E,'input')
    b.add('steel-chest',x+2.5,4.5)
    i(x,3,S,R); i(x,5,N,R); i(x+2,3,N,R); i(x+2,5,S,R)
for p in [(0,2),(4,4),(5,8),(10,3),(16,3),(19,3)]: pole(*p)
b.add('electric-energy-interface',-2,4)
q=list(P.values())
for a,c in zip(q,q[1:]): b.w.append([a,5,c,5])
b.w=[w for w in b.w if w!=[P[5,8],5,P[10,3],5]]+[[P[4,4],5,P[10,3],5]]
b.save(sys.argv[1] if len(sys.argv)>1 else 'blueprint.txt')
E
python3 d1.py; fsim

=== RESULT
Exit code 1
FAIL  green_science
  logistic-science-pack: 0.833/s delivered, target 1/s (first arrival 27 s)
  machines assembling-machine-2 / copper-cable: {'working': 1}
  machines assembling-machine-2 / electronic-circuit: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / logistic-science-pack: {'working': 7, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / transport-belt: {'item_ingredient_shortage': 1}
  footprint 21x9 = 189 tiles, 13 machines, 74 entities

=== THINK


=== CALL Bash
cd /work; fsim --json /work/blueprint.txt | head -c 5000

=== RESULT
usage: score.py [-h] [--json] task blueprint
score.py: error: the following arguments are required: blueprint

=== THINK


=== CALL Bash
cd /work; FACTORIO_DIR=/opt/bench/game python3 /opt/bench/score.py --json green_science /work/blueprint.txt | head -c 5000

=== RESULT
{"task": "green_science", "passed": false, "rate_fraction": 0.833, "violations": [], "footprint": [21, 9], "area": 189, "entities": 74, "machines": 13, "rates_per_s": {"logistic-science-pack": 0.833}, "target_per_s": {"logistic-science-pack": 1}, "first_item_s": {"logistic-science-pack": 27}, "stray_items": {}, "not_built": {}, "machine_status": {"assembling-machine-2 / inserter": {"item_ingredient_shortage": 1}, "assembling-machine-2 / copper-cable": {"working": 1}, "assembling-machine-2 / electronic-circuit": {"item_ingredient_shortage": 1}, "assembling-machine-2 / iron-gear-wheel": {"full_output": 1}, "assembling-machine-2 / transport-belt": {"item_ingredient_shortage": 1}, "assembling-machine-2 / logistic-science-pack": {"working": 7, "item_ingredient_shortage": 1}}}

=== THINK


=== TEXT
The first 189-tile design runs, but it only delivers 0.83/s against the 1/s target. I'm now testing variants in parallel to find out which stage is the bottleneck.

=== CALL Bash
cd /work; cat > var.py <<'E'
import sys,json
src=open('d1.py').read()
def mk(n,reps):
    s=src
    for a,c in reps:
        assert a in s,a
        s=s.replace(a,c)
    open(f'/tmp/{n}.py','w').write("import sys;sys.path.insert(0,'/work')\n"+s)
ch=lambda x,y:f"b.add('steel-chest',{x}.5,{y}.5)"
mk('I',[("ug(4,3,E,'input'); ug(7,3,E,'output')",ch(4,3))])
mk('T',[("belt(8,3,S); belt(8,4,E)",ch(8,4))])
mk('EE',[("belt(5,4,W)",ch(5,4))])
E
cat > run.sh <<'E'
cd /tmp
for n in "$@"; do (python3 $n.py $n.txt; FACTORIO_DIR=/opt/bench/game python3 /opt/bench/score.py --json green_science $n.txt > $n.out 2>&1; echo "$n $(head -c 1500 $n.out)") & done; wait
E
python3 var.py; bash run.sh I T EE

=== RESULT
T {"task": "green_science", "passed": false, "rate_fraction": 0.0, "violations": [], "footprint": [21, 9], "area": 189, "entities": 73, "machines": 13, "rates_per_s": {"logistic-science-pack": 0.0}, "target_per_s": {"logistic-science-pack": 1}, "first_item_s": {"transport-belt": 3}, "stray_items": {"transport-belt": 750}, "not_built": {}, "machine_status": {"assembling-machine-2 / inserter": {"full_output": 1}, "assembling-machine-2 / copper-cable": {"full_output": 1}, "assembling-machine-2 / electronic-circuit": {"full_output": 1}, "assembling-machine-2 / iron-gear-wheel": {"working": 1}, "assembling-machine-2 / transport-belt": {"working": 1}, "assembling-machine-2 / logistic-science-pack": {"item_ingredient_shortage": 8}}}
EE {"task": "green_science", "passed": false, "rate_fraction": 0.667, "violations": [], "footprint": [21, 9], "area": 189, "entities": 74, "machines": 13, "rates_per_s": {"logistic-science-pack": 0.667}, "target_per_s": {"logistic-science-pack": 1}, "first_item_s": {"electronic-circuit": 4, "logistic-science-pack": 27}, "stray_items": {"electronic-circuit": 50}, "not_built": {}, "machine_status": {"assembling-machine-2 / inserter": {"working": 1}, "assembling-machine-2 / copper-cable": {"working": 1}, "assembling-machine-2 / electronic-circuit": {"working": 1}, "assembling-machine-2 / iron-gear-wheel": {"full_output": 1}, "assembling-machine-2 / transport-belt": {"full_output": 1}, "assembling-machine-2 / logistic-science-pack": {"working": 5, "item_ingredient_shortage": 3}}}
I {"task": "green_science", "passed": false, "rate_fraction": 0.0, "violations": [], "footprint": [21, 9], "area": 189, "entities": 73, "machines": 13, "rates_per_s": {"logistic-science-pack": 0.0}, "target_per_s": {"logistic-science-pack": 1}, "first_item_s": {"inserter": 16}, "stray_items": {"inserter": 250}, "not_built": {}, "machine_status": {"assembling-machine-2 / inserter": {"working": 1}, "assembling-machine-2 / copper-cable": {"full_output": 1}, "assembling-machine-2 / electronic-circuit": {"working": 1}, "assembling-machine-2 / iron-gear-wheel": {"working": 1}, "assembling-machine-2 / transport-belt": {"full_output": 1}, "assembling-machine-2 / logistic-science-pack": {"item_ingredient_shortage": 8}}}

=== THINK


=== CALL Bash
cd /work; python3 -c "
import json;d=json.load(open('gamedata.json'))
for r in ['copper-cable','electronic-circuit','inserter','transport-belt','iron-gear-wheel','logistic-science-pack']: print(d['recipe'][r])
for e,v in d['entity'].items():
  if 'inserter' in e or 'pole' in e or 'sub' in e or 'assem' in e: print(e,{k:x for k,x in v.items() if k not in('fluid_boxes','collision_box','selection_box','crafting_categories')})"

=== RESULT
{'ingredients': [{'amount': 1, 'name': 'copper-plate', 'type': 'item'}], 'name': 'copper-cable', 'results': [{'amount': 2, 'name': 'copper-cable', 'type': 'item'}], 'type': 'recipe'}
{'ingredients': [{'amount': 1, 'name': 'iron-plate', 'type': 'item'}, {'amount': 3, 'name': 'copper-cable', 'type': 'item'}], 'name': 'electronic-circuit', 'results': [{'amount': 1, 'name': 'electronic-circuit', 'type': 'item'}], 'type': 'recipe'}
{'ingredients': [{'amount': 1, 'name': 'electronic-circuit', 'type': 'item'}, {'amount': 1, 'name': 'iron-gear-wheel', 'type': 'item'}, {'amount': 1, 'name': 'iron-plate', 'type': 'item'}], 'name': 'inserter', 'results': [{'amount': 1, 'name': 'inserter', 'type': 'item'}], 'type': 'recipe'}
{'ingredients': [{'amount': 1, 'name': 'iron-plate', 'type': 'item'}, {'amount': 1, 'name': 'iron-gear-wheel', 'type': 'item'}], 'name': 'transport-belt', 'results': [{'amount': 2, 'name': 'transport-belt', 'type': 'item'}], 'type': 'recipe'}
{'ingredients': [{'amount': 2, 'name': 'iron-plate', 'type': 'item'}], 'name': 'iron-gear-wheel', 'results': [{'amount': 1, 'name': 'iron-gear-wheel', 'type': 'item'}], 'type': 'recipe'}
{'energy_required': 6, 'ingredients': [{'amount': 1, 'name': 'inserter', 'type': 'item'}, {'amount': 1, 'name': 'transport-belt', 'type': 'item'}], 'name': 'logistic-science-pack', 'results': [{'amount': 1, 'name': 'logistic-science-pack', 'type': 'item'}], 'type': 'recipe'}
assembling-machine-2 {'crafting_speed': 0.75, 'energy_usage': '150kW', 'name': 'assembling-machine-2', 'type': 'assembling-machine'}
inserter {'extension_speed': 0.035, 'insert_position': [0, 1.2], 'name': 'inserter', 'pickup_position': [0, -1], 'rotation_speed': 0.014000000000000002, 'type': 'inserter'}
long-handed-inserter {'extension_speed': 0.05, 'insert_position': [0, 2.2], 'name': 'long-handed-inserter', 'pickup_position': [0, -2], 'rotation_speed': 0.02, 'type': 'inserter'}
substation {'name': 'substation', 'type': 'electric-pole'}

=== THINK


=== TEXT
The bottleneck was one cable inserter with no power: tile (4,0) isn't covered by any pole. I'm adding a pole at (4,2).

=== CALL Bash
cd /work; sed -i 's/for p in \[(0,2),(4,4)/for p in [(0,2),(4,2),(4,4)/' d1.py; python3 d1.py; fsim

=== RESULT
PASS  green_science
  logistic-science-pack: 1.0/s delivered, target 1/s (first arrival 27 s)
  machines assembling-machine-2 / copper-cable: {'working': 1}
  machines assembling-machine-2 / electronic-circuit: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  machines assembling-machine-2 / logistic-science-pack: {'working': 8}
  machines assembling-machine-2 / transport-belt: {'working': 1}
  footprint 21x9 = 189 tiles, 13 machines, 75 entities

=== THINK


=== TEXT
`/work/blueprint.txt` holds a design that passes the official judge. It delivers 1.0 logistic science packs per second against the target of 1, with no violations listed.

- **Footprint:** 21×9, or 189 tiles, with 13 assembling-machine-2.
- **Science:** eight machines sit in two rows of four, fed by one belt with inserters on one lane and transport belts on the other. Packs go into steel chests in the gaps between underground belt sections.
- **Intermediates:** there is one machine each for copper cable, circuits, gears, inserters and transport belts at the left end. Cable goes straight into the circuit machine by inserter, and the rest travels over very short belts.
- **Inputs:** only iron plates and copper plates, from infinity chests.

**Margin:** the eight science machines have no spare capacity, because eight is exactly what 1 pack per second needs. The cable machine also has to run all the time.

**Smaller versions:** I worked through several tighter layouts on paper, down to about 160 tiles, but didn't build any of them. The closest was 20×9 (180 tiles). It had no free tile for a power pole that reaches the gear machine's inserters, so I kept the 189-tile version.

The script that generates the blueprint is `/work/d1.py`, which uses `/work/bp.py`.
