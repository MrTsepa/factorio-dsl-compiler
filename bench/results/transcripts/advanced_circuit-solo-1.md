
=== CALL Bash
cd /work; ls -la; python3 -c "
import json
d=json.load(open('gamedata.json'))
print({k:(type(v).__name__,len(v)) for k,v in d.items()})
print(json.dumps(d)[:9000])"; grep -o 'inserter_stack[^,]*' gamedata.json|head

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 06:32 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 06:32 gamedata.json
{'factorio_version': ('str', 6), 'entity': ('dict', 17), 'recipe': ('dict', 212)}
{"factorio_version": "2.0.76", "entity": {"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}, "chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "volume": 100}], "name": "chemical-plant", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}, "electric-energy-interface": {"collision_box": [[-0.9, -0.9], [0.9, 0.9]], "energy_usage": "0kW", "name": "electric-energy-interface", "selection_box": [[-1, -1], [1, 1]], "type": "electric-energy-interface"}, "electric-furnace": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["smelting"], "crafting_speed": 2, "energy_usage": "180kW", "name": "electric-furnace", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "furnace"}, "infinity-chest": {"collision_box": [[-0.35, -0.35], [0.35, 0.35]], "name": "infinity-chest", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "infinity-container"}, "infinity-pipe": {"collision_box": [[-0.29, -0.29], [0.29, 0.29]], "fluid_box": {"pipe_connections": [{"direction": 0, "position": [0, 0]}, {"direction": 4, "position": [0, 0]}, {"direction": 8, "position": [0, 0]}, {"direction": 12, "position": [0, 0]}], "volume": 100}, "name": "infinity-pipe", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "infinity-pipe"}, "inserter": {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}, "loader": {"collision_box": [[-0.4, -0.9], [0.4, 0.9]], "name": "loader", "selection_box": [[-0.5, -1], [0.5, 1]], "speed": 0.03125, "type": "loader"}, "long-handed-inserter": {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.05, "insert_position": [0, 2.2], "name": "long-handed-inserter", "pickup_position": [0, -2], "rotation_speed": 0.02, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}, "pipe": {"collision_box": [[-0.29, -0.29], [0.29, 0.29]], "fluid_box": {"pipe_connections": [{"direction": 

=== THINK


=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
E=[];W=[]
def add(n,x,y,d=0,**k):
    e=dict(entity_number=len(E)+1,name=n,position={"x":x,"y":y},**k)
    if d:e["direction"]=d
    E.append(e);return e["entity_number"]
def t(n,x,y,d=0,**k): return add(n,x+.5,y+.5,d,**k)      # 1x1 by tile
def m(n,x,y,r,d=0): return add(n,x+1.5,y+1.5,d,recipe=r)  # 3x3 by top-left tile
def F(x,y,d,**k): t("fast-inserter",x,y,d,**k)
def L(x,y,d): t("long-handed-inserter",x,y,d)
def B(x,y,d=0): t("transport-belt",x,y,d)
def chest(x,y,i): t("infinity-chest",x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":i,"count":1000,"mode":"exactly"}]})
A="assembling-machine-2";N,Ea,S,We=0,4,8,12
filt=dict(use_filters=True,filters=[{"index":1,"name":"advanced-circuit","quality":"normal","comparator":"="}])
# advanced circuits
for y in (0,3,8,11,14):
    m(A,0,y,"advanced-circuit")
    c,l,o=(2,1,0) if y==0 else (0,1,2)
    F(3,y+c,Ea);L(3,y+l,Ea);F(3,y+o,We)
for y in range(0,33,3):
    m(A,8,y,"advanced-circuit")
    c,l,o=(2,1,0) if y==0 else (0,1,2)
    F(7,y+c,We);L(7,y+l,We);F(7,y+o,Ea)
for y in range(0,18): B(4,y)
for y in range(1,35): B(5,y)
for y in range(2,33): B(6,y)
t("steel-chest",6,0); F(5,0,We,**filt); F(6,1,S,**filt)
# left cable feed
for x in (1,2,3): B(x,17,Ea)
m(A,0,19,"copper-cable"); F(1,18,S);F(2,18,S);F(0,18,N);chest(0,17,"copper-plate")
# plastic
for y,o in ((22,(22,23)),(31,(32,33))):
    m("chemical-plant",1,y,"plastic-bar",12)
    for q in o:F(4,q,We)
    F(0,y+1,We);chest(-1,y+1,"coal")
    for q in (y,y+2): t("infinity-pipe",0,q,infinity_settings={"name":"petroleum-gas","percentage":1.0,"mode":"at-least"})
# right cable feed
for y in (25,28):
    m(A,1,y,"copper-cable")
    for q in range(3):L(4,y+q,We)
    F(0,y+1,We);chest(-1,y+1,"copper-plate")
# green circuits
for y,q in ((34,35),(37,38),(40,41),(43,43)):
    m(A,7,y,"copper-cable");F(10,q,Ea);chest(11,q,"copper-plate")
for y in (35,38,42):
    m(A,3,y,"electronic-circuit")
    for q in range(3):F(6,y+q,Ea)
    F(2,y+1,Ea)
    for q in (0,2):L(2,y+q,We);chest(0,y+q,"iron-plate")
for y in range(35,44):B(1,y)
for x in range(1,5):B(x,34,Ea)
# power
s1=add("substation",3,7);s2=add("substation",4,21)
P=lambda x,y:t("medium-electric-pole",x,y)
a,b,c,d,e,f,g=P(4,24),P(4,31),P(0,34),P(6,34),P(10,33),P(10,40),P(4,41)
for u,v in ((s1,s2),(s2,a),(a,b),(b,c),(b,d),(d,e),(e,f),(d,g)):W.append([u,5,v,5])
add("electric-energy-interface",-2,3)
bp={"blueprint":{"item":"blueprint","version":562949954207746,"label":"advanced circuits 2/s","icons":[{"signal":{"name":"advanced-circuit"},"index":1}],"entities":E,"wires":W}}
open("blueprint.txt","w").write("0"+base64.b64encode(zlib.compress(json.dumps(bp).encode(),9)).decode())
E
cat > sim.py <<'E'
import json,zlib,base64,math,sys
from collections import defaultdict,Counter
bp=json.loads(zlib.decompress(base64.b64decode(open("blueprint.txt").read()[1:])))["blueprint"]
R=json.load(open("gamedata.json"))["recipe"];ents=bp["entities"]
size=lambda n:3 if n[:4]in("asse","chem") else 2 if n in("substation","electric-energy-interface") else 1
g={};box=[]
SC={"infinity-chest","infinity-pipe","steel-chest","loader","electric-energy-interface"}
for e in ents:
    s=size(e["name"]);x=round(e["position"]["x"]-s/2);y=round(e["position"]["y"]-s/2);e["t"]=(x,y,s)
    for i in range(s):
        for j in range(s):
            assert (x+i,y+j) not in g,("overlap",e,g[x+i,y+j]);g[x+i,y+j]=e
            if e["name"] not in SC:box.append((x+i,y+j))
xs=[a for a,b in box];ys=[b for a,b in box];w=max(xs)-min(xs)+1;h=max(ys)-min(ys)+1
print("box",w,h,w*h,"tiles",len(box))
# power
rng={"substation":(9,18),"medium-electric-pole":(3.5,9)}
poles=[e for e in ents if e["name"] in rng];by={e["entity_number"]:e for e in ents}
con={poles[0]["entity_number"]}
for a,_,b,_ in bp["wires"]:
    p,q=by[a],by[b];d=math.dist(p["position"].values(),q["position"].values());assert d<=min(rng[p["name"]][1],rng[q["name"]][1]),d
for _ in poles:
    for a,_,b,_ in bp["wires"]:
        if a in con or b in con:con|={a,b}
assert len(con)==len(poles)
for e in ents:
    if size(e["name"])==3 or "inserter" in e["name"] or "energy" in e["name"]:
        s=size(e["name"]);hw={1:.15,2:.9,3:1.2}[s];p=e["position"]
        assert any(abs(p["x"]-q["position"]["x"])<rng[q["name"]][0]+hw and abs(p["y"]-q["position"]["y"])<rng[q["name"]][0]+hw for q in poles),("unpowered",e)
V={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
belts={k:e for k,e in g.items() if e["name"]=="transport-belt"}
lane={(k,l):[None]*4 for k in belts for l in(0,1)}  # 0 left 1 right; idx3 = exit
feeds=defaultdict(list)
for k,e in belts.items():
    v=V[e.get("direction",0)];n=(k[0]+v[0],k[1]+v[1])
    if n in belts and V[belts[n].get("direction",0)]!=(-v[0],-v[1]):feeds[n].append(k)
    e["n"]=n if n in belts else None
for n,f in feeds.items():assert len(f)==1,"no sideloads expected"
order=[];seen=set()
def visit(k):
    if k in seen:return
    seen.add(k)
    if belts[k]["n"]:visit(belts[k]["n"])
    order.append(k)
for k in belts:visit(k)
M=[];I=[];T={"fast-inserter":13,"long-handed-inserter":25,"inserter":36}
for e in ents:
    if "recipe" in e:
        r=R[e["recipe"]];e["ing"]={i["name"]:i["amount"] for i in r["ingredients"] if i["type"]=="item"}
        sp=1 if e["name"][0]=="c" else .75
        e["T"]=math.ceil(r.get("energy_required",.5)/sp*60-1e-6);e["out"]=r["results"][0];e["inv"]=Counter();e["o"]=0;e["p"]=-1;e["busy"]=0;e["mult"]=2+math.ceil(60/e["T"]);M.append(e)
    if "inserter" in e["name"]:
        d=e.get("direction",0);v=V[d];r=2 if e["name"][0]=="l" else 1;x,y,_=e["t"]
        e["src"]=(x+v[0]*r,y+v[1]*r);e["dst"]=(x-v[0]*r,y-v[1]*r);assert e["src"] in g and e["dst"] in g,e
        e["hand"]=None;e["w"]=0;e["ph"]=0;e["cnt"]=0
        if e["dst"] in belts:
            b=V[belts[e["dst"]].get("direction",0)];right=(-b[1],b[0]);dot=-(v[0]*right[0]+v[1]*right[1]);assert dot,("parallel drop",e)
            e["dl"]=1 if dot>0 else 0
        I.append(e)
def want(e,i):
    d=g[e["dst"]]
    if "filters" in e and i!=e["filters"][0]["name"]:return False
    if "ing" in d:return i in d["ing"] and d["inv"][i]<d["ing"][i]*d["mult"]
    return True
got=Counter();res=[];laneitems=defaultdict(set)
for tk in range(int(sys.argv[1])*60 if len(sys.argv)>1 else 54000):
    if tk==36000:
        base=Counter(got)
        for m in M:m["b0"]=m["busy"]
    if tk%8==0:
        for k in order:
            n=belts[k]["n"]
            for l in(0,1):
                a=lane[k,l]
                if a[3] and n and lane[n,l][0] is None:lane[n,l][0]=a[3];a[3]=None
                for i in(2,1,0):
                    if a[i] and a[i+1] is None:a[i+1]=a[i];a[i]=None
    for m in M:
        if m["p"]>=0:
            m["p"]+=1;m["busy"]+=1
            if m["p"]>=m["T"]:m["o"]+=m["out"]["amount"];m["p"]=-1
        if m["p"]<0 and m["o"]<max(2,m["mult"])*m["out"]["amount"] and all(m["inv"][i]>=a for i,a in m["ing"].items()):
            for i,a in m["ing"].items():m["inv"][i]-=a
            m["p"]=0
    for e in I:
        if e["w"]:e["w"]-=1;continue
        if e["ph"]==0:
            s=g[e["src"]];it=None
            if "ing" in s:
                if s["o"]>0 and want(e,s["out"]["name"]):it=s["out"]["name"];s["o"]-=1
            elif s["name"]=="infinity-chest":
                i=s["infinity_settings"]["filters"][0]["name"]
                if want(e,i):it=i
            else:
                for l in(0,1):
                    a=lane[e["src"],l]
                    for i in(3,2,1,0):
                        if a[i] and want(e,a[i]):it=a[i];a[i]=None;break
                    if it:break
            if it:e["hand"]=it;e["ph"]=1;e["w"]=T[e["name"]]-1
        else:
            d=g[e["dst"]];i=e["hand"]
            if "ing" in d:assert i in d["ing"];d["inv"][i]+=1
            elif d["name"]=="steel-chest":got[i]+=1
            else:
                a=lane[e["dst"],e["dl"]]
                if a[2] is not None:continue
                a[2]=i;laneitems[e["dst"],e["dl"]].add(i)
            e["ph"]=0;e["w"]=T[e["name"]]-1;e["cnt"]+=1
print({k:(got[k]-base[k])/300 for k in got})
for m in M:print(m["recipe"],m["t"][:2],round((m["busy"]-m["b0"])/18000,3),dict(m["inv"]))
print("lane contents x4,5,6 & 1:",{(k[0][0],k[1]):v for k,v in laneitems.items()})
E
python3 gen.py && python3 sim.py

=== RESULT
box 11 46 506 tiles 455
{'advanced-circuit': 1.9966666666666666}
advanced-circuit (0, 0) 1.0 {'copper-cable': 12, 'plastic-bar': 6, 'electronic-circuit': 6}
advanced-circuit (0, 3) 1.0 {'copper-cable': 12, 'plastic-bar': 4, 'electronic-circuit': 6}
advanced-circuit (0, 8) 1.0 {'copper-cable': 9, 'plastic-bar': 4, 'electronic-circuit': 5}
advanced-circuit (0, 11) 1.0 {'copper-cable': 12, 'plastic-bar': 6, 'electronic-circuit': 6}
advanced-circuit (0, 14) 1.0 {'copper-cable': 12, 'plastic-bar': 6, 'electronic-circuit': 6}
advanced-circuit (8, 0) 1.0 {'plastic-bar': 6, 'copper-cable': 12, 'electronic-circuit': 0}
advanced-circuit (8, 3) 1.0 {'plastic-bar': 5, 'copper-cable': 12, 'electronic-circuit': 5}
advanced-circuit (8, 6) 1.0 {'plastic-bar': 6, 'copper-cable': 12, 'electronic-circuit': 6}
advanced-circuit (8, 9) 1.0 {'plastic-bar': 5, 'copper-cable': 12, 'electronic-circuit': 6}
advanced-circuit (8, 12) 1.0 {'plastic-bar': 4, 'copper-cable': 9, 'electronic-circuit': 4}
advanced-circuit (8, 15) 1.0 {'plastic-bar': 5, 'copper-cable': 12, 'electronic-circuit': 6}
advanced-circuit (8, 18) 1.0 {'plastic-bar': 6, 'copper-cable': 12, 'electronic-circuit': 6}
advanced-circuit (8, 21) 1.0 {'plastic-bar': 6, 'copper-cable': 12, 'electronic-circuit': 6}
advanced-circuit (8, 24) 1.0 {'copper-cable': 12, 'plastic-bar': 6, 'electronic-circuit': 6}
advanced-circuit (8, 27) 1.0 {'copper-cable': 9, 'plastic-bar': 4, 'electronic-circuit': 5}
advanced-circuit (8, 30) 1.0 {'plastic-bar': 6, 'copper-cable': 12, 'electronic-circuit': 6}
copper-cable (0, 19) 0.834 {'copper-plate': 4}
plastic-bar (1, 22) 1.0 {'coal': 3}
plastic-bar (1, 31) 1.0 {'coal': 3}
copper-cable (1, 25) 0.831 {'copper-plate': 4}
copper-cable (1, 28) 1.0 {'copper-plate': 4}
copper-cable (7, 34) 1.0 {'copper-plate': 4}
copper-cable (7, 37) 1.0 {'copper-plate': 4}
copper-cable (7, 40) 1.0 {'copper-plate': 4}
copper-cable (7, 43) 1.0 {'copper-plate': 4}
electronic-circuit (3, 35) 1.0 {'iron-plate': 3, 'copper-cable': 0}
electronic-circuit (3, 38) 0.667 {'iron-plate': 3, 'copper-cable': 1}
electronic-circuit (3, 42) 1.0 {'iron-plate': 3, 'copper-cable': 0}
lane contents x4,5,6 & 1: {(1, 0): {'electronic-circuit'}, (2, 0): {'copper-cable'}, (6, 1): {'copper-cable'}, (5, 1): {'plastic-bar'}, (6, 0): {'advanced-circuit'}, (4, 1): {'advanced-circuit'}}

=== THINK


=== TEXT
Simulated output is 1.997/s with everything powered. I'll stress it with slower inserters before stopping.

=== CALL Bash
cd /work; sed 's/"fast-inserter":13,"long-handed-inserter":25/"fast-inserter":15,"long-handed-inserter":29/' sim.py > s2.py; python3 s2.py | head -2; sed 's/\*60-1e-6)/*61.5)/' sim.py > s3.py; python3 s3.py|head -2; rm s2.py s3.py; ls -l blueprint.txt

=== RESULT
box 11 46 506 tiles 455
{'advanced-circuit': 2.0033333333333334}
Traceback (most recent call last):
  File "/work/s2.py", line 111, in <module>
    for m in M:print(m["recipe"],m["t"][:2],round((m["busy"]-m["b0"])/18000,3),dict(m["inv"]))
               ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
BrokenPipeError: [Errno 32] Broken pipe
box 11 46 506 tiles 455
{'advanced-circuit': 1.9533333333333334}
Traceback (most recent call last):
  File "/work/s3.py", line 111, in <module>
    for m in M:print(m["recipe"],m["t"][:2],round((m["busy"]-m["b0"])/18000,3),dict(m["inv"]))
               ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
BrokenPipeError: [Errno 32] Broken pipe
-rw-r--r-- 1 root root 2861 Dec 22 06:39 blueprint.txt

=== THINK


=== TEXT
`/work/blueprint.txt` now holds a design that makes about 2.0 advanced circuits per second in my own simulator, against the 1.9/s needed to pass. I couldn't run it in the real game.

**Simulated results** (600 s warm-up, then 300 s counted):

| Case | Advanced circuits per second |
|---|---|
| Normal | 1.997 |
| Inserters about 15% slower | 2.003 |
| All machines about 2.5% slower | 1.953 |

The simulator also found no overlapping entities and no unpowered machines. The pole network is fully connected, and only advanced circuits reach the output chest.

**Footprint:** 11 × 46, or 506 tiles as a bounding box, with 455 of those occupied, not counting the test scaffolding.

**Machines (28):**
- **Advanced circuits:** 16 assembling-machine-2, which is exactly 2.0/s with every machine running all the time.
- **Copper cable:** 7 assembling-machine-2. Four of them insert straight into the green circuit machines.
- **Green circuits:** 3 assembling-machine-2.
- **Plastic:** 2 chemical plants.

**How it works:**
- The advanced circuit machines sit in two columns with three belts between them.
- The middle belt carries green circuits on one lane and plastic on the other.
- Each outer belt carries cable on one lane and finished circuits on the other.
- Filtered inserters at the top move only finished circuits into the single output chest.

**Risks:**
- **Thin margin:** the design has only about 5% to spare. The advanced circuit machines and chemical plants must run almost constantly, and so must the cable machines feeding the green circuits.
- **Raw supplies:** they come from infinity chests and pipes along the edges, not loaders and belts. Some of these sit in the outermost columns, inside the 11 × 46 box. The rules allow this, but a real factory would need supply belts there.

The generator (`gen.py`) and simulator (`sim.py`) are also in `/work`.
