
=== CALL Bash
cd /work; ls -la; python3 -c "
import json
d=json.load(open('gamedata.json'))
print(d.keys())
for k,v in d.items():
  if isinstance(v,dict):
    print(k,list(v)[:60])
    for n in ['fast-inserter','inserter','electronic-circuit','copper-cable','iron-gear-wheel','assembling-machine-2','assembling-machine-1','long-handed-inserter','medium-electric-pole','substation','small-electric-pole']:
      if n in v: print(n,json.dumps(v[n]))
  else: print(k,str(v)[:1500])
"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 23:31 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 23:31 gamedata.json
dict_keys(['factorio_version', 'entity', 'recipe'])
factorio_version 2.0.76
entity ['assembling-machine-2', 'chemical-plant', 'electric-energy-interface', 'electric-furnace', 'infinity-chest', 'infinity-pipe', 'inserter', 'loader', 'long-handed-inserter', 'pipe', 'pipe-to-ground', 'splitter', 'steel-chest', 'storage-tank', 'substation', 'transport-belt', 'underground-belt']
inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
assembling-machine-2 {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
long-handed-inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed":
[... shortened]

=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64,math
E=[];occ={};N,EA,S,W=0,4,8,12
def add(n,x,y,w=1,h=1,**k):
    e=dict(entity_number=len(E)+1,name=n,position={"x":x+w/2,"y":y+h/2},**k);E.append(e)
    for i in range(x,x+w):
        for j in range(y,y+h):
            assert (i,j) not in occ,(n,i,j,occ[i,j]); occ[i,j]=e
    e['_b']=(x,y,w,h);return e
def am(r,x,y):add("assembling-machine-2",x,y,3,3,recipe=r)
CC,EC='copper-cable','electronic-circuit'
for x in(0,3,6):am(CC,x,0)
am(EC,1,4);am(EC,5,4);am('iron-gear-wheel',8,4);am('fast-inserter',3,8);am('inserter',7,8)
def ins(x,y,d,n='fast-inserter'):add(n,x,y,direction=d)
for x in(1,2,3,5,6,7):ins(x,3,N)
ins(0,3,S);ins(4,3,S);ins(9,3,N);ins(10,3,N)
ins(9,0,EA);ins(0,5,W);ins(10,9,EA)
ins(3,7,N);ins(5,7,N,'inserter');ins(7,7,N);ins(6,7,S);ins(8,7,N);ins(9,7,N)
ins(6,9,EA);ins(2,8,EA);ins(2,9,W);ins(2,10,W)
def belt(x,y,d):add('transport-belt',x,y,direction=d)
def ug(x,y,d,t):add('underground-belt',x,y,direction=d,type=t)
ug(0,4,EA,'input');ug(4,4,EA,'output');ug(6,10,N,'input');ug(6,8,N,'output')
belt(1,8,W);belt(0,8,W);belt(0,9,EA);belt(1,9,S);belt(1,10,S)
belt(10,0,W);belt(10,2,W);belt(9,2,W)
P=[add('medium-electric-pole',*p) for p in((0,6),(4,5),(4,7),(10,7),(8,3))]
def inf(i,x,y):add('infinity-chest',x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":i,"count":1000,"mode":"exactly"}]})
Fe,Cu='iron-plate','copper-plate'
def ld(x,y,w,h,d,t='output'):add('loader',x,y,w,h,direction=d,type=t)
ld(-2,4,2,1,EA);inf(Cu,-3,4);inf(Fe,-1,5)
ld(-2,8,2,1,W,'input');add('steel-chest',-3,8)
ld(-2,9,2,1,EA);inf(Fe,-3,9)
ld(11,0,2,1,W);inf(Cu,13,0);ld(11,2,2,1,W);inf(Fe,13,2)
inf(Fe,11,9);ld(6,11,1,2,N);inf(Fe,6,13)
add('electric-energy-interface',11,5,2,2)
wires=[[P[a]['entity_number'],5,P[b]['entity_number'],5] for a,b in((0,1),(1,2),(2,3),(1,4))]
# checks
scaf={'infinity-chest','steel-chest','loader','electric-energy-interface'}
B=[e['_b'] for e in E if e['name'] not in scaf]
x0=min(b[0] for b in B);x1=max(b[0]+b[2] for b in B);y0=min(b[1] for b in B);y1=max(b[1]+b[3] for b in B)
print('footprint',x1-x0,y1-y0)
for e in E:
    x,y,w,h=e['_b']
    if e['name'] in scaf: assert x>=x1 or x+w<=x0 or y>=y1 or y+h<=y0
    if e['name'] in scaf|{'transport-belt','underground-belt','medium-electric-pole'} and 'energy' not in e['name']:continue
    assert any(x<p['position']['x']+3.5 and x+w>p['position']['x']-3.5 and y<p['position']['y']+3.5 and y+h>p['position']['y']-3.5 for p in P),e
# simulation: inserters at 26/72 ticks/cycle, belts/chests as endless sources (labels by tracing)
rec=json.load(open('gamedata.json'))['recipe']
sup={(0,4):Cu,(4,4):Cu,(10,0):Cu,(6,8):Fe,(1,9):Fe,(1,10):Fe,(10,2):Fe,(9,2):Fe}
M={id(e):dict(r=e['recipe'],inp={i['name']:0 for i in rec[e['recipe']]['ingredients']},out=0,p=0.,busy=0,done=0) for e in E if 'recipe' in e}
I=[]
for e in E:
    if 'inserter' in e['name']:
        x,y=e['_b'][:2];dx,dy={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}[e['direction']]
        a,b=occ[x+dx,y+dy],occ[x-dx,y-dy]
        src=sup.get((x+dx,y+dy)) or (Fe if a['name']=='infinity-chest' else M[id(a)])
        dst=M[id(b)] if id(b) in M else None
        it=src if isinstance(src,str) else src['r']
        assert dst is None or it in dst['inp'],(x,y,it)
        print((x,y),it,'->',dst['r'] if dst else 'OUT')
        I.append(dict(s=src,d=dst,it=it,h=13 if 'fast' in e['name'] else 36,st=0,t=0,n=0))
out=0
for t in range(54000):
    if t==36000:o0=out;[m.update(done=0) for m in M.values()]
    for m in M.values():
        R=rec[m['r']];am_=R['results'][0]['amount'];ing={i['name']:i['amount'] for i in R['ingredients']}
        if m['busy']:
            m['p']+=1/40
            if m['p']>=1-1e-9:m['busy']=0;m['p']=0;m['out']+=am_;m['done']+=1
        if not m['busy'] and m['out']<=2*am_ and all(m['inp'][k]>=v for k,v in ing.items()):
            m['busy']=1
            for k,v in ing.items():m['inp'][k]-=v
    for i in I:
        if i['t']>0:i['t']-=1;continue
        if i['st']==0:
            if i['d'] is not None:
                q={k['name']:k['amount'] for k in rec[i['d']['r']]['ingredients']}[i['it']]
                if i['d']['inp'][i['it']]>=2*q:continue
            if isinstance(i['s'],dict):
                if i['s']['out']<1:continue
                i['s']['out']-=1
            i['st']=1;i['t']=i['h']-1
        else:
            if i['d'] is None:out+=1
            else:i['d']['inp'][i['it']]+=1
            i['st']=0;i['t']=i['h']-1
print('rate',(out-o0)/300);[print(m['r'],m['done']/300/1.5) for m in M.values()]
for e in E:del e['_b']
bp={"blueprint":{"item":"blueprint","version":562949954207746,"entities":E,"wires":wires}}
open('blueprint.txt','w').write("0"+base64.b64encode(zlib.compress(json.dumps(bp).encode(),9)).decode())
E
python3 gen.py; wc -c blueprint.txt
python3 -c "
import json;d=json.load(open('gamedata.json'))['entity']
print(d['loader'],d['underground-belt'],d['electric-energy-interface'])"

=== RESULT
footprint 11 11
(1, 3) copper-cable -> electronic-circuit
(2, 3) copper-cable -> electronic-circuit
(3, 3) copper-cable -> electronic-circuit
(5, 3) copper-cable -> electronic-circuit
(6, 3) copper-cable -> electronic-circuit
(7, 3) copper-cable -> electronic-circuit
(0, 3) copper-plate -> copper-cable
(4, 3) copper-plate -> copper-cable
(9, 3) iron-plate -> iron-gear-wheel
(10, 3) iron-plate -> iron-gear-wheel
(9, 0) copper-plate -> copper-cable
(0, 5) iron-plate -> electronic-circuit
(10, 9) iron-plate -> inserter
(3, 7) electronic-circuit -> fast-inserter
(5, 7) electronic-circuit -> fast-inserter
(7, 7) electronic-circuit -> inserter
(6, 7) iron-plate -> electronic-circuit
(8, 7) iron-gear-wheel -> inserter
(9, 7) iron-gear-wheel -> inserter
(6, 9) inserter -> fast-inserter
(2, 8) fast-inserter -> OUT
(2, 9) iron-plate -> fast-inserter
(2, 10) iron-plate -> fast-inserter
rate 1.0
copper-cable 1.0
copper-cable 1.0
copper-cable 1.0
electronic-circuit 1.0
electronic-circuit 1.0
iron-gear-wheel 0.6666666666666666
fast-inserter 0.6666666666666666
inserter 0.6666666666666666
1133 blueprint.txt
{'collision_box': [[-0.4, -0.9], [0.4, 0.9]], 'name': 'loader', 'selection_box': [[-0.5, -1], [0.5, 1]], 'speed': 0.03125, 'type': 'loader'} {'collision_box': [[-0.4, -0.4], [0.4, 0.4]], 'max_distance': 5, 'name': 'underground-belt', 'selection_box': [[-0.5, -0.5], [0.5, 0.5]], 'speed': 0.03125, 'type': 'underground-belt'} {'collision_box': [[-0.9, -0.9], [0.9, 0.9]], 'energy_usage': '0kW
[... shortened]

=== TEXT
I've written an 11×11 (121-tile) design to `/work/blueprint.txt`, and I expect it to meet the 1 fast-inserter per second target. I couldn't run it in Factorio here. I checked it with a script and a simple tick simulation I wrote myself.

| Machine (all assembling-machine-2) | Count | Expected utilisation |
|---|---|---|
| Copper cable | 3 | 100% |
| Electronic circuit | 2 | 100% |
| Iron gear wheel | 1 | 67% |
| Inserter | 1 | 67% |
| Fast inserter | 1 | 67% |

- **How it works:** all intermediate items pass straight from machine to machine by inserter. Belts only carry plates in and finished fast-inserters out.
- **What the script checked:**
  - No entities overlap.
  - Every inserter carries an item its target machine needs.
  - Every machine, inserter and the power source is within range of a pole.
  - All the chests, loaders and the power source sit outside the 11×11 block.
- **Simulated rate:** 1.0 fast-inserter per second, measured over 300 s after a 600 s warm-up. The simulation treats belts as endless supplies and doesn't model belts, loaders or power.
- **Main risk:** the cable and circuit machines have no spare capacity, so the only margin is the 5% the target allows. If they stall more than that in the real game, the design would miss the target.
- **Untested assumption:** one inserter takes copper from the entrance piece of an underground belt. I believe Factorio allows this, but I couldn't confirm it here. If it doesn't work, one cable machine gets no copper and the design fails.
- **Footprint:** I worked through several smaller layouts by hand, but each one I tried left a machine short of an input or an output. I didn't search exhaustively, so a smaller passing layout may exist.

The script that builds and checks the blueprint is `/work/gen.py`.
