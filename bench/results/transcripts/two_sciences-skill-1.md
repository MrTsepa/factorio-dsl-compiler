
=== CALL Skill
{"skill": "factorio-blueprint"}

=== RESULT
Launching skill: factorio-blueprint

=== CALL Bash
cd /work; ls -la; head -c 1500 gamedata.json

=== RESULT
total 84
drwxr-xr-x  3 root root  4096 Dec 22 07:01 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
drwxr-xr-x  3 root root  4096 Dec 22 07:01 .claude
-rw-r--r--  1 root root 72932 Dec 22 07:01 gamedata.json
{"factorio_version": "2.0.76",
"entity": {
"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"},
"chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "volume": 100}], "name": "chemical-plant", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"},
"electric-energy-interface": {"collision

=== THINK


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
output o1 @ 0.55/s
output o2 @ 0.55/s
iron -> gear, chip, ins, belt
copper -> cable, red
cable -> chip
gear -> ins, belt, red
chip -> ins
ins -> green
belt -> green
red -> o1
green -> o2
E
time fgr solve line.fgr --bp-out fgr.txt | tail -30; [ -f fgr.txt ] && fsim fgr.txt; ls
python3 - <<E
import json
d=json.load(open('gamedata.json'));print(d.keys())
for k in d['entity']: 
  e=d['entity'][k]; print(k,{a:b for a,b in e.items() if a not in('fluid_boxes','crafting_categories','name')})
r=d.get('recipe',d.get('recipes'));
for k in 'inserter transport-belt iron-gear-wheel copper-cable electronic-circuit automation-science-pack logistic-science-pack'.split(): print(r[k])
E

=== RESULT
# bank template not applicable (bank template handles exactly one output); using the generic solver + router
      },
      "output_arms_per_copy": 1,
      "binding": "machine"
    }
  },
  "input_lanes": {
    "copper": 1,
    "iron": 1
  },
  "input_draw_per_s": {
    "copper": 1.375,
    "iron": 4.125
  },
  "output_chests": {
    "o1": 1,
    "o2": 1
  },
  "expanded": {
    "nodes": 20,
    "edges": 39
  }
}

## sized layout: 653 entities — VERIFIES

## placed-layout capacity (lane-aware static analysis)
  o1: 0.6/s through the placed hardware vs target 0.55/s [ok]
  o2: 0.625/s through the placed hardware vs target 0.55/s [ok]

## blueprint string written to fgr.txt

real	0m0.804s
user	0m0.740s
sys	0m0.016s
FAIL  two_sciences
  automation-science-pack: 0.29/s delivered, target 0.5/s (first arrival 645 s)
  logistic-science-pack: 0.237/s delivered, target 0.5/s (first arrival 237 s)
  machines assembling-machine-2 / automation-science-pack: {'working': 2, 'item_ingredient_shortage': 2}
  machines assembling-machine-2 / copper-cable: {'full_output': 1, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 2}
  machines assembling-machine-2 / logistic-science-pack: {'working': 2, 'item_ingredient_shortage': 3}
  machines assembling-machine-2 / transport-belt: {'full_output': 1}
  footprint 122x74 = 9028 tiles, 16 machines, 653 entities
fgr.txt
gamedata.json
line.fgr
dict_keys(['factorio_version', 'entity', 'recipe'])
assembling-machine-2 {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_speed': 0.75, 'energy_usage': '150kW', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'assembling-machine'}
chemical-plant {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_speed': 1, 'energy_usage': '210kW', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'assembling-machine'}
electric-energy-interface {'collision_box': [[-0.9, -0.9], [0.9, 0.9]], 'energy_usage': '0kW', 'selection_box': [[-1, -1], [1, 1]], 'type': 'electric-energy-interface'}
electric-furnace {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_speed': 2, 'energy_usage': '180kW', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'furnace'}
infinity-chest {'collision_box': [[-0.35, -0.35], [0.35, 0.35]], 'selection_box': [[-0.5, -0.5], [0.5, 0.5]], 'type': 'infinity-container'}
infinity-pipe {'collision_box': [[-0.29, -0.29], [0.29, 0.29]], 'fluid_box': {'pipe_connections': [{'direction': 0, 'position': [0, 0]}, {'direction': 4, 'position': [0, 0]}, {'direction': 8, 'position': [0, 0]}, {'direction': 12, 'position': [0, 0]}], 'volume': 100}, 'selection_box': [[-0.5, -0.5], [0.5, 0.5]], 'type': 'infinity-pipe'}
inserter {'collision_box': [[-0.15, -0.15], [0.15, 0.15]], 'extension_speed': 0.035, 'insert_position': [0, 1.2], 'pickup_position': [0, -1], 'rotation_speed': 0.014000000000000002, 'selection_box': [[-0.4, -0.35], [0.4, 0.45]], 'type': 'inserter'}
loader {'collision_box': [[-0.4, -0.9], [0.4, 0.9]], 'selection_box': [[-0.5, -1], [0.5, 1]], 'speed': 0.03125, 'type': 'loader'}
long-handed-inserter {'collision_box': [[-0.15, -0.15], [0.15, 0.15]], 'extension_speed': 0.05, 'insert_position': [0, 2.2], 'pickup_position': [0, -2], 'rotation_speed': 0.02, 'selection_box': [[-0.4, -0.35], [0.4, 0.45]], 'type': 'inserter'}
pipe {'collision_box': [[-0.29, -0.29], [0.29, 0.29]], 'fluid_box'

=== THINK


=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
E=[]
def add(n,x,y,**k):
    e=dict(entity_number=len(E)+1,name=n,position=dict(x=x,y=y),**k);E.append(e);return e['entity_number']
def t(n,x,y,d=0,**k): return add(n,x+.5,y+.5,direction=d,**k)   # 1x1 by tile
def m(r,x,y): add('assembling-machine-2',x+1.5,y+1.5,recipe=r)    # 3x3 by corner tile
I,L,F='inserter','long-handed-inserter','fast-inserter'
R,G='automation-science-pack','logistic-science-pack'
# belts, all flowing west. y4: copper N lane + red S lane, then finished packs
# y5: gears N lane + iron S lane, then inserters N + belts S to the green assemblers
for y,a in((4,7),(5,8)):
    for x in range(a,21): t('transport-belt',x,y,12)
    t('underground-belt',21,y,12,type='output')  # lone exit: side-loads one lane only
for x in range(0,6): t('transport-belt',x,4,12)
for x in range(0,7): t('transport-belt',x,5,12)
t(I,6,4,4,use_filters=True,filters=[dict(index=1,name=R,quality='normal',comparator='=')])
# top row
for x in(0,3):
    m(G,x,0); t(L,x+1,3,8); t(I,x+2,3,0)
    m(G,x,7); t(I,x+1,6,0); t(L,x+2,6,8)
m('transport-belt',6,0); t(L,6,3,0); t(L,8,3,8)
for x in(9,12,15,18):
    m(R,x,0); t(L,x,3,8); t(I,x+1,3,8); t(I,x+2,3,0)
# bottom row
m('inserter',6,7); t(I,6,6,8); t(F,8,6,0)
t(L,9,9,4); m('electronic-circuit',11,7); t(I,12,6,0)
t(F,14,8,4); m('copper-cable',15,7); t(L,15,6,0)
m('iron-gear-wheel',18,7); t(F,18,6,0); t(F,19,6,0); t(F,20,6,8)
s=add('substation',10,8); p=t('medium-electric-pole',17,6)
# scaffolding
def chest(n,x,y): t('infinity-chest',x,y,infinity_settings=dict(remove_unfiltered_items=True,filters=[dict(index=1,name=n,count=1000,mode='exactly')]))
chest('copper-plate',21,1); add('loader',21.5,3,direction=8,type='output')
chest('iron-plate',21,8); add('loader',21.5,7,direction=0,type='output')
add('loader',-1,4.5,direction=12,type='input'); t('steel-chest',-3,4)
add('electric-energy-interface',10,11)
for e in E: e['position']['x']+=10; e['position']['y']+=10
bp=dict(blueprint=dict(item='blueprint',version=562949954207746,entities=E,wires=[[s,5,p,5]]))
open('blueprint.txt','w').write('0'+base64.b64encode(zlib.compress(json.dumps(bp).encode(),9)).decode())
E
python3 gen.py; time fsim blueprint.txt

=== RESULT
PASS  two_sciences
  automation-science-pack: 0.6/s delivered, target 0.5/s (first arrival 22 s)
  logistic-science-pack: 0.503/s delivered, target 0.5/s (first arrival 34 s)
  machines assembling-machine-2 / automation-science-pack: {'working': 4}
  machines assembling-machine-2 / copper-cable: {'working': 1}
  machines assembling-machine-2 / electronic-circuit: {'full_output': 1}
  machines assembling-machine-2 / inserter: {'full_output': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  machines assembling-machine-2 / logistic-science-pack: {'working': 4}
  machines assembling-machine-2 / transport-belt: {'full_output': 1}
  footprint 22x10 = 220 tiles, 13 machines, 96 entities

real	0m46.028s
user	0m11.413s
sys	0m35.941s

=== THINK


=== TEXT
The design in `/work/blueprint.txt` passes the official judge, with a footprint of 22×10 (220 tiles), 13 machines and 96 entities.

| Product | Delivered | Target |
|---|---|---|
| automation-science-pack | 0.60/s | 0.5/s |
| logistic-science-pack | 0.503/s | 0.5/s |

- **Machines:** all are assembling-machine-2. Four make each science pack, and one each makes gears, cable, circuits, inserters and belts.
- **Layout:** there are two rows of machines with two shared belts running left between them. Copper and iron enter at the right edge, each on one side of its belt.
    - Gears travel beside the iron on their belt, and red science travels beside the copper on the other.
    - Cable passes straight into the circuit machine, and circuits pass straight into the inserter machine.
- **Output:** both science packs leave on one belt at the left edge into a single output chest. One inserter there is set to pick up only red science, so copper can't get through.
- **Margin:** green science has no spare capacity. Its four machines run flat out for 0.5/s, which is still about 6% above the 95% pass mark.

I stopped at 220 tiles. The next step down would be 21×10, which means removing the column where the raw plates enter, and I found no way to do that with this layout. The `fgr` compiler's version, by comparison, failed the judge at 122×74.

The script that generates the blueprint is `/work/gen.py`, if you want to change anything.
