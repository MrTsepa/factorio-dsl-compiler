
=== CALL Bash
cd /work; ls -la; python3 -c "
import json;d=json.load(open('gamedata.json'));print(d.keys())
def f(o,p=''):
  s=json.dumps(o);print(p,s[:1500])
for k in d:f(d[k],k)
r=d.get('recipes',{})
for n in ['automation-science-pack','logistic-science-pack','inserter','transport-belt','electronic-circuit','copper-cable','iron-gear-wheel']:print(n,json.dumps(r[n]) if isinstance(r,dict) else [x for x in r if x.get('name')==n])
"; fsim --help | head -40

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 07:00 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 07:00 gamedata.json
dict_keys(['factorio_version', 'entity', 'recipe'])
factorio_version "2.0.76"
entity {"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}, "chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "volume": 100}], "name": "chemical-plant", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}, "electric-energy-interface": {"collision_box": [[-0.9, -0.9], [0.9, 0.9]], "energy
recipe {"accumulator": {"energy_required": 10, "ingredients": [{"amount": 2, "name": "iron-plate", "type": "item"}, {"amount": 5, "name": "battery", "type": "item"}], "name": "accumulator", "results": [{"amount": 1, "name": "accumulator", "type": "item"}], "type": "recipe"}, "active-provider-chest": {"ingredients": [{"amount": 1, "name": "steel-chest", "type": "item"}, {"amount": 3, "name": "electronic-circuit", "type": "item"}, {"amount": 1, "name": "advanced-circuit", "type": "item"}], "name": "active-provider-chest", "results": [{"amount": 1, "name": "active-provider-chest", "type": "item"}], "type": "recipe"}, "advanced-circuit": {"energy_required": 6, "ingredients": [{"amount": 2, "name": "electronic-circuit", "type": "item"}, {"amount": 2, "name": "plastic-bar", "type": "item"}, {"amount": 4, "name": "copper-cable", "type": "item"}], "name": "advanced-circuit", "results": [{"amount": 1, "name": "advanced-circuit", "type": "item"}], "type": "recipe"}, "advanced-oil-processing": {"category": "oil-processing", "energy_required": 5, "ingredients": [{"amount": 50, "name": "water", "type": "fluid"}, {"amount": 100, "name": "crude-oil", "type": "fluid"}], "name": "advanced-oil-processing", "results": [{"amount": 25, "name": "heavy-oil", "type": "fluid"}, {"amount": 45, "name": "light-oil", "type": "fluid"}, {"amount": 55, "name": "petroleum-gas", "type": "fluid"}], "type": "recipe"}, "arithmetic-combinator": {"ingredients": [{"amount": 5, "name": "copper-cable", "type": "item"}, {"am
Traceback (most recent call last):
  File "<string>", line 7, in <module>
    for n in ['automation-science-pack','logistic-science-pack','inserter','transport-belt','electronic-circuit','copper-cable','iron-gear-wheel']:print(n,json.dumps(r[n]) if 

=== THINK


=== CALL Bash
cd /work; python3 -c "
import json;d=json.load(open('gamedata.json'));r=d['recipe']
print([k for k in r if 'science' in k or 'inserter' in k or k in('transport-belt','electronic-circuit','copper-cable','iron-gear-wheel')])
for k in r:
  if 'science' in k or k in('inserter','transport-belt','electronic-circuit','copper-cable','iron-gear-wheel'):print(k,json.dumps(r[k]))
print(list(d['entity']))
for k,v in d['entity'].items():
  print(k,{a:b for a,b in v.items() if a not in('fluid_boxes','selection_box','crafting_categories')})
"; file $(which fsim); cat $(which fsim)|head -30

=== RESULT
['automation-science-pack', 'bulk-inserter', 'burner-inserter', 'chemical-science-pack', 'copper-cable', 'electronic-circuit', 'fast-inserter', 'inserter', 'iron-gear-wheel', 'logistic-science-pack', 'long-handed-inserter', 'military-science-pack', 'production-science-pack', 'transport-belt', 'utility-science-pack']
automation-science-pack {"energy_required": 5, "ingredients": [{"amount": 1, "name": "copper-plate", "type": "item"}, {"amount": 1, "name": "iron-gear-wheel", "type": "item"}], "name": "automation-science-pack", "results": [{"amount": 1, "name": "automation-science-pack", "type": "item"}], "type": "recipe"}
chemical-science-pack {"energy_required": 24, "ingredients": [{"amount": 2, "name": "engine-unit", "type": "item"}, {"amount": 3, "name": "advanced-circuit", "type": "item"}, {"amount": 1, "name": "sulfur", "type": "item"}], "name": "chemical-science-pack", "results": [{"amount": 2, "name": "chemical-science-pack", "type": "item"}], "type": "recipe"}
copper-cable {"ingredients": [{"amount": 1, "name": "copper-plate", "type": "item"}], "name": "copper-cable", "results": [{"amount": 2, "name": "copper-cable", "type": "item"}], "type": "recipe"}
electronic-circuit {"ingredients": [{"amount": 1, "name": "iron-plate", "type": "item"}, {"amount": 3, "name": "copper-cable", "type": "item"}], "name": "electronic-circuit", "results": [{"amount": 1, "name": "electronic-circuit", "type": "item"}], "type": "recipe"}
inserter {"ingredients": [{"amount": 1, "name": "electronic-circuit", "type": "item"}, {"amount": 1, "name": "iron-gear-wheel", "type": "item"}, {"amount": 1, "name": "iron-plate", "type": "item"}], "name": "inserter", "results": [{"amount": 1, "name": "inserter", "type": "item"}], "type": "recipe"}
iron-gear-wheel {"ingredients": [{"amount": 2, "name": "iron-plate", "type": "item"}], "name": "iron-gear-wheel", "results": [{"amount": 1, "name": "iron-gear-wheel", "type": "item"}], "type": "recipe"}
logistic-science-pack {"energy_required": 6, "ingredients": [{"amount": 1, "name": "inserter", "type": "item"}, {"amount": 1, "name": "transport-belt", "type": "item"}], "name": "logistic-science-pack", "results": [{"amount": 1, "name": "logistic-science-pack", "type": "item"}], "type": "recipe"}
military-science-pack {"energy_required": 10, "ingredients": [{"amount": 1, "name": "piercing-rounds-magazine", "type": "item"}, {"amount": 1, "name": "grenade", "type": "item"}, {"amount": 2, "name": "stone-wall", "type": "item"}], "name": "military-science-pack", "results": [{"amount": 2, "name": "military-science-pack", "type": "item"}], "type": "recipe"}
production-science-pack {"energy_required": 21, "ingredients": [{"amount": 1, "name": "electric-furnace", "type": "item"}, {"amount": 1, "name": "productivity-module", "type": "item"}, {"amount": 30, "name": "rail", "type": "item"}], "name": "production-science-pack", "results": [{"amount": 3, "name": "production-science-pack", "type": "item"}], "type": "recipe"}
transport-belt {"ingredients": [{"amount": 1, "name": "iron-plate", "type": "item"}, {"amount": 1, "name": "iron-gear-wheel", "type": "item"}], "name": "transport-belt", "results": [{"amount": 2, "name": "transport-belt", "type": "item"}], "type": "recipe"}
utility-science-pack {"energy_required": 21, "ingredients": [{"amount": 3, "name": "low-density-structure", "type": "item"}, {"amount": 2, "name": "processing-unit", "type": "item"}, {"amount": 1, "name": "flying-robot-frame", "type": "item"}], "name": "utility-science-

=== THINK


=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
E=[];N,EA,S,W=0,4,8,12
def e(n,x,y,**k):
    E.append(dict(entity_number=len(E)+1,name=n,position={"x":x,"y":y},**k));return len(E)
def asm(r,x,y): e("assembling-machine-2",x+1.5,y+1.5,recipe=r)
def ins(x,y,d,k=""): e({"":"inserter","l":"long-handed-inserter","f":"fast-inserter"}[k],x+.5,y+.5,direction=d)
def belt(x,y,d): e("transport-belt",x+.5,y+.5,direction=d)
def src(item,x,y):
    e("infinity-chest",x+.5,y+.5,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":item,"count":1000,"mode":"exactly"}]})
R,G="automation-science-pack","logistic-science-pack"
asm(R,2,0);asm("copper-cable",5,0);asm("electronic-circuit",9,0);asm("inserter",13,0)
for x in(16,19,22):asm(G,x,0);ins(x,3,S,"l");ins(x+1,3,N)
for x in(0,3,6):asm(R,x,7);ins(x,6,N);ins(x+1,6,S,"l")
asm("iron-gear-wheel",9,7);asm("transport-belt",16,7);asm(G,19,7)
ins(19,6,N);ins(20,6,S,"l")
ins(2,3,S,"l");ins(3,3,N)
ins(5,3,S,"l");ins(8,1,W,"f");ins(10,3,S);ins(12,1,W)
ins(13,3,S,"l");ins(14,3,S);ins(15,3,N,"l")
for x in(9,10,11):ins(x,6,N,"l")
ins(12,7,W,"f");ins(15,8,W);ins(15,7,W,"l");ins(16,6,S)
belt(12,9,N);belt(12,8,EA)
for y in range(6,10):belt(13,y,N)
for x in range(0,14):belt(x,5,W)
for y in range(5,10):belt(14,y,N)
for x in range(9,15):belt(x,4,W)
for x in range(0,8):belt(x,4,W)
for x in range(15,23):belt(x,5,EA)
for x in range(16,25):belt(x,4,EA)
for x,i in((12,"copper-plate"),(14,"iron-plate")):
    e("loader",x+.5,11,type="output",direction=N);src(i,x,12)
e("loader",-1,4.5,type="input",direction=W);e("steel-chest",-2.5,4.5)
e("loader",26,4.5,type="input",direction=EA);e("steel-chest",27.5,4.5)
e("electric-energy-interface",-1,8)
P=[(2,6),(4,3),(8,3),(8,6),(12,3),(12,6),(18,3),(18,6),(24,3)]
I=[e("medium-electric-pole",x+.5,y+.5) for x,y in P]
occ={}
for q in E:
    n=q["name"];w=3 if "assem" in n else 1
    if n in("loader","electric-energy-interface"):continue
    for a in range(w):
        for b in range(w):
            c=(q["position"]["x"]-w/2+a,q["position"]["y"]-w/2+b)
            assert c not in occ,(c,n,occ[c]);occ[c]=n
json_=json.dumps({"blueprint":{"item":"blueprint","version":562949954207746,"entities":E,"wires":[[a,5,b,5] for a,b in zip(I,I[1:])]}})
open("blueprint.txt","w").write("0"+base64.b64encode(zlib.compress(json_.encode(),9)).decode())
E
python3 gen.py && fsim blueprint.txt

=== RESULT
PASS  two_sciences
  automation-science-pack: 0.6/s delivered, target 0.5/s (first arrival 31 s)
  logistic-science-pack: 0.497/s delivered, target 0.5/s (first arrival 26 s)
  machines assembling-machine-2 / automation-science-pack: {'working': 4}
  machines assembling-machine-2 / copper-cable: {'full_output': 1}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  machines assembling-machine-2 / logistic-science-pack: {'working': 4}
  machines assembling-machine-2 / transport-belt: {'full_output': 1}
  footprint 25x10 = 250 tiles, 13 machines, 117 entities

=== THINK


=== TEXT
Passing and saved at 250 tiles. The footprint is the bounding box, so I'm trying a tighter layout: raw materials enter at one end, and the poles sit in underground-belt gaps.

=== CALL Bash
cd /work; cp blueprint.txt pass250.txt
python3 - <<'X'
s=open('gen.py').read()
a=s.index("asm(R,2,0)");b=s.index("occ={}")
new='''
def ug(x,y,d,t): e("underground-belt",x+.5,y+.5,direction=d,type=t)
for x in(0,3):asm(G,x,0);asm(G,x,7)
asm("transport-belt",6,0);asm("inserter",6,7);asm("electronic-circuit",10,7);asm("copper-cable",14,7);asm("iron-gear-wheel",17,7)
for x in(9,12,15,18):asm(R,x,0)
for x in(2,5):                      # greens: in from y4, out to y5
    ins(x,3,S);ins(x-1,3,N,"l");ins(x,6,N,"l");ins(x-1,6,S)
ins(6,3,N);ins(7,3,S);ins(8,3,S,"l")          # T out, iron, gear
ins(6,6,S,"l");ins(7,6,N,"l");ins(8,6,N)      # I out, iron, gear
ins(9,7,EA);ins(11,6,N,"l");ins(13,7,EA,"f");ins(14,6,N,"l")
ins(20,7,EA,"f");ins(18,6,N,"l");ins(19,6,S,"f")
for c,g,o in((11,10,9),(14,13,12),(15,17,16),(20,18,19)):
    ins(c,3,S);ins(g,3,S,"l");ins(o,3,N,"l")
e("fast-inserter",7.5,5.5,direction=EA,use_filters=True,filters=[{"index":1,"name":R,"quality":"normal","comparator":"="}])
for x in range(8,20):belt(x,5,W)
for x in range(0,7):belt(x,5,W)
for x in(21,20,19,15,14,13,12,8,6,5,1):belt(x,4,W)
belt(7,4,N)
for x in(17,10,3):ug(x+1,4,W,"input");ug(x-1,4,W,"output")
for y in range(5,10):belt(21,y,N)
ug(21,0,S,"input");ug(21,3,S,"output")
e("loader",21.5,11,type="output",direction=N);src("iron-plate",21,12)
e("loader",21.5,-1,type="output",direction=S);src("copper-plate",21,-3)
e("loader",-1,5.5,type="input",direction=W);e("steel-chest",-2.5,5.5)
e("electric-energy-interface",24,2)
P=[(3,4),(10,4),(17,4),(21,1)]
I=[e("medium-electric-pole",x+.5,y+.5) for x,y in P]
'''
open('gen2.py','w').write((s[:a]+new+s[b:]).replace('open("blueprint.txt"','open("b2.txt"'))
X
python3 gen2.py && fsim b2.txt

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
  footprint 22x10 = 220 tiles, 13 machines, 102 entities

=== THINK


=== CALL Bash
cd /work; cp b2.txt blueprint.txt && fsim | head -3; fsim | tail -1

=== RESULT
PASS  two_sciences
  automation-science-pack: 0.6/s delivered, target 0.5/s (first arrival 21 s)
  logistic-science-pack: 0.5/s delivered, target 0.5/s (first arrival 35 s)
  footprint 22x10 = 220 tiles, 13 machines, 102 entities

=== TEXT
`/work/blueprint.txt` now holds a design that passes the official judge, with a footprint of 22×10 = 220 tiles.

| Product | Delivered | Target |
|---|---|---|
| automation-science-pack | 0.6/s | 0.5/s |
| logistic-science-pack | 0.5/s | 0.5/s |

- **Machines:** there are 13 assembling-machine-2: four for each science pack, and one each for gears, copper cable, circuits, inserters and transport belts.
- **Inputs:** iron and copper plates each come from one infinity chest outside the block. They enter at the right-hand edge and share one belt, one lane each.
- **Layout:** two rows of machines face each other across a two-belt corridor. Cable goes straight from its machine into the circuit machine, and circuits straight into the inserter machine.
- **Output:** all the science leaves on one belt at the left into a single steel chest. A fast inserter filtered to automation science moves those packs onto that belt.
- **Power:** three of the four medium poles sit in gaps where the belt runs underground, so they add no width.

**Margin:** logistic science lands right at its target. Its four machines can make at most 0.5/s, so its only margin is the 5% tolerance; a fifth machine would make the block bigger.

I first saved a 25×10 (250-tile) version, which also passes and is kept as `/work/pass250.txt`. I looked at going down to 21 columns on paper, but couldn't find a way to feed both plates without the edge column, so I stopped at 22.
