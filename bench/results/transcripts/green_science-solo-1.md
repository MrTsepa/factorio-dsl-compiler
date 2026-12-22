
=== CALL Bash
cd /work; ls -la; head -c 1500 gamedata.json; python3 -c "
import json;d=json.load(open('gamedata.json'))
print(d.keys())
def f(o,p=''):
  if isinstance(o,dict):
    for k,v in o.items():
      if k in('logistic-science-pack','inserter','transport-belt','electronic-circuit','iron-gear-wheel','copper-cable','fast-inserter','assembling-machine-2','assembling-machine-1','long-handed-inserter','medium-electric-pole','substation','small-electric-pole','loader','underground-belt'):print(p,k,json.dumps(v))
      else:f(v,p+'/'+k)
f(d)"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 06:13 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 06:13 gamedata.json
{"factorio_version": "2.0.76",
"entity": {
"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"},
"chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "volume": 100}], "name": "chemical-plant", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"},
"electric-energy-interface": {"collisiondict_keys(['factorio_version', 'entity', 'recipe'])
/entity assembling-machine-2 {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
/entity inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
/entity loader {"collision_box": [[-0.4, -0.9], [0.4, 0.9]], "name": "loader", "selection_box": [[-0.5, -1], [0.5, 1]], "speed": 0.03125, "type": "loader"}
/entity long-handed-inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.05, "insert_position": [0, 2.2], "name": "long-handed-inserter", "pickup_position": [0, -2], "rotation_speed": 0.02, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
/entity substation {"collision_box": [[-0.7, -0.7], [0.7, 0.7]], "name": "substation", "selection_box": [[-1, -1], [1, 1]], "type": "electric-pole"}
/entity transport-belt {"collision_box": [[-0.4, -0.4], [0.4, 0.4]], "name": "transport-belt", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "speed": 0.03125, "type": "transport-belt"}
/entity underground-belt {"collision_box": [[-0.4, -0.4], [0.4, 0.4]], "max_distance": 5, "name": "underground-belt", "select

=== THINK


=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
E=[];occ={}
def add(n,x,y,w=1,h=1,**k):
    e=dict(entity_number=len(E)+1,name=n,position={"x":x+w/2,"y":y+h/2},**k);E.append(e)
    for i in range(w):
        for j in range(h):
            assert (x+i,y+j) not in occ,(n,x+i,y+j); occ[x+i,y+j]=e
    return e["entity_number"]
def asm(r,x,y): add("assembling-machine-2",x,y,3,3,recipe=r)
def ins(n,x,y,d): add(n,x,y,direction=d)
def inf(i,x,y): add("infinity-chest",x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":i,"count":1000,"mode":"exactly"}]})
def belt(x,y,d): add("transport-belt",x,y,direction=d)
N,EA,S,W=0,4,8,12
F,L,I="fast-inserter","long-handed-inserter","inserter"
asm("electronic-circuit",1,0);asm("iron-gear-wheel",4,0)
asm("copper-cable",0,6);asm("inserter",3,6);asm("transport-belt",6,6)
for x in(9,12,15,18):
    asm("logistic-science-pack",x,0);asm("logistic-science-pack",x,6)
# cable -> circuit
inf("copper-plate",0,4);ins(F,0,5,N)
for x in(1,2): ins(F,x,5,S);belt(x,4,EA);ins(F,x,3,S)
inf("iron-plate",3,5);ins(L,3,3,S);ins(L,3,4,N)
inf("iron-plate",4,4);ins(F,4,5,N)
ins(L,5,4,N);ins(L,5,5,S);ins(L,6,4,N)
for y in(0,1): ins(F,7,y,EA);inf("iron-plate",8,y)
ins(I,8,2,EA);add("steel-chest",7,2)
ins(F,7,5,S);belt(7,4,N);inf("iron-plate",8,4);ins(F,8,5,N)
for x in(5,6,7,8): belt(x,3,EA)
belt(9,3,S)
for x in(9,10,11,12,16,17,18): belt(x,4,EA)
add("underground-belt",13,4,direction=EA,type="input");add("underground-belt",15,4,direction=EA,type="output")
for x in(10,12,16,18): ins(I,x,3,S);ins(I,x,5,N)
for x in(13,15,19): ins(L,x,3,N);add("steel-chest",x,5)
for x in(11,14,17,20): ins(L,x,5,S);add("steel-chest",x,3)
P=[add("medium-electric-pole",*p) for p in((0,3),(4,3),(9,5),(14,4),(19,4))]
add("electric-energy-interface",-2,3,2,2)
wires=[[a,5,b,5] for a,b in zip(P,P[1:])]
bp={"blueprint":{"item":"blueprint","version":562949954207746,"entities":E,"wires":wires}}
open("blueprint.txt","w").write("0"+base64.b64encode(zlib.compress(json.dumps(bp).encode(),9)).decode())
# checks
poles=[(int(E[p-1]["position"]["x"]-.5),int(E[p-1]["position"]["y"]-.5)) for p in P]
cov={(a+i,b+j) for a,b in poles for i in range(-3,4) for j in range(-3,4)}
D={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
lab=lambda e:e and (e.get("recipe") or e["name"]+(":"+e["infinity_settings"]["filters"][0]["name"] if "infinity_settings" in e else ""))
for e in E:
    t=[k for k,v in occ.items() if v is e]
    if e["name"][:4] in("asse","elec") or "inserter" in e["name"]: assert any(k in cov for k in t),e
    if "inserter" in e["name"]:
        (x,y),(dx,dy)=t[0],D[e["direction"]];r=2 if e["name"]==L else 1
        print((x,y),e["name"],lab(occ.get((x+dx*r,y+dy*r))),"->",lab(occ.get((x-dx*r,y-dy*r))))
c=[k for k,v in occ.items() if v["name"] not in("infinity-chest","steel-chest","electric-energy-interface")]
print("bbox",min(x for x,_ in c),max(x for x,_ in c),min(y for _,y in c),max(y for _,y in c),"free",[(x,y) for x in range(21) for y in range(9) if (x,y) not in occ])
E
python3 gen.py

=== RESULT
(0, 5) fast-inserter infinity-chest:copper-plate -> copper-cable
(1, 5) fast-inserter copper-cable -> transport-belt
(1, 3) fast-inserter transport-belt -> electronic-circuit
(2, 5) fast-inserter copper-cable -> transport-belt
(2, 3) fast-inserter transport-belt -> electronic-circuit
(3, 3) long-handed-inserter infinity-chest:iron-plate -> electronic-circuit
(3, 4) long-handed-inserter electronic-circuit -> inserter
(4, 5) fast-inserter infinity-chest:iron-plate -> inserter
(5, 4) long-handed-inserter iron-gear-wheel -> inserter
(5, 5) long-handed-inserter inserter -> transport-belt
(6, 4) long-handed-inserter iron-gear-wheel -> transport-belt
(7, 0) fast-inserter infinity-chest:iron-plate -> iron-gear-wheel
(7, 1) fast-inserter infinity-chest:iron-plate -> iron-gear-wheel
(8, 2) inserter logistic-science-pack -> steel-chest
(7, 5) fast-inserter transport-belt -> transport-belt
(8, 5) fast-inserter infinity-chest:iron-plate -> transport-belt
(10, 3) inserter transport-belt -> logistic-science-pack
(10, 5) inserter transport-belt -> logistic-science-pack
(12, 3) inserter transport-belt -> logistic-science-pack
(12, 5) inserter transport-belt -> logistic-science-pack
(16, 3) inserter transport-belt -> logistic-science-pack
(16, 5) inserter transport-belt -> logistic-science-pack
(18, 3) inserter transport-belt -> logistic-science-pack
(18, 5) inserter transport-belt -> logistic-science-pack
(13, 3) long-handed-inserter logistic-science-pack -> steel-chest
(15, 3) long-handed-inserter logistic-science-pack -> steel-chest
(19, 3) long-handed-inserter logistic-science-pack -> steel-chest
(11, 5) long-handed-inserter logistic-science-pack -> steel-chest
(14, 5) long-handed-inserter logistic-science-pack -> steel-chest
(17, 5) long-handed-inserter logistic-science-pack -> steel-chest
(20, 5) long-handed-inserter logistic-science-pack -> steel-chest
bbox 0 20 0 8 free [(0, 0), (0, 1), (0, 2), (6, 5), (20, 4)]

=== THINK


=== TEXT
I've written a design to `/work/blueprint.txt` that should make 1 logistic science per second in a 21 × 9 tile footprint. I couldn't run it in Factorio here. My checks covered overlapping entities, pole coverage and where each inserter picks up and drops. The production rates are calculated, not measured.

- **Machines:** there are 13 assembling-machine-2s: one each for copper cable, circuits, gears, inserters and belts, plus eight for science. Eight science machines give exactly 1.0 per second.
- **Item flow:** the machines that make the parts mostly pass items directly to each other through inserters. A single belt feeds all eight science machines, with inserters on one lane and transport belts on the other, so neither should block the other.
- **Raw inputs:** plates come straight from infinity chests next to the machines that need them.
- **Outputs:** each science machine unloads into its own steel chest.
- **Test scaffolding:** every chest fits inside the 21 × 9 area. Only the power source sits outside it, just to the left.

**Main risk:** the cable, gear and science machines all run at exactly full capacity at the target rate. The only slack is the 5% the test allows. Every inserter link is sized above its required rate, so I expect it to stay above 95%.

I stopped at 189 tiles because it is the narrowest I could make this two-row layout. I only briefly considered other arrangements, so a smaller design may exist. The generator script with the checks is `/work/gen.py`.
