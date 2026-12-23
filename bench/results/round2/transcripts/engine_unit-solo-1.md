
=== CALL Bash
cd /work; ls -la; python3 -c "
import json
d=json.load(open('gamedata.json'))
print({k:(type(v).__name__,len(v)) for k,v in d.items()})
def f(o,p=''):
  if isinstance(o,dict):
    for k,v in o.items():
      if k in('engine-unit','pipe','iron-gear-wheel','assembling-machine-1','assembling-machine-2','inserter','fast-inserter','long-handed-inserter','small-electric-pole','medium-electric-pole','loader','electric-energy-interface','transport-belt','substation'): print(p+'/'+k,json.dumps(v)[:900])
      else: f(v,p+'/'+k)
  elif isinstance(o,list):
    for v in o:
      if isinstance(v,dict) and v.get('name') in('engine-unit','pipe','iron-gear-wheel','inserter'):print(p,json.dumps(v)[:600])
f(d)"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 23:24 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 23:24 gamedata.json
{'factorio_version': ('str', 6), 'entity': ('dict', 17), 'recipe': ('dict', 212)}
/entity/assembling-machine-2 {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
/entity/electric-energy-interface {"collision_box": [[-0.9, -0.9], [0.9, 0.9]], "energy_usage": "0kW", "name": "electric-energy-interface", "selection_box": [[-1, -1], [1, 1]], "type": "electric-energy-interface"}
/entity/inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
/entity/loader {"collision_box": [[-0.4, -0.9], [0.4, 0.9]], "name": "loader", "selection_box": [[-0.5, -1], [0.5, 1]], "speed": 0.03125, "type": "loader"
[... shortened]

=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
E=[]
def add(n,x,y,d=0,**k):
    e=dict(entity_number=len(E)+1,name=n,position={"x":x,"y":y},**k)
    if d:e["direction"]=d
    E.append(e)
def c(n,x,y,d=0,**k): add(n,x+.5,y+.5,d,**k)
def inf(x,y,i): c("infinity-chest",x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":i,"count":1000,"mode":"exactly"}]})
am="assembling-machine-2"
for i in range(4):
    c(am,3*i+1,2,recipe="engine-unit" if i else "pipe"); c(am,3*i+1,8,recipe="engine-unit")
    if i:
        c("inserter",3*i,0,0); inf(3*i,-1,"steel-plate")
        c("inserter",3*i+1,0,8); c("steel-chest",3*i+1,-1)
    c("inserter",3*i,10,8); inf(3*i,11,"steel-plate")
    c("inserter",3*i+1,10,0); c("steel-chest",3*i+1,11)
c("fast-inserter",1,0,0); inf(1,-1,"iron-plate")
c(am,9,5,recipe="iron-gear-wheel")
F,I,L,B,U="fast-inserter inserter long-handed-inserter transport-belt underground-belt".split()
c(F,0,4,0);c(B,1,4,8);c(F,2,4,4);c(U,3,4,12,type="output");c(I,4,4,8);c(U,5,4,12,type="input");c(I,6,4,8);c(L,7,4,4);c(I,11,4,8)
c(B,0,5,4);c(U,1,5,4,type="input");c(U,4,5,4,type="output");c(B,5,5,4);c(B,6,5,4);c(U,7,5,4,type="input");c(U,11,5,4,type="output")
c(U,0,6,4,type="input");c(I,1,6,0);c(I,4,6,0);c(U,5,6,4,type="output");c(I,6,6,0);c(L,7,6,12);c(I,11,6,0)
add("substation",3,6)
add("loader",-1,6.5,4,type="output"); inf(-3,6,"iron-plate")
add("electric-energy-interface",-2,3)
# checks
S={am:3,"substation":2,"electric-energy-interface":2}
occ={}
for e in E:
    x,y=e["position"].values();w=h=S.get(e["name"],1)
    if e["name"]=="loader":w=2
    for a in range(w):
        for b in range(h):
            k=(int(x-w/2+a),int(y-h/2+b)) if min(x-w/2,y-h/2)>=0 else (round(x-w/2+a),round(y-h/2+b))
            assert k not in occ,(k,e);occ[k]=e
sc=("infinity-chest","steel-chest","loader","electric-energy-interface")
inn=[k for k,e in occ.items() if e["name"] not in sc]
xs=[k[0] for k in inn];ys=[k[1] for k in inn]
print("bbox",min(xs),max(xs),min(ys),max(ys))
for k,e in occ.items():
    if e["name"] in sc: assert not(min(xs)<=k[0]<=max(xs) and min(ys)<=k[1]<=max(ys)),e
D={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
def nm(k):
    e=occ.get(k);return "NONE" if not e else e["name"]+":"+str(e.get("recipe") or e.get("type") or (e.get("infinity_settings") or {"filters":[{"name":""}]})["filters"][0]["name"])
for k,e in occ.items():
    if "inserter" in e["name"]:
        r=2 if "long" in e["name"] else 1;d=D[e.get("direction",0)]
        print(k,e["name"],nm((k[0]+d[0]*r,k[1]+d[1]*r)),"->",nm((k[0]-d[0]*r,k[1]-d[1]*r)))
for y in range(-1,12):print("".join({am:"A","inserter":"i",F:"f",L:"l",B:"b",U:"u","substation":"S","loader":"o","infinity-chest":"I","steel-chest":"O","electric-energy-interface":"E"}.get(occ[(x,y)]["name"]) if (x,y) in occ else "." for x in range(-3,13)))
bp={"blueprint":{"item":"blueprint","version":562949954207746,"entities":E,"wires":[]}}
open("blueprint.txt","w").write("0"+base64.b64encode(zlib.compress(json.dumps(bp).encode(),9)).decode())
E
python3 gen.py; python3 -c "
import json;d=json.load(open('gamedata.json'))['entity'];print(list(d));print(d['substation'],d['loader'],d.get('underground-belt'))"

=== RESULT
bbox 0 11 0 10
(0, 10) inserter infinity-chest:steel-plate -> assembling-machine-2:engine-unit
(1, 10) inserter assembling-machine-2:engine-unit -> steel-chest:
(3, 0) inserter infinity-chest:steel-plate -> assembling-machine-2:engine-unit
(4, 0) inserter assembling-machine-2:engine-unit -> steel-chest:
(3, 10) inserter infinity-chest:steel-plate -> assembling-machine-2:engine-unit
(4, 10) inserter assembling-machine-2:engine-unit -> steel-chest:
(6, 0) inserter infinity-chest:steel-plate -> assembling-machine-2:engine-unit
(7, 0) inserter assembling-machine-2:engine-unit -> steel-chest:
(6, 10) inserter infinity-chest:steel-plate -> assembling-machine-2:engine-unit
(7, 10) inserter assembling-machine-2:engine-unit -> steel-chest:
(9, 0) inserter infinity-chest:steel-plate -> assembling-machine-2:engine-unit
(10, 0) inserter assembling-machine-2:engine-unit -> steel-chest:
(9, 10) inserter infinity-chest:steel-plate -> assembling-machine-2:engine-unit
(10, 10) inserter assembling-machine-2:engine-unit -> steel-chest:
(1, 0) fast-inserter infinity-chest:iron-plate -> assembling-machine-2:pipe
(0, 4) fast-inserter assembling-machine-2:pipe -> transport-belt:
(2, 4) fast-inserter underground-belt:output -> transport-belt:
(4, 4) inserter underground-belt:output -> assembling-machine-2:engine-unit
(6, 4) inserter transport-belt: -> assembling-machine-2:engine-unit
(7, 4) long-handed-inserter assembling-machine-2:iron-gear-wheel -> underground-belt:input
(11, 4) inserter undergrou
[... shortened]

=== TEXT
I've written a design to `/work/blueprint.txt` that should make about 0.525 engine units per second, 5% above the 0.5 target. It fits in a 12×11 footprint (132 tiles). I couldn't run it in the game here. A script confirmed that nothing overlaps, every inserter picks up from and drops to the right thing, and all the chests and the loader sit outside the block. The rates below are my own calculations.

**How it's laid out**
- **Machines:** there are nine assembling-machine-2s: seven make engine units, one makes pipes and one makes gears.
- **Steel and output:** each engine machine sits on the top or bottom edge. It takes steel directly from an outside chest and drops finished engines into its own output chest.
- **Pipes and gears:** one belt runs through the middle, with pipes on one lane and gears on the other, and all seven engine machines draw from it. Each lane only ever carries one item, so neither can clog the other.
- **Power:** a single substation covers the whole block, and the belts run underground beneath it.

**Margins**

| Step | Can supply | Needed at full speed |
|---|---|---|
| Engine units | 0.525/s | 0.475/s to pass |
| Pipes | 1.5/s | 1.05/s |
| Iron into the gear machine | about 1.15/s | 1.05/s |

**What to watch**
- **Tightest point:** one long-handed inserter carries all the iron for the gears. It would have to fall below 0.95/s before the block missed the pass mark.
- **Game behaviour I'm relying on:** gears join the main belt from the side at an underground entrance, which only accepts one lane. The gears are placed on the lane that gets through. If engine output stalls in a real run, check that spot first.

I looked at smaller layouts, down to about 120 tiles, but couldn't find one that fit all the inserters, belts and power. The script that builds the blueprint is `/work/gen.py`.
