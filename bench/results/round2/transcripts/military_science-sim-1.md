
=== CALL Bash
cd /work; ls -la; python3 -c "
import json;d=json.load(open('gamedata.json'))
print(d.keys())
for k,v in d.items():
  s=json.dumps(v);print(k,len(s),s[:1500])
def f(o):
  if isinstance(o,dict):
    for k,v in o.items():
      if k in('military-science-pack','piercing-rounds-magazine','firearm-magazine','grenade','stone-wall','assembling-machine-2','inserter','fast-inserter','long-handed-inserter'):print(k,json.dumps(v))
      f(v)
f(d)"; fsim --help | head -40

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 23 00:04 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 23 00:04 gamedata.json
dict_keys(['factorio_version', 'entity', 'recipe'])
factorio_version 8 "2.0.76"
entity 5026 {"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}, "chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "po
[... shortened]

=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64,sys
LW,LG,LP=[int(a) for a in sys.argv[1:4]] if len(sys.argv)>3 else (3,3,2)
E=[];W=[]
def add(n,x,y,**k):
    E.append(dict(entity_number=len(E)+1,name=n,position={"x":x,"y":y},**k));return len(E)
N,EA,S,WE=0,4,8,12
def t(n,x,y,**k): return add(n,x+.5,y+.5,**k)
def m(x,y,r): return t("assembling-machine-2",x+1,y+1,recipe=r)
def src(x,y,i): t("infinity-chest",x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":i,"count":1000,"mode":"exactly"}]})
def ins(x,y,d,k="inserter"): return t(k,x,y,direction=d)
FI,LI="fast-inserter","long-handed-inserter"
M,G,P,F,Wl="military-science-pack","grenade","piercing-rounds-magazine","firearm-magazine","stone-wall"
# machines
m(0,1,M);m(3,1,M);m(6,1,P);m(10,1,F)
m(2,4,M);m(8,4,G)
m(0,7,M);m(4,7,Wl);m(7,7,G);m(10,7,G)
# belt
t("underground-belt",12,5,direction=WE,type="input");t("underground-belt",7,5,direction=WE,type="output")
b=t("transport-belt",6,5,direction=WE)
t("underground-belt",5,5,direction=WE,type="input");t("underground-belt",0,5,direction=WE,type="output")
b_ctl=E[b-1]; b_ctl["control_behavior"]={"circuit_read_hand_contents":True,"circuit_contents_read_mode":2}
# sources -> belt, limited by belt contents
def lim(e,item,n):
    E[e-1]["control_behavior"]={"circuit_enabled":True,"circuit_condition":{"first_signal":{"name":item},"constant":n,"comparator":"<"}}
    W.append([b,1,e,1])
lim(ins(7,4,N),P,LP); lim(ins(6,6,S),Wl,LW)
for e in(ins(7,6,S),ins(12,6,S),ins(11,5,WE)): lim(e,G,LG)
ins(9,2,EA)                      # F->P
ins(0,4,S);ins(5,4,S);ins(0,6,N);ins(1,5,WE)   # belt -> M
# outputs
for x in(1,5): ins(x,0,S); t("steel-chest",x,-1)
ins(1,10,N); t("steel-chest",1,11)
ins(1,4,EA,LI); t("steel-chest",-1,4)
# raw
def top(x,i,k="inserter"): ins(x,0,N,k); src(x,-1,i)
def bot(x,i,k="inserter"): ins(x,10,S,k); src(x,11,i)
top(6,"copper-plate");top(7,"steel-plate");top(11,"iron-plate",FI)
bot(4,"stone-brick",FI);bot(5,"stone-brick",FI)
bot(7,"iron-plate");bot(8,"coal",FI);bot(11,"iron-plate");bot(12,"coal",FI)
ins(11,4,EA,LI);src(13,4,"iron-plate");ins(11,6,EA,LI);src(13,6,"coal")
p=[t("medium-electric-pole",*q) for q in((3,0),(3,7),(9,3),(9,10))]
for a,c in zip(p,p[1:]): W.append([a,5,c,5])
add("electric-energy-interface",3,-1)
s="0"+base64.b64encode(zlib.compress(json.dumps({"blueprint":{"item":"blueprint","version":562949954207746,"entities":E,"wires":W}}).encode(),9)).decode()
open("blueprint.txt","w").write(s)
E
python3 gen.py; fsim blueprint.txt

=== RESULT
Exit code 1
FAIL  military_science
  military-science-pack: 0.0/s delivered, target 0.5/s (first arrival 32 s)
  machines assembling-machine-2 / firearm-magazine: {'full_output': 1}
  machines assembling-machine-2 / grenade: {'full_output': 3}
  machines assembling-machine-2 / military-science-pack: {'item_ingredient_shortage': 4}
  machines assembling-machine-2 / piercing-rounds-magazine: {'full_output': 1}
  machines assembling-machine-2 / stone-wall: {'full_output': 1}
  footprint 13x11 = 143 tiles, 10 machines, 60 entities

=== CALL Bash
cd /work; nproc; grep -n "blueprint.txt\"" gen.py; sed -i 's/open("blueprint.txt","w")/open(sys.argv[4] if len(sys.argv)>4 else "blueprint.txt","w")/' gen.py
time (for c in "2 1 1" "1 1 1" "2 2 1" "2 1 2"; do set -- $c; python3 gen.py $c /tmp/b$1$2$3.txt; (fsim /tmp/b$1$2$3.txt > /tmp/o$1$2$3 2>&1)& done; wait); head -8 /tmp/o???

=== RESULT
4
45:open("blueprint.txt","w").write(s)

real	0m44.338s
user	0m41.043s
sys	0m22.468s
==> /tmp/o111 <==
FAIL  military_science
  military-science-pack: 0.0/s delivered, target 0.5/s (first arrival 32 s)
  machines assembling-machine-2 / firearm-magazine: {'full_output': 1}
  machines assembling-machine-2 / grenade: {'full_output': 3}
  machines assembling-machine-2 / military-science-pack: {'item_ingredient_shortage': 4}
  machines assembling-machine-2 / piercing-rounds-magazine: {'full_output': 1}
  machines assembling-machine-2 / stone-wall: {'full_output': 1}
  footprint 13x11 = 143 tiles, 10 machines, 60 entities

==> /tmp/o211 <==
PASS  military_science
  military-science-pack: 0.507/s delivered, target 0.5/s (first arrival 32 s)
  machines assembling-machine-2 / firearm-magazine: {'full_output': 1}
  machines assembling-machine-2 / grenade: {'working': 3}
  machines assembling-machine-2 / military-science-pack: {'working': 3, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / piercing-rounds-magazine: {'working': 1}
  machines assembling-machine-2 / stone-wall: {'item_ingredient_shortage': 1}
  footprint 13x11 = 143 tiles, 10 machines, 60 entities

==> /tmp/o212 <==
PASS  military_science
  military-science-pack: 0.503/s delivered, target 0.5/s (first arrival 32 s)
  machines assembling-machine-2 / firearm-magazine: {'full_output': 1}
  machines assembling-machine-2 / grenade: {'working': 3}
  machines assembling-machine-2 / military-science-pack: {'working
[... shortened]

=== CALL Bash
cd /work; cp /tmp/b211.txt blueprint.txt
cat > /tmp/shuf.py <<'E'
import sys,json,zlib,base64,random
d=json.loads(zlib.decompress(base64.b64decode(open(sys.argv[1]).read()[1:])));random.seed(int(sys.argv[2]))
b=d["blueprint"];e=b["entities"];random.shuffle(e);mp={}
for i,x in enumerate(e): mp[x["entity_number"]]=i+1;x["entity_number"]=i+1
b["wires"]=[[mp[a],p,mp[c],q] for a,p,c,q in b["wires"]]
open(sys.argv[3],"w").write("0"+base64.b64encode(zlib.compress(json.dumps(d).encode(),9)).decode())
E
run(){ fsim $1 > $1.o 2>&1; }
for v in 211 212; do for s in 1 2; do python3 /tmp/shuf.py /tmp/b$v.txt $s /tmp/s$v-$s.txt;run /tmp/s$v-$s.txt& done;done;wait
cp blueprint.txt /tmp/final.txt; run /tmp/final.txt; head -2 /tmp/s*.o /tmp/final.txt.o

=== RESULT
[1]   Done                    run /tmp/s$v-$s.txt
[2]   Done                    run /tmp/s$v-$s.txt
[3]-  Done                    run /tmp/s$v-$s.txt
[4]+  Done                    run /tmp/s$v-$s.txt
==> /tmp/s211-1.txt.o <==
PASS  military_science
  military-science-pack: 0.507/s delivered, target 0.5/s (first arrival 32 s)

==> /tmp/s211-2.txt.o <==
PASS  military_science
  military-science-pack: 0.507/s delivered, target 0.5/s (first arrival 32 s)

==> /tmp/s212-1.txt.o <==
PASS  military_science
  military-science-pack: 0.503/s delivered, target 0.5/s (first arrival 32 s)

==> /tmp/s212-2.txt.o <==
PASS  military_science
  military-science-pack: 0.503/s delivered, target 0.5/s (first arrival 32 s)

==> /tmp/final.txt.o <==
PASS  military_science
  military-science-pack: 0.507/s delivered, target 0.5/s (first arrival 32 s)

=== TEXT
`/work/blueprint.txt` holds a design that passes the official judge. It delivers **0.507 military science packs per second** against the 0.5 target, in a **13×11 footprint (143 tiles)**.

**Machines:** there are 10 assembling-machine-2, all making intermediates or science inside the block:

| Product | Machines |
|---|---|
| Military science | 4 |
| Grenades | 3 |
| Piercing rounds | 1 |
| Firearm magazines | 1 |
| Stone walls | 1 |

**Layout:** two rows of four machines sit above and below a three-tile strip, with the other two machines inside that strip. Raw materials come straight from chests just outside the edge by inserter, and finished packs leave the same way. Magazines pass directly into the piercing-rounds machine.

**Shared belt:** grenades, piercing rounds and walls share one short belt through the strip. Circuit wires let a machine add an item only while the belt holds fewer than a set number of it (2 walls, 1 grenade, 1 piercing round).

**Sensitivity:** those belt limits matter. With 2/1/1 or 2/1/2 the block runs steadily, but 3/3/2, 1/1/1 and 2/2/1 all jammed the belt and delivered nothing. The saved design passed twice, and it also passed with its entities listed in two different random orders. Don't change the limits without re-running `fsim`.

**Going smaller:** I estimated a 12×11 version on paper but didn't build it. It looked unworkable because it leaves too few spots for inserters to reach the belt and no room for the power poles.

The script that generates the blueprint is `/work/gen.py`. Its built-in default limits are the jamming 3/3/2 set, so to recreate the saved file run `python3 gen.py 2 1 1`.
