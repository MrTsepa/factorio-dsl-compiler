
=== CALL Bash
cd /work; ls -la; wc -c gamedata.json; python3 -c "
import json
d=json.load(open('gamedata.json'))
print(d.keys())
s=json.dumps(d)
print(s[:9000])"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 06:47 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 06:47 gamedata.json
72932 gamedata.json
dict_keys(['factorio_version', 'entity', 'recipe'])
{"factorio_version": "2.0.76", "entity": {"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}, "chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "volume": 100}], "name": "chemical-plant", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}, "electric-energy-interface": {"collision_box": [[-0.9, -0.9], [0.9, 0.9]], "energy_usage": "0kW", "name": "electric-energy-interface", "selection_box": [[-1, -1], [1, 1]], "type": "electric-energy-interface"}, "electric-furnace": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["smelting"], "crafting_speed": 2, "energy_usage": "180kW", "name": "electric-furnace", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "furnace"}, "infinity-chest": {"collision_box": [[-0.35, -0.35], [0.35, 0.35]], "name": "infinity-chest", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "infinity-container"}, "infinity-pipe": {"collision_box": [[-0.29, -0.29], [0.29, 0.29]], "fluid_box": {"pipe_connections": [{"direction": 0, "position": [0, 0]}, {"direction": 4, "position": [0, 0]}, {"direction": 8, "position": [0, 0]}, {"direction": 12, "position": [0, 0]}], "volume": 100}, "name": "infinity-pipe", "selection_box": [[-0.5, -0.5], [0.5, 0.5]], "type": "infinity-pipe"}, "inserter": {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}, "loader": {"collision_box": [[-0.4, -0.9], [0.4, 0.9]], "name": "loader", "selection_box": [[-0.5, -1], [0.5, 1]], "speed": 0.03125, "type": "loader"}, "long-handed-inserter": {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.05, "insert_position": [0, 2.2], "name": "long-handed-inserter", "pickup_position": [0, -2], "rotation_speed": 0.02, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}, "pipe": {"collision_box": [[-0.29, -0.29], [0.29, 0.29]], "fluid_box": {"pipe_connections": [{"direction": 0, "positi

=== CALL Bash
cd /work; python3 -c "
import json
d=json.load(open('gamedata.json'))
print(d['entity'].keys())
for r in ['chemical-science-pack','engine-unit','advanced-circuit','sulfur','plastic-bar','electronic-circuit','copper-cable','iron-gear-wheel','pipe','steel-plate']: print(json.dumps(d['recipe'][r]))"

=== RESULT
dict_keys(['assembling-machine-2', 'chemical-plant', 'electric-energy-interface', 'electric-furnace', 'infinity-chest', 'infinity-pipe', 'inserter', 'loader', 'long-handed-inserter', 'pipe', 'pipe-to-ground', 'splitter', 'steel-chest', 'storage-tank', 'substation', 'transport-belt', 'underground-belt'])
{"energy_required": 24, "ingredients": [{"amount": 2, "name": "engine-unit", "type": "item"}, {"amount": 3, "name": "advanced-circuit", "type": "item"}, {"amount": 1, "name": "sulfur", "type": "item"}], "name": "chemical-science-pack", "results": [{"amount": 2, "name": "chemical-science-pack", "type": "item"}], "type": "recipe"}
{"category": "advanced-crafting", "energy_required": 10, "ingredients": [{"amount": 1, "name": "steel-plate", "type": "item"}, {"amount": 1, "name": "iron-gear-wheel", "type": "item"}, {"amount": 2, "name": "pipe", "type": "item"}], "name": "engine-unit", "results": [{"amount": 1, "name": "engine-unit", "type": "item"}], "type": "recipe"}
{"energy_required": 6, "ingredients": [{"amount": 2, "name": "electronic-circuit", "type": "item"}, {"amount": 2, "name": "plastic-bar", "type": "item"}, {"amount": 4, "name": "copper-cable", "type": "item"}], "name": "advanced-circuit", "results": [{"amount": 1, "name": "advanced-circuit", "type": "item"}], "type": "recipe"}
{"category": "chemistry", "energy_required": 1, "ingredients": [{"amount": 30, "name": "water", "type": "fluid"}, {"amount": 30, "name": "petroleum-gas", "type": "fluid"}], "name": "sulfur", "results": [{"amount": 2, "name": "sulfur", "type": "item"}], "type": "recipe"}
{"category": "chemistry", "energy_required": 1, "ingredients": [{"amount": 20, "name": "petroleum-gas", "type": "fluid"}, {"amount": 1, "name": "coal", "type": "item"}], "name": "plastic-bar", "results": [{"amount": 2, "name": "plastic-bar", "type": "item"}], "type": "recipe"}
{"ingredients": [{"amount": 1, "name": "iron-plate", "type": "item"}, {"amount": 3, "name": "copper-cable", "type": "item"}], "name": "electronic-circuit", "results": [{"amount": 1, "name": "electronic-circuit", "type": "item"}], "type": "recipe"}
{"ingredients": [{"amount": 1, "name": "copper-plate", "type": "item"}], "name": "copper-cable", "results": [{"amount": 2, "name": "copper-cable", "type": "item"}], "type": "recipe"}
{"ingredients": [{"amount": 2, "name": "iron-plate", "type": "item"}], "name": "iron-gear-wheel", "results": [{"amount": 1, "name": "iron-gear-wheel", "type": "item"}], "type": "recipe"}
{"ingredients": [{"amount": 1, "name": "iron-plate", "type": "item"}], "name": "pipe", "results": [{"amount": 1, "name": "pipe", "type": "item"}], "type": "recipe"}
{"category": "smelting", "energy_required": 16, "ingredients": [{"amount": 5, "name": "iron-plate", "type": "item"}], "name": "steel-plate", "results": [{"amount": 1, "name": "steel-plate", "type": "item"}], "type": "recipe"}

=== THINK


=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
ents=[];wires=[]
FAST='fast-inserter';LONG='long-handed-inserter'
SZ={'assembling-machine-2':(3,3),'electric-furnace':(3,3),'chemical-plant':(3,3),'substation':(2,2),'electric-energy-interface':(2,2),'loader':(1,2)}
def add(name,x,y,d=0,**k):   # x,y = top-left tile
    w,h=SZ.get(name,(1,1))
    if d in(4,12): w,h=h,w
    e={'entity_number':len(ents)+1,'name':name,'position':{'x':x+w/2,'y':y+h/2}}
    if d:e['direction']=d
    e.update(k);e['_t']=[(x+i,y+j) for i in range(w) for j in range(h)];ents.append(e);return e['entity_number']
def am(x,y,r):add('assembling-machine-2',x,y,recipe=r)
def chest(x,y,i):add('infinity-chest',x,y,infinity_settings={'remove_unfiltered_items':True,'filters':[{'index':1,'name':i,'count':1000,'mode':'exactly'}]})
def ipipe(x,y,f):add('infinity-pipe',x,y,infinity_settings={'name':f,'percentage':1.0,'mode':'at-least'})
def belt(x,y,d):add('transport-belt',x,y,d)
N,E,S,W=0,4,8,12
# P row
am(-3,1,'iron-gear-wheel');add(FAST,-2,0,N);chest(-2,-1,'iron-plate')
for x in(2,8,14,20):
    add('electric-furnace',x,1);add(FAST,x+1,0,N);chest(x+1,-1,'iron-plate')
add(FAST,-3,4,N);belt(-3,5,E);belt(-2,5,N)
for x in range(-2,23):belt(x,4,E)
am(-3,6,'pipe');add(FAST,-1,5,S)
add(LONG,-3,9,S);belt(-3,11,S);add('loader',-5,11,E,type='output');chest(-6,11,'iron-plate')
steel=[2,3,8,9,14,15,20,21];norm=[1,4,7,10,13,16,19,22]
for i in range(8):
    am(3*i,6,'engine-unit');add(LONG,steel[i],5,N);add(FAST,norm[i],5,N)
    am(3*i,11,'chemical-science-pack')
    add(LONG,3*i,10,N);add(FAST,3*i+1,10,N);add(FAST,3*i+2,10,S)
    am(3*i,15,'advanced-circuit');add(FAST,3*i+1,14,S)
    add(LONG,3*i,18,S);add(FAST,3*i+1,18,S)
# sulfur
add('chemical-plant',-3,12,W,recipe='sulfur');ipipe(-4,12,'petroleum-gas');ipipe(-4,14,'water')
add(FAST,-1,11,S);belt(-1,10,W);belt(-2,10,N)
for x in range(-2,24):belt(x,9,E)
add(FAST,24,9,W,use_filters=True,filters=[{'index':1,'name':'chemical-science-pack','quality':'normal','comparator':'='}]);add('steel-chest',25,9)
# plastic
add('chemical-plant',-3,15,W,recipe='plastic-bar');ipipe(-4,17,'petroleum-gas')
add(FAST,-3,18,S);belt(-3,19,N);add('loader',-5,19,E,type='output');chest(-6,19,'coal')
add(FAST,-1,18,N)
# circuits
am(-3,22,'electronic-circuit');add(FAST,-3,21,S);belt(-3,20,E);belt(-2,20,N)
for x in range(-2,24):belt(x,19,E)
for x in range(0,24):belt(x,20,W)
belt(-1,20,S);add(FAST,-1,21,N)
add(FAST,-2,25,S);chest(-2,26,'iron-plate')
am(6,22,'electronic-circuit');add(LONG,7,21,S);add(FAST,7,25,S);chest(7,26,'iron-plate')
for x in(1,10,18,21):
    am(x,22,'copper-cable');add(FAST,x+1,25,S);chest(x+1,26,'copper-plate')
for y in(22,23,24):add(FAST,0,y,E);add(FAST,9,y,E)
for x in(19,20,22,23):add(FAST,x,21,S)
# power
a=add('substation',5,2);b=add('substation',17,2);c=add('substation',4,22);d=add('substation',15,22)
M='medium-electric-pole'
p1=add(M,0,5);p2=add(M,-2,11);p3=add(M,2,14)
ee=add('electric-energy-interface',14,28)
for u,v in((a,b),(a,p1),(p1,p2),(p2,p3),(p3,c),(c,d)):wires.append([u,5,v,5])
if __name__=='__main__':
    occ={}
    for e in ents:
        for t in e['_t']:
            assert t not in occ,(t,e['name'],occ[t]);occ[t]=e['name']
    # power coverage + wire reach
    reach={'substation':(9,18),M:(3.5,9)};P=[e for e in ents if e['name'] in reach]
    for e in ents:
        if 'inserter' in e['name'] or e['name'] in SZ and e['name'] not in('substation','loader'):
            xs=[t[0] for t in e['_t']];ys=[t[1] for t in e['_t']]
            ok=any(max(xs)+.9>p['position']['x']-reach[p['name']][0] and min(xs)+.1<p['position']['x']+reach[p['name']][0] and max(ys)+.9>p['position']['y']-reach[p['name']][0] and min(ys)+.1<p['position']['y']+reach[p['name']][0] for p in P)
            assert ok,e
    for u,_,v,_ in wires:
        A,B=ents[u-1],ents[v-1];D=((A['position']['x']-B['position']['x'])**2+(A['position']['y']-B['position']['y'])**2)**.5
        assert D<=min(reach[A['name']][1],reach[B['name']][1]),(A,B,D)
    sc={'infinity-chest','infinity-pipe','steel-chest','loader','electric-energy-interface'}
    T=[t for e in ents if e['name'] not in sc for t in e['_t']]
    w=max(t[0] for t in T)-min(t[0] for t in T)+1;h=max(t[1] for t in T)-min(t[1] for t in T)+1
    print('footprint',w,h,w*h,'tiles used',len(T))
    out=[]
    for e in ents:
        e={k:v for k,v in e.items() if k!='_t'};e['position']={'x':e['position']['x']+10,'y':e['position']['y']+10};out.append(e)
    bp={'blueprint':{'item':'blueprint','label':'chem science 0.5/s','version':562949954207746,'icons':[{'signal':{'name':'chemical-science-pack'},'index':1}],'entities':out,'wires':wires}}
    open('blueprint.txt','w').write('0'+base64.b64encode(zlib.compress(json.dumps(bp).encode(),9)).decode())
E
python3 gen.py
cat > sim.py <<'E'
# tick sim reading ONLY blueprint.txt
import json,zlib,base64,collections,sys
bp=json.loads(zlib.decompress(base64.b64decode(open('blueprint.txt').read()[1:])))['blueprint']
R=json.load(open('gamedata.json'))['recipe']
D={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
at={};M=[];B={};I=[];cnt=collections.Counter()
for e in bp['entities']:
    n=e['name'];d=e.get('direction',0);x,y=e['position']['x'],e['position']['y']
    s=3 if n in('assembling-machine-2','electric-furnace','chemical-plant') else 1
    x0,y0=int(x-s/2),int(y-s/2)
    if s==3:
        r=R[e.get('recipe','steel-plate')];sp={'assembling-machine-2':.75,'electric-furnace':2,'chemical-plant':1}[n]
        o=dict(k='m',r=r,name=r['name'],ing={i['name']:i['amount'] for i in r['ingredients'] if i['type']=='item'},out=r['results'][0]['amount'],t=r.get('energy_required',.5)/sp*60,inv=collections.Counter(),prod=0,left=None,busy=0)
        ct=o['t'];o['mult']=max(2,1+-(-60//ct)) # buffered crafts
        for i in range(3):
            for j in range(3):at[x0+i,y0+j]=o
        M.append(o)
    elif n=='infinity-chest':at[x0,y0]=dict(k='src',i=e['infinity_settings']['filters'][0]['name'])
    elif n=='steel-chest':at[x0,y0]=dict(k='sink')
    elif n=='transport-belt':
        b=dict(k='b',d=d,p=(x0,y0),l=[[],[]]);at[x0,y0]=b;B[x0,y0]=b   # lanes 0=left,1=right; pos 0..1
    elif n=='loader':
        o=(int(x-1),int(y-.5));src=at.get((o[0]-1,o[1]));e['_o']=o
        at[o[0]+1,o[1]]=dict(k='load',o=o)
    elif 'inserter' in n:
        I.append(dict(k='i',long=n[0]=='l',d=d,p=(x0,y0),st=0,h=None,t=0,half=25 if n[0]=='l' else 13,f=e.get('filters')))
L=[(o['o'][0]+2,o['o'][1],at[o['o'][0]-1,o['o'][1]]['i']) for o in list(at.values()) if o['k']=='load']
for b in B.values():
    dx,dy=D[b['d']];nx=(b['p'][0]+dx,b['p'][1]+dy);t=B.get(nx)
    if t and (t['d']-b['d'])%16==8:t=None
    b['n']=t
for b in B.values():
    b['in']=[c for c in B.values() if c.get('n') is b]
    b['straight']=any(c['d']==b['d'] for c in b['in'])
GAP=.25
def ins(l,p):
    if all(abs(q-p)>=GAP-1e-9 for q,_ in l):return True
def put(b,lane,p,i):b['l'][lane].append((p,i));b['l'][lane].sort(reverse=True)
def move(b):
    n=b['n']
    for ln in(0,1):
        l=b['l'][ln];lim=None;new=[]
        for q,i in l:
            q2=q+.03125
            if lim is not None:q2=min(q2,lim-GAP)
            elif q2>=1:
                if n:
                    if b['d']==n['d'] or(not n['straight'] and len(n['in'])==1):tl,tp=ln,q2-1
                    else:tl,tp=(0 if (b['d']-n['d'])%16==4 else 1),.5   # from left side going right => left lane
                    if ins(n['l'][tl],tp):put(n,tl,tp,i);continue
                q2=max(q,.99) if q<.99 else q
            elif n and (b['d']==n['d'] or len(n['in'])==1):
                m=min([1+a for a,_ in n['l'][ln]],default=9);q2=min(q2,max(q,m-GAP))
            q2=max(q2,q) if lim is None else max(q,min(q2,lim-GAP)) if q<=lim-GAP else q
            new.append((q2,i));lim=q2
        b['l'][ln]=new
def want(o,i):
    if o['k']=='sink':return True
    if o['k']=='m':return i in o['ing'] and o['inv'][i]<o['ing'][i]*o['mult']
    return o['k']=='b'
got=[]
def step(I_,T):
    k=2 if I_['long'] else 1;dx,dy=D[I_['d']];x,y=I_['p']
    s=at[x+k*dx,y+k*dy];t=at[x-k*dx,y-k*dy]
    if I_['t']>0:I_['t']-=1;return
    if I_['h'] is None:
        it=None
        if s['k']=='src' and want(t,s['i']):it=s['i']
        elif s['k']=='m' and s['prod']>0 and want(t,s['name']):it=s['name'];s['prod']-=1
        elif s['k']=='b':
            for l in s['l']:
                for a in l:
                    if .1<=a[0] and want(t,a[1]) and not(I_['f'] and I_['f'][0]['name']!=a[1]):l.remove(a);it=a[1];break
                if it:break
        if it:I_['h']=it;I_['t']=I_['half']
    else:
        i=I_['h']
        if t['k']=='m':t['inv'][i]+=1
        elif t['k']=='sink':got.append((T,i))
        else:
            # far lane; drop vector v=-d
            v=(I_['d']+8)%16;r=(v-t['d'])%16
            assert r in(4,12),('parallel drop',I_['p'])
            ln=1 if r==4 else 0
            if not ins(t['l'][ln],.5):return
            put(t,ln,.5,i)
        I_['h']=None;I_['t']=I_['half']
marks={}
for T in range(54000):
    for x,y,i in L:
        for ln in(0,1):
            if ins(B[x,y]['l'][ln],.0):put(B[x,y],ln,.0,i)
    for b in B.values():
        if b['l'][0] or b['l'][1]:move(b)
    for q in I:step(q,T)
    for m in M:
        if m['left'] is None and m['prod']<=max(m['out'],m['out']*(m['mult']-1)) and all(m['inv'][i]>=a for i,a in m['ing'].items()):
            for i,a in m['ing'].items():m['inv'][i]-=a
            m['left']=m['t']
        if m['left'] is not None:
            m['left']-=1
            if T>=36000:m['busy']+=1
            if m['left']<=0:m['prod']+=m['out'];m['left']=None
    if T%6000==5999:print(T//60+1,len(got))
print(collections.Counter(i for _,i in got),'window',sum(1 for t,_ in got if t>=36000),'need 142.5')
for m in M:print(m['name'],round(m['busy']/18000,2),end='; ')
lanes=collections.defaultdict(set)
for p,b in B.items():lanes[p[1]-10]|={(ln,i) for ln in(0,1) for _,i in b['l'][ln]}
print();[print(k,v) for k,v in sorted(lanes.items())]
E
time python3 sim.py

=== RESULT
footprint 28 26 728 tiles used 566
100 7
200 52
300 99
400 144
500 194
600 244
700 296
800 344
900 393
Counter({'chemical-science-pack': 393}) window 149 need 142.5
iron-gear-wheel 0.33; steel-plate 1.0; steel-plate 1.0; steel-plate 1.0; steel-plate 1.0; pipe 0.7; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.75; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.75; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.73; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.75; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.76; sulfur 0.12; plastic-bar 0.76; electronic-circuit 1.0; electronic-circuit 0.0; copper-cable 1.0; copper-cable 0.0; copper-cable 0.51; copper-cable 1.0; 
4 {(0, 'pipe'), (1, 'iron-gear-wheel')}
5 {(1, 'iron-gear-wheel')}
9 {(1, 'sulfur')}
10 {(1, 'sulfur')}
11 {(0, 'iron-plate'), (1, 'iron-plate')}
19 {(1, 'coal'), (0, 'coal'), (1, 'plastic-bar'), (0, 'electronic-circuit')}
20 {(0, 'electronic-circuit'), (1, 'copper-cable')}

real	0m26.887s
user	0m26.670s
sys	0m0.012s

=== THINK


=== THINK
The simulator run passes with 149 packs in the window against 142.5 needed. I'm moving the output inserter into the S7 corridor to drop one column, then stress-testing it with slower inserters.



=== CALL Bash
cd /work; cp blueprint.txt /tmp/v1.txt
python3 - <<'E'
s=open('gen.py').read()
s=s.replace("""    add(LONG,3*i,10,N);add(FAST,3*i+1,10,N);add(FAST,3*i+2,10,S)
""","""    o=(0,1,2) if i<7 else (2,0,1)
    add(LONG,3*i+o[0],10,N);add(FAST,3*i+o[1],10,N);add(FAST,3*i+o[2],10,S)
""")
s=s.replace("for x in range(-2,24):belt(x,9,E)","for x in range(-2,23):belt(x,9,E)").replace("add(FAST,24,9,W","add(FAST,23,9,W").replace("add('steel-chest',25,9)","add('steel-chest',24,9)")
open('gen.py','w').write(s)
t=open('sim.py').read()
t=t.replace("half=25 if n[0]=='l' else 13","half=(25 if n[0]=='l' else 13)+int(sys.argv[1])")
t=t.replace("at={};M=[]","NOE2=len(sys.argv)>2\nat={};M=[]")
t=t.replace("        M.append(o)","        if NOE2 and o['name']=='electronic-circuit' and x0==16:o['ing']={'nothing':1}\n        M.append(o)")
open('sim.py','w').write(t)
E
python3 gen.py
(python3 sim.py 0 >/tmp/a & python3 sim.py 3 >/tmp/b & python3 sim.py 0 x >/tmp/c & wait)
for f in a b c;do echo "== $f";cat /tmp/$f;done; nproc

=== RESULT
footprint 27 26 702 tiles used 565
== a
100 8
200 52
300 100
400 144
500 194
600 244
700 296
800 344
900 394
Counter({'chemical-science-pack': 394}) window 150 need 142.5
iron-gear-wheel 0.33; steel-plate 1.0; steel-plate 1.0; steel-plate 1.0; steel-plate 1.0; pipe 0.7; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.75; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.75; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.73; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.75; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.76; sulfur 0.12; plastic-bar 0.76; electronic-circuit 1.0; electronic-circuit 0.0; copper-cable 1.0; copper-cable 0.0; copper-cable 0.51; copper-cable 1.0; 
4 {(1, 'iron-gear-wheel'), (0, 'pipe')}
5 {(1, 'iron-gear-wheel')}
9 {(1, 'sulfur')}
10 {(1, 'sulfur')}
11 {(0, 'iron-plate'), (1, 'iron-plate')}
19 {(1, 'coal'), (0, 'electronic-circuit'), (1, 'plastic-bar'), (0, 'coal')}
20 {(1, 'copper-cable'), (0, 'electronic-circuit')}
== b
100 6
200 48
300 93
400 138
500 190
600 242
700 292
800 342
900 391
Counter({'chemical-science-pack': 391}) window 149 need 142.5
iron-gear-wheel 0.33; steel-plate 1.0; steel-plate 1.0; steel-plate 1.0; steel-plate 1.0; pipe 0.69; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.75; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.82; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.73; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.76; sulfur 0.12; plastic-bar 0.75; electronic-circuit 1.0; electronic-circuit 0.0; copper-cable 1.0; copper-cable 0.0; copper-cable 0.51; copper-cable 1.0; 
4 {(1, 'iron-gear-wheel'), (0, 'pipe')}
5 {(1, 'iron-gear-wheel')}
9 {(1, 'sulfur'), (0, 'chemical-science-pack')}
10 {(1, 'sulfur')}
11 {(0, 'iron-plate'), (1, 'iron-plate')}
19 {(0, 'electronic-circuit'), (1, 'coal'), (0, 'coal'), (1, 'plastic-bar')}
20 {(1, 'copper-cable'), (0, 'electronic-circuit')}
== c
100 4
200 42
300 82
400 128
500 178
600 228
700 280
800 328
900 376
Counter({'chemical-science-pack': 376}) window 148 need 142.5
iron-gear-wheel 0.33; steel-plate 1.0; steel-plate 1.0; steel-plate 1.0; steel-plate 1.0; pipe 0.66; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.75; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.75; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.82; chemical-science-pack 1.0; advanced-circuit 0.73; engine-unit 0.83; chemical-science-pack 1.0; advanced-circuit 0.76; engine-unit 0.82; chemical-science-pack 1.0; advanced-circuit 0.73; engine-unit 0.84; chemical-science-pack 1.0; advanced-circuit 0.76; sulfur 0.12; plastic-bar 0.75; electronic-circuit 1.0; electronic-circuit 0.0; copper-cable 1.0; copper-cable 0.0; copper-cable 0.5; copper-cable 1.0; 
4 {(0, 'pipe'), (1, 'iron-gear-wheel')}
5 {(1, 'iron-gear-wheel')}
9 {(0, 'chemical-sci

=== THINK


=== TEXT
The blueprint is saved in `/work/blueprint.txt`. It should pass, but I could only test it in a simulator I wrote, not in the real game.

**Simulated result:** about 150 packs arrived in the 300 s window, against 142.5 needed to pass. Production settles at 0.5 per second after about 300 s, well inside the warm-up. It still reached 148–149 packs in two harder runs, one with every inserter slowed and one with the second circuit assembler disabled.

**Footprint:** 27 × 26 = 702 tiles, not counting the test scaffolding.

**Layout, top to bottom:**
- **Steel:** 4 electric furnaces insert steel directly into the engine assemblers. A shared belt brings them gears and pipes.
- **Main columns:** 8 engine, 8 science and 8 advanced-circuit assemblers sit in columns. Engines and advanced circuits go straight into the science assemblers. One belt carries sulfur in and finished packs out.
- **Bottom row:** 2 electronic-circuit and 4 copper-cable assemblers feed the advanced-circuit row by belt.
- **Left side:** one assembler each for gears and pipes, and one chemical plant each for sulfur and plastic.

All raw supplies enter from the outer edge of the block. The output inserter is filtered, so only science packs reach the chest.

**Checks and remaining risks:**
- **Checked by script:** there are no overlapping entities, every powered machine is covered by a pole, and all wires are within reach.
- **Sulfur plant inputs:** I assumed its two fluid inputs follow the recipe's ingredient order, water then petroleum gas. My simulator doesn't model fluids, so if that order is wrong, no science would be made.
- **No spare speed:** the science assemblers and furnaces run at exactly full capacity, so the only slack is the 5% the pass mark allows.

I stopped at 702 tiles. The smaller layouts I sketched would save roughly 4–7% but need much tighter belt routing, which wasn't worth risking the pass.
