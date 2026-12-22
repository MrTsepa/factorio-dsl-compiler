
=== CALL Skill
{"skill": "factorio-blueprint"}

=== RESULT
Launching skill: factorio-blueprint

=== CALL Bash
cd /work; ls -la; python3 -c "
import json;d=json.load(open('gamedata.json'));print(d.keys());print(str(d)[:1500])"

=== RESULT
total 84
drwxr-xr-x  3 root root  4096 Dec 22 06:13 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
drwxr-xr-x  3 root root  4096 Dec 22 06:13 .claude
-rw-r--r--  1 root root 72932 Dec 22 06:13 gamedata.json
dict_keys(['factorio_version', 'entity', 'recipe'])
{'factorio_version': '2.0.76', 'entity': {'assembling-machine-2': {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_categories': ['basic-crafting', 'crafting', 'advanced-crafting', 'crafting-with-fluid'], 'crafting_speed': 0.75, 'energy_usage': '150kW', 'fluid_boxes': [{'pipe_connections': [{'direction': 0, 'flow_direction': 'input', 'position': [0, -1]}], 'production_type': 'input', 'volume': 1000}, {'pipe_connections': [{'direction': 8, 'flow_direction': 'output', 'position': [0, 1]}], 'production_type': 'output', 'volume': 1000}], 'name': 'assembling-machine-2', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'assembling-machine'}, 'chemical-plant': {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_categories': ['chemistry'], 'crafting_speed': 1, 'energy_usage': '210kW', 'fluid_boxes': [{'pipe_connections': [{'direction': 0, 'flow_direction': 'input', 'position': [-1, -1]}], 'production_type': 'input', 'volume': 1000}, {'pipe_connections': [{'direction': 0, 'flow_direction': 'input', 'position': [1, -1]}], 'production_type': 'input', 'volume': 1000}, {'pipe_connections': [{'direction': 8, 'flow_direction': 'output', 'position': [-1, 1]}], 'production_type': 'output', 'volume': 100}, {'pipe_connections': [{'direction': 8, 'flow_direction': 'output', 'position': [1, 1]}], 'production_type': 'output', 'volume': 100}], 'name': 'chemical-plant', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'assembling-machine'}, 'electric-energy-interface': {'collision_

=== CALL Bash
cd /work; cat > line.fgr <<E
input     iron   : iron-plate
input     copper : copper-plate
assembler cable  : copper-cable
assembler chip   : electronic-circuit
output    out @ 6/s

copper -> cable
cable  -> chip
iron   -> chip
chip   -> out
E
fgr solve line.fgr --bp-out blueprint.txt; time fsim blueprint.txt; python3 -c "
import json
d=json.load(open('gamedata.json'))
for k in ['copper-cable','electronic-circuit']:print(d['recipe'][k])
for k,v in d['entity'].items():
  if 'insert' in k or 'pole' in k or k=='substation' or 'assem' in k:print(k,{a:b for a,b in v.items() if a!='fluid_boxes'})"

=== RESULT
# line.fgr — sizing plan
{
  "mode": "bank",
  "target_per_s": {
    "out": 6.0
  },
  "machines": {
    "cable": {
      "copies": 8,
      "per_copy_crafts_per_s": 1.2212,
      "arms": {
        "k_far": 0,
        "k_near": 2,
        "k_sin": 0,
        "k_out": 3
      }
    },
    "chip": {
      "copies": 8,
      "per_copy_crafts_per_s": 0.7625,
      "arms": {
        "k_far": 2,
        "k_near": 1,
        "k_sin": 0,
        "k_out": 1
      }
    }
  },
  "blocks": 1,
  "collectors": 1,
  "expected_actual_per_s": {
    "out": 6.4213
  }
}

## sized layout: 276 entities — VERIFIES

## placed-layout capacity (lane-aware static analysis)
  out: 6.421/s through the placed hardware vs target 6.0/s [ok]

## blueprint string written to blueprint.txt
PASS  circuits_6
  electronic-circuit: 6.477/s delivered, target 6/s (first arrival 31 s)
  machines assembling-machine-2 / copper-cable: {'full_output': 2, 'working': 5, 'item_ingredient_shortage': 1}
  machines assembling-machine-2 / electronic-circuit: {'working': 5, 'item_ingredient_shortage': 2, 'full_output': 1}
  footprint 55x14 = 770 tiles, 16 machines, 276 entities

real	0m30.241s
user	0m8.833s
sys	0m24.263s
{'ingredients': [{'amount': 1, 'name': 'copper-plate', 'type': 'item'}], 'name': 'copper-cable', 'results': [{'amount': 2, 'name': 'copper-cable', 'type': 'item'}], 'type': 'recipe'}
{'ingredients': [{'amount': 1, 'name': 'iron-plate', 'type': 'item'}, {'amount': 3, 'name': 'copper-cable', 'type': 'item'}], 'name': 'electronic-circuit', 'results': [{'amount': 1, 'name': 'electronic-circuit', 'type': 'item'}], 'type': 'recipe'}
assembling-machine-2 {'collision_box': [[-1.2, -1.2], [1.2, 1.2]], 'crafting_categories': ['basic-crafting', 'crafting', 'advanced-crafting', 'crafting-with-fluid'], 'crafting_speed': 0.75, 'energy_usage': '150kW', 'name': 'assembling-machine-2', 'selection_box': [[-1.5, -1.5], [1.5, 1.5]], 'type': 'assembling-machine'}
inserter {'collision_box': [[-0.15, -0.15], [0.15, 0.15]], 'extension_speed': 0.035, 'insert_position': [0, 1.2], 'name': 'inserter', 'pickup_position': [0, -1], 'rotation_speed': 0.014000000000000002, 'selection_box': [[-0.4, -0.35], [0.4, 0.45]], 'type': 'inserter'}
long-handed-inserter {'collision_box': [[-0.15, -0.15], [0.15, 0.15]], 'extension_speed': 0.05, 'insert_position': [0, 2.2], 'name': 'long-handed-inserter', 'pickup_position': [0, -2], 'rotation_speed': 0.02, 'selection_box': [[-0.4, -0.35], [0.4, 0.45]], 'type': 'inserter'}
substation {'collision_box': [[-0.7, -0.7], [0.7, 0.7]], 'name': 'substation', 'selection_box': [[-1, -1], [1, 1]], 'type': 'electric-pole'}

=== THINK


=== CALL Bash
cd /work; cp blueprint.txt fgr770.txt; nproc; free -g|head -2; python3 -V
cat > sa.py <<'E'
import random,math,sys,time,json
R=2.3
def ev(W,H,ms,poles,chests,full=False):
    # ms:(x,y,t) t0 cable,1 chip ; poles:(x,y,size) ; chests:(x,y,k) k:0 copper 1 iron 2 steel
    P=W+2; g=[0]*(P*(H+2))          # 0 free, -1 outside
    for x in range(P): g[x]=-1; g[(H+1)*P+x]=-1
    for y in range(H+2): g[y*P]=-1; g[y*P+P-1]=-1
    ov=0
    for i,(x,y,t) in enumerate(ms):
        b=(y+1)*P+x+1
        for r in (b,b+P,b+2*P):
            for c in (r,r+1,r+2):
                if g[c]: ov+=1
                else: g[c]=i+1
    cov=[]
    pl=[]
    for (x,y,s) in poles:
        b=(y+1)*P+x+1
        cs=(b,) if s==1 else (b,b+1,b+P,b+P+1)
        if any(g[c] for c in cs): continue
        for c in cs: g[c]=100
        pl.append((x,y,s))
        cov.append((x-3,y-3,x+3,y+3) if s==1 else (x-8,y-8,x+9,y+9))
    chs=[]
    for (x,y,k) in chests:
        c=(y+1)*P+x+1
        if g[c]==0: g[c]=101+k; chs.append((x,y,k))
    n=len(ms); un=0
    for (x,y,t) in ms:
        if not any(x<=c[2] and x+2>=c[0] and y<=c[3] and y+2>=c[1] for c in cov): un+=1
    adj=[[] for _ in range(3*n)]  # slot kinds: 3i: supply, 3i+1: out(chip), 3i+2: link(cable)
    links=[0]*n; lk={}
    for y in range(H):
        xs=[(c[0],c[2]) for c in cov if c[1]<=y<=c[3]]
        if not xs: continue
        b=(y+1)*P+1
        for x in range(W):
            c=b+x
            if g[c]: continue
            for l,h in xs:
                if l<=x<=h: break
            else: continue
            for d in (1,P):
                p=g[c-d]; q=g[c+d]
                for (p,q,dd) in ((p,q,-d),(q,p,d)):   # p machine side at c+dd
                    if 0<p<100:
                        i=p-1
                        if ms[i][2]==0:
                            if q==-1 or q==101: adj[3*i].append((c,dd))
                            elif 0<q<100 and ms[q-1][2]==1:
                                adj[3*i+2].append((c,dd)); links[q-1]+=1; lk[c,dd]=(i,q-1)
                        else:
                            if q==-1 or q==102: adj[3*i].append((c,dd))
                            if q==-1 or q==103: adj[3*i+1].append((c,dd))
    slots=[]
    for i,m in enumerate(ms):
        if m[2]: slots+=[3*i,3*i+1]
        else: slots+=[3*i,3*i+2,3*i+2]
    slots.sort(key=lambda s:len(adj[s]))
    mt={}
    def aug(k,seen):
        for a in adj[slots[k]]:
            c=a[0]
            if c not in mt: mt[c]=(k,a); return True
        for a in adj[slots[k]]:
            c=a[0]
            if c in seen: continue
            seen.add(c)
            if aug(mt[c][0],seen): mt[c]=(k,a); return True
        return False
    mis=0;mw=0
    for k in range(len(slots)):
        if not aug(k,set()): 
            mis+=1
            if slots[k]%3!=2: mw+=1
    short=sum(max(0,2-links[i]) for i in range(n) if ms[i][2])
    E=ov*0.7+mis+0.3*mw+un+0.5*short
    ok=False
    if ov==0 and mw==0 and un==0 and mis<=2 or full:
        # add spare links, then flow
        used={c:(slots[k],a) for c,(k,a) in mt.items()}
        for (c,dd),(i,j) in lk.items():
            if c not in used: used[c]=(3*i+2,(c,dd))
        cap={}
        for c,(s,a) in used.items():
            if s%3==2: e=lk[a]; cap[e]=cap.get(e,0)+R
        fl=flow(ms,cap)
        E+= max(0,(17.4-fl))*0.7 
        ok= ov==0 and mw==0 and un==0 and fl>=17.25
        if ok:
            ok=conn(pl) and (fl,used)
            if not ok:E+=.5
            else: E=0
    return E,ok,pl,chs
def conn(pl):
    s=[0];seen={0}
    while s:
        a=s.pop()
        for b in range(len(pl)):
            if b not in seen and math.dist(ctr(pl[a]),ctr(pl[b]))<=9: seen.add(b);s.append(b)
    return len(seen)==len(pl)
def ctr(p): return (p[0]+p[2]/2,p[1]+p[2]/2)
def flow(ms,cap):
    n=len(ms); r=[[0]*(n+2) for _ in range(n+2)]
    for i,m in enumerate(ms):
        if m[2]: r[i][n+1]=4.5
        else: r[n][i]=3.0
    for (i,j),v in cap.items(): r[i][j]=v
    f=0
    while 1:
        par={n:None};q=[n]
        for u in q:
            for v in range(n+2):
                if v not in par and r[u][v]>1e-9: par[v]=u;q.append(v)
        if n+1 not in par: return f
        v=n+1;b=99
        while par[v] is not None: b=min(b,r[par[v]][v]);v=par[v]
        v=n+1
        while par[v] is not None: r[par[v]][v]-=b;r[v][par[v]]+=b;v=par[v]
        f+=b
def run(W,H,seed,tl):
    rnd=random.Random(seed*1000+W*37+H); t0=time.time(); best=99;ne=0;runs=0
    while time.time()-t0<tl:
        runs+=1
        sym=rnd.choice([0,1,1,2,3])
        half=sym>0
        sub=rnd.random()<.5
        def rm(t): return (rnd.randint(0,W-3),rnd.randint(0,H-3),t)
        M=[rm(t) for t in ([0,0,0,1,1] if half else [0]*6+[1]*4)]
        if sub: Pn=1
        else: Pn=rnd.choice([1,2] if half else [2,3,4])
        def rp(): return (rnd.randint(0,W-2),rnd.randint(0,H-2),2) if sub else (rnd.randint(0,W-1),rnd.randint(0,H-1),1)
        def rc(): return (rnd.randint(0,W-1),rnd.randint(0,H-1),rnd.choice((0,0,1,2)))
        S=[M,[rp() for _ in range(Pn)],[rc() for _ in range(rnd.choice([1,2,3]) if half else rnd.randint(1,6))]]
        def ref(o,s):
            x,y,t=o
            if sym in(1,2): x=W-s-x
            if sym in(1,3): y=H-s-y
            return (x,y,t)
        def E(S):
            if not half: return ev(W,H,*S)
            p=S[1]
            if sub==0: p=p+[ref(o,1) for o in p]
            return ev(W,H,S[0]+[ref(o,3) for o in S[0]],p,S[2]+[ref(o,1) for o in S[2]])
        cur=E(S)[0]; N=12000 if half else 25000
        for it in range(N):
            T=0.9*(0.12/0.9)**(it/N)
            r=rnd.random(); k=0 if r<.7 else 1 if r<.82 else 2
            i=rnd.randrange(len(S[k])); o=S[k][i]; sz=3 if k==0 else o[2] if k==1 else 1
            q=rnd.random(); A=list(S[k])
            if q<.65:
                d=rnd.choice(((1,0),(-1,0),(0,1),(0,-1)))
                nx,ny=o[0]+d[0],o[1]+d[1]
                if not(0<=nx<=W-sz and 0<=ny<=H-sz): continue
                A[i]=(nx,ny,o[2])
            elif q<.85 or k: A[i]=rm(o[2]) if k==0 else rp() if k==1 else rc()
            else:
                j=rnd.randrange(len(A)); A[i]=(A[j][0],A[j][1],o[2]); A[j]=(o[0],o[1],A[j][2])
            S2=list(S);S2[k]=A
            res=E(S2);ne+=1
            if res[1]:
                m=S2[0]+([ref(o,3) for o in S2[0]] if half else [])
                return dict(W=W,H=H,ms=m,poles=res[2],chests=res[3],fl=res[1][0],used=[(c,s,a[1]) for c,(s,a) in res[1][1].items()],t=time.time()-t0)
            e=res[0]
            if e<=cur or rnd.random()<math.exp((cur-e)/T): S,cur=S2,e
            if e<best: best=e;bs=(S2,sym)
        if time.time()-t0>tl: break
    return dict(W=W,H=H,fail=best,runs=runs,ne=ne)
if __name__=='__main__':
    W,H,s,tl=map(int,sys.argv[1:])
    r=run(W,H,s,tl); 
    if 'ms' in r: json.dump(r,open(f'sol_{W}x{H}_{s}.json','w'))
    print(W,H,W*H,s,{k:r[k] for k in ('fail','runs','ne','fl','t') if k in r},flush=True)
E
for a in "10 14" "9 15" "10 13" "9 14"; do for s in 1 2; do timeout 100 python3 sa.py $a $s 50 & done; done; wait

=== RESULT
4
               total        used        free      shared  buff/cache   available
Mem:              15           0          14           0           0          15
Python 3.13.18
10 14 140 1 {'fail': 1.3, 'runs': 10, 'ne': 109628}
[1]   Done                    timeout 100 python3 sa.py $a $s 50
10 13 130 1 {'fail': 1.4, 'runs': 9, 'ne': 133271}
10 14 140 2 {'fail': 2.8, 'runs': 9, 'ne': 122336}
[2]   Done                    timeout 100 python3 sa.py $a $s 50
[5]   Done                    timeout 100 python3 sa.py $a $s 50
10 13 130 2 {'fail': 2.8, 'runs': 11, 'ne': 130536}
9 14 126 2 {'fail': 5.199999999999999, 'runs': 12, 'ne': 129727}
9 15 135 2 {'fail': 3.3, 'runs': 10, 'ne': 121725}
9 14 126 1 {'fail': 4.6, 'runs': 11, 'ne': 129826}
9 15 135 1 {'fail': 2.8, 'runs': 8, 'ne': 135342}
[3]   Done                    timeout 100 python3 sa.py $a $s 50
[4]   Done                    timeout 100 python3 sa.py $a $s 50
[6]   Done                    timeout 100 python3 sa.py $a $s 50
[7]-  Done                    timeout 100 python3 sa.py $a $s 50
[8]+  Done                    timeout 100 python3 sa.py $a $s 50

=== THINK


=== CALL Bash
cd /work; cat > build.py <<'E'
import json,zlib,base64,sys,math
from sa import ev
def build(W,H,ms,pl,chs,used,fn):
    P=W+2; en=[];wires=[];occ=set()
    def add(name,x,y,**k):
        en.append(dict(entity_number=len(en)+1,name=name,position={'x':x,'y':y},**k)); return len(en)
    def inf(x,y,item): add('infinity-chest',x+.5,y+.5,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":item,"count":1000,"mode":"exactly"}]})
    for x,y,t in ms: add('assembling-machine-2',x+1.5,y+1.5,recipe=['copper-cable','electronic-circuit'][t])
    ip=['copper-plate','iron-plate']
    chest={(x,y):k for x,y,k in chs}; need=set()
    for c,s,dd in used:
        x,y=c%P-1,c//P-1
        dx,dy={-P:(0,-1),P:(0,1),-1:(-1,0),1:(1,0)}[dd]   # machine side
        kind=s%3; t=ms[s//3][2]
        if kind==0: px,py,ch=-dx,-dy,t
        else: px,py,ch=dx,dy,(2 if kind==1 else None)
        add('fast-inserter',x+.5,y+.5,direction={(0,-1):0,(1,0):4,(0,1):8,(-1,0):12}[px,py])
        if ch is not None:
            q=(x-dx,y-dy)
            if q in chest: assert chest[q]==ch
            need.add((q,ch))
    for (x,y),k in need:
        occ.add((x,y))
        if k<2: inf(x,y,ip[k])
        else: add('steel-chest',x+.5,y+.5)
    ids=[add('substation' if s==2 else 'medium-electric-pole',x+s/2,y+s/2) for x,y,s in pl]
    c=lambda p:(p[0]+p[2]/2,p[1]+p[2]/2)
    seen=[0]
    while len(seen)<len(pl):
        for a in seen:
            for b in range(len(pl)):
                if b not in seen and math.dist(c(pl[a]),c(pl[b]))<=9: seen.append(b);wires.append([ids[a],5,ids[b],5])
    done=False
    for ex in range(-3,W+2):
        for ey in range(-3,H+2):
            if done or (ex+1>=0 and ex<W and ey+1>=0 and ey<H): continue
            if {(ex,ey),(ex+1,ey),(ex,ey+1),(ex+1,ey+1)}&occ: continue
            if any((x-3<=ex+1 and ex<=x+3 and y-3<=ey+1 and ey<=y+3) if s==1 else (x-8<=ex+1 and ex<=x+9 and y-8<=ey+1 and ey<=y+9) for x,y,s in pl):
                add('electric-energy-interface',ex+1,ey+1); done=True
    assert done
    bp={"blueprint":{"item":"blueprint","version":562949954207746,"entities":en,"wires":wires}}
    open(fn,'w').write("0"+base64.b64encode(zlib.compress(json.dumps(bp).encode(),9)).decode())
if __name__=='__main__':
    r=json.load(open(sys.argv[1])); build(r['W'],r['H'],r['ms'],r['poles'],r['chests'],r['used'],sys.argv[2])
E
cat > hand.py <<'E'
from sa import *; from build import build
W,H=10,14
m=[(0,0,0),(3,0,0),(6,0,0),(1,4,1),(5,4,1)]; c=[(0,4,0),(4,4,0),(9,4,1),(9,5,2)]
ms=m+[(x,11-y,t) for x,y,t in m]; ch=c+[(x,13-y,t) for x,y,t in c]
E,ok,pl,cs=ev(W,H,ms,[(8,6,2)],ch,True); print(E,bool(ok),ok and ok[0])
build(W,H,ms,pl,cs,[(c,s,a[1]) for c,(s,a) in ok[1].items()],'h140.txt')
E
python3 hand.py && fsim h140.txt & 
for a in "10 13 11" "9 14 12" "10 12 13"; do timeout 70 python3 sa.py $a 55 & done; wait

=== RESULT
0 True 18.0
10 13 130 11 {'fail': 3.9, 'runs': 7, 'ne': 135345}
10 12 120 13 {'fail': 8.799999999999999, 'runs': 14, 'ne': 162611}
9 14 126 12 {'fail': 4.6, 'runs': 12, 'ne': 153619}
PASS  circuits_6
  electronic-circuit: 6.0/s delivered, target 6/s (first arrival 2 s)
  machines assembling-machine-2 / copper-cable: {'working': 6}
  machines assembling-machine-2 / electronic-circuit: {'working': 4}
  footprint 10x14 = 140 tiles, 10 machines, 52 entities
[1]   Done                    python3 hand.py && fsim h140.txt
[2]   Done                    timeout 70 python3 sa.py $a 55
[3]-  Done                    timeout 70 python3 sa.py $a 55
[4]+  Done                    timeout 70 python3 sa.py $a 55

=== THINK


=== CALL Bash
cd /work; cp h140.txt blueprint.txt
cat > patch.py <<'E'
s=open('sa.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r("chests,full=False):","chests,full=False,half=False):")
r("    links=[0]*n; lk={}\n    for y in range(H):","    links=[0]*n; lk={}\n    N0=n\n    if half: n=n//2; ov/=2; un/=2\n    for y in range((H+1)//2 if half else H):")
r("i=p-1\n","i=(p-1)%n\n")
r("links[q-1]+=1; lk[c,dd]=(i,q-1)","j=(q-1)%n; links[j]+=1; lk[c,dd]=(i,j)")
r("for i,m in enumerate(ms):\n        if m[2]: slots","for i,m in enumerate(ms[:n]):\n        if m[2]: slots")
r("    ok=False\n    if ov==0","    ok=False\n    if half: return E,(ov==0 and mw==0 and un==0 and mis<=1),pl,chs\n    if ov==0")
r("rnd.choice([0,1,1,2,3])","rnd.choice([1,1,3]) if rnd.random()<.85 else 0")
r("def E(S):","def E(S,fin=False):")
r("S[2]+[ref(o,1) for o in S[2]])","S[2]+[ref(o,1) for o in S[2]],False,not fin)")
r("N=12000 if half else 25000","N=NIT if half else 2*NIT")
r("            if res[1]:\n","            if res[1] and half: res=E(S2,True)\n            if res[1]:\n")
r("R=2.3\n","R=2.3\nNIT=40000\n")
open('sa.py','w').write(s)
E
python3 patch.py
for a in "10 14 21" "14 9 22" "13 10 23" "10 13 24"; do timeout 75 python3 sa.py $a 45 & done; wait

=== RESULT
14 9 126 22 {'fail': 2.8, 'runs': 5, 'ne': 221067}
13 10 130 23 {'fail': 0.7, 'runs': 8, 'ne': 288739}
10 13 130 24 {'fail': 0.7, 'runs': 7, 'ne': 253467}
10 14 140 21 {'fail': 0.7, 'runs': 7, 'ne': 294290}
[1]   Done                    timeout 75 python3 sa.py $a 45
[2]   Done                    timeout 75 python3 sa.py $a 45
[3]-  Done                    timeout 75 python3 sa.py $a 45
[4]+  Done                    timeout 75 python3 sa.py $a 45

=== THINK


=== TEXT
I have a 10x14 (140-tile) design saved that passes at 6.0/s, down from 770 tiles for the first one. I'm now running a search for smaller layouts.

=== CALL Bash
cd /work; for a in "11 12 34" "14 9 32" "13 10 33" "10 13 31"; do timeout 170 python3 sa.py $a 110 & done 2>/dev/null; wait; ls sol*

=== RESULT
Exit code 2
13 10 130 33 {'fail': 0.7, 'runs': 11, 'ne': 434417}
11 12 132 34 {'fail': 1.7, 'runs': 9, 'ne': 403353}
[1]   Done                    timeout 170 python3 sa.py $a 110
[3]-  Done                    timeout 170 python3 sa.py $a 110
10 13 130 31 {'fail': 0.7, 'runs': 10, 'ne': 432116}
14 9 126 32 {'fail': 2.6999999999999997, 'runs': 11, 'ne': 438199}
[2]-  Done                    timeout 170 python3 sa.py $a 110
[4]+  Done                    timeout 170 python3 sa.py $a 110
ls: cannot access 'sol*': No such file or directory

=== THINK


=== CALL Bash
cd /work; cat > p2.py <<'E'
s=open('sa.py').read()
s=s.replace("fail=best,","fail=best,bs=bs,")
s=s.replace("    print(W,H,W*H,s,{","""    if 'bs' in r:
        (M,Pl,C),sym=r['bs']
        def ref(o,z): return (W-z-o[0] if sym in(1,2) else o[0], H-z-o[1] if sym in(1,3) else o[1], o[2])
        g=[['.']*W for _ in range(H)]
        def put(o,z,ch):
            for a in range(z):
                for b in range(z):
                    q=g[o[1]+a][o[0]+b]; g[o[1]+a][o[0]+b]=ch if q=='.' else '#' if z==3 else q
        for i,o in enumerate(M):
            put(o,3,('abcdefXYZW' if sym==0 else 'abcXY')[i])
            if sym: put(ref(o,3),3,'ABCUV'[i])
        for o in Pl:
            put(o,o[2],'*')
            if sym and o[2]==1: put(ref(o,1),1,'*')
        for o in C:
            put(o,1,'cis'[o[2]].replace('c','$').replace('i','%').replace('s','&'))
            if sym: put(ref(o,1),1,'$%&'[o[2]])
        print('sym',sym); print('\\n'.join(map(''.join,g)))
    print(W,H,W*H,s,{""")
open('sa.py','w').write(s)
E
python3 p2.py
python3 - <<'E'
from sa import *
W,H=10,14
m=[(0,0,0),(3,0,0),(6,0,0),(1,4,1),(5,4,1)]; c=[(0,4,0),(4,4,0),(9,4,1),(9,5,2)]
ms=m+[(x,11-y,t) for x,y,t in m]; ch=c+[(x,13-y,t) for x,y,t in c]
print(ev(W,H,ms,[(8,6,2)],ch,False,True)[:2])
E
i=40; for a in "10 13" "13 10" "10 13" "9 14"; do i=$((i+1)); timeout 80 python3 sa.py $a $i 50 >o$i & done; wait; cat o4?

=== RESULT
(0.0, True)
[1]   Done                    timeout 80 python3 sa.py $a $i 50 > o$i
[2]   Done                    timeout 80 python3 sa.py $a $i 50 > o$i
[3]-  Done                    timeout 80 python3 sa.py $a $i 50 > o$i
[4]+  Done                    timeout 80 python3 sa.py $a $i 50 > o$i
sym 1
..$.bbbccc
XXX.bbbccc
XXX.bbbccc
XX#aa.$...
**aaa.YYY$
**aaa.YYY.
.VVV..YYY.
.VVV.AAA..
$VVV.AAA..
...$.AA#UU
CCCBBB.UUU
CCCBBB.UUU
CCCBBB.$..
10 13 130 41 {'fail': 0.7, 'runs': 4, 'ne': 180767}
sym 1
AAA.$...$.BBB
AAA...VVV.BBB
AAAcccVVV.BBB
...cccVVVXXX.
.UU#cc...XXX.
.UUU...CC#XX.
.UUUYYYCCC...
bbb.YYYCCCaaa
bbb.YYY**.aaa
bbb.$..**.aaa
13 10 130 42 {'fail': 0.7, 'runs': 6, 'ne': 217583}
sym 1
....bbb...
YYY.bbbCCC
YYY.bbbCCC
YY#aa..CCC
..aaa.$...
.X##a.UUU.
.XXX..UUU.
.XXX.A##U.
...**AAA..
ccc**AA#VV
cccBBB.VVV
cccBBB.VVV
...BBB....
10 13 130 43 {'fail': 3.0999999999999996, 'runs': 4, 'ne': 182106}
sym 1
aa#cc....
aa#cc.XXX
aa#cc.XXX
...*.*XXX
$VVV$BBB.
.VVV.BBB.
.VVV.BBB.
.bbb.YYY.
.bbb.YYY.
.bbb$YYY$
UUU*.*...
UUU.CC#AA
UUU.CC#AA
....CC#AA
9 14 126 44 {'fail': 2.0999999999999996, 'runs': 4, 'ne': 184240}

=== THINK


=== CALL Bash
cd /work; sed -i 's/E=ov\*0.7+/E=ov*OW+/; s/^NIT=40000/NIT=30000\nOW=1.0/; s/T=0.9\*(0.12\/0.9)/T=0.7*(0.16\/0.7)/' sa.py; grep -n "OW\|T=0" sa.py
i=50; for a in "10 13" "13 10" "12 11" "10 13"; do i=$((i+1)); timeout 160 python3 sa.py $a $i 110 >o$i & done; wait; cat o5?; ls sol*

=== RESULT
Exit code 2
4:OW=1.0
81:    E=ov*OW+mis+0.3*mw+un+0.5*short
152:            T=0.7*(0.16/0.7)**(it/N)
[1]   Done                    timeout 160 python3 sa.py $a $i 110 > o$i
[2]   Done                    timeout 160 python3 sa.py $a $i 110 > o$i
[3]-  Done                    timeout 160 python3 sa.py $a $i 110 > o$i
[4]+  Done                    timeout 160 python3 sa.py $a $i 110 > o$i
sym 1
AAA....BBB
AAA.VVVBBB
AAA.VVVBBB
..cc#VV...
$.ccc.UUU$
..ccc.UUU.
.XXX..UUU.
.XXX.CCC**
$XXX.CCC**
...YY#CC..
bbbYYY.aaa
bbbYYY.aaa
bbb....aaa
10 13 130 51 {'fail': 1.0, 'runs': 14, 'ne': 402096}
sym 1
AAA.$...$.bbb
AAA...YYY.bbb
AAAcccYYY.bbb
...cccYYYUUU.
.XX#cc...UUU.
.XXX...CC#UU.
.XXXVVVCCC...
BBB.VVVCCCaaa
BBB.VVV.**aaa
BBB.$...**aaa
13 10 130 52 {'fail': 1.0, 'runs': 14, 'ne': 405031}
sym 1
....$.CCC...
..UUU.CCCVVV
..UUU.CCCVVV
aa#UU.BBBVVV
aaa.$.BBB...
aaabbbBBBAAA
...bbb.$.AAA
YYYbbb.XX#AA
YYYccc.XXX**
YYYccc.XXX**
...ccc.$....
12 11 132 53 {'fail': 2.0, 'runs': 9, 'ne': 328419}
sym 1
ccc....aaa
cccYYY.aaa
cccYYY.aaa
...YY#bb..
$XXX.bbb.$
.XXX.bbb..
.XXX..UUU.
..BBB.UUU.
**BBB.UUU$
**BB#VV...
AAA.VVVCCC
AAA.VVVCCC
AAA....CCC
10 13 130 54 {'fail': 1.0, 'runs': 13, 'ne': 401821}
ls: cannot access 'sol*': No such file or directory

=== THINK


=== CALL Bash
cd /work; date; ls -l --time-sync line.fgr 2>/dev/null; stat -c '%y' line.fgr
cat > p3.py <<'E'
s=open('sa.py').read()
a="        if time.time()-t0>tl: break\n"
assert a in s
s=s.replace(a,"""        if half and cur<=3 and time.time()-t0<tl:
            # break symmetry, refine
            B=[S[0]+[ref(o,3) for o in S[0]], S[1]+([] if sub else [ref(o,1) for o in S[1]]), S[2]+[ref(o,1) for o in S[2]]]
            half=False; e0=cur
            S=B; cur=E(S)[0]; N=24000
            for it in range(N):
                T=0.5*(0.14/0.5)**(it/N)
                r=rnd.random(); k=0 if r<.65 else 1 if r<.8 else 2
                i=rnd.randrange(len(S[k])); o=S[k][i]; sz=3 if k==0 else o[2] if k==1 else 1
                q=rnd.random(); A=list(S[k])
                if q<.7:
                    d=rnd.choice(((1,0),(-1,0),(0,1),(0,-1)))
                    nx,ny=o[0]+d[0],o[1]+d[1]
                    if not(0<=nx<=W-sz and 0<=ny<=H-sz): continue
                    A[i]=(nx,ny,o[2])
                    if k==0 and q<.3:   # push whatever it now touches/overlaps
                        for j,b in enumerate(A):
                            if j!=i and abs(b[0]-nx)<3 and abs(b[1]-ny)<3:
                                A[j]=(min(W-3,max(0,b[0]+d[0])),min(H-3,max(0,b[1]+d[1])),b[2])
                elif q<.85 or k: A[i]=rm(o[2]) if k==0 else rp() if k==1 else rc()
                else:
                    j=rnd.randrange(len(A)); A[i]=(A[j][0],A[j][1],o[2]); A[j]=(o[0],o[1],A[j][2])
                S2=list(S);S2[k]=A
                res=E(S2);ne+=1
                if res[1]:
                    return dict(W=W,H=H,ms=S2[0],poles=res[2],chests=res[3],fl=res[1][0],used=[(c,s,a[1]) for c,(s,a) in res[1][1].items()],t=time.time()-t0)
                e=res[0]
                if e<=cur or rnd.random()<math.exp((cur-e)/T): S,cur=S2,e
                if e<best: best=e;bs=(S2,0)
            print('ref',e0,cur)
        if time.time()-t0>tl: break
""")
s=s.replace("rnd.choice([1,1,3]) if rnd.random()<.85 else 0","rnd.choice([1,1,3])")
s=s.replace("NIT=30000","NIT=20000")
s=s.replace("'abcdefXYZW' if sym==0 else 'abcXY')[i]","'?'*10 if 0 else ('cX'[o[2]] if sym==0 else 'abcXY'[i]))")
open('sa.py','w').write(s)
E
python3 p3.py
i=60; for a in "10 13" "13 10" "9 15" "11 12"; do i=$((i+1)); timeout 160 python3 sa.py $a $i 100 >o$i 2>&1 & done; wait; cat o6?; ls sol*

=== RESULT
Exit code 2
Tue Dec 22 06:25:15 UTC 2026
2026-12-22 06:13:19.655598403 +0000
[1]   Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
[2]   Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
[3]-  Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
[4]+  Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
ref 2.6 7.9
ref 1.3 7.2
ref 2.3 2.3
ref 1.0 4.6
ref 2.6 7.9
sym 1
BBB....AAA
BBBXXX.AAA
BBBXXX.AAA
...XX#cc..
$YYY.ccc.$
.YYY.ccc..
.YYY..VVV.
**CCC.VVV.
**CCC.VVV$
..CC#UU...
aaa.UUUbbb
aaa.UUUbbb
aaa....bbb
10 13 130 61 {'fail': 1.0, 'runs': 14, 'ne': 356462}
ref 2.0 3.3
ref 1.0 3.3
ref 2.3 6.6
ref 1.0 8.3
ref 2.3 5.9
ref 2.3 5.6
sym 1
aaa.$...$.CCC
aaa.YYY...CCC
aaa.YYYbbbCCC
.XXXYYYbbb...
.XXX...bb#UU.
.XX#BB...UUU.
...BBBVVVUUU.
cccBBBVVV.AAA
ccc.**VVV.AAA
ccc.**..$.AAA
13 10 130 62 {'fail': 1.0, 'runs': 15, 'ne': 395028}
ref 2.0 6.3
ref 2.0 4.0
ref 2.3 6.3
ref 2.0 4.0
ref 2.0 4.0
ref 2.0 5.0
ref 2.3 4.0
sym 1
..$.AAA..
YYY.AA#BB
YYY.AA#BB
YYY.**BBB
.ccc**...
.ccc.UUU.
.ccc.UUU.
.XXX.UUU.
.XXX.CCC.
.XXX.CCC.
.....CCC.
bbb...VVV
bb#aa.VVV
bb#aa.VVV
..aaa.$..
9 15 135 63 {'fail': 2.0, 'runs': 10, 'ne': 338071}
ref 2.0 3.3
ref 2.0 3.3
ref 2.0 4.0
ref 2.6 3.3
sym 1
.XXXccc....
.XXXccc.YYY
.XXXccc.YYY
.....BBBYYY
aaa.$BBB...
aaa..BBBAAA
aaabbb**AAA
...bbb**AAA
VVVbbb.....
VVV.CCCUUU.
VVV.CCCUUU.
....CCCUUU.
11 12 132 64 {'fail': 2.0, 'runs': 16, 'ne': 378285}
ls: cannot access 'sol*': No such file or directory

=== THINK


=== CALL Bash
cd /work
cat > p4.py <<'E'
s=open('sa.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b,1)
r("half and cur<=3","half and cur<=1.3")
r("T=0.5*(0.14/0.5)","T=0.28*(0.12/0.28)")
r("            elif q<.85 or k: A[i]","""                if k==0 and q<.35:
                    # push: symmetric copies included through index i>=5
                    for j,b in enumerate(A):
                        if j==i: continue
                        if abs(b[0]-nx)<3 and abs(b[1]-ny)<3:
                            A[j]=(min(W-3,max(0,b[0]+d[0])),min(H-3,max(0,b[1]+d[1])),b[2])
                        else:
                            c=ref(b,3)
                            if abs(c[0]-nx)<3 and abs(c[1]-ny)<3:
                                c=(min(W-3,max(0,c[0]+d[0])),min(H-3,max(0,c[1]+d[1])),c[2]); A[j]=ref(c,3)
            elif q<.85 or k: A[i]""")
r("        cur=E(S)[0]; N=","        global OW; OW=rnd.choice([.5,.7,1.]); NIT=rnd.choice([15000,30000,60000])\n        cur=E(S)[0]; N=")
r("print('ref',e0,cur)","print('ref',e0,cur,OW,NIT)")
open('sa.py','w').write(s)
E
python3 p4.py
i=70; for a in "10 13" "13 10" "15 9" "12 11"; do i=$((i+1)); timeout 160 python3 sa.py $a $i 100 >o$i 2>&1 & done; wait; cat o7?; ls sol*; date

=== RESULT
[1]   Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
[4]+  Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
[2]-  Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
[3]+  Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
ref 0.7 1.4 0.7 60000
sym 1
BBB...*aaa
BBB.YYYaaa
BBB.YYYaaa
..CC#YY...
$.CCC.XXX$
.*CCC.XXX.
.UUU..XXX.
.UUU.ccc*.
$UUU.ccc.$
...VV#cc..
AAAVVV.bbb
AAAVVV.bbb
AAA*...bbb
10 13 130 71 {'fail': 0.7, 'runs': 10, 'ne': 290081}
sym 1
bbb.$...$.AAA
bbb.VVV*..AAA
bbb.VVVcccAAA
*XXXVVVccc...
.XXX...cc#UU.
.XX#CC...UUU.
...CCCYYYUUU*
aaaCCCYYY.BBB
aaa..*YYY.BBB
aaa.$...$.BBB
13 10 130 72 {'fail': 1.0, 'runs': 9, 'ne': 325540}
ref 1.0 3.5 0.5 15000
sym 1
.....$.CCC.....
bbbUUU.CC#AAYYY
bbbUUU.CC#AAYYY
bbbUUU**.AAAYYY
......**.......
VVVaaa...XXXBBB
VVVaa#cc.XXXBBB
VVVaa#cc.XXXBBB
.....ccc.$.....
15 9 135 73 {'fail': 1.0, 'runs': 8, 'ne': 299853}
ref 1.3 2.6 0.7 60000
sym 1
.YYY....UUU*
.YYY.CCCUUU.
$YYY.CCCUUU.
..*..CCC....
BBBaaaAAAbbb
BBBaaaAAAbbb
BBBaaaAAAbbb
....ccc..*..
.XXXccc.VVV$
.XXXccc.VVV.
*XXX....VVV.
12 11 132 74 {'fail': 1.3, 'runs': 8, 'ne': 296583}
ls: cannot access 'sol*': No such file or directory
Tue Dec 22 06:28:59 UTC 2026

=== THINK


=== CALL Bash
cd /work
cat > p5.py <<'E'
s=open('sa.py').read()
def r(a,b,n=1):
    global s
    assert a in s,a; s=s.replace(a,b)
r("full=False,half=False):","full=False,half=False,lim=1e9):")
r("    cov=[]\n","    if (ov*OW/2 if half else ov*OW)>lim: return 1e9,False,0,0\n    cov=[]\n")
r("    slots=[]\n","    if ov*OW+un+.5*sum(max(0,2-links[i]) for i in range(n) if ms[i][2])+sum(1.3 for i in range(n) if not adj[3*i])>lim: return 1e9,False,0,0\n    slots=[]\n")
r("def E(S,fin=False):","def E(S,fin=False,lim=1e9):")
r("return ev(W,H,*S)","return ev(W,H,*S,False,False,lim)")
r("False,not fin)","False,not fin,lim)")
r("res=E(S2);ne+=1","lim=cur-T*math.log(1-rnd.random()); res=E(S2,False,lim);ne+=1")
r("if e<=cur or rnd.random()<math.exp((cur-e)/T):","if e<=lim:")
r("if e<best: best=e;","if e<best and res[2]!=0: best=e;")
r("[15000,30000,60000]","[40000,80000,150000]")
open('sa.py','w').write(s)
E
python3 p5.py
i=80; for a in "10 13" "13 10" "12 11" "9 15"; do i=$((i+1)); timeout 160 python3 sa.py $a $i 100 >o$i 2>&1 & done; wait; cat o8?; ls sol*; date

=== RESULT
[1]   Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
[2]   Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
[3]-  Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
[4]+  Done                    timeout 160 python3 sa.py $a $i 100 > o$i 2>&1
sym 3
.ccc......
.cc#aa.YYY
.cc#aa.YYY
*..aaa*YYY
.XXX.BBB..
.XXX.BBB..
.###.###.$
.UUU.bbb..
.UUU.bbb..
*..AAA*VVV
.CC#AA.VVV
.CC#AA.VVV
.CCC......
10 13 130 81 {'fail': 2.5, 'runs': 5, 'ne': 356462}
sym 1
ccc*....$VVV.
ccc.XXX..VVV.
ccc.XX#aaVVV.
.BBBXX#aa.*..
$BBB..aaabbb.
.BBBAAA..bbb$
..*.AA#UUbbb.
.YYYAA#UU.CCC
.YYY..UUU.CCC
.YYY$....*CCC
13 10 130 82 {'fail': 1.4, 'runs': 6, 'ne': 387896}
ref 1.0 3.5 0.5 150000
sym 1
CCC......AAA
CCCVVV.$.AAA
CCCVVV...AAA
...VVVbbb...
$UUU..bb#XX.
.UU#BBbb#XX.
.UU#BB..XXX$
...BBBYYY...
aaa**.YYYccc
aaa**.YYYccc
aaa......ccc
12 11 132 83 {'fail': 1.0, 'runs': 5, 'ne': 447185}
sym 1
.bbb.XXX.
.bbb.XXX.
.bbb.XXX.
.VVV.CCC.
.VVV.CCC.
$VVV.C##a
...**.aaa
AAA**.aaa
AAA......
A##c.YYY$
.ccc.YYY.
.ccc.YYY.
.UUU.BBB.
.UUU.BBB.
.UUU.BBB.
9 15 135 84 {'fail': 1.4, 'runs': 4, 'ne': 449679}
ls: cannot access 'sol*': No such file or directory
Tue Dec 22 06:31:20 UTC 2026

=== THINK


=== TEXT
A 130-tile layout keeps missing by a single tile of overlap. I'll give the search one more round with new seeds, then finalise.

=== CALL Bash
cd /work
sed -i 's/\[40000,80000,150000\]/[20000,30000,45000]/; s/rnd.choice(\[1,1,3\])/rnd.choice([1,1,1,3])/' sa.py
i=90; for a in "10 13" "13 10" "15 9" "11 12"; do i=$((i+1)); timeout 290 python3 sa.py $a $i 240 >o$i 2>&1 & done; wait; cat o9?; ls sol*; date

=== RESULT
[1]   Done                    timeout 290 python3 sa.py $a $i 240 > o$i 2>&1
[3]-  Done                    timeout 290 python3 sa.py $a $i 240 > o$i 2>&1
[4]+  Done                    timeout 290 python3 sa.py $a $i 240 > o$i 2>&1
[2]+  Done                    timeout 290 python3 sa.py $a $i 240 > o$i 2>&1
ref 1.0 2.8 0.5 20000
ref 0.5 4.0 0.5 20000
ref 0.5 2.8 0.5 20000
ref 1.3 5.9 0.7 45000
ref 1.0 2.0 1.0 20000
ref 0.7 1.4 0.7 45000
ref 0.7 1.4 0.7 20000
ref 1.3 5.1 0.5 30000
ref 1.3 7.2 0.7 20000
sym 1
AAA....bbb
AAAXXX.bbb
AAAXXX.bbb
...XX#CC..
$YYY.CCC.$
.YYY.CCC..
.YYY..VVV.
..ccc.VVV.
**ccc.VVV$
**cc#UU...
BBB.UUUaaa
BBB.UUUaaa
BBB....aaa
10 13 130 91 {'fail': 0.5, 'runs': 76, 'ne': 2428133}
ref 0.5 1.0 0.5 30000
ref 1.0 2.0 1.0 45000
ref 0.7 1.4 0.7 45000
ref 1.0 2.0 1.0 20000
ref 1.0 3.0 1.0 45000
ref 0.5 1.0 0.5 30000
sym 1
ccc.$...$.bbb
ccc..*VVV.bbb
cccaaaVVV.bbb
...aaaVVVUUU*
.XX#aa...UUU.
.XXX...AA#UU.
*XXXYYYAAA...
BBB.YYYAAACCC
BBB.YYY*..CCC
BBB.$...$.CCC
13 10 130 92 {'fail': 0.5, 'runs': 80, 'ne': 2443690}
ref 1.0 2.5 0.5 20000
ref 1.25 2.5 0.5 30000
ref 1.0 2.5 0.5 30000
ref 1.25 2.5 0.5 45000
ref 1.0 2.0 0.5 20000
sym 1
.......CCC.....
AAAVVV.CC#bbXXX
AAAVVV.CC#bbXXX
AAAVVV**.bbbXXX
......**$......
UUUBBB...YYYaaa
UUUBB#cc.YYYaaa
UUUBB#cc.YYYaaa
.....ccc.......
15 9 135 93 {'fail': 1.0, 'runs': 78, 'ne': 2409519}
ref 1.3 2.6 0.7 20000
ref 1.3 2.6 0.7 45000
ref 1.3 2.6 1.0 20000
ref 1.3 2.6 1.0 20000
ref 1.3 2.6 0.7 20000
ref 1.3 2.6 0.5 30000
ref 1.3 2.6 1.0 20000
ref 1.3 2.6 0.7 45000
sym 1
.UUU....aaa
.UUU.BBBaaa
.UUU.BBBaaa
.$.cc#BB...
...ccc.YYY$
.VV#cc.YYY.
.VVV.CC#YY.
$VVV.CCC**.
...bb#CC**.
AAAbbb.XXX.
AAAbbb.XXX.
AAA....XXX.
11 12 132 94 {'fail': 1.0, 'runs': 80, 'ne': 2508446}
ls: cannot access 'sol*': No such file or directory
Tue Dec 22 06:36:04 UTC 2026

=== THINK


=== CALL Bash
cd /work; cmp h140.txt blueprint.txt && fsim blueprint.txt

=== RESULT
PASS  circuits_6
  electronic-circuit: 6.0/s delivered, target 6/s (first arrival 2 s)
  machines assembling-machine-2 / copper-cable: {'working': 6}
  machines assembling-machine-2 / electronic-circuit: {'working': 4}
  footprint 10x14 = 140 tiles, 10 machines, 52 entities

=== TEXT
`/work/blueprint.txt` holds a design that passes the official judge. It delivers **6.0 electronic circuits/s** (target 6/s) in a **10×14 footprint, 140 tiles**.

- **Machines:** there are 6 copper-cable and 4 electronic-circuit assembling-machine-2, the fewest that can reach 6/s. The judge reports all 10 working.
- **Layout:** it is two copies of the same half, one a mirror image of the other. In each half, 3 cable machines pass cable straight to 2 circuit machines with fast inserters.
- **Power:** one substation covers the whole block.
- **No belts:** plates go from infinity-chests straight into the machines by inserter, and circuits go straight into steel chests. Your rules allow this and the judge reported no violations. If you use this in a normal game, you would need to add belts to those chest positions.

My first passing design, from the `fgr` compiler, was 55×14 (770 tiles). I also ran an automated search for layouts of 126 to 135 tiles. The closest attempts, at 130 tiles, still had machines overlapping by one tile. The search was not exhaustive, so a slightly smaller layout may still exist.
