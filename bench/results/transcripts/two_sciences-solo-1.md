
=== CALL Bash
cd /work; ls -la; wc -c gamedata.json; python3 -c "
import json
d=json.load(open('gamedata.json'))
print({k:(type(v).__name__,len(v)) for k,v in d.items()})
s=json.dumps(d)
for k,v in d.items():
  if isinstance(v,dict):
    for n,x in v.items():
      if len(s)<30000 or n in('automation-science-pack','logistic-science-pack','inserter','transport-belt','electronic-circuit','iron-gear-wheel','copper-cable','assembling-machine-2','assembling-machine-1','fast-inserter','long-handed-inserter','medium-electric-pole','substation','loader'): print(k,n,json.dumps(x)[:700])
  else: print(k,json.dumps(v)[:600])
"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 06:56 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 06:56 gamedata.json
72932 gamedata.json
{'factorio_version': ('str', 6), 'entity': ('dict', 17), 'recipe': ('dict', 212)}
factorio_version "2.0.76"
entity assembling-machine-2 {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
entity inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
entity loader {"collision_box": [[-0.4, -0.9], [0.4, 0.9]], "name": "loader", "selection_box": [[-0.5, -1], [0.5, 1]], "speed": 0.03125, "type": "loader"}
entity long-handed-inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.05, "insert_position": [0, 2.2], "name": "long-handed-inserter", "pickup_position": [0, -2], "rotation_speed": 0.02, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
entity substation {"collision_box": [[-0.7, -0.7], [0.7, 0.7]], "name": "substation", "selection_box": [[-1, -1], [1, 1]], "type": "electric-pole"}
entity transport-belt {"collision_box": [[-0.4, -0.4], [0.4, 0.4]], "name": "transport-belt", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "speed": 0.03125, "type": "transport-belt"}
recipe assembling-machine-1 {"ingredients": [{"amount": 3, "name": "electronic-circuit", "type": "item"}, {"amount": 5, "name": "iron-gear-wheel", "type": "item"}, {"amount": 9, "name": "iron-plate", "type": "item"}], "name": "assembling-machine-1", "results": [{"amount": 1, "name": "assembling-machine-1", "type": "item"}], "type": "recipe"}
recipe assembling-machine-2 {"ingredients": [{"amount": 2, "name": "steel-plate", "type": "item"}, {"amount": 3, "name": "electronic-circuit", "type": "item"}, {"amount": 5, "name": "iron-gear-wheel", "type": "item"}, {"amount": 1, "name": "assembling-machine-1", "type": "item"}], "name": "assembling-machine-2", "results": [{"amount": 1, "name": "assembling-machine-2", "type": "item"}], "type": "recipe"}
recipe automation-science-pack {"energy_required": 5, "ingredients": [{"amount": 1, "name": "copper-plate", "type": "item"}, {"amount": 1, "name": "iron-gear-wheel", "type": "item"}], "name": "automation-science-pack", "results": [{"amount": 1, "name": "automation-science-pack", "type": "item"}], "type": "recipe"}
recipe copper-cable {"ingredients": [{"amount": 1, "name": "copper-plate", "type": "item"}], "name": "copper-cable", "results": [{"amount": 2, "name": "copper-cable", "type": "item"}], "type": "recipe"}
recipe electronic-circuit {"ingredients": [{"amount": 1, "name": "iron-plate", "type": "item"}, {"amount": 3, "name": "copper-cable", "type": "item"}], "name": "electronic-circuit", "results": [{"amount": 1, "name": "electronic-circuit", "type": "item"}], "type": "recipe"}
recipe fas

=== THINK


=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
N,E,S,W=0,4,8,12
ents=[];occ={};info=[]
SZ={'assembling-machine-2':(3,3),'electric-energy-interface':(2,2)}
def add(n,x,y,**k):  # x,y = top-left tile
    w,h=SZ.get(n,(1,1))
    if n=='loader': w,h=2,1
    e=dict(entity_number=len(ents)+1,name=n,position=dict(x=x+w/2,y=y+h/2),**k); ents.append(e)
    for i in range(w):
        for j in range(h):
            assert (x+i,y+j) not in occ,(n,x+i,y+j,occ[(x+i,y+j)]['name']); occ[(x+i,y+j)]=e
    return e['entity_number']
def m(x,y,r): add('assembling-machine-2',x,y,recipe=r)
def b(x,y,d): add('transport-belt',x,y,direction=d)
def ins(n,x,y,d): add(n,x,y,direction=d) # d = pickup side
F,L='fast-inserter','long-handed-inserter'
m(0,0,'copper-cable');m(4,0,'electronic-circuit');m(7,0,'transport-belt')
m(3,7,'iron-gear-wheel');m(7,7,'inserter')
for i in range(4):
    x=10+3*i
    m(x,0,'automation-science-pack');m(x,8,'logistic-science-pack')
    ins(F,x,3,S);ins(L,x+1,3,N);ins(F,x,7,N);ins(L,x+1,7,S)
# belts
for x in range(22): b(x,4,E)
b(0,5,E);b(1,5,N)
b(0,8,E);b(1,8,E);b(2,9,N);b(2,8,N);b(2,7,N);b(2,6,N)
for x in range(2,8): b(x,5,E)
b(8,5,S);b(9,5,E);b(10,5,S)
for x in range(10,22): b(x,6,E)
for x in range(11,22): b(x,5,E)
# inserters
ins(F,2,3,S);ins(F,3,1,W);ins(L,4,3,S);ins(L,5,3,N)
ins(F,7,3,S);ins(L,8,3,S);ins(L,9,3,N)
ins(F,3,6,N);ins(F,4,6,N);ins(L,5,6,S);ins(F,6,8,W)
ins(F,7,6,N);ins(F,9,6,S)
P=[add('medium-electric-pole',*p) for p in[(3,3),(6,3),(12,3),(18,3),(6,7),(12,7),(18,7)]]
wires=[[P[a],5,P[c],5] for a,c in[(0,1),(1,2),(2,3),(1,4),(4,5),(5,6)]]
add('electric-energy-interface',0,6)
def inf(x,y,i): add('infinity-chest',x,y,infinity_settings=dict(remove_unfiltered_items=True,filters=[dict(index=1,name=i,count=1000,mode='exactly')]))
inf(-3,5,'copper-plate');add('loader',-2,5,direction=E,type='output')
inf(-3,8,'iron-plate');add('loader',-2,8,direction=E,type='output')
add('loader',22,5,direction=E,type='input');add('steel-chest',24,5)
s='0'+base64.b64encode(zlib.compress(json.dumps(dict(blueprint=dict(item='blueprint',version=562949954207746,entities=ents,wires=wires))).encode(),9)).decode()
open('blueprint.txt','w').write(s)

# ---- checks ----
D={N:(0,-1),E:(1,0),S:(0,1),W:(-1,0)}
rv={N:S,S:N,E:W,W:E}
# lane contents: lane 0=left,1=right of belt direction
belts={p:e['direction'] for p,e in occ.items() if e['name']=='transport-belt'}
lane={p:[set(),set()] for p in belts}
def feeders(p): return [q for q in((p[0]+a,p[1]+c) for a,c in D.values()) if q in belts and (q[0]+D[belts[q]][0],q[1]+D[belts[q]][1])==p]
for p,it in(((0,5),'copper-plate'),((0,8),'iron-plate')):
    lane[p]=[{it},{it}]
desc=[]
for (x,y),e in occ.items():
    if 'inserter' in e['name']:
        k=2 if e['name'][0]=='l' else 1; d=D[e['direction']]
        a=(x+d[0]*k,y+d[1]*k);c=(x-d[0]*k,y-d[1]*k)
        A,C=occ[a],occ[c]; desc.append((e,(x,y),a,c))
        if c in belts:
            assert 'recipe' in A
            bd=belts[c]; mv=(-d[0],-d[1]) # motion dir
            right=(-D[bd][1],D[bd][0]); dot=mv[0]*right[0]+mv[1]*right[1]
            assert dot; lane[c][1 if dot>0 else 0].add(A['recipe'])
for _ in range(100):
    for p in belts:
        f=feeders(p); bd=belts[p]; back=(p[0]-D[bd][0],p[1]-D[bd][1])
        for q in f:
            if q==back or len(f)==1: 
                for l in(0,1): lane[p][l]|=lane[q][l]
            else:
                right=(-D[bd][1],D[bd][0]); l=1 if (q[0]-p[0],q[1]-p[1])==right else 0
                lane[p][l]|=lane[q][0]|lane[q][1]
for p in sorted(lane,key=lambda p:(p[1],p[0])): 
    if max(map(len,lane[p]))>1: print('MIXED',p,lane[p])
R=json.load(open('gamedata.json'))['recipe'];got={}
for e,p,a,c in desc:
    C=occ[c]
    if 'recipe' in C:
        need={i['name'] for i in R[C['recipe']]['ingredients']}
        src={occ[a]['recipe']} if 'recipe' in occ[a] else lane[a][0]|lane[a][1]
        assert need&src,(p,need,src); got.setdefault(C['entity_number'],set()).update(need&src)
        print(p,e['name'],'->',C['recipe'],need&src)
    else: print(p,e['name'],occ[a]['recipe'],'-> belt',c)
for e in ents:
    if 'recipe' in e: assert got[e['entity_number']]=={i['name'] for i in R[e['recipe']]['ingredients']},e
    if 'recipe' in e or 'inserter' in e['name'] or 'interface' in e['name']:
        assert any(abs(t[0]+.5-ents[q-1]['position']['x'])<=3 and abs(t[1]+.5-ents[q-1]['position']['y'])<=3 for t,o in occ.items() if o is e for q in P),e
print('ends',lane[(21,4)],lane[(8,5)],lane[(21,5)],lane[(21,6)])
ch={'transport-belt':None,F:'f',L:'l','inserter':'i','medium-electric-pole':'P','assembling-machine-2':'A','loader':'=','infinity-chest':'C','steel-chest':'O','electric-energy-interface':'Z'}
for y in range(11): print(''.join('.' if (x,y) not in occ else ch[occ[(x,y)]['name']] or {0:'^',4:'>',8:'v',12:'<'}[belts[(x,y)]] for x in range(-3,25)))
E
python3 gen.py

=== RESULT
(10, 3) fast-inserter -> automation-science-pack {'copper-plate', 'iron-gear-wheel'}
(11, 3) long-handed-inserter automation-science-pack -> belt (11, 5)
(10, 7) fast-inserter -> logistic-science-pack {'transport-belt', 'inserter'}
(11, 7) long-handed-inserter logistic-science-pack -> belt (11, 5)
(13, 3) fast-inserter -> automation-science-pack {'copper-plate', 'iron-gear-wheel'}
(14, 3) long-handed-inserter automation-science-pack -> belt (14, 5)
(13, 7) fast-inserter -> logistic-science-pack {'transport-belt', 'inserter'}
(14, 7) long-handed-inserter logistic-science-pack -> belt (14, 5)
(16, 3) fast-inserter -> automation-science-pack {'copper-plate', 'iron-gear-wheel'}
(17, 3) long-handed-inserter automation-science-pack -> belt (17, 5)
(16, 7) fast-inserter -> logistic-science-pack {'transport-belt', 'inserter'}
(17, 7) long-handed-inserter logistic-science-pack -> belt (17, 5)
(19, 3) fast-inserter -> automation-science-pack {'copper-plate', 'iron-gear-wheel'}
(20, 3) long-handed-inserter automation-science-pack -> belt (20, 5)
(19, 7) fast-inserter -> logistic-science-pack {'transport-belt', 'inserter'}
(20, 7) long-handed-inserter logistic-science-pack -> belt (20, 5)
(2, 3) fast-inserter -> copper-cable {'copper-plate'}
(3, 1) fast-inserter -> electronic-circuit {'copper-cable'}
(4, 3) long-handed-inserter -> electronic-circuit {'iron-plate'}
(5, 3) long-handed-inserter electronic-circuit -> belt (5, 5)
(7, 3) fast-inserter -> transport-belt {'iron-gear-wheel'}
(8, 3) long-handed-inserter -> transport-belt {'iron-plate'}
(9, 3) long-handed-inserter transport-belt -> belt (9, 5)
(3, 6) fast-inserter -> iron-gear-wheel {'iron-plate'}
(4, 6) fast-inserter -> iron-gear-wheel {'iron-plate'}
(5, 6) long-handed-inserter iron-gear-wheel -> belt (5, 4)
(6, 8) fast-inserter -> inserter {'iron-gear-wheel'}
(7, 6) fast-inserter -> inserter {'iron-plate', 'electronic-circuit'}
(9, 6) fast-inserter inserter -> belt (9, 5)
ends [{'iron-gear-wheel'}, {'copper-plate'}] [{'iron-plate'}, {'electronic-circuit'}] [{'logistic-science-pack'}, {'automation-science-pack'}] [{'inserter'}, {'transport-belt'}]
...AAA.AAAAAAAAAAAAAAAAAA...
...AAAfAAAAAAAAAAAAAAAAAA...
...AAA.AAAAAAAAAAAAAAAAAA...
.....fPllPfllflPfl.flPfl....
...>>>>>>>>>>>>>>>>>>>>>>...
C==>^>>>>>>v>v>>>>>>>>>>>==O
...ZZ^ffl.f.f>>>>>>>>>>>>...
...ZZ^AAAPAAAflPfl.flPfl....
C==>>^AAAfAAAAAAAAAAAAAAA...
.....^AAA.AAAAAAAAAAAAAAA...
.............AAAAAAAAAAAA...

=== THINK


=== TEXT
I've saved an importable design to `/work/blueprint.txt`, but it hasn't been run in Factorio. My script `gen.py` built it and checked these things:
- nothing overlaps
- every inserter's source and target make sense
- every machine gets all its ingredients
- each belt lane carries only one item
- all machines and inserters have pole coverage

I calculated the rates by hand from the recipe data, not by simulation.

**Footprint:** 22 × 11 tiles, not counting the scaffolding.

| Part | Assembling-machine-2 count | Capacity | Needed at target |
|---|---|---|---|
| Automation science | 4 | 0.60/s | 0.50/s |
| Logistic science | 4 | 0.50/s | 0.50/s |
| Gears | 1 | 1.50/s | 1.25/s |
| Copper cable | 1 | 3.0/s | 1.5/s |
| Electronic circuits | 1 | 1.5/s | 0.5/s |
| Inserters | 1 | 1.5/s | 0.5/s |
| Transport belts | 1 | 3.0/s | 0.5/s |

- **Layout:** three parallel belts run between two rows of machines. Copper plates and gears share one belt, and inserters and transport belts share another. The middle belt carries iron plates and circuits on the left half. On the right half, it carries both science packs to a single output chest.
- **Inputs:** one iron chest and one copper chest, both on the left edge.
- **Tightest point:** logistic science has no spare capacity, because four machines make exactly 0.50/s. The pass mark is 0.475/s, so there's about 5% of slack if they run without stopping. Everything feeding them has at least three times the capacity they need, except gears, which have 20% to spare. The 600 s warm-up should be long enough to fill the belts.

I chose this layout for reliability. A slightly smaller footprint may be possible, but the tighter arrangements I sketched had problems getting cable or gears to where they were needed.
