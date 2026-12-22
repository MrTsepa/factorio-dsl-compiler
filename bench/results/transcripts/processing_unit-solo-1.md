
=== CALL Bash
cd /work; ls -la; wc -c gamedata.json; python3 -c "
import json
d=json.load(open('gamedata.json'))
for k,v in d.items(): print(k,type(v),len(v), str(v)[:1500])
"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 06:37 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 06:37 gamedata.json
72932 gamedata.json
factorio_version <class 'str'> 6 2.0.76
entity <class 'dict'> 17 {'assembling-machine-2': {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_categories': ['basic-crafting', 'crafting', 'advanced-crafting', 'crafting-with-fluid'], 'crafting_speed': 0.75, 'energy_usage': '150kW', 'fluid_boxes': [{'pipe_connections': [{'direction': 0, 'flow_direction': 'input', 'position': [0, -1]}], 'production_type': 'input', 'volume': 1000}, {'pipe_connections': [{'direction': 8, 'flow_direction': 'output', 'position': [0, 1]}], 'production_type': 'output', 'volume': 1000}], 'name': 'assembling-machine-2', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'assembling-machine'}, 'chemical-plant': {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_categories': ['chemistry'], 'crafting_speed': 1, 'energy_usage': '210kW', 'fluid_boxes': [{'pipe_connections': [{'direction': 0, 'flow_direction': 'input', 'position': [-1, -1]}], 'production_type': 'input', 'volume': 1000}, {'pipe_connections': [{'direction': 0, 'flow_direction': 'input', 'position': [1, -1]}], 'production_type': 'input', 'volume': 1000}, {'pipe_connections': [{'direction': 8, 'flow_direction': 'output', 'position': [-1, 1]}], 'production_type': 'output', 'volume': 100}, {'pipe_connections': [{'direction': 8, 'flow_direction': 'output', 'position': [1, 1]}], 'production_type': 'output', 'volume': 100}], 'name': 'chemical-plant', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'assembling-machine'}, 'electric-energy-interface': {'collision_box': [[-0.9, -0.9], [0.9, 0.9]], 'energy
recipe <class 'dict'> 212 {'accumulator': {'energy_required': 10, 'ingredients': [{'amount': 2, 'name': 'iron-plate', 'type': 'item'}, {'amount': 5, 'name': 'battery', 'type': 'item'}], 'name': 'accumulator', 'results': [{'amount': 1, 'name': 'accumulator', 'type': 'item'}], 'type': 'recipe'}, 'active-provider-chest': {'ingredients': [{'amount': 1, 'name': 'steel-chest', 'type': 'item'}, {'amount': 3, 'name': 'electronic-circuit', 'type': 'item'}, {'amount': 1, 'name': 'advanced-circuit', 'type': 'item'}], 'name': 'active-provider-chest', 'results': [{'amount': 1, 'name': 'active-provider-chest', 'type': 'item'}], 'type': 'recipe'}, 'advanced-circuit': {'energy_required': 6, 'ingredients': [{'amount': 2, 'name': 'electronic-circuit', 'type': 'item'}, {'amount': 2, 'name': 'plastic-bar', 'type': 'item'}, {'amount': 4, 'name': 'copper-cable', 'type': 'item'}], 'name': 'advanced-circuit', 'results': [{'amount': 1, 'name': 'advanced-circuit', 'type': 'item'}], 'type': 'recipe'}, 'advanced-oil-processing': {'category': 'oil-processing', 'energy_required': 5, 'ingredients': [{'amount': 50, 'name': 'water', 'type': 'fluid'}, {'amount': 100, 'name': 'crude-oil', 'type': 'fluid'}], 'name': 'advanced-oil-processing', 'results': [{'amount': 25, 'name': 'heavy-oil', 'type': 'fluid'}, {'amount': 45, 'name': 'light-oil', 'type': 'fluid'}, {'amount': 55, 'name': 'petroleum-gas', 'type': 'fluid'}], 'type': 'recipe'}, 'arithmetic-combinator': {'ingredients': [{'amount': 5, 'name': 'copper-cable', 'type': 'item'}, {'am

=== CALL Bash
cd /work; python3 -c "
import json
d=json.load(open('gamedata.json'))
for k,v in d['entity'].items(): print(k,json.dumps(v))
for r in ['processing-unit','electronic-circuit','advanced-circuit','copper-cable','plastic-bar']: print(d['recipe'][r])
"

=== RESULT
assembling-machine-2 {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
chemical-plant {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "volume": 100}], "name": "chemical-plant", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
electric-energy-interface {"collision_box": [[-0.9, -0.9], [0.9, 0.9]], "energy_usage": "0kW", "name": "electric-energy-interface", "selection_box": [[-1, -1], [1, 1]], "type": "electric-energy-interface"}
electric-furnace {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["smelting"], "crafting_speed": 2, "energy_usage": "180kW", "name": "electric-furnace", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "furnace"}
infinity-chest {"collision_box": [[-0.35, -0.35], [0.35, 0.35]], "name": "infinity-chest", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "infinity-container"}
infinity-pipe {"collision_box": [[-0.29, -0.29], [0.29, 0.29]], "fluid_box": {"pipe_connections": [{"direction": 0, "position": [0, 0]}, {"direction": 4, "position": [0, 0]}, {"direction": 8, "position": [0, 0]}, {"direction": 12, "position": [0, 0]}], "volume": 100}, "name": "infinity-pipe", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "infinity-pipe"}
inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
loader {"collision_box": [[-0.4, -0.9], [0.4, 0.9]], "name": "loader", "selection_box": [[-0.5, -1], [0.5, 1]], "speed": 0.03125, "type": "loader"}
long-handed-inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.05, "insert_position": [0, 2.2], "name": "long-handed-inserter", "pickup_position": [0, -2], "rotation_speed": 0.02, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
pipe {"collision_box": [[-0.29, -0.29], [0.29, 0.29]], "fluid_box": {"pipe_connections": [{"direction": 0, "position": [0, 0]}, {"direction": 4, "position": [0, 0]}, {"direction": 8, "position": [0, 0]}, {"direction": 12, "position": [0, 0]}], "volume": 100}, "name": "pipe", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "pipe"}
pipe-to-ground {"collision_box": [[-0.29, -0.29], [0.29, 0.2]], "fluid_box": {"pipe_con

=== THINK


=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
E=[];W=[]
N,EA,S,WE=0,4,8,12
def add(n,x,y,w=1,h=1,**k):   # x,y = top-left tile
    e=dict(entity_number=len(E)+1,name=n,position=dict(x=x+w/2,y=y+h/2),**k);E.append(e);return e['entity_number']
def belt(x,y,d): add('transport-belt',x,y,direction=d)
def ug(x,y,d,t): add('underground-belt',x,y,direction=d,type=t)
def ins(n,x,y,d): add(n,x,y,direction=d)
def am(r,x,y,d=0): add('assembling-machine-2',x,y,3,3,recipe=r,direction=d)
F,L,I='fast-inserter','long-handed-inserter','inserter'
def inf(x,y,n): add('infinity-chest',x,y,infinity_settings=dict(remove_unfiltered_items=True,filters=[dict(index=1,name=n,count=1000,mode='exactly')]))
def infp(x,y,n): add('infinity-pipe',x,y,infinity_settings=dict(name=n,percentage=1.0,mode='at-least'))
# --- block A : 12 cable + 8 green
for cy,iy,oy,ey,d in((6,5,9,10,N),(21,24,20,17,S)):
    for i in range(6):
        am('copper-cable',3*i,cy); ins(F,3*i+1,iy,d)
    for m in(0,9):
        for ex in(1,5): am('electronic-circuit',m+ex,ey)
        for x in(1,2,3,5,6,7): ins(F,m+x,oy,d)
        for ex in(1,5):
            if d==N:
                ins(F,m+ex+1,13,S)
                for x in(0,2): ins(L,m+ex+x,13,N)
            else:
                ins(F,m+ex+1,16,S)
                for x in(0,2): ins(L,m+ex+x,16,N)
for x in range(17): belt(x,14,EA)
for x in range(1,18): belt(x,15,EA)
for x in range(17): belt(x,25,EA)
for y in(14,25):
    add('loader',-2,y,2,1,direction=EA,type='output'); inf(-3,y,'iron-plate' if y==14 else 'copper-plate')
for y in(-1,0,1,2): belt(4,y,S)
add('splitter',4,3,2,1,direction=S)
for x in range(5): belt(x,4,WE)
for x in range(5,17): belt(x,4,EA)
add('loader',4,-3,1,2,direction=S,type='output'); inf(4,-4,'copper-plate')
# --- strip: red cable, plastic
am('copper-cable',0,1);am('copper-cable',6,1)
ins(F,3,1,EA);ins(F,5,1,WE)
for x in(0,1,7,8): ins(F,x,0,S)
def row(y,x0,x1,ugs):
    x=x0
    while x<=x1:
        if x in ugs: ug(x,y,EA,'input');ug(ugs[x],y,EA,'output');x=ugs[x]+1
        else: belt(x,y,EA);x+=1
row(-1,0,29,{2:6,14:17,21:23})
row(0,9,28,{14:17,21:23})
for y in(1,2,3): belt(9,y,N)
ins(F,10,1,EA);ins(F,10,2,EA)
add('chemical-plant',11,1,3,3,recipe='plastic-bar',direction=EA)
ins(F,14,2,EA)
belt(15,-1,S);ug(15,0,S,'input');ug(15,2,S,'output')
add('loader',15,-3,1,2,direction=S,type='output'); inf(15,-4,'coal')
for p in((14,1),(15,1),(16,1),(16,0),(16,-1),(16,2),(16,3),(15,3),(14,3)): add('pipe',*p)
infp(16,-2,'petroleum-gas')
# --- block B
add('splitter',18,14,1,2,direction=EA)
for y in range(1,15): belt(19,y,N)
for y in range(15,26): belt(19,y,S)
for y in list(range(4,13))+list(range(17,26)): belt(18,y,S)
ug(18,13,S,'input');ug(18,16,S,'output')
add('loader',18,26,1,2,direction=S,type='input');add('steel-chest',18,28)
for y in range(0,26): belt(29,y,S)
for y in range(-1,26): belt(30,y,S)
for y,d,e,o in((2,N,3,4),(5,S,5,6),(9,N,10,11),(12,S,13,12),(16,N,18,17),(19,S,20,19),(23,N,25,24)):
    am('processing-unit',21,y,d); ins(F,20,e,WE); ins(L,20,o,EA)
for t in(1,8,15,22):
    for x in(20,21,22): add('pipe',x,t)
    if t<22: add('pipe-to-ground',20,t+1,direction=N);add('pipe-to-ground',20,t+6,direction=S)
add('pipe',22,0);add('pipe',22,-1);infp(22,-2,'sulfuric-acid')
pol={4:4,17:17,23:24}
for y in(1,4,7,11,14,17,20,23):
    am('advanced-circuit',25,y)
    r=[v for v in(y,y+1,y+2) if v!=pol.get(y)]
    ins(F,28,r[0],EA);ins(L,28,r[1],EA)
for y in(2,4,5,7,9,11,12,14,16,17,19,20,24): ins(I,24,y,EA)
# --- power
s1=add('substation',8,10,2,2);s2=add('substation',8,17,2,2)
M=lambda x,y:add('medium-electric-pole',x,y)
a=M(3,0);b=M(10,3);c=M(17,12)
g=[M(23,y) for y in(1,8,15,22)];h=[M(28,y) for y in(4,10,17,24)]
for p,q in[(a,b),(b,s1),(s1,s2),(s1,c),(c,g[2]),(g[0],g[1]),(g[1],g[2]),(g[2],g[3]),(g[2],h[2]),(h[0],h[1]),(h[1],h[2]),(h[2],h[3])]: W.append([p,5,q,5])
add('electric-energy-interface',0,-3,2,2)
bp=dict(blueprint=dict(item='blueprint',label='Processing units 0.5/s',icons=[dict(signal=dict(name='processing-unit'),index=1)],version=562949954207746,entities=E,wires=W))
open('blueprint.txt','w').write('0'+base64.b64encode(zlib.compress(json.dumps(bp).encode(),9)).decode())
E
cat > sim.py <<'E'
import json,zlib,base64,math,sys
from collections import defaultdict,Counter
D=json.load(open('gamedata.json'))
bp=json.loads(zlib.decompress(base64.b64decode(open('blueprint.txt').read()[1:])))['blueprint']
Es={e['entity_number']:e for e in bp['entities']}
SZ={'assembling-machine-2':(3,3),'chemical-plant':(3,3),'substation':(2,2),'electric-energy-interface':(2,2)}
V={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
SC={'infinity-chest','infinity-pipe','steel-chest','loader','electric-energy-interface'}
T={}
for e in Es.values():
    d=e.get('direction',0);w,h=SZ.get(e['name'],(1,1))
    if e['name']=='splitter':w,h=(2,1) if d in(0,8) else(1,2)
    if e['name']=='loader':w,h=(1,2) if d in(0,8) else(2,1)
    x0=e['position']['x']-w/2;y0=e['position']['y']-h/2
    assert x0==int(x0) and y0==int(y0),e
    e['t']=[(int(x0)+i,int(y0)+j) for i in range(w) for j in range(h)]
    for t in e['t']:
        assert t not in T,(t,e,T[t]);T[t]=e
ft=[t for t,e in T.items() if e['name'] not in SC]
xs=[t[0] for t in ft];ys=[t[1] for t in ft]
print('bbox',max(xs)-min(xs)+1,max(ys)-min(ys)+1,'tiles',len(ft),Counter(e['name'] for e in Es.values()))
# power
R={'medium-electric-pole':(3.5,9),'substation':(9,18)}
adj=defaultdict(set)
for a,_,b,_ in bp['wires']:
    A,B=Es[a],Es[b];dist=math.hypot(A['position']['x']-B['position']['x'],A['position']['y']-B['position']['y'])
    assert dist<=min(R[A['name']][1],R[B['name']][1]),(a,b,dist);adj[a].add(b);adj[b].add(a)
poles=[k for k,e in Es.items() if e['name'] in R]
seen={poles[0]};st=[poles[0]]
while st:
    for q in adj[st.pop()]-seen: seen.add(q);st.append(q)
assert seen==set(poles)
def pw(e):
    for p in poles:
        P=Es[p]['position'];r=R[Es[p]['name']][0]
        if any(abs(x+.5-P['x'])<r+.4 and abs(y+.5-P['y'])<r+.4 for x,y in e['t']): return 1
for e in Es.values():
    if 'inserter' in e['name'] or e['name'] in('assembling-machine-2','chemical-plant','electric-energy-interface'): assert pw(e),('nopower',e)
# fluids
def rot(p,d):
    x,y=p
    for _ in range(d//4): x,y=-y,x
    return x,y
def conns(e):
    n=e['name'];d=e.get('direction',0);t=e['t'][0]
    if n in('pipe','infinity-pipe'): return [(t,q) for q in V]
    if n=='pipe-to-ground': return [(t,d)]
    c=e['t'][4] if len(e['t'])==9 else None
    if n=='chemical-plant': return [((c[0]+rot(p,d)[0],c[1]+rot(p,d)[1]),d) for p in((-1,-1),(1,-1))]
    if e.get('recipe')=='processing-unit': return [((c[0]+rot((0,-1),d)[0],c[1]+rot((0,-1),d)[1]),d)]
    return []
C={(t,d):e for e in Es.values() for t,d in conns(e)}
fa=defaultdict(set)
for (t,d),e in C.items():
    o=C.get(((t[0]+V[d][0],t[1]+V[d][1]),(d+8)%16))
    if o: fa[e['entity_number']].add(o['entity_number']);fa[o['entity_number']].add(e['entity_number'])
for e in Es.values():
    if e['name']=='pipe-to-ground':
        d=(e['direction']+8)%16;t=e['t'][0]
        for k in range(1,11):
            o=T.get((t[0]+V[d][0]*k,t[1]+V[d][1]*k))
            if o and o['name']=='pipe-to-ground' and o['direction']==d: fa[e['entity_number']].add(o['entity_number']);break
        else: raise Exception(('ptg',e))
fl=defaultdict(set)
for e in Es.values():
    if e['name']=='infinity-pipe':
        s={e['entity_number']};st=list(s)
        while st:
            for q in fa[st.pop()]-s:
                s.add(q)
                if 'recipe' not in Es[q]: st.append(q)
        for q in s: fl[q].add(e['infinity_settings']['name'])
for e in Es.values():
    if e.get('recipe')=='processing-unit': assert fl[e['entity_number']]=={'sulfuric-acid'},e
    if e.get('recipe')=='plastic-bar': assert fl[e['entity_number']]=={'petroleum-gas'},e
# belts: lanes 0=left 1=right, slots 0(tail)..n-1(head)
BL={'transport-belt','underground-belt','splitter','loader'}
B={}
for t,e in T.items():
    if e['name'] in BL: B[t]=dict(e=e,d=e['direction'],l=[[None]*4,[None]*4],t=t)
def nxt(t,d,k=1): return(t[0]+V[d][0]*k,t[1]+V[d][1]*k)
for t,b in B.items():
    e=b['e'];d=b['d'];b['ugin']=e['name']=='underground-belt' and e['type']=='input'
    if b['ugin']:
        for k in range(1,6):
            o=B.get(nxt(t,d,k))
            if o and o['e']['name']=='underground-belt' and o['d']==d:
                assert o['e']['type']=='output',t
                b['next']=o; b['l']=[[None]*(4*k) for _ in(0,1)];break
        else: raise Exception(('ug',t))
    else: b['next']=B.get(nxt(t,d))
for t,b in B.items(): b['in']=[o for o in B.values() if o['next'] is b]
def target(b):
    n=b['next']
    if not n or (n['d']-b['d'])%16==8: return None
    if n['d']==b['d']: return 's',n
    if n['e']['name']!='transport-belt': return None if n['e']['name'] in('splitter','loader') else ('side',n)
    if any(o['d']==n['d'] for o in n['in']) or len(n['in'])>1: return 'side',n
    return 's',n
for b in B.values(): b['tg']=target(b)
def put(b,lane,it):
    if b['tg'] is None: return False
    k,n=b['tg']
    if k=='s': dl=lane;sl=0
    else: dl=0 if (b['d']-n['d'])%16==4 else 1;sl=1   # coming from left side => heading right => near lane=left
    if n['l'][dl][sl] is None: n['l'][dl][sl]=it;return True
    return False
order=[];vis=set()
def go(b):
    st=[(b,0)]
    while st:
        b,f=st.pop()
        if f: order.append(b);continue
        if id(b) in vis: continue
        vis.add(id(b));st.append((b,1))
        if b['next']: st.append((b['next'],0))
for b in B.values(): go(b)
spl=defaultdict(int)
def beltstep():
    for b in order:
        n=b['e']['name']
        if n=='steel': continue
        for ln in(0,1):
            l=b['l'][ln]
            if l[-1] is not None:
                it=l[-1]
                if n=='loader' and b['next'] is None and b['e']['type']=='input': l[-1]=None;out[it]+=1
                elif n=='splitter':
                    o=[B[t] for t in b['e']['t']];k=(b['e']['entity_number'],ln)
                    for z in(0,1):
                        q=o[(spl[k]+z)%2]
                        if put(q,ln,it): spl[k]=spl[k]+z+1;l[-1]=None;break
                elif put(b,ln,it): l[-1]=None
            for i in range(len(l)-2,-1,-1):
                if l[i+1] is None and l[i] is not None:l[i+1]=l[i];l[i]=None
out=Counter()
srcs=[]
for e in Es.values():
    if e['name']=='loader' and e['type']=='output':
        tail=[t for t in e['t'] if nxt(t,e['direction'],-1) not in e['t']][0]
        ch=T[nxt(tail,e['direction'],-1)];assert ch['name']=='infinity-chest'
        srcs.append((B[tail],ch['infinity_settings']['filters'][0]['name']))
M={}
for e in Es.values():
    if 'recipe' in e:
        r=D['recipe'][e['recipe']];tm=r.get('energy_required',.5)/(1 if e['name']=='chemical-plant' else .75)*60
        M[e['entity_number']]=dict(r=e['recipe'],need={i['name']:i['amount'] for i in r['ingredients'] if i['type']=='item'},amt=r['results'][0]['amount'],tm=round(tm)+PEN if (PEN:=int(sys.argv[1]) if len(sys.argv)>1 else 0) else round(tm),inv=Counter(),out=0,p=None,busy=0)
INS=[]
for e in Es.values():
    if 'inserter' in e['name']:
        k=2 if 'long' in e['name'] else 1;d=e['direction'];t=e['t'][0]
        s=nxt(t,d,k);q=nxt(t,d,-k);assert s in T and q in T,e
        for z in(s,q): assert z in B or 'recipe' in T[z],e
        INS.append(dict(e=e,s=s,q=q,h={'inserter':36,'fast-inserter':13,'long-handed-inserter':25}[e['name']],hand=None,rdy=0,res=0))
def mach(t): return M.get(T[t]['entity_number'])
def want(m,i):
    if i not in m['need']: return False
    return m['inv'][i]<m['need'][i]*(3 if m['tm']<=60 else 2)
def farlane(i): # lane of target belt farthest from the inserter
    d=B[i['q']]['d'];dr=(i['e']['direction']+8)%16  # drop heading
    r=(dr-d)%16
    return 0 if r==12 else 1 if r==4 else 1
TK=54000
hist={}
for tick in range(TK):
    if tick==36000: base=Counter(out);bb={k:m['busy'] for k,m in M.items()}
    if tick%8==0:
        beltstep()
        for b,it in srcs:
            for ln in(0,1):
                if b['l'][ln][0] is None:b['l'][ln][0]=it
    for m in M.values():
        if m['p'] is not None:
            m['p']-=1;m['busy']+=1
            if m['p']<=0:m['out']+=m['amt'];m['p']=None
        if m['p'] is None and m['out']<=m['amt']*2 and all(m['inv'][i]>=a for i,a in m['need'].items()):
            for i,a in m['need'].items():m['inv'][i]-=a
            m['p']=m['tm']
    for i in INS:
        if tick<i['rdy']: continue
        if i['hand'] is None:
            it=None;tm=mach(i['q'])
            if i['s'] in B:
                for l in B[i['s']]['l']:
                    for z in range(min(4,len(l))-1,-1,-1):
                        if l[z] and (tm is None or want(tm,l[z])): it=l[z];l[z]=None;break
                    if it:break
            else:
                sm=mach(i['s'])
                if sm['out']>0 and (tm is None or want(tm,sm['r'])): it=sm['r'];sm['out']-=1
            if it: i['hand']=it;i['rdy']=tick+i['h']
        else:
            it=i['hand']
            if i['q'] in B:
                l=B[i['q']]['l'][farlane(i)]
                for z in(1,2):
                    if l[z] is None: l[z]=it;break
                else: continue
            else:
                tm=mach(i['q'])
                if tm['inv'][it]>=tm['need'][it]*4: continue
                tm['inv'][it]+=1
            i['hand']=None;i['rdy']=tick+i['h']
print('rate',{k:(v-base[k])/300 for k,v in out.items()})
g=defaultdict(list)
for k,m in M.items(): g[m['r']].append(round((m['busy']-bb[k])/(TK-36000),2))
for k,v in g.items():print(k,v)
cont=defaultdict(set)
for t,b in B.items():
    for ln in(0,1): cont[t]|={(ln,i) for i in b['l'][ln] if i}
for t in((29,20),(30,20),(19,3),(19,20),(18,24),(29,1)):print(t,cont[t])
E
python3 gen.py && time python3 sim.py && python3 sim.py 1|grep rate; wc -c blueprint.txt

=== RESULT
bbox 31 27 tiles 723 Counter({'transport-belt': 203, 'fast-inserter': 68, 'assembling-machine-2': 37, 'long-handed-inserter': 31, 'pipe': 23, 'underground-belt': 14, 'inserter': 13, 'medium-electric-pole': 11, 'pipe-to-ground': 6, 'loader': 5, 'infinity-chest': 4, 'splitter': 2, 'infinity-pipe': 2, 'substation': 2, 'chemical-plant': 1, 'steel-chest': 1, 'electric-energy-interface': 1})
rate {'processing-unit': 0.4866666666666667}
copper-cable [1.0, 1.0, 1.0, 1.0, 0.9, 0.81, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.3]
electronic-circuit [1.0, 1.0, 1.0, 0.81, 1.0, 1.0, 1.0, 1.0]
plastic-bar [1.0]
processing-unit [1.0, 1.0, 1.0, 1.0, 0.83, 0.84, 0.84]
advanced-circuit [0.81, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
(29, 20) {(1, 'electronic-circuit'), (0, 'plastic-bar')}
(30, 20) {(0, 'copper-cable')}
(19, 3) {(1, 'electronic-circuit'), (0, 'electronic-circuit')}
(19, 20) {(1, 'electronic-circuit'), (0, 'electronic-circuit')}
(18, 24) set()
(29, 1) {(1, 'electronic-circuit'), (0, 'plastic-bar')}

real	0m10.936s
user	0m10.892s
sys	0m0.004s
rate {'processing-unit': 0.49}
4361 blueprint.txt

=== THINK


=== TEXT
The design clears 95% in my simulator, but one advanced-circuit machine is being blocked. I'll test link variants in parallel to get more margin.

=== CALL Bash
cd /work; nproc; cp blueprint.txt blueprint_v1.txt
sed -i "s/^import json,zlib,base64\$/import json,zlib,base64,os\nDROP=[int(v) for v in os.environ.get('DROP','').split(',') if v]\nOUT=os.environ.get('OUT','blueprint.txt')/; s/^for y in(2,4,5,7,9,11,12,14,16,17,19,20,24): ins(I,24,y,EA)/for y in(2,4,5,7,9,11,12,14,16,17,19,20,24):\n    if y not in DROP: ins(I,24,y,EA)/; s/open('blueprint.txt','w')/open(OUT,'w')/" gen.py
sed -i "s/open('blueprint.txt')/open(sys.argv[2] if len(sys.argv)>2 else 'blueprint.txt')/" sim.py
t(){ OUT=/tmp/b_$1 DROP=$1 python3 gen.py; python3 sim.py 0 /tmp/b_$1 > /tmp/r_$1; }
export -f t
time printf '%s\n' 4 7 4,9 4,17 11 9 7,4 14 | xargs -P $(nproc) -I{} bash -c 't {}'
for v in 4 7 4,9 4,17 11 9 7,4 14; do echo "== $v"; grep -E "rate|processing-unit \[|advanced-circuit \[|electronic-circuit \[" /tmp/r_$v; done

=== RESULT
4

real	0m25.740s
user	1m35.423s
sys	0m0.192s
== 4
rate {'processing-unit': 0.49}
electronic-circuit [1.0, 1.0, 1.0, 0.79, 1.0, 1.0, 1.0, 1.0]
processing-unit [0.83, 1.0, 1.0, 1.0, 1.0, 0.84, 0.84]
advanced-circuit [1.0, 0.81, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
== 7
rate {'processing-unit': 0.48333333333333334}
electronic-circuit [1.0, 1.0, 1.0, 0.79, 1.0, 1.0, 1.0, 1.0]
processing-unit [1.0, 0.65, 1.0, 1.0, 1.0, 1.0, 0.84]
advanced-circuit [1.0, 1.0, 0.81, 1.0, 1.0, 1.0, 1.0, 1.0]
== 4,9
rate {'processing-unit': 0.45}
electronic-circuit [1.0, 1.0, 0.97, 0.24, 1.0, 1.0, 1.0, 1.0]
processing-unit [0.83, 1.0, 0.83, 0.83, 0.83, 0.84, 0.84]
advanced-circuit [1.0, 0.61, 0.61, 1.0, 1.0, 1.0, 1.0, 1.0]
== 4,17
rate {'processing-unit': 0.44}
electronic-circuit [1.0, 1.0, 0.9, 0.1, 1.0, 1.0, 1.0, 1.0]
processing-unit [0.83, 1.0, 1.0, 1.0, 0.18, 1.0, 0.84]
advanced-circuit [1.0, 0.81, 1.0, 1.0, 1.0, 0.61, 0.61, 1.0]
== 11
rate {'processing-unit': 0.46}
electronic-circuit [1.0, 1.0, 0.96, 0.44, 1.0, 1.0, 1.0, 1.0]
processing-unit [1.0, 1.0, 0.35, 1.0, 1.0, 1.0, 0.84]
advanced-circuit [0.81, 1.0, 1.0, 0.8, 1.0, 1.0, 0.79, 1.0]
== 9
rate {'processing-unit': 0.46}
electronic-circuit [1.0, 1.0, 0.98, 0.42, 1.0, 1.0, 1.0, 1.0]
processing-unit [1.0, 1.0, 0.83, 0.83, 0.83, 0.84, 0.84]
advanced-circuit [0.6, 1.0, 0.8, 1.0, 1.0, 1.0, 1.0, 1.0]
== 7,4
rate {'processing-unit': 0.4866666666666667}
electronic-circuit [1.0, 1.0, 1.0, 0.81, 1.0, 1.0, 1.0, 1.0]
processing-unit [0.83, 0.83, 1.0, 1.0, 1.0, 1.0, 0.84]
advanced-circuit [1.0, 1.0, 0.81, 1.0, 1.0, 1.0, 1.0, 1.0]
== 14
rate {'processing-unit': 0.4533333333333333}
electronic-circuit [1.0, 1.0, 0.85, 0.36, 1.0, 1.0, 1.0, 1.0]
processing-unit [1.0, 1.0, 1.0, 0.18, 1.0, 1.0, 0.84]
advanced-circuit [0.81, 1.0, 1.0, 1.0, 0.6, 1.0, 0.8, 1.0]

=== THINK


=== CALL Bash
cd /work; python3 - <<'E'
s=open('sim.py').read()
s=s.replace("TK=54000\n","TK=54000\nimport os,random\nsd=int(os.environ.get('SEED','0'))\nif sd==1: INS.reverse()\nelif sd>1: random.Random(sd).shuffle(INS)\n")
s=s.replace("for k,v in g.items():print(k,v)","for k,v in g.items():print(k,v)\nprint('RATE',round(.075*sum((m['busy']-bb[k])/18000 for k,m in M.items() if m['r']=='processing-unit'),4))")
open('sim.py','w').write(s)
E
t(){ OUT=/tmp/c_$1_$2 DROP=${1#x} python3 gen.py; SEED=$2 python3 sim.py 0 /tmp/c_$1_$2 > /tmp/q_$1_$2; echo "$1 seed$2 $(grep RATE /tmp/q_$1_$2) $(grep 'rate {' /tmp/q_$1_$2)"; }
export -f t
for v in x x4 x4,7 x4,19 x19; do for s in 1 2 3 4; do echo $v $s; done; done | xargs -P4 -L1 bash -c 't $0 $1' | sort
grep -h "advanced-circuit \[\|processing-unit \[" /tmp/q_x_1 /tmp/q_x4,19_1

=== RESULT
x seed1 RATE 0.4877 rate {'processing-unit': 0.4866666666666667}
x seed2 RATE 0.501 rate {'processing-unit': 0.5}
x seed3 RATE 0.4995 rate {'processing-unit': 0.5066666666666667}
x seed4 RATE 0.5011 rate {'processing-unit': 0.5}
x19 seed1 RATE 0.488 rate {'processing-unit': 0.49}
x19 seed2 RATE 0.5005 rate {'processing-unit': 0.5033333333333333}
x19 seed3 RATE 0.4884 rate {'processing-unit': 0.4866666666666667}
x19 seed4 RATE 0.5008 rate {'processing-unit': 0.5033333333333333}
x4 seed1 RATE 0.4877 rate {'processing-unit': 0.4866666666666667}
x4 seed2 RATE 0.4869 rate {'processing-unit': 0.49}
x4 seed3 RATE 0.5001 rate {'processing-unit': 0.5066666666666667}
x4 seed4 RATE 0.5001 rate {'processing-unit': 0.5033333333333333}
x4,19 seed1 RATE 0.488 rate {'processing-unit': 0.49}
x4,19 seed2 RATE 0.4878 rate {'processing-unit': 0.49}
x4,19 seed3 RATE 0.4881 rate {'processing-unit': 0.49}
x4,19 seed4 RATE 0.4881 rate {'processing-unit': 0.49}
x4,7 seed1 RATE 0.4877 rate {'processing-unit': 0.4866666666666667}
x4,7 seed2 RATE 0.4877 rate {'processing-unit': 0.49}
x4,7 seed3 RATE 0.4878 rate {'processing-unit': 0.49333333333333335}
x4,7 seed4 RATE 0.4878 rate {'processing-unit': 0.49}
processing-unit [0.83, 0.84, 1.0, 1.0, 1.0, 1.0, 0.84]
advanced-circuit [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.8, 1.0]
processing-unit [0.83, 1.0, 1.0, 1.0, 1.0, 0.84, 0.84]
advanced-circuit [1.0, 1.0, 1.0, 1.0, 1.0, 0.79, 1.0, 1.0]

=== THINK


=== CALL Bash
cd /work; cmp blueprint.txt blueprint_v1.txt && rm blueprint_v1.txt; (python3 sim.py 0 | grep -E "bbox|RATE") & (python3 sim.py 1 | grep RATE) & wait; ls

=== RESULT
bbox 31 27 tiles 723 Counter({'transport-belt': 203, 'fast-inserter': 68, 'assembling-machine-2': 37, 'long-handed-inserter': 31, 'pipe': 23, 'underground-belt': 14, 'inserter': 13, 'medium-electric-pole': 11, 'pipe-to-ground': 6, 'loader': 5, 'infinity-chest': 4, 'splitter': 2, 'infinity-pipe': 2, 'substation': 2, 'chemical-plant': 1, 'steel-chest': 1, 'electric-energy-interface': 1})
RATE 0.4882
[1]-  Done                    ( python3 sim.py 0 | grep -E "bbox|RATE" )
RATE 0.488
[2]+  Done                    ( python3 sim.py 1 | grep RATE )
blueprint.txt
gamedata.json
gen.py
sim.py

=== TEXT
I've written the blueprint string to `/work/blueprint.txt`. In my own simulator it makes at least about 0.488 processing units per second, which is 97.5% of the target. I couldn't run it in the real game here, so nothing has confirmed the result in Factorio itself.

**Footprint:** 31 × 27 tiles, with 723 tiles occupied, not counting the test scaffolding.

**Machines**

| Product | Machines | Capacity vs. need |
|---|---|---|
| Processing units | 7 assembling-machine-2 | 5% spare |
| Advanced circuits | 8 assembling-machine-2, each inserting directly into the processing-unit machines | exactly 100% |
| Electronic circuits | 8 assembling-machine-2 | exactly 100% |
| Copper cable for electronic circuits | 12 assembling-machine-2, inserting directly | exactly 100% |
| Copper cable for advanced circuits | 2 assembling-machine-2 | 50% spare |
| Plastic | 1 chemical plant | exactly 100% |

Raw materials enter at the edges of the block, and all output goes to a single steel chest.

**What I checked**
- **Layout:** there are no overlapping entities, every inserter has a valid source and target, and every machine and inserter has power. The acid and petroleum pipes connect to the right machines and don't mix.
- **Throughput:** the simulator models each belt lane, splitter and inserter, with 600 s of warm-up and then 300 s of counting. I ran it with five different inserter priority orders, and the rate stayed between 0.488 and 0.501 per second. Adding one tick to every craft still gave 0.488.

**Main risk:** the margin over the 95% limit is thin, about 2.5 percentage points in the worst case, or roughly 4 items out of the 142.5 needed. The rate falls below 0.5 when one processing-unit machine fills up on advanced circuits and briefly blocks its neighbour. I kept this layout because adding a ninth advanced-circuit machine for more margin would have made the block about 11% larger.

I also left the generator (`gen.py`) and the simulator (`sim.py`) in `/work`.
