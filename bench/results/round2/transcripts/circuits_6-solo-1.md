
=== CALL Bash
cd /work; ls -la; head -c 1500 gamedata.json; python3 -c "
import json;d=json.load(open('gamedata.json'))
def w(x,p,dep):
  if isinstance(x,dict):
    for k,v in x.items():
      if any(s in k for s in ['circuit','cable','assembling','inserter','belt','loader','pole','substation']) and dep<4: print(p+'/'+k,json.dumps(v)[:500])
      else: w(v,p+'/'+k,dep+1)
w(d,'',0)"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 22:47 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 22:47 gamedata.json
{"factorio_version": "2.0.76",
"entity": {
"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"},
"chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "v
[... shortened]

=== CALL Bash
cd /work; nproc; python3 -V; cat > s.py <<'E'
import random,math,sys,time,json,os
from multiprocessing import Process
FC,LC=2.3,1.19
TY='CCCCCCEEEE'
def run(W,H,seed,tlim):
    R=random.Random(seed); S=W+6
    pos=[(y+3)*S+x+3 for y in range(H) for x in range(W)]
    base=[-1]*(S*(H+6))
    for p in pos: base[p]=0
    off=[a*S+b for a in(-1,0,1) for b in(-1,0,1)]
    D=(1,-1,S,-S)
    ctr=[(y+3)*S+x+3 for y in range(1,H-1) for x in range(1,W-1)]; cs=set(ctr)
    def path(g,p,it):
        # shortest free path from p to outside; returns list p..edge
        if g[p]==it: return []
        if g[p]!=0: return None
        q=[p];pr={p:0}
        for u in q:
            for d in D:
                v=u+d
                if g[v]==-1:
                    o=[u]
                    while pr[u]: u=pr[u]; o.append(u)
                    return o[::-1]
                if g[v]==0 and v not in pr: pr[v]=u;q.append(v)
            if len(q)>14: break
        return None
    def ev(M,full=False):
        g=base[:]; ov=0
        for i,c in enumerate(M):
            for o in off:
                if g[c+o]: ov+=1
                else: g[c+o]=i+1
        cab={}; so=[[] for _ in range(10)]
        for t in pos:
            if g[t]: continue
            l=None
            for d in D:
                a=g[t+d]
                b=g[t-d]
                if a>0:
                    if b==-1: so[a-1].append((t,d))
                    elif b==0: so[a-1].append((t,d))
                    elif a<=6<b:
                        l=l or []; l.append((FC,a-1,b-7,t,d,1))
                a=g[t+2*d]
                if 0<a<=6:
                    b=g[t-2*d]
                    if b>6 and not(g[t+d]==a and g[t-d]==b):
                        l=l or []; l.append((LC,a-1,b-7,t,d,2))
            if l: cab[t]=l
        sv=[];un=0
        order=sorted([(len(so[i]),i,k) for i in range(10) for k in ((0,) if i<6 else (1,2))])
        for _,i,k in order:
            it=-2-k; best=None;bc=99
            for t,d in so[i]:
                if g[t]: continue
                c=1.0+(1.5 if t in cab else 0)
                if c>=bc: continue
                p=t-d; pl=[]
                if g[p]!=-1:
                    g[t]=-9
                    pl=path(g,p,it); g[t]=0
                    if pl is None: continue
                    for q in pl: c+=1+(1.5 if q in cab else 0)
                if c<bc: bc=c;best=(t,d,pl)
            if best is None: un+=1;continue
            t,d,pl=best
            g[t]=-9
            for q in pl:g[q]=it
            sv.append((i,k,t,d,pl))
        cap=[[0]*4 for _ in range(6)]; tot=[0]*4; ch=[]
        for t,l in sorted(cab.items(),key=lambda z:len(z[1])):
            if g[t]: continue
            b=min(l,key=lambda z:tot[z[2]]-z[0]+cap[z[1]][z[2]]*.5) if len(l)>1 else l[0]
            cap[b[1]][b[2]]+=b[0]; tot[b[2]]+=b[0]; ch.append(b)
        fl=flow(cap)
        e=ov*1.5+un*3+18-fl
        if full: return e,g,sv,ch,cap
        return e
    def flow(cap):
        best=99
        for m in range(16):
            s=18-4.5*bin(m).count('1')
            for r in cap:
                z=0
                for j in range(4):
                    if m>>j&1:z+=r[j]
                s+=z if z<3 else 3
            if s<best:best=s
        return best
    def fin(M):
        e,g,sv,ch,cap=ev(M,True)
        best=None
        for tr in range(30):
            c2=[r[:] for r in cap]; keep=[]
            R.shuffle(ch)
            l=sorted(ch,key=lambda b:b[0]) if tr%2 else ch[:]
            for b in l:
                c2[b[1]][b[2]]-=b[0]
                if flow(c2)<17.999: c2[b[1]][b[2]]+=b[0]; keep.append(b)
            occ={b[3] for b in keep}|{s[2] for s in sv}
            free=[p for p in pos if (g[p]==0 or g[p]==-9) and p not in occ]
            xy=lambda p:(p%S-3,p//S-3)
            boxes=[(xy(c)[0]-1,xy(c)[1]-1,xy(c)[0]+1,xy(c)[1]+1) for c in M]+[xy(p)*2 for p in occ]
            cov=[]
            for f in free:
                x,y=xy(f)
                cov.append((f,'m',sum(1<<k for k,b in enumerate(boxes) if b[0]<=x+3 and b[2]>=x-3 and b[1]<=y+3 and b[3]>=y-3)))
                if all(q in free for q in(f+1,f+S,f+S+1)):
                    cov.append((f,'s',sum(1<<k for k,b in enumerate(boxes) if b[0]<=x+9 and b[2]>=x-8 and b[1]<=y+9 and b[3]>=y-8)))
            al=(1<<len(boxes))-1
            sol=None
            for t in range(40):
                mask=0;use=[]
                while mask!=al and len(use)<6:
                    b=max(cov,key=lambda c:bin(c[2]&~mask).count('1')+R.random()*4*(t>0),default=None)
                    if not b or not b[2]&~mask:break
                    # connectivity
                    mask|=b[2];use.append(b)
                if mask==al:
                    P=[(xy(f),k) for f,k,_ in use]
                    if any(k=='s' for _,k in P) and len(P)>1: continue
                    conn={0};ch_=True;w=[]
                    while ch_:
                        ch_=False
                        for a in list(conn):
                            for b in range(len(P)):
                                if b not in conn and math.dist(P[a][0],P[b][0])<=9: conn.add(b);w.append((a,b));ch_=True
                    # near edge for interface: medium reaches 3 tiles, sub 8
                    ok=any(k=='s' and (x<8 or y<8 or x>W-10 or y>H-10) or k=='m' and (x<3 or y<3 or x>W-4 or y>H-4) for (x,y),k in P)
                    if len(conn)==len(P) and ok: sol=(P,w);break
            if sol:
                return dict(W=W,H=H,M=[xy(c) for c in M],
                 sv=[(i,k,xy(t),(1,0) if d==1 else (-1,0) if d==-1 else (0,1) if d==S else(0,-1),[xy(q) for q in pl]) for i,k,t,d,pl in sv],
                 cab=[(b[1],b[2]+6,xy(b[3]),(1,0) if b[4]==1 else (-1,0) if b[4]==-1 else (0,1) if b[4]==S else(0,-1),b[5]) for b in keep],P=sol[0],w=sol[1])
        return None
    t0=time.time();n=0;gb=99;zs=0
    while time.time()-t0<tlim:
        M=[R.choice(ctr) for _ in range(10)]
        e=ev(M);N=25000
        lb=e
        for it in range(N):
            T=2.0*(0.12**(it/N))
            M2=M[:];r=R.random();i=R.randrange(10)
            if r<.6: M2[i]+=R.choice(D)
            elif r<.7: M2[i]=R.choice(ctr)
            elif r<.8:
                j=R.randrange(10);M2[i],M2[j]=M2[j],M2[i]
                if (i<6)==(j<6):continue
            else:
                d=R.choice(D)
                a=set(R.sample(range(10),2)) if r<.9 else [k for k in range(10) if abs(M[k]-M[i])%S<2 or abs(M[k]//S-M[i]//S)<2 and r<.95]
                for k in a:M2[k]+=d
            if any(c not in cs for c in M2):continue
            e2=ev(M2);n+=1
            if e2<=e or R.random()<math.exp((e-e2)/T):
                M,e=M2,e2
                if e<lb:lb=e
                if e<0.01:
                    zs+=1
                    s=fin(M)
                    if s:
                        fn='sol_%d_%dx%d_%d.json'%(W*H,W,H,seed)
                        json.dump(s,open(fn,'w'));print('FOUND',fn,int(time.time()-t0),flush=True);return
        gb=min(gb,lb)
        print(W,H,seed,'restart best',round(lb,2),'glob',round(gb,2),'zeros',zs,'n',n,int(time.time()-t0),flush=True)
if __name__=='__main__':
    tl=float(sys.argv[1]);ps=[]
    for k,a in enumerate(sys.argv[2:]):
        w,h=map(int,a.split('x'))
        p=Process(target=run,args=(w,h,int(time.time())%10000*10+k,tl));p.start();ps.append(p)
    for p in ps:p.join()
E
timeout 100 python3 s.py 80 9x18 9x16 10x14 12x12

=== RESULT
4
Python 3.13.18
FOUND sol_144_12x12_97803.json 3
FOUND sol_162_9x18_97800.json 6
9 16 97801 restart best 0.62 glob 0.62 zeros 0 n 19447 7
10 14 97802 restart best 0.0 glob 0.0 zeros 28 n 19202 8
FOUND sol_144_9x16_97801.json 10
10 14 97802 restart best 0.31 glob 0.0 zeros 28 n 38506 13
FOUND sol_140_10x14_97802.json 17

=== CALL Bash
cd /work; timeout 70 python3 s.py 55 9x15 10x13 11x12 9x14; cat sol_140*

=== RESULT
10 13 98001 restart best 4.81 glob 4.81 zeros 0 n 19264 8
9 14 98003 restart best 3.62 glob 3.62 zeros 0 n 19278 8
11 12 98002 restart best 1.5 glob 1.5 zeros 0 n 19286 9
9 15 98000 restart best 0.0 glob 0.0 zeros 18 n 18982 11
9 14 98003 restart best 0.0 glob 0.0 zeros 2 n 38451 18
10 13 98001 restart best 3.0 glob 3.0 zeros 0 n 38456 19
11 12 98002 restart best 1.81 glob 1.5 zeros 0 n 38507 20
9 15 98000 restart best 1.81 glob 0.0 zeros 18 n 38271 22
9 14 98003 restart best 6.0 glob 0.0 zeros 2 n 57416 24
10 13 98001 restart best 3.0 glob 3.0 zeros 0 n 57488 26
11 12 98002 restart best 2.43 glob 1.5 zeros 0 n 57850 27
9 14 98003 restart best 3.0 glob 0.0 zeros 2 n 76316 30
9 15 98000 restart best 3.62 glob 0.0 zeros 18 n 57592 30
10 13 98001 restart best 2.51 glob 2.51 zeros 0 n 76551 31
11 12 98002 restart best 1.5 glob 1.5 zeros 0 n 77027 32
9 14 98003 restart best 6.31 glob 0.0 zeros 2 n 95580 35
10 13 98001 restart best 1.81 glob 1.81 zeros 0 n 95702 36
9 15 98000 restart best 0.0 glob 0.0 zeros 26 n 76893 36
11 12 98002 restart best 1.5 glob 1.5 zeros 0 n 96322 37
9 14 98003 restart best 3.0 glob 0.0 zeros 2 n 114287 40
10 13 98001 restart best 2.12 glob 1.81 zeros 0 n 114832 41
9 14 98003 restart best 3.0 glob 0.0 zeros 2 n 133097 46
11 12 98002 restart best 1.5 glob 1.5 zeros 0 n 115679 46
10 13 98001 restart best 3.0 glob 1.81 zeros 0 n 133998 50
9 14 98003 restart best 4.81 glob 0.0 zeros 2 n 152284 52
11 12 98002 restart best 1.5 glob 1.5 zeros 0 n 134999 54
10 13
[... shortened]

=== CALL Bash
cd /work; python3 - <<'E'
s=open('s.py').read()
s=s.replace("    def fin(M):\n","    def fin(M,NT=8):\n        mm=99\n").replace("for tr in range(30)","for tr in range(NT)").replace("for t in range(40)","for t in range(12)")
s=s.replace("                if mask==al:\n","                mm=min(mm,bin(al&~mask).count('1')+(len(use)>3)*2)\n                if mask==al:\n")
s=s.replace("if sol:\n                return dict(","if sol:\n                return 0,dict(").replace("        return None\n    t0","        return mm+1,None\n    t0")
s=s.replace("e2=ev(M2);n+=1\n","""e2=ev(M2);n+=1
            if e2<.01:
                zs+=1
                mm,s=fin(M2)
                if s:
                    fn='sol_%d_%dx%d_%d.json'%(W*H,W,H,seed)
                    json.dump(s,open(fn,'w'));print('FOUND',fn,int(time.time()-t0),flush=True);return
                e2=min(1.4,.25+.12*mm)
""")
a=s.index("                if e<0.01:\n                    zs");b=s.index("        gb=min")
s=s[:a]+s[b:]
open('s2.py','w').write(s)
E
(python3 s2.py 240 9x15 9x14 10x13 11x12 > l1.txt 2>&1) & sleep 50; grep FOUND l1.txt; tail -4 l1.txt

=== CALL Bash
cd /work; cat > build.py <<'E'
import json,sys,zlib,base64
# solution json -> blueprint; verify geometry & simulate
def build(s):
    W,H=s['W'],s['H'];E=[];X=[]
    dirn=lambda d:{(0,-1):0,(1,0):4,(0,1):8,(-1,0):12}[tuple(d)]
    def add(L,n,x,y,**k): e=dict(name=n,position={'x':x,'y':y},**k);L.append(e);return e
    for i,(x,y) in enumerate(s['M']):
        add(E,'assembling-machine-2',x+.5,y+.5,recipe='copper-cable' if i<6 else 'electronic-circuit')
    out=lambda x,y:not(0<=x<W and 0<=y<H)
    def inf(x,y,it):add(X,'infinity-chest',x+.5,y+.5,infinity_settings={'remove_unfiltered_items':True,'filters':[{'index':1,'name':it,'count':1000,'mode':'exactly'}]})
    belts={}
    def loader(x,y,dx,dy,it):  # x,y edge belt tile; dx,dy outward
        a=(x+dx+.5+dx*.5,y+dy+.5+dy*.5)
        cx,cy=x+3*dx,y+3*dy
        if it=='out': add(X,'loader',*a,type='input',direction=dirn((dx,dy)));add(X,'steel-chest',cx+.5,cy+.5)
        else: add(X,'loader',*a,type='output',direction=dirn((-dx,-dy)));inf(cx,cy,it)
    for i,k,t,d,pl in s['sv']:
        it=['copper-plate','iron-plate','out'][k]
        px,py=t[0]-d[0],t[1]-d[1]
        # d points from tile to machine
        idir=dirn(d) if k==2 else dirn((-d[0],-d[1]))
        add(E,'fast-inserter',t[0]+.5,t[1]+.5,direction=idir)
        if not pl:
            if out(px,py):
                if k==2: add(X,'steel-chest',px+.5,py+.5)
                else: inf(px,py,it)
            else: assert belts[px,py][0]==it
        else:
            x,y=pl[-1]
            od=[q for q in((1,0),(-1,0),(0,1),(0,-1)) if out(x+q[0],y+q[1])]
            st=(pl[-1][0]-pl[-2][0],pl[-1][1]-pl[-2][1]) if len(pl)>1 else None
            od.sort(key=lambda q:(q!=st, q!=(-d[0],-d[1])))
            o=od[0]
            loader(x,y,*o,it)
            for j,p in enumerate(pl):
                n=pl[j+1] if j+1<len(pl) else [x+o[0],y+o[1]]
                b=pl[j-1] if j else None
                if k==2: bd=(n[0]-p[0],n[1]-p[1])
                elif b: bd=(b[0]-p[0],b[1]-p[1])
                else: bd=(p[0]-n[0],p[1]-n[1])
                belts[tuple(p)]=(it,bd)
    for (x,y),(it,bd) in belts.items():
        add(E,'transport-belt',x+.5,y+.5,direction=dirn(bd))
        n=(x+bd[0],y+bd[1])
        if n in belts and (belts[n][0]!=it): print('SPILL?',x,y,it,belts[n])
    for c,m,t,d,l in s['cab']:
        add(E,'fast-inserter' if l==1 else 'long-handed-inserter',t[0]+.5,t[1]+.5,direction=dirn(d) if 0 else dirn(( -d[0],-d[1])) if src(s,t,d,l,c) else dirn(d))
    P=[]
    for (x,y),k in s['P']:
        P.append(add(E,'substation' if k=='s' else 'medium-electric-pole',*((x+1,y+1) if k=='s' else (x+.5,y+.5))))
    SZ={'assembling-machine-2':(3,3),'substation':(2,2),'electric-energy-interface':(2,2)}
    def tiles(e):
        n=e['name'];w,h=SZ.get(n,(1,1))
        if n=='loader': w,h=(1,2) if e['direction'] in(0,8) else (2,1)
        x,y=e['position']['x'],e['position']['y']
        return {(int(x-w/2+a+100)-100,int(y-h/2+b+100)-100) for a in range(w) for b in range(h)}
    occ={}
    for e in E+X:
        for t in tiles(e):
            assert t not in occ,(e,occ[t]); occ[t]=e
    for e in E: assert all(not out(*t) for t in tiles(e))
    for e in X: assert all(out(*t) for t in tiles(e)),e
    def cov(p,e):
        r=9 if p['name']=='substation' else 3.5
        x,y=p['position'].values()
        return any(abs(a+.5-x)<r+.5 and abs(b+.5-y)<r+.5 for a,b in tiles(e))
    for e in E:
        if 'inserter' in e['name'] or 'assem' in e['name']: assert any(cov(p,e) for p in P),e
    done=False
    for g in range(1,5):
        for x in range(-g-3,W+g+3):
            for y in range(-g-3,H+g+3):
                e=dict(name='electric-energy-interface',position={'x':x,'y':y})
                T=tiles(e)
                if not done and all(out(*t) and t not in occ for t in T) and any(cov(p,e) for p in P): X.append(e);done=True
    assert done
    ents=E+X
    for i,e in enumerate(ents):e['entity_number']=i+1
    wires=[[P[a]['entity_number'],5,P[b]['entity_number'],5] for a,b in s['w']]
    xs=[t for e in E for t in tiles(e)]
    print('bbox',max(a for a,_ in xs)-min(a for a,_ in xs)+1,max(b for _,b in xs)-min(b for _,b in xs)+1,'ents',len(E),'poles',s['P'])
    G=[['.']*W for _ in range(H)]
    for e in E:
        for x,y in tiles(e):
            n=e['name'];a='^>v<'[e.get('direction',0)//4]
            G[y][x]={'a':'C' if e.get('recipe')=='copper-cable' else 'E','t':'b','f':a,'l':'L','s':'P','m':'P'}[n[0]]
    print('\n'.join(map(''.join,G)))
    return ents,wires
def src(s,t,d,l,c):
    # is machine c on the +d side?
    x,y=s['M'][c];q=(t[0]+l*d[0],t[1]+l*d[1]);r= abs(q[0]-x)<2 and abs(q[1]-y)<2
    # returned True => pickup on -d side
    return not r
def enc(ents,wires):
    j={'blueprint':{'item':'blueprint','version':562949954207746,'entities':ents,'wires':wires}}
    return '0'+base64.b64encode(zlib.compress(json.dumps(j,separators=(',',':')).encode(),9)).decode()
D4={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
def sim(ents,slack=1):
    """tick sim working only from the entity list. belts: each belt net = instant supply w/ delay ignored; sinks absorb"""
    at={};M=[];I=[]
    for e in ents:
        x,y=e['position']['x'],e['position']['y'];n=e['name']
        if n[0]=='a':
            m=dict(r=e['recipe'],i={},o=0,p=0,on=False);M.append(m)
            for a in(-1,0,1):
                for b in(-1,0,1):at[int(x-.5)+a,int(y-.5)+b]=m
        elif n in('infinity-chest','steel-chest','transport-belt'): at[x-.5,y-.5]=e
    ld={}
    for e in ents:
        if e['name']=='loader':
            x,y=e['position']['x'],e['position']['y'];d=D4[e['direction']]
            for z in(.5,-.5): ld[x-.5+z*d[0],y-.5+z*d[1]]=e
    def trace(p,rev):  # follow belt net to resolve item/sink
        seen=set()
        q=[p]
        for u in q:
            e=at.get(u) if u not in ld else ld[u]
            if e is None:continue
            if e['name']=='loader':
                d=D4[e['direction']];sg=-1 if rev else 1
                a=u
                for _ in range(3):
                    if a in at and a not in ld:return at[a]
                    a=(a[0]+sg*d[0],a[1]+sg*d[1])
                continue
            if e['name']!='transport-belt':return e
            if u in seen:continue
            seen.add(u)
            if rev:
                for d in D4.values():
                    v=(u[0]-d[0],u[1]-d[1]);f=ld.get(v) or at.get(v)
                    if f and 'direction' in f and D4[f['direction']]==d:q.append(v)
            else:
                d=D4[e['direction']];q.append((u[0]+d[0],u[1]+d[1]))
        raise Exception('belt unresolved %s'%(p,))
    for e in ents:
        if 'inserter' in e['name']:
            l=2 if e['name'][0]=='l' else 1;d=D4[e['direction']]
            x,y=e['position']['x']-.5,e['position']['y']-.5
            a=(x+l*d[0],y+l*d[1]);b=(x-l*d[0],y-l*d[1])
            A,B=at[a],at[b]
            ex=0
            if A.get('name')=='transport-belt':A=trace(a,True);ex=3
            if B.get('name')=='transport-belt':B=trace(b,False)
            I.append(dict(a=A,b=B,h=None,t=0,s=0,c=(25 if l==2 else 13)+slack,ex=ex))
    ING={'copper-cable':{'copper-plate':1},'electronic-circuit':{'iron-plate':1,'copper-cable':3}}
    tot=0
    for T in range(54000):
        for m in M:
            g=ING[m['r']]
            if m['on']:
                m['p']+=1
                if m['p']>=40: m['o']+=2 if m['r']=='copper-cable' else 1;m['on']=False
            if not m['on'] and m['o']<(20 if m['r']=='copper-cable' else 10) and all(m['i'].get(k,0)>=v for k,v in g.items()):
                for k,v in g.items():m['i'][k]-=v
                m['on']=True;m['p']=0
        for i in I:
            if i['t']>0:i['t']-=1;continue
            A,B=i['a'],i['b']
            if i['h'] is None:
                if 'r' in A:
                    if A['o']<1:continue
                    it=A['r']
                else:
                    assert A['name']=='infinity-chest',A
                    it=A['infinity_settings']['filters'][0]['name']
                if 'r' in B:
                    g=ING[B['r']];assert it in g,(it,B['r'])
                    if B['i'].get(it,0)>=g[it]*3:continue   # conservative buffer cap
                else: assert B['name']=='steel-chest' and it=='electronic-circuit'
                if 'r' in A:A['o']-=1
                i['h']=it;i['t']=i['c']-1+i['ex']
            else:
                if 'r' in B:B['i'][i['h']]=B['i'].get(i['h'],0)+1
                elif T>=36000:tot+=1
                i['h']=None;i['t']=i['c']-1
    return tot/300
if __name__=='__main__':
    s=json.load(open(sys.argv[1]));e,w=build(s)
    for sl in(0,1): print('rate slack',sl,sim(e,sl))
    if len(sys.argv)>2: open('blueprint.txt','w').write(enc(e,w));print('saved')
E
python3 build.py sol_144_9x16*.json save; python3 build.py sol_140*.json save; ls sol*; grep FOUND l1.txt

=== RESULT
9 14 98781 restart best 7.01 glob 3.0 zeros 0 n 152202 41
9 15 98780 restart best 0.62 glob 0.31 zeros 657 n 133790 46
10 13 98782 restart best 4.5 glob 2.12 zeros 0 n 173261 46
11 12 98783 restart best 2.51 glob 1.5 zeros 0 n 174574 49

=== RESULT
bbox 9 16 ents 49 poles [[[3, 7], 's']]
<EEEbEEE>
>EEEbEEE<
bEEEbEEEb
^vvv^vvv^
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
...PP....
CCCPP.CCC
CCCCCCCCC
CCCCCCCCC
v.LCCCLLv
bLL^v^.Lb
<EEEbEEE>
>EEEbEEE<
.EEEbEEE.
rate slack 0 6.0
rate slack 1 6.0
saved
bbox 10 14 ents 47 poles [[[4, 7], 's']]
b<EEEbEEE>
b>EEEbEEE<
..EEEbEEEb
..vvv^vvv^
<CCCCCCCCC
.CCCCCCCCC
.CCCCCCCCC
<CCCPPEEE>
.CCCPPEEE<
bCCCLLEEEb
^.^.CCCvv^
EEE>CCCCCC
EEE>CCCCCC
EEE<bv.CCC
rate slack 0 6.0
rate slack 1 6.0
saved
sol_140_10x14_97802.json
sol_144_12x12_97803.json
sol_144_9x16_97801.json
sol_162_9x18_97800.json

=== CALL Bash
cd /work; sleep 45; grep -h FOUND l1.txt; for s in 9x15 9x14 10x13 11x12; do w=${s/x/ }; grep "^$w" l1.txt | tail -1; done

=== RESULT
9 15 98780 restart best 0.31 glob 0.31 zeros 860 n 210536 101
9 14 98781 restart best 7.5 glob 1.4 zeros 57 n 266273 100
10 13 98782 restart best 3.31 glob 1.81 zeros 0 n 269844 102
11 12 98783 restart best 2.82 glob 1.4 zeros 0 n 271054 103

=== TEXT
Passing 9×16 and 10×14 designs are already found, and the 10×14 is saved. I'm now searching smaller footprints (126–135 tiles), accepting slightly less rate margin and annealing for longer.

=== CALL Bash
cd /work; pkill -f s2.py; sed -e 's/<17.999/<17.39/' -e 's/un\*3+18-fl/un*3+max(0,17.4-fl)/' -e 's/N=25000/N=60000/' s2.py > s3.py
(python3 s3.py 420 9x15 9x14 10x13 11x12 > l2.txt 2>&1) & sleep 58; cat /work/l2.txt

=== CALL Bash
cd /work; sleep 58; cat l2.txt

=== CALL Bash
cd /work; sleep 58; cat l2.txt|tail -8

=== RESULT
9 14 99921 restart best 3.02 glob 3.02 zeros 0 n 45283 19
11 12 99923 restart best 0.9 glob 0.9 zeros 0 n 46129 21
10 13 99922 restart best 1.52 glob 1.52 zeros 0 n 45911 22
9 15 99920 restart best 0.02 glob 0.02 zeros 435 n 45829 32
9 14 99921 restart best 3.02 glob 3.02 zeros 0 n 90337 37
10 13 99922 restart best 2.61 glob 1.52 zeros 0 n 92553 43
11 12 99923 restart best 0.8 glob 0.8 zeros 0 n 92291 44

=== RESULT
9 14 99921 restart best 3.02 glob 3.02 zeros 0 n 45283 19
11 12 99923 restart best 0.9 glob 0.9 zeros 0 n 46129 21
10 13 99922 restart best 1.52 glob 1.52 zeros 0 n 45911 22
9 15 99920 restart best 0.02 glob 0.02 zeros 435 n 45829 32
9 14 99921 restart best 3.02 glob 3.02 zeros 0 n 90337 37
10 13 99922 restart best 2.61 glob 1.52 zeros 0 n 92553 43
11 12 99923 restart best 0.8 glob 0.8 zeros 0 n 92291 44
9 14 99921 restart best 3.02 glob 3.02 zeros 0 n 135561 58
10 13 99922 restart best 1.52 glob 1.52 zeros 0 n 138731 66
9 15 99920 restart best 0.02 glob 0.02 zeros 732 n 91476 66
11 12 99923 restart best 1.83 glob 0.8 zeros 0 n 138760 70
9 14 99921 restart best 3.02 glob 3.02 zeros 0 n 180892 74
10 13 99922 restart best 2.4 glob 1.52 zeros 0 n 184301 83
11 12 99923 restart best 1.21 glob 0.8 zeros 0 n 184939 87
9 14 99921 restart best 3.1 glob 3.02 zeros 0 n 226349 90
9 15 99920 restart best 0.02 glob 0.02 zeros 958 n 137485 92
10 13 99922 restart best 1.21 glob 1.21 zeros 0 n 230028 104
11 12 99923 restart best 0.8 glob 0.8 zeros 0 n 230902 107
9 14 99921 restart best 4.52 glob 3.02 zeros 0 n 272260 111

=== RESULT
9 14 99921 restart best 3.02 glob 3.02 zeros 0 n 180892 74
10 13 99922 restart best 2.4 glob 1.52 zeros 0 n 184301 83
11 12 99923 restart best 1.21 glob 0.8 zeros 0 n 184939 87
9 14 99921 restart best 3.1 glob 3.02 zeros 0 n 226349 90
9 15 99920 restart best 0.02 glob 0.02 zeros 958 n 137485 92
10 13 99922 restart best 1.21 glob 1.21 zeros 0 n 230028 104
11 12 99923 restart best 0.8 glob 0.8 zeros 0 n 230902 107
9 14 99921 restart best 4.52 glob 3.02 zeros 0 n 272260 111

=== CALL Bash
cd /work; pkill -f s3.py; python3 - <<'E'
s=open('s3.py').read()
s=s.replace("e2=min(1.4,.25+.12*mm)","""e2=min(1.4,.25+.12*mm)
                if mm<bm:
                    bm=mm;_,g,sv,ch,cap=ev(M2,True);G=[g[p] for p in pos]
                    for t in sv:G[pos.index(t[2])]=-9
                    for b in ch:G[pos.index(b[3])]=-8 if b[5]==1 else -7
                    print(W,H,'near',mm,'\\n'+'\\n'.join(''.join({0:'.',-9:'s',-8:'c',-7:'l',-2:'b',-3:'i',-4:'o'}.get(v) or ('C' if v<7 else 'E') for v in G[y*W:y*W+W]) for y in range(H)),flush=True)""")
s=s.replace("gb=99;","gb=99;bm=99;").replace("N=60000","N=25000")
open('s4.py','w').write(s)
E
(python3 s4.py 400 9x15 9x15 9x14 9x14 > l3.txt 2>&1) & sleep 57; cat /work/l3.txt

=== RESULT
9 15 near 7 
CCCCCCsbs
CCCCCCCCC
CCCCCCCCC
sccc.lCCC
bEEE.lcc.
sEEE.EEEs
sEEE.EEEs
sEEE.EEE.
sEEE.EEEs
.EEE.EEEs
.ccl.EEEb
CCCl.cccs
CCCCCCCCC
CCCCCCCCC
sbsCCCCCC
9 14 1152 restart best 5.71 glob 5.71 zeros 0 n 19165 8
9 15 1150 restart best 2.71 glob 2.71 zeros 0 n 19279 8
9 15 1151 restart best 0.1 glob 0.1 zeros 4 n 19296 8
9 14 1153 restart best 5.4 glob 5.4 zeros 0 n 19115 9
9 15 near 3 
sEEEbEEEs
sEEEbEEEs
bEEEbEEEb
scccscccs
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
isEEECCCs
osEEECCC.
..EEECCC.
..cll.cc.
CCCll.EEE
CCCCCCEEE
CCCCCCEEE
sbsCCCss.
9 14 1152 restart best 2.71 glob 2.71 zeros 0 n 38036 16
9 14 1153 restart best 3.02 glob 3.02 zeros 0 n 37825 17
9 15 1151 restart best 3.02 glob 0.1 zeros 4 n 38679 18
9 15 1150 restart best 0.02 glob 0.02 zeros 84 n 38476 19
9 14 1152 restart best 2.71 glob 2.71 zeros 0 n 57001 24
9 14 1153 restart best 5.71 glob 3.02 zeros 0 n 57225 25
9 15 1151 restart best 1.91 glob 0.1 zeros 4 n 57749 28
9 15 1150 restart best 3.02 glob 0.02 zeros 84 n 58002 29
9 14 1152 restart best 2.71 glob 2.71 zeros 0 n 76130 32
9 14 1153 restart best 2.71 glob 2.71 zeros 0 n 76238 34
9 15 1151 restart best 1.21 glob 0.1 zeros 4 n 76942 37
9 14 1152 restart best 3.02 glob 2.71 zeros 0 n 95095 40
9 15 1150 restart best 0.1 glob 0.02 zeros 204 n 76934 41
9 14 1153 restart best 4.21 glob 2.71 zeros 0 n 95659 41
9 15 near 5 
sEEEbEEEs
sEEEbEEEs
bEEEbEEEb
scclblccs
CCClslCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
sllCCClls
bllcscllb
sEEEbEEEs
sEEEbEEEs
.EE
[... shortened]

=== CALL Bash
cd /work; pkill -f s4.py; python3 - <<'E'
s=open('s4.py').read()
a=s.index("        if g[p]!=0: return None\n");b=s.index("    def ev(")
s=s[:a]+'''        if g[p]!=0: return None
        q=[(p,0,0,None)];seen={(p,0)}
        for nd in q:
            u,di,f,_=nd
            for d in ((f,) if f else D):
                if di==-d: continue
                v=u+d; gv=g[v]
                if gv==-1:
                    o=[]
                    while nd: o.append(nd[0]); nd=nd[3]
                    return o[::-1]
                if gv==0:
                    k=(v,0)
                    if k not in seen: seen.add(k);q.append((v,d,0,nd))
                if not f and (di==0 or di==d):
                    v+=d
                    for _ in range(4):
                        gv=g[v]
                        if gv==-1:break
                        if gv==0:
                            k=(v,d)
                            if k not in seen: seen.add(k);q.append((v,d,d,nd))
                        v+=d
            if len(q)>40: break
        return None
'''+s[b:]
open('s5.py','w').write(s)
b=open('build.py').read()
b=b.replace("st=(pl[-1][0]-pl[-2][0],pl[-1][1]-pl[-2][1]) if len(pl)>1 else None","st=sg(pl[-2],pl[-1]) if len(pl)>1 else None")
b=b.replace("bd=(n[0]-p[0],n[1]-p[1])","bd=sg(p,n)").replace("bd=(b[0]-p[0],b[1]-p[1])","bd=sg(p,b)").replace("bd=(p[0]-n[0],p[1]-n[1])","bd=sg(n,p)")
b=b.replace("                belts[tuple(p)]=(it,bd)\n","""                far=lambda q:abs(q[0]-p[0])+abs(q[1]-p[1])>1
                u=None
                if b and far(b): u='input' if k!=2 else 'output'
                if far(n): assert u is None; u='output' if k!=2 else 'input'
                belts[tuple(p)]=(it,bd,u)
""")
b=b.replace("""(it,bd) in belts.items():
        add(E,'transport-belt',x+.5,y+.5,direction=dirn(bd))
""","""(it,bd,u) in belts.items():
        if u:
            add(E,'underground-belt',x+.5,y+.5,direction=dirn(bd),type=u)
            sgn=1 if u=='input' else -1
            for z in range(1,6):
                o=belts.get((x+sgn*z*bd[0],y+sgn*z*bd[1]))
                if o and o[2] and (o[1][0]*bd[0]!=0 or o[1][1]*bd[1]!=0):
                    assert o[2]!=u and o[1]==bd and o[0]==it,'UG mispair'; break
            else: raise Exception('UG unpaired')
            if u=='input':continue
        else: add(E,'transport-belt',x+.5,y+.5,direction=dirn(bd))
""")
b=b.replace("    out=lambda x,y","    sg=lambda a,b:tuple((v>0)-(v<0) for v in (b[0]-a[0],b[1]-a[1]))\n    out=lambda x,y")
b=b.replace("'t':'b'","'t':'b','u':'u'")
b=b.replace("'steel-chest','transport-belt')","'steel-chest','transport-belt','underground-belt')")
b=b.replace("if e['name']!='transport-belt':return e","if e['name'] not in BT:return e").replace("A.get('name')=='transport-belt'","A.get('name') in BT").replace("B.get('name')=='transport-belt'","B.get('name') in BT")
b=b.replace("D4={","BT=('transport-belt','underground-belt')\nD4={",1)
b=b.replace("            seen.add(u)\n","""            seen.add(u)
            if e.get('type')==('output' if rev else 'input'):
                d=D4[e['direction']];sg=-1 if rev else 1
                for z in range(1,6):
                    v=(u[0]+sg*z*d[0],u[1]+sg*z*d[1]);f=at.get(v,{})
                    if f.get('name')=='underground-belt' and f['direction']==e['direction'] and f['type']!=e['type']:q.append(v);break
                continue
""")
open('build.py','w').write(b)
E
python3 build.py sol_140*.json | tail -2
(python3 s5.py 500 9x15 9x14 10x13 11x12 > l4.txt 2>&1) & sleep 55; grep -v near /work/l4.txt|grep '[a-z]'|grep -v '^[a-zCE.]*$'

=== RESULT
rate slack 0 6.0
rate slack 1 6.0
9 15 2470 restart best 0.02 glob 0.02 zeros 2 n 18842 10
10 13 2472 restart best 2.71 glob 2.71 zeros 0 n 19091 10
9 14 2471 restart best 2.4 glob 2.4 zeros 0 n 18718 10
11 12 2473 restart best 0.9 glob 0.9 zeros 0 n 19173 11
9 14 2471 restart best 3.8 glob 2.4 zeros 0 n 37515 19
9 15 2470 restart best 0.85 glob 0.02 zeros 3 n 37795 23
11 12 2473 restart best 0.9 glob 0.9 zeros 0 n 38462 23
10 13 2472 restart best 1.91 glob 1.91 zeros 0 n 37871 24
9 14 2471 restart best 3.1 glob 2.4 zeros 0 n 56578 28
9 15 2470 restart best 1.21 glob 0.02 zeros 3 n 56981 35
9 14 2471 restart best 5.61 glob 2.4 zeros 0 n 75594 39
11 12 2473 restart best 0.02 glob 0.02 zeros 0 n 57369 40
10 13 2472 restart best 1.52 glob 1.52 zeros 0 n 57096 40
9 15 2470 restart best 0.02 glob 0.02 zeros 77 n 76008 48
10 13 2472 restart best 1.52 glob 1.52 zeros 0 n 76068 50
11 12 2473 restart best 2.4 glob 0.02 zeros 0 n 76425 51
9 14 2471 restart best 1.4 glob 1.4 zeros 30 n 94272 51

=== CALL Bash
cd /work; python3 - <<'E'
s=open('s5.py').read()
s=s.replace("<17.39","<17.3").replace("e2<.01","e2<.05")
s=s.replace("c=1.0+(1.5 if t in cab else 0)","c=1.0+(1.5 if t in cab else 0)+(R.random()*1.5 if jit else 0)")
s=s.replace("def ev(M,full=False):","def ev(M,full=False,jit=False):")
s=s.replace("        e,g,sv,ch,cap=ev(M,True)\n        best=None\n        for tr in range(NT):\n","        best=None\n        for tr in range(NT):\n            if tr%2==0:\n                r_=ev(M,True,tr>0)\n                if tr==0 or r_[0]<.05: e,g,sv,ch,cap=r_\n",1)
s=s.replace("for it in range(N):\n            T=2.0*(0.12**(it/N))","bs=None\n        for it in range(N+60000):\n            if it==N:\n                if not bs: break\n                M,e=bs[1][:],bs[0]\n            if it>N and it%10000==0: M,e=bs[1][:],bs[0]\n            T=2.0*(0.12**(it/N)) if it<N else .3")
s=s.replace("                if mm<bm:","                if not bs or e2<=bs[0]: bs=(e2,M2[:])\n                if mm<bm:")
open('s6.py','w').write(s)
E
pkill -f s5.py
(python3 s6.py 600 9x15 9x14 10x13 11x12 > l5.txt 2>&1) & sleep 57; grep -E -A15 'near|FOUND|restart|Err' /work/l5.txt|tail -60

=== RESULT
scccscccs
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
bbsCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCl.llls
sccl.lllb
bEEE.EEEs
sEEE.EEEs
sEEE.EEE.
9 15 near 6 
sEEE.EEEs
sEEE.EEEs
bEEEbEEEb
scccscccs
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
slllsllls
blllblllb
sEEE.EEEs
sEEE.EEEs
.EEE.EEE.
9 15 near 4 
sEEEbEEEs
sEEE.EEEs
bEEE.EEEb
scclblccs
CCClslCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
sllCCClls
bllcscllb
sEEEbEEEb
sEEE.EEEs
.EEE.EEEs
9 14 near 10 
sEEE.EEEs
sEEE.EEEs
bEEEbEEEb
scccscccs
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
scccscccs
bEEEbEEEb
sEEE.EEEs
sEEEbEEEs
10 13 3112 restart best 1.52 glob 1.52 zeros 0 n 75941 50

=== CALL Bash
cd /work; sleep 58; grep -E 'near|FOUND|restart|Err' l5.txt|tail -14

=== CALL Bash
cd /work; sleep 58; grep -E 'near|FOUND|restart|Err' l5.txt|tail -8

=== CALL Bash
cd /work; sleep 58; grep -E 'near|FOUND|restart|Err' l5.txt|tail -8

=== RESULT
10 13 3112 restart best 0.9 glob 0.9 zeros 0 n 113984 73
11 12 3113 restart best 0.9 glob 0.41 zeros 554 n 102176 74
9 14 3111 restart best 2.71 glob 1.4 zeros 98 n 138858 80
10 13 3112 restart best 1.52 glob 0.9 zeros 0 n 133034 83
9 14 3111 restart best 2.71 glob 1.4 zeros 98 n 157793 86
10 13 3112 restart best 0.9 glob 0.9 zeros 0 n 151963 93
9 14 3111 restart best 5.4 glob 1.4 zeros 98 n 176851 94
10 13 3112 restart best 2.84 glob 0.9 zeros 0 n 170969 104
11 12 3113 restart best 0.41 glob 0.41 zeros 948 n 166291 104
11 12 3113 restart best 0.8 glob 0.41 zeros 948 n 185601 112
10 13 3112 restart best 1.52 glob 0.9 zeros 0 n 190119 112
9 14 3111 restart best 1.4 glob 1.4 zeros 273 n 236685 112
10 13 3112 restart best 1.52 glob 0.9 zeros 0 n 209030 119
9 14 3111 restart best 4.21 glob 1.4 zeros 273 n 255841 119

=== RESULT
10 13 3112 restart best 2.84 glob 0.9 zeros 0 n 170969 104
11 12 3113 restart best 0.41 glob 0.41 zeros 948 n 166291 104
11 12 3113 restart best 0.8 glob 0.41 zeros 948 n 185601 112
10 13 3112 restart best 1.52 glob 0.9 zeros 0 n 190119 112
9 14 3111 restart best 1.4 glob 1.4 zeros 273 n 236685 112
10 13 3112 restart best 1.52 glob 0.9 zeros 0 n 209030 119
9 14 3111 restart best 4.21 glob 1.4 zeros 273 n 255841 119
11 12 3113 restart best 0.9 glob 0.41 zeros 948 n 204820 120

=== RESULT
10 13 3112 restart best 2.84 glob 0.9 zeros 0 n 170969 104
11 12 3113 restart best 0.41 glob 0.41 zeros 948 n 166291 104
11 12 3113 restart best 0.8 glob 0.41 zeros 948 n 185601 112
10 13 3112 restart best 1.52 glob 0.9 zeros 0 n 190119 112
9 14 3111 restart best 1.4 glob 1.4 zeros 273 n 236685 112
10 13 3112 restart best 1.52 glob 0.9 zeros 0 n 209030 119
9 14 3111 restart best 4.21 glob 1.4 zeros 273 n 255841 119
11 12 3113 restart best 0.9 glob 0.41 zeros 948 n 204820 120

=== CALL Bash
cd /work; sleep 50; grep -E 'near' l5.txt|sort -k1,2 -s; grep -A12 '11 12 near' l5.txt | tail -13; grep -A15 '9 15 near' l5.txt | tail -16;  grep -E 'FOUND|restart|Err' l5.txt|tail -9

=== RESULT
11 12 near 17 
11 12 near 7 
9 14 near 10 
9 15 near 8 
9 15 near 6 
9 15 near 4 
11 12 near 7 
sisEEEcCCCs
CCCEEEcCCC.
CCCEEEcCCC.
CCCs.CCCsbb
occolCCCCCC
sEEEcCCCCCC
sEEECCC.CCC
.EEECCCllls
EEEcCCCsblb
EEEcCCCEEEs
EEEcCCCEEEs
ssbsCCCEEE.
9 15 near 4 
sEEEbEEEs
sEEE.EEEs
bEEE.EEEb
scclblccs
CCClslCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
sllCCClls
bllcscllb
sEEEbEEEb
sEEE.EEEs
.EEE.EEEs
10 13 3112 restart best 0.8 glob 0.8 zeros 0 n 266462 145
9 14 3111 restart best 2.4 glob 1.4 zeros 273 n 330787 146
11 12 3113 restart best 2.14 glob 0.41 zeros 948 n 262291 148
10 13 3112 restart best 2.71 glob 0.8 zeros 0 n 285458 153
9 14 3111 restart best 5.4 glob 1.4 zeros 273 n 349748 154
10 13 3112 restart best 1.11 glob 0.8 zeros 0 n 304582 161
11 12 3113 restart best 0.64 glob 0.41 zeros 948 n 281480 162
9 14 3111 restart best 3.9 glob 1.4 zeros 273 n 368629 166
10 13 3112 restart best 1.11 glob 0.8 zeros 0 n 323698 169

=== TEXT
Passing designs remain saved at 140 tiles (10×14). The 9×14 layout fits all the machines but leaves no room for power poles. I'm giving the 130–136 tile shapes one more search before finalising.

=== CALL Bash
cd /work; pkill -f s6.py; grep -A15 'FOUND' l5.txt
(python3 s6.py 420 11x12 11x12 10x13 8x17 > l6.txt 2>&1) & sleep 58; grep -E 'near|FOUND|restart|Err' /work/l6.txt|tail -20

=== RESULT
FOUND sol_135_9x15_3110.json 63
10 13 3112 restart best 1.52 glob 1.52 zeros 0 n 94984 64
11 12 3113 restart best 0.41 glob 0.41 zeros 554 n 83054 65
9 14 3111 restart best 1.4 glob 1.4 zeros 98 n 119648 70
10 13 3112 restart best 0.9 glob 0.9 zeros 0 n 113984 73
11 12 3113 restart best 0.9 glob 0.41 zeros 554 n 102176 74
9 14 3111 restart best 2.71 glob 1.4 zeros 98 n 138858 80
10 13 3112 restart best 1.52 glob 0.9 zeros 0 n 133034 83
9 14 3111 restart best 2.71 glob 1.4 zeros 98 n 157793 86
10 13 3112 restart best 0.9 glob 0.9 zeros 0 n 151963 93
9 14 3111 restart best 5.4 glob 1.4 zeros 98 n 176851 94
10 13 3112 restart best 2.84 glob 0.9 zeros 0 n 170969 104
11 12 3113 restart best 0.41 glob 0.41 zeros 948 n 166291 104
11 12 3113 restart best 0.8 glob 0.41 zeros 948 n 185601 112
10 13 3112 restart best 1.52 glob 0.9 zeros 0 n 190119 112
9 14 3111 restart best 1.4 glob 1.4 zeros 273 n 236685 112
8 17 near 4 
11 12 5111 restart best 0.8 glob 0.8 zeros 0 n 19348 6
FOUND sol_136_8x17_5113.json 7
10 13 5112 restart best 2.4 glob 2.4 zeros 0 n 19319 8
11 12 5110 restart best 1.91 glob 1.91 zeros 0 n 19230 8
11 12 near 17 
11 12 5111 restart best 0.9 glob 0.8 zeros 0 n 38694 15
10 13 5112 restart best 1.52 glob 1.52 zeros 0 n 38664 18
11 12 near 8 
11 12 near 7 
10 13 5112 restart best 1.52 glob 1.52 zeros 0 n 57659 29
10 13 5112 restart best 0.9 glob 0.9 zeros 0 n 76877 40
11 12 5110 restart best 0.41 glob 0.41 zeros 378 n 83704 43
10 13 5112 restart best 0.9 glob 0.9 zeros 0 n
[... shortened]

=== CALL Bash
cd /work; pkill -f s6.py
(python3 s6.py 420 8x16 8x15 11x12 7x18 > l7.txt 2>&1) & cd /work; python3 build.py sol_135*.json; python3 build.py sol_136*.json; sleep 30;  grep -E 'near|FOUND|restart|Err' /work/l7.txt|tail -20

=== RESULT
bbox 9 15 ents 51 poles [[[3, 11], 'm'], [[4, 1], 'm'], [[7, 3], 'm'], [[1, 4], 'm'], [[6, 11], 'm']]
.EEE.EEE<
>EEEPEEE>
<EEEuEEEu
bLLv^vLPb
^PLCCCLL^
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCLvLCCC
v^^PuLP^v
bEEE.EEEb
>EEE.EEE>
<EEEuEEE<
rate slack 0 5.77
rate slack 1 5.716666666666667
bbox 8 17 ents 43 poles [[[4, 5], 'm'], [[3, 13], 'm'], [[2, 0], 'm'], [[3, 7], 'm'], [[5, 9], 'm']]
.^Pb<CCC
>EEE>CCC
.EEE>CCC
.EEE>CCC
.EEE>CCC
<EEEPCCC
>EEECCCv
.vvPCCCb
<CCCCCC>
bCCC^P..
^CCCEEE.
CCC.EEE<
CCC<EEE>
CCCPLEEE
.CCC<EEE
.CCC<EEE
<CCC.v^.
rate slack 0 5.773333333333333
rate slack 1 5.71
7 18 5733 restart best 0.9 glob 0.9 zeros 0 n 18251 10
8 15 5731 restart best 8.4 glob 8.4 zeros 0 n 19026 13
11 12 5732 restart best 0.9 glob 0.9 zeros 0 n 19372 15
8 16 5730 restart best 3.9 glob 3.9 zeros 0 n 18971 15
7 18 5733 restart best 0.9 glob 0.9 zeros 0 n 36533 19
8 15 5731 restart best 7.91 glob 7.91 zeros 0 n 38020 23
7 18 5733 restart best 0.9 glob 0.9 zeros 0 n 54905 26
8 16 5730 restart best 1.11 glob 1.11 zeros 0 n 37983 27
11 12 5732 restart best 1.52 glob 0.9 zeros 0 n 38628 28
8 15 5731 restart best 6.0 glob 6.0 zeros 0 n 56920 32
7 18 5733 restart best 0.9 glob 0.9 zeros 0 n 73259 34

=== CALL Bash
cd /work; python3 build.py sol_135*.json save|tail -1; pkill -f s6.py; mkdir -p ref; python3 - <<'E'
s=open('s6.py').read()
s=s.replace("max(0,17.4-fl)","max(0,TF-fl)").replace("<17.3","<TF-.1").replace("FC,LC=","TF=float(os.environ.get('TF','17.4'))\nST=os.environ.get('ST')\nFC,LC=")
s=s.replace("        e=ev(M);N=25000","""        if ST:
            j=json.load(open(ST));M=[(y+3)*S+x+3 for x,y in j['M']]
        e=ev(M);N=25000""").replace("T=2.0*(0.12**(it/N)) if it<N else .3","T=(2.0*(0.12**(it/N)) if it<N else .3) if not ST else .6*(.4**(it/N))")
s=s.replace("fn='sol_%d_%dx%d_%d.json'%(W*H,W,H,seed)","fn='ref/sol_%d_%dx%d_%d_%g.json'%(W*H,W,H,seed,TF)")
open('s7.py','w').write(s)
E
(ST=sol_135_9x15_3110.json TF=17.7 python3 s7.py 300 9x15 > r1.txt 2>&1)&
(ST=sol_135_9x15_3110.json TF=18 python3 s7.py 300 9x15 > r2.txt 2>&1)&
(TF=17.4 python3 s7.py 300 8x16 11x12 > r3.txt 2>&1)&
sleep 55; for i in 1 2 3; do echo ==$i; grep -E 'near|FOUND|restart|Err' r$i.txt|tail -9;done

=== RESULT
saved
==1
9 15 near 7 
9 15 near 5 
9 15 near 2 
==2
9 15 near 7 
==3
8 16 6220 restart best 3.41 glob 3.41 zeros 0 n 18931 8
11 12 near 17 
8 16 6220 restart best 1.11 glob 1.11 zeros 0 n 37836 17
8 16 6220 restart best 3.1 glob 1.11 zeros 0 n 56690 27
8 16 6220 restart best 2.3 glob 1.11 zeros 0 n 75684 34
8 16 6220 restart best 3.9 glob 1.11 zeros 0 n 94740 42
11 12 6221 restart best 0.41 glob 0.41 zeros 543 n 64300 43
8 16 6220 restart best 3.9 glob 1.11 zeros 0 n 113568 50
11 12 6221 restart best 1.6 glob 0.41 zeros 543 n 83402 53

=== CALL Bash
cd /work; python3 - <<'E'
import json
s=json.load(open('sol_135_9x15_3110.json'))
for c in s['cab']:print(c,s['M'][c[0]])
s['P']=[[[5,11],k] if p==[6,11] else [p,k] for p,k in s['P']]
s['cab']=[c for c in s['cab'] if c[2]!=[5,11]]
r=next(c for c in s['cab'] if c[2]==[7,11]);s['cab'].append([r[0],r[1],[6,11],r[3],1])
json.dump(s,open('hand135.json','w'));print(s['w'],s['P'])
E
python3 build.py hand135.json; for i in 1 2 3; do echo ==$i; grep -E 'near|FOUND|restart|Err' r$i.txt|tail -5;done

=== RESULT
[3, 7, [3, 3], [0, 1], 1] [4, 5]
[3, 9, [5, 3], [0, 1], 1] [4, 5]
[2, 8, [7, 11], [0, -1], 1] [7, 9]
[5, 6, [1, 11], [0, -1], 1] [1, 9]
[1, 7, [1, 3], [0, 1], 2] [1, 6]
[0, 6, [3, 10], [0, -1], 2] [4, 8]
[1, 7, [2, 4], [0, 1], 2] [1, 6]
[0, 8, [5, 10], [0, -1], 2] [4, 8]
[5, 6, [2, 11], [0, -1], 1] [1, 9]
[4, 9, [7, 4], [0, 1], 2] [7, 6]
[0, 8, [5, 11], [0, -1], 2] [4, 8]
[1, 7, [2, 3], [0, 1], 2] [1, 6]
[4, 9, [6, 3], [0, 1], 2] [7, 6]
[4, 9, [6, 4], [0, 1], 2] [7, 6]
[[0, 2], [0, 3], [0, 4], [2, 1]] [[[3, 11], 'm'], [[4, 1], 'm'], [[7, 3], 'm'], [[1, 4], 'm'], [[5, 11], 'm']]
bbox 9 15 ents 51 poles [[[3, 11], 'm'], [[4, 1], 'm'], [[7, 3], 'm'], [[1, 4], 'm'], [[5, 11], 'm']]
.EEE.EEE<
>EEEPEEE>
<EEEuEEEu
bLLv^vLPb
^PLCCCLL^
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCCCCCCC
CCCLvLCCC
v^^PuP^^v
bEEE.EEEb
>EEE.EEE>
<EEEuEEE<
rate slack 0 5.8
rate slack 1 5.766666666666667
==1
9 15 near 7 
9 15 near 5 
9 15 near 2 
9 15 6220 restart best 0.0 glob 0.0 zeros 972 n 63342 56
==2
9 15 near 7 
9 15 6220 restart best 0.0 glob 0.0 zeros 856 n 63645 60
==3
11 12 6221 restart best 2.4 glob 0.41 zeros 543 n 102672 60
11 12 6221 restart best 0.33 glob 0.33 zeros 543 n 122111 65
8 16 6220 restart best 1.52 glob 1.11 zeros 0 n 151347 65
8 16 6220 restart best 1.21 glob 1.11 zeros 0 n 170384 71
11 12 6221 restart best 0.33 glob 0.33 zeros 543 n 141345 72

=== CALL Bash
cd /work; python3 build.py hand135.json save|tail -1; sleep 55; ls -la --time-sort=yes ref gamedata.json 2>/dev/null; ls ref; date;  ls -l --time-style=full-iso s.py; for i in 1 2 3; do echo ==$i; grep -E 'near|FOUND|restart|Err' r$i.txt|tail -5;done

=== CALL Bash
cd /work; python3 - <<'E'
import json,zlib,base64
from collections import Counter
b=json.loads(zlib.decompress(base64.b64decode(open('/work/blueprint.txt').read()[1:])))['blueprint']
print(Counter(e['name'] for e in b['entities']),b['wires'])
for e in b['entities']:
  if e['name'] in('loader','underground-belt','infinity-chest','steel-chest','electric-energy-interface','transport-belt','medium-electric-pole'):print(e['entity_number'],e['name'],list(e['position'].values()),e.get('direction'),e.get('type'),(e.get('infinity_settings')or{}).get('filters',[{}])[0].get('name'))
E

=== RESULT
saved
Tue Dec 22 23:06:04 UTC 2026
-rw-r--r-- 1 root root 7342 2026-12-22 22:49:40.741405307 +0000 s.py
==1
9 15 near 7 
9 15 near 5 
9 15 near 2 
9 15 6220 restart best 0.0 glob 0.0 zeros 972 n 63342 56
9 15 6220 restart best 0.0 glob 0.0 zeros 2319 n 126793 111
==2
9 15 near 7 
9 15 6220 restart best 0.0 glob 0.0 zeros 856 n 63645 60
9 15 6220 restart best 0.0 glob 0.0 zeros 2156 n 127409 120
==3
11 12 near 8 
11 12 near 7 
11 12 6221 restart best 0.41 glob 0.33 zeros 1141 n 224753 123
8 16 6220 restart best 1.52 glob 0.41 zeros 0 n 284210 127
8 16 6220 restart best 3.9 glob 0.41 zeros 0 n 303093 136

=== RESULT
Counter({'fast-inserter': 20, 'assembling-machine-2': 10, 'infinity-chest': 10, 'long-handed-inserter': 8, 'loader': 6, 'medium-electric-pole': 5, 'transport-belt': 4, 'underground-belt': 4, 'steel-chest': 4, 'electric-energy-interface': 1}) [[47, 5, 49, 5], [47, 5, 50, 5], [47, 5, 51, 5], [49, 5, 48, 5]]
25 transport-belt [8.5, 12.5] 12 None None
26 transport-belt [0.5, 12.5] 4 None None
27 underground-belt [4.5, 11.5] 0 output None
28 underground-belt [4.5, 14.5] 0 input None
29 transport-belt [0.5, 3.5] 4 None None
30 underground-belt [4.5, 2.5] 12 output None
31 underground-belt [8.5, 2.5] 12 input None
32 transport-belt [8.5, 3.5] 12 None None
47 medium-electric-pole [3.5, 11.5] None None None
48 medium-electric-pole [4.5, 1.5] None None None
49 medium-electric-pole [7.5, 3.5] None None None
50 medium-electric-pole [1.5, 4.5] None None None
51 medium-electric-pole [5.5, 11.5] None None None
52 loader [10.0, 12.5] 12 output None
53 infinity-chest [11.5, 12.5] None None copper-plate
54 loader [-1.0, 12.5] 4 output None
55 infinity-chest [-2.5, 12.5] None None copper-plate
56 loader [4.5, 16.0] 0 output None
57 infinity-chest [4.5, 17.5] None None copper-plate
58 loader [-1.0, 3.5] 4 output None
59 infinity-chest [-2.5, 3.5] None None copper-plate
60 loader [10.0, 2.5] 12 output None
61 infinity-chest [11.5, 2.5] None None copper-plate
62 loader [10.0, 3.5] 12 output None
63 infinity-chest [11.5, 3.5] None None copper-plate
64 infinity-chest [-0.5, 14.5] None None iron-plat
[... shortened]

=== TEXT
9×15 (135 tiles, simulated 5.8/s) is saved. There's time left, so I'll do one more search of the 126–132 tile shapes.

=== CALL Bash
cd /work; pkill -f s7.py; (TF=17.4 timeout 600 python3 s7.py 480 8x16 11x12 7x18 11x12 > r4.txt 2>&1)& sleep 5; echo started

=== CALL Bash
sleep 295; cd /work; grep -E 'near|FOUND|Err' r4.txt; grep restart r4.txt|tail -8

=== RESULT
started

=== RESULT
Command running in background with ID: buwgllk8b. Output is being written to: /tmp/claude-0/-work/24bd7979-306d-4f65-a171-3b651a02c1fe/tasks/buwgllk8b.output. You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /work; directory changes made by the backgrounded command do not apply to subsequent commands.

=== TEXT
The saved design is final unless the search finds something smaller. I'm waiting on that search now and will finish when it reports.

=== CALL Bash
cd /work; date; ls ref; grep -E 'near|FOUND|Err' r4.txt; grep restart r4.txt|tail -5; pkill -f s7.py; python3 build.py hand135.json save | tail -3; ls -l blueprint.txt

=== RESULT
Tue Dec 22 23:11:12 UTC 2026
11 12 near 9 
11 12 near 8 
11 12 near 7 
11 12 near 7 
7 18 7702 restart best 2.4 glob 0.9 zeros 0 n 567952 276
7 18 7702 restart best 2.4 glob 0.9 zeros 0 n 586389 292
8 16 7700 restart best 1.11 glob 0.41 zeros 0 n 493525 294
11 12 7701 restart best 3.02 glob 0.41 zeros 458 n 450191 295
11 12 7703 restart best 1.34 glob 0.33 zeros 100 n 431255 295
rate slack 0 5.8
rate slack 1 5.766666666666667
saved
-rw-r--r-- 1 root root 1201 Dec 22 23:11 blueprint.txt

=== TEXT
`/work/blueprint.txt` now holds a 9×15 design (135 tiles) that should make about 5.8 electronic circuits per second. The pass mark is 5.7, so the margin is thin. I couldn't run it in the real game; the rate comes from a tick simulator I wrote.

- **Rate:** the simulator gives 5.80/s with normal inserter timing, and 5.77/s if every inserter swing is one tick slower. It treats belts as an instant supply, so belt behaviour is not tested.
- **Layout:** six copper-cable and four electronic-circuit assembling-machine-2s. Inserters pass cable straight from the cable machines to the circuit machines, so no cable runs on belts.
- **Edges:** plates come in from infinity chests outside the block, by inserter, short belt or underground belt. Circuits leave by inserter into four steel chests, also outside.
- **Checks:** no entities overlap, all test scaffolding sits outside the block, and all five medium poles are wired together. Every machine and inserter is within a pole's reach.

**Smaller sizes:** I also searched 8×16, 7×18, 9×14, 10×13 and 11×12, and none gave a complete design. The closest was 9×14: all the machines and inserters fit, but there was no room for power poles.

**Fallback:** if the real game falls just short of 5.7/s, there is a 10×14 design (140 tiles) that simulates at the full 6.0/s. To switch to it, run `python3 build.py sol_140_10x14_97802.json save` in `/work`, which overwrites `blueprint.txt`.
