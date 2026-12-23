
=== CALL Bash
cd /work; ls -la; head -c 1500 gamedata.json; python3 -c "
import json
d=json.load(open('gamedata.json'))
print(d.keys())
def f(o,p=''):
  if isinstance(o,dict):
    for k,v in o.items():
      if k in('automation-science-pack','logistic-science-pack','inserter','transport-belt','iron-gear-wheel','electronic-circuit','copper-cable','assembling-machine-1','assembling-machine-2','fast-inserter','long-handed-inserter','small-electric-pole','medium-electric-pole','substation'): print(p,k,json.dumps(v))
      else: f(v,p+'/'+k)
f(d)"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 23:11 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 23:11 gamedata.json
{"factorio_version": "2.0.76",
"entity": {
"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"},
"chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "v
[... shortened]

=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
N,Ea,S,W=0,4,8,12
D={N:(0,-1),Ea:(1,0),S:(0,1),W:(-1,0)}
E=[];wires=[];occ={}
def add(name,x,y,w=1,h=1,**k):
    e=dict(entity_number=len(E)+1,name=name,position={"x":x+w/2,"y":y+h/2},**k);e['_t']=(x,y,w,h)
    for i in range(w):
        for j in range(h):
            assert (x+i,y+j) not in occ,(name,x,y,occ[(x+i,y+j)]['name']); occ[(x+i,y+j)]=e
    E.append(e);return e
def am(x,y,r): add('assembling-machine-2',x,y,3,3,recipe=r)
def ins(x,y,flow,name='fast-inserter'): add(name,x,y,direction=(flow+8)%16) # flow = drop direction
L='long-handed-inserter'
def belt(x,y,d): add('transport-belt',x,y,direction=d)
def ug(x,y,d,t): add('underground-belt',x,y,direction=d,type=t)
def src(x,y,i): add('infinity-chest',x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":i,"count":1000,"mode":"exactly"}]})
def out(x,y): add('steel-chest',x,y)
Fe,Cu='iron-plate','copper-plate'
R='automation-science-pack';G='logistic-science-pack'
am(1,0,R);am(1,3,R);am(9,0,R);am(9,3,R);am(5,1,'iron-gear-wheel')
am(0,6,'electronic-circuit');am(4,6,'copper-cable');am(7,6,'transport-belt');am(10,6,G)
am(1,12,'inserter');am(4,12,G);am(7,12,G);am(10,12,G)
# reds
for y in(0,3):
    ins(0,y,Ea);src(-1,y,Cu);ins(0,y+1,W);out(-1,y+1)
    ins(12,y,W);src(13,y,Cu);ins(12,y+1,Ea);out(13,y+1)
for y in(1,3): ins(4,y,W);ins(8,y,Ea)
# gear
for x in(5,7): ins(x,0,S);src(x,-1,Fe)
ins(5,4,S);ug(5,5,S,'input');ug(5,9,S,'output');belt(5,10,W);belt(4,10,W);belt(3,10,S);ins(3,11,S)
ins(7,5,S,L)
# raw feeds through the top
for x,i in((4,Cu),(8,Fe)):
    ug(x,0,S,'input');ug(x,4,S,'output');ins(x,5,S)
    add('loader',x,-2,1,2,direction=S,type='output');src(x,-3,i)
ins(3,6,W);ins(3,7,W)                     # cable -> circuit
ins(0,9,N);belt(0,10,Ea);add('loader',-2,10,2,1,direction=Ea,type='output');src(-3,10,Fe)
ins(1,10,S,L)                             # circuit -> inserter asm
ins(2,15,N);src(2,16,Fe)
# inserter items
ins(2,11,N);belt(2,10,N);belt(2,9,Ea);belt(3,9,Ea);ug(4,9,Ea,'input');ug(9,9,Ea,'output');belt(10,9,S)
ins(4,11,S,L);ins(9,11,S,L)
# belt items
ins(7,9,S);belt(7,10,W);belt(6,10,S);ins(6,11,S)
ins(8,9,S);belt(8,10,Ea);belt(9,10,Ea);belt(10,10,Ea);belt(11,10,S);ins(8,11,S)
ins(11,9,N);ins(11,11,S)
ins(12,9,S);belt(12,10,Ea);add('loader',13,10,2,1,direction=Ea,type='input');out(15,10)
for x in(5,8,11): ins(x,15,S);out(x,16)
P=[(6,0),(0,2),(12,2),(6,5),(6,9),(1,9),(10,11),(3,15),(9,15)]
p=[add('medium-electric-pole',*q) for q in P]
for a,b in((0,1),(0,2),(0,3),(3,4),(4,5),(4,6),(5,7),(6,8)):
    assert ((P[a][0]-P[b][0])**2+(P[a][1]-P[b][1])**2)**.5<9
    wires.append([p[a]['entity_number'],5,p[b]['entity_number'],5])
add('electric-energy-interface',3,16+0,2,2) if (3,16) not in occ else 0
# ---- checks ----
scaf=('chest','loader','interface')
blk=[e for e in E if not any(s in e['name'] for s in scaf)]
x0=min(e['_t'][0] for e in blk);x1=max(e['_t'][0]+e['_t'][2] for e in blk)
y0=min(e['_t'][1] for e in blk);y1=max(e['_t'][1]+e['_t'][3] for e in blk)
print('bbox',x1-x0,y1-y0,(x1-x0)*(y1-y0))
for e in E:
    x,y,w,h=e['_t']
    if e not in blk: assert x>=x1 or y>=y1 or x+w<=x0 or y+h<=y0
    if any(s in e['name'] for s in('inserter','assembling','interface')):
        assert any(x<a+4 and x+w>a-3 and y<b+4 and y+h>b-3 for a,b in P),e
# item propagation: belt -> set of (lane,item); lane -1 left, +1 right
rec=json.load(open('gamedata.json'))['recipe']
C={id(e):set() for e in E}
def nxt(e):
    x,y,w,h=e['_t'];dx,dy=D[e['direction']]
    if e['name']=='underground-belt' and e['type']=='input':
        for k in range(1,6):
            f=occ.get((x+dx*k,y+dy*k))
            if f and f['name']=='underground-belt' and f['direction']%8==e['direction']%8:
                assert f['type']=='output' and f['direction']==e['direction'];return f,True
        assert 0,e
    s=w if dx>0 else h if dy>0 else 1
    return occ.get((x+dx*s,y+dy*s)),False
B=('transport-belt','underground-belt')
def feeders(f): return [e for e in E if (e['name'] in B or e['name']=='loader' and e['type']=='output') and nxt(e)[0] is f]
for it in range(60):
  for e in E:
    n=e['name'];c=C[id(e)]
    if n in B or n=='loader':
        if n=='loader' and e['type']=='output':
            x,y,w,h=e['_t'];dx,dy=D[e['direction']]
            i=occ[(x-dx,y-dy)]['infinity_settings']['filters'][0]['name'];c|={(-1,i),(1,i)}
        f,tun=nxt(e)
        if f and (f['name'] in B or f['name']=='loader'):
            d,g=e['direction'],f['direction']
            if (d-g)%16==8: continue
            if d==g or (f['name']=='transport-belt' and len(feeders(f))==1): C[id(f)]|=c
            else:
                assert f['name']=='transport-belt',f
                side=-1 if (d-g)%16==4 else 1   # flowing clockwise of f => came from its left
                C[id(f)]|={(side,i) for _,i in c}
        elif f and f['name']=='steel-chest': C[id(f)]|=c
    elif 'inserter' in n:
        x,y,_,_=e['_t'];r=2 if n[0]=='l' else 1;dx,dy=D[e['direction']]
        a,b=occ[(x+dx*r,y+dy*r)],occ[(x-dx*r,y-dy*r)]
        src_={a['recipe']} if 'recipe' in a else {a['infinity_settings']['filters'][0]['name']} if a['name']=='infinity-chest' else {i for _,i in C[id(a)]}
        if 'recipe' in b:
            need={i['name'] for i in rec[b['recipe']]['ingredients']};mv=src_&need;C[id(b)]|={(0,i) for i in mv}
        elif b['name']=='steel-chest': mv=src_;C[id(b)]|={(0,i) for i in mv}
        else:
            fl=(e['direction']+8)%16;g=b['direction']
            lanes=(-1,1) if (fl-g)%8==0 else ((1,) if (fl-g)%16==4 else (-1,)) # far lane
            mv=src_;C[id(b)]|={(l,i) for l in lanes for i in mv}
        if it==59: print(n,(x,y),a.get('recipe',a['name']),'->',b.get('recipe',b['name']),sorted(mv)); assert mv
for e in E:
    c=C[id(e)]
    if 'recipe' in e: assert {i for _,i in c}=={i['name'] for i in rec[e['recipe']]['ingredients']},(e,c)
    if e['name']=='steel-chest': assert len({i for _,i in c})==1 and {i for _,i in c}<={R,G},c
    if e['name'] in B:
        for l in(-1,1): assert len({i for m,i in c if m==l})<=1,(e,c)
        print(e['name'],e['_t'][:2],sorted(c))
for e in E: del e['_t']
s='0'+base64.b64encode(zlib.compress(json.dumps({"blueprint":{"item":"blueprint","version":562949954207746,"entities":E,"wires":wires}}).encode(),9)).decode()
open('blueprint.txt','w').write(s);print('saved',len(E),[e['name'] for e in E].count('electric-energy-interface'))
E
python3 gen.py
python3 - <<'E'
import json
d=json.load(open('/work/gamedata.json'))['entity']
for k in('underground-belt','medium-electric-pole','fast-inserter','loader','electric-energy-interface'):print(d.get(k))
E

=== RESULT
bbox 13 16 208
fast-inserter (0, 0) infinity-chest -> automation-science-pack ['copper-plate']
fast-inserter (0, 1) automation-science-pack -> steel-chest ['automation-science-pack']
fast-inserter (12, 0) infinity-chest -> automation-science-pack ['copper-plate']
fast-inserter (12, 1) automation-science-pack -> steel-chest ['automation-science-pack']
fast-inserter (0, 3) infinity-chest -> automation-science-pack ['copper-plate']
fast-inserter (0, 4) automation-science-pack -> steel-chest ['automation-science-pack']
fast-inserter (12, 3) infinity-chest -> automation-science-pack ['copper-plate']
fast-inserter (12, 4) automation-science-pack -> steel-chest ['automation-science-pack']
fast-inserter (4, 1) iron-gear-wheel -> automation-science-pack ['iron-gear-wheel']
fast-inserter (8, 1) iron-gear-wheel -> automation-science-pack ['iron-gear-wheel']
fast-inserter (4, 3) iron-gear-wheel -> automation-science-pack ['iron-gear-wheel']
fast-inserter (8, 3) iron-gear-wheel -> automation-science-pack ['iron-gear-wheel']
fast-inserter (5, 0) infinity-chest -> iron-gear-wheel ['iron-plate']
fast-inserter (7, 0) infinity-chest -> iron-gear-wheel ['iron-plate']
fast-inserter (5, 4) iron-gear-wheel -> underground-belt ['iron-gear-wheel']
fast-inserter (3, 11) transport-belt -> inserter ['iron-gear-wheel']
long-handed-inserter (7, 5) iron-gear-wheel -> transport-belt ['iron-gear-wheel']
fast-inserter (4, 5) underground-belt -> copper-cable ['copper-plate']
fast-inserter (8, 5) underground-b
[... shortened]

=== TEXT
I've saved an importable blueprint to `/work/blueprint.txt`. It has a 13 × 16 footprint (208 tiles). I couldn't run it in Factorio here, so the rates below are calculated, not measured.

I checked the design with a script, and everything passed:
- **Layout:** nothing overlaps, and all chests, loaders and the power source sit outside the block's rectangle.
- **Power:** every machine and inserter is within range of a pole, and all the poles are wired together.
- **Item flow:** underground belts pair up correctly, and every machine receives exactly its ingredients. No belt lane mixes items, and only finished packs reach the output chests.

All 13 machines are assembling-machine-2:

| Product | Machines | Needed per second | Maximum per second |
|---|---|---|---|
| Automation science | 4 | 0.5 | 0.6 |
| Logistic science | 4 | 0.5 | 0.5 |
| Iron gears | 1 | 1.25 | 1.5 |
| Copper cable | 1 | 1.5 | 3.0 |
| Electronic circuits | 1 | 0.5 | 1.5 |
| Inserters | 1 | 0.5 | 1.5 |
| Transport belts | 1 | 0.5 | 3.0 |

- **Least margin:** logistic science runs exactly at its target rate. It passes only if those four machines are almost never short of parts, because the threshold is 0.475 per second. The machines feeding them have plenty of spare capacity, and the 600 s warm-up should fill the belts.
- **Least certain part:** one inserter drops gears directly onto an underground belt entrance. I expect that to work in the game, but my script assumes it rather than proving it.

I tried a 13 × 15 version by hand but couldn't fit the belts between the machines, so 208 tiles is the smallest I found, not a proven minimum. The script that builds and checks the blueprint is `/work/gen.py`.
