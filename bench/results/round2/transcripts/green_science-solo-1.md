
=== CALL Bash
cd /work; ls -la; python3 -c "
import json
d=json.load(open('gamedata.json'))
print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in d.items()})
s=json.dumps(d)
def f(o,p=''):
  if isinstance(o,dict):
    for k,v in o.items():
      if k in('logistic-science-pack','inserter','transport-belt','electronic-circuit','iron-gear-wheel','copper-cable','assembling-machine-1','assembling-machine-2','small-electric-pole','medium-electric-pole','substation','long-handed-inserter','fast-inserter'):print(p+'/'+k,json.dumps(v))
      else:f(v,p+'/'+k)
f(d)
"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 22:56 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 22:56 gamedata.json
{'factorio_version': ('str', 6), 'entity': ('dict', 17), 'recipe': ('dict', 212)}
/entity/assembling-machine-2 {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}
/entity/inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.2], "name": "inserter", "pickup_position": [0, -1], "rotation_speed": 0.014000000000000002, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
/entity/long-handed-inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.05, "insert_position": [0, 2.2], "name": "long-handed-inserter", "pickup_position": [0, -2], "rotation_speed": 0.02, "selection_box": [[-0.4, -0.35], [0.4, 0.45]], "type": "inserter"}
/entity/substation {"collision_box": [[-0.7, -0.7], [0.7, 0.7]], "name": "substation
[... shortened]

=== CALL Bash
cd /work; which gcc pypy3 node; nproc; cat > s.py <<'E'
import sys,itertools,random,time
W=10;D=[(0,-1),(1,0),(0,1),(-1,0)]
H=int(sys.argv[1]);nl=int(sys.argv[2]);ci=int(sys.argv[3]);nr=8-nl;lim=float(sys.argv[4])
co=9-ci
tl=H-3*nl;tr=H-3*nr
blk=set()
def rect(x,y):return [(x+i,y+j) for i in range(3) for j in range(3)]
for n,t,x,c in((nl,tl,0,3),(nr,tr,7,6)):
  for k in range(n):
    blk|=set(rect(x,t+3*k)); blk|={(c,t+3*k+1),(c,t+3*k+2)}
st=min(tl if nl else 99,tr if nr else 99)+1
main=[(ci,y) for y in range(st,H)]
blk|=set(main)|{(co,y) for y in range(st,H)}
free={(x,y) for x in range(W) for y in range(H)}-blk
pos=[(x,y) for x in range(W-2) for y in range(H-2) if all(c in free for c in rect(x,y))]
R={p:frozenset(rect(*p)) for p in pos}
inside=lambda c:0<=c[0]<W and 0<=c[1]<H
def mk(c,d,r): return (c[0]-D[d][0]*r,c[1]-D[d][1]*r),(c[0]+D[d][0]*r,c[1]+D[d][1]*r)
# ins = (cell,d,reach): moves in direction d
ALL=[(c,d,r)+mk(c,d,r) for c in free for d in range(4) for r in(1,2)]
raw={p:[i for i in ALL if not inside(i[3]) and i[4] in R[p] and i[0] not in R[p]] for p in pos}
from collections import defaultdict
link={}
for a in pos:
  for b in pos:
    if not R[a]&R[b]:
      l=[i for i in ALL if i[3] in R[a] and i[4] in R[b] and i[0] not in R[a] and i[0] not in R[b]]
      if l: link[a,b]=l
nb=defaultdict(list)
for a,b in link: nb[a].append(b)
rnb=defaultdict(list)
for a,b in link: rnb[b].append(a)
# belt paths ending at main[0]
paths=[]
def ext(p):
  paths.append(list(p))
  if len(p)>=9:return
  for d in D:
    n=(p[0][0]+d[0],p[0][1]+d[1])
    if n in free and n not in p and sum((n[0]+e[0],n[1]+e[1]) in p for e in D)==1: ext([n]+p)
ext([main[0]])
P=[]
for p in paths:
  q=p+main[1:]
  dirs=[(q[i+1][0]-q[i][0],q[i+1][1]-q[i][1]) for i in range(len(q)-1)]+[(0,1)]
  drop={}
  for i,c in enumerate(q[:len(p)+2]):
    if i and dirs[i]!=dirs[i-1]: continue
    d=dirs[i]
    for m in D:
      cr=d[0]*m[1]-d[1]*m[0]
      if cr: drop[c,m]=cr  # moving dir m => far lane side
  P.append((frozenset(p)&free,drop,dirs,q,len(p)))
P.sort(key=lambda t:t[4])
print(len(pos),len(link),len(P),flush=True)
F=1;L=2
def assign(reqs,used):
  # reqs: list of (cands,) choose distinct; most constrained first
  if not reqs: yield [];return
  best=None
  for i,(n,cs,k) in enumerate(reqs):
    f=[c for c in cs if c[0] not in used]
    if not f:return
    if best is None or len(f)<len(best[1]):best=(i,f)
  i,f=best;n=reqs[i][0]
  rest=reqs[:i]+reqs[i+1:]
  for c in f:
    for r in assign(rest,used|{c[0]}): yield [(n,c)]+r
def polecover(items,cells):
  # items: list of cell sets; need cover each by a pole within +-3 cheb
  covs=[(c,frozenset(i for i,s in enumerate(items) if any(abs(a-c[0])<=3 and abs(b-c[1])<=3 for a,b in s))) for c in cells]
  full=frozenset(range(len(items)))
  def rec(u,ch):
    if not u:return ch
    if len(ch)>=4:return None
    t=min(u,key=lambda i:sum(i in v for _,v in covs))
    for c,v in covs:
      if t in v:
        r=rec(u-v,ch+[c])
        if r is not None:return r
  return rec(full,[])
t0=time.time();cnt=[0]*6;found=0
order=pos[:];random.seed(1);random.shuffle(order)
def fast(l):return [i for i in l if i[2]==1]
for g in order:
  if len(raw[g])<2 or not fast(raw[g]):continue
  for i in nb[g]:
    if not raw[i]:continue
    u=R[g]|R[i]
    for b in nb[g]:
      if R[b]&u or not raw[b]:continue
      ub=u|R[b]
      for e in rnb[i]:
        if R[e]&ub or not raw[e]:continue
        ue=ub|R[e]
        for c in rnb[e]:
          if R[c]&ue or not fast(raw[c]) or len(link[c,e])<2 or not fast(link[c,e]):continue
          if time.time()-t0>lim:print('timeout',cnt,found);sys.exit()
          occ=ue|R[c];cnt[0]+=1
          reqs=[('G1',fast(raw[g]),0),('G2',raw[g],0),('I0',raw[i],0),('B0',raw[b],0),('E0',raw[e],0),('C0',fast(raw[c]),0),('CE1',fast(link[c,e]),0),('CE2',link[c,e],0),('EI',link[e,i],0),('GI',link[g,i],0),('GB',link[g,b],0)]
          reqs=[(n,[q for q in l if q[0] not in occ],k) for n,l,k in reqs]
          if any(not l for _,l,_ in reqs):continue
          cnt[1]+=1
          if next(assign(reqs,frozenset()),None) is None:continue
          cnt[2]+=1
          Io=[q for q in ALL if q[0] not in occ and q[3] in R[i] and q[4] not in R[i]]
          Bo=[q for q in ALL if q[0] not in occ and q[3] in R[b] and q[4] not in R[b]]
          done=False
          for cells,drop,dirs,q,pl in P:
            if cells&occ:continue
            io=[(z,drop[z[4],D[z[1]]]) for z in Io if (z[4],D[z[1]]) in drop and z[0] not in cells]
            if not io:continue
            bo=[(z,drop[z[4],D[z[1]]]) for z in Bo if (z[4],D[z[1]]) in drop and z[0] not in cells]
            for (z,l1),(y,l2) in itertools.product(io,bo):
              if l1==l2 or z[0]==y[0]:continue
              for a in itertools.islice(assign(reqs,cells|{z[0],y[0]}),20):
                a=a+[('Io',z),('Bo',y)]
                us={v[0] for _,v in a}|cells
                cnt[3]+=1
                fc=free-occ-us
                items=[R[m] for m in(g,i,b,e,c)]+[{v[0]} for _,v in a]
                for n,t,x,cc in((nl,tl,0,3),(nr,tr,7,6)):
                  for k in range(n): items+=[set(rect(x,t+3*k)),{(cc,t+3*k+1)},{(cc,t+3*k+2)}]
                pc=polecover(items,sorted(fc))
                if pc is None:continue
                found+=1;done=True
                print('FOUND',H,nl,ci,repr(dict(G=g,I=i,B=b,E=e,C=c,ins=a,belt=q,poles=pc)),flush=True)
                if found>=3:sys.exit()
                break
              if done:break
            if done:break
print('end',cnt,found)
E
for h in 18 19;do for n in 4 5 3 6 2;do for c in 4 5;do echo "$h $n $c";done;done;done | xargs -P$(nproc) -I{} sh -c 'set -- {}; timeout 170 python3 s.py $1 $2 $3 150 > o_$1_$2_$3' ; tail -n 3 o_* | cut -c1-1500

=== RESULT
/usr/bin/gcc
/opt/node22/bin/node
4
==> o_18_2_4 <==
20 120 334
end [0, 0, 0, 0, 0, 0] 0

==> o_18_2_5 <==
20 120 70
end [0, 0, 0, 0, 0, 0] 0

==> o_18_3_4 <==
23 134 959
end [0, 0, 0, 0, 0, 0] 0

==> o_18_3_5 <==
23 134 467
end [0, 0, 0, 0, 0, 0] 0

==> o_18_4_4 <==
34 280 571
end [0, 0, 0, 0, 0, 0] 0

==> o_18_4_5 <==
34 280 571
end [0, 0, 0, 0, 0, 0] 0

==> o_18_5_4 <==
23 134 467
end [0, 0, 0, 0, 0, 0] 0

==> o_18_5_5 <==
23 134 959
end [0, 0, 0, 0, 0, 0] 0

==> o_18_6_4 <==
20 120 70
end [0, 0, 0, 0, 0, 0] 0

==> o_18_6_5 <==
20 120 334
end [0, 0, 0, 0, 0, 0] 0

==> o_19_2_4 <==
22 144 459
end [0, 0, 0, 0, 0, 0] 0

==> o_19_2_5 <==
22 144 145
end [0, 0, 0, 0, 0, 0] 0

==> o_19_3_4 <==
31 250 1180
end [0, 0, 0, 0, 0, 0] 0

==> o_19_3_5 <==
31 250 625
end [0, 0, 0, 0, 0, 0] 0

==> o_19_4_4 <==
42 458 572
end [12, 2, 0, 0, 0, 0] 0

==> o_19_4_5 <==
42 458 572
end [12, 2, 0, 0, 0, 0] 0

==> o_19_5_4 <==
31 250 625
end [0, 0, 0, 0, 0, 0] 0

==> o_19_5_5 <==
31 250 1180
end [0, 0, 0, 0, 0, 0] 0

==> o_19_6_4 <==
22 144 145
end [0, 0, 0, 0, 0, 0] 0

==> o_19_6_5 <==
22 144 459
end [0, 0, 0, 0, 0, 0] 0

=== CALL Bash
cd /work; for h in 20 21;do for n in 4 5 3 6;do for c in 4 5;do echo "$h $n $c";done;done;done | xargs -P4 -I{} sh -c 'set -- {}; timeout 130 python3 s.py $1 $2 $3 110 > o_$1_$2_$3' ; tail -n 2 o_2* | cut -c1-1500

=== RESULT
==> o_20_3_4 <==
39 382 1268
end [3, 3, 2, 0, 0, 0] 0

==> o_20_3_5 <==
39 382 699
end [3, 3, 2, 0, 0, 0] 0

==> o_20_4_4 <==
50 704 572
end [260, 96, 58, 1560, 0, 0] 0

==> o_20_4_5 <==
50 704 572
end [260, 96, 58, 1560, 0, 0] 0

==> o_20_5_4 <==
39 382 699
end [3, 3, 2, 0, 0, 0] 0

==> o_20_5_5 <==
39 382 1268
end [3, 3, 2, 0, 0, 0] 0

==> o_20_6_4 <==
27 192 281
end [0, 0, 0, 0, 0, 0] 0

==> o_20_6_5 <==
27 192 690
end [0, 0, 0, 0, 0, 0] 0

==> o_21_3_4 <==
47 544 1284
end [123, 115, 78, 160, 0, 0] 0

==> o_21_3_5 <==
47 544 714
end [123, 115, 78, 160, 0, 0] 0

==> o_21_4_4 <==
58 998 572
end [1284, 660, 440, 6520, 0, 0] 0

==> o_21_4_5 <==
58 998 572
end [1284, 660, 440, 6520, 0, 0] 0

==> o_21_5_4 <==
47 544 714
end [123, 115, 78, 160, 0, 0] 0

==> o_21_5_5 <==
47 544 1284
end [123, 115, 78, 160, 0, 0] 0

==> o_21_6_4 <==
35 284 467
end [3, 3, 3, 0, 0, 0] 0

==> o_21_6_5 <==
35 284 999
end [3, 3, 3, 0, 0, 0] 0

=== CALL Bash
cd /work; sed -i 's/len(ch)>=4/len(ch)>=7/' s.py; for a in "20 4 4" "20 4 5" "21 4 4" "21 5 4";do echo $a;done | xargs -P4 -I{} sh -c 'set -- {}; timeout 60 python3 s.py $1 $2 $3 50 > p_$1_$2_$3' ; tail -n 3 p_* | cut -c1-1800

=== RESULT
==> p_20_4_4 <==
FOUND 20 4 4 {'G': (7, 1), 'I': (3, 0), 'B': (6, 5), 'E': (1, 5), 'C': (0, 1), 'ins': [('I0', ((1, 0), 1, 2, (-1, 0), (3, 0))), ('C0', ((0, 0), 2, 1, (0, -1), (0, 1))), ('CE1', ((2, 4), 2, 1, (2, 3), (2, 5))), ('CE2', ((1, 4), 2, 1, (1, 3), (1, 5))), ('EI', ((3, 3), 0, 2, (3, 5), (3, 1))), ('G1', ((8, 0), 2, 1, (8, -1), (8, 1))), ('G2', ((7, 0), 2, 1, (7, -1), (7, 1))), ('GI', ((6, 2), 3, 1, (7, 2), (5, 2))), ('GB', ((8, 4), 2, 1, (8, 3), (8, 5))), ('B0', ((9, 5), 3, 1, (10, 5), (8, 5))), ('E0', ((0, 5), 1, 1, (-1, 5), (1, 5))), ('Io', ((5, 4), 2, 2, (5, 2), (5, 6))), ('Bo', ((5, 7), 3, 1, (6, 7), (4, 7)))], 'belt': [(5, 6), (4, 6), (4, 7), (4, 8), (4, 9), (4, 10), (4, 11), (4, 12), (4, 13), (4, 14), (4, 15), (4, 16), (4, 17), (4, 18), (4, 19)], 'poles': [(2, 0), (3, 14), (3, 17), (6, 14), (5, 3), (0, 6), (6, 8)]}
FOUND 20 4 4 {'G': (7, 1), 'I': (3, 1), 'B': (6, 5), 'E': (1, 5), 'C': (0, 1), 'ins': [('CE1', ((2, 4), 2, 1, (2, 3), (2, 5))), ('CE2', ((1, 4), 2, 1, (1, 3), (1, 5))), ('EI', ((3, 4), 0, 1, (3, 5), (3, 3))), ('G1', ((8, 0), 2, 1, (8, -1), (8, 1))), ('C0', ((0, 0), 2, 1, (0, -1), (0, 1))), ('G2', ((7, 0), 2, 1, (7, -1), (7, 1))), ('GB', ((8, 4), 2, 1, (8, 3), (8, 5))), ('I0', ((4, 0), 2, 1, (4, -1), (4, 1))), ('B0', ((9, 5), 3, 1, (10, 5), (8, 5))), ('E0', ((0, 5), 1, 1, (-1, 5), (1, 5))), ('GI', ((6, 2), 3, 1, (7, 2), (5, 2))), ('Io', ((5, 4), 2, 2, (5, 2), (5, 6))), ('Bo', ((5, 7), 3, 1, (6, 7), (4, 7)))], 'belt': [(5, 6), (4, 6), (4, 7), (4, 8), 
[... shortened]

=== CALL Bash
cd /work; python3 - <<'E'
s=open('s.py').read()
a=s.index("H=int(");b=s.index("free={(x,y)")
hdr='''H=16;seed=int(sys.argv[1]);lim=float(sys.argv[2])
nl=ci=0
def rect(x,y):return [(x+i,y+j) for i in range(3) for j in range(3)]
blk={(x,y) for x in range(12) for y in range(6,16)}
spare=[(x,9) for x in(3,6,9)]+[(x,12) for x in(0,3,6,9)]
main=[(0,5)]
'''
s=s[:a]+hdr+s[b:]
s=s.replace("W=10;","W=12;").replace("random.seed(1)","random.seed(seed)")
s=s.replace("if len(p)>=9:return\n  for d in D:","if len(p)>=9:return\n  for d in ([(0,-1)] if len(p)==1 else D):")
s=s.replace("for i,c in enumerate(q[:len(p)+2]):","for i,c in enumerate(q[:-1]):")
s=s.replace("fc=free-occ-us","fc=(free-occ-us)|set(spare)")
i=s.index("                for n,t,x,cc in");j=s.index("                pc=polecover")
s=s[:i]+'''                for x in range(0,12,3): items+=[set(rect(x,6)),set(rect(x,13)),{(x+1,9)},{(x+2,9)},{(x+1,12)},{(x+2,12)}]
'''+s[j:]
s=s.replace(",sorted(fc))",",sorted(fc))").replace("found>=3","found>=4")
open('t.py','w').write(s)
E
for i in 1 2 3 4;do timeout 60 python3 t.py $i 50 > t_$i & done;wait; tail -n 3 t_? | cut -c1-1700

=== RESULT
[1]   Done                    timeout 60 python3 t.py $i 50 > t_$i
[2]   Done                    timeout 60 python3 t.py $i 50 > t_$i
[3]-  Done                    timeout 60 python3 t.py $i 50 > t_$i
[4]+  Done                    timeout 60 python3 t.py $i 50 > t_$i
==> t_1 <==
40 420 347
end [0, 0, 0, 0, 0, 0] 0

==> t_2 <==
40 420 347
end [0, 0, 0, 0, 0, 0] 0

==> t_3 <==
40 420 347
end [0, 0, 0, 0, 0, 0] 0

==> t_4 <==
40 420 347
end [0, 0, 0, 0, 0, 0] 0

=== CALL Bash
cd /work; cat > build.py <<'E'
import json,zlib,base64
es=[]
def add(n,x,y,**k):
    es.append(dict(entity_number=len(es)+1,name=n,position={"x":x,"y":y},**k));return len(es)
def asm(x,y,r):add("assembling-machine-2",x+1.5,y+1.5,recipe=r)
PD=[8,12,0,4] # moving N,E,S,W -> pickup direction
def ins(n,x,y,d):add(n,x+.5,y+.5,direction=PD[d])
for p,r in(((7,1),'iron-gear-wheel'),((3,1),'inserter'),((6,5),'transport-belt'),((1,5),'electronic-circuit'),((0,1),'copper-cable')):asm(*p,r)
F="fast-inserter";L="long-handed-inserter"
for x,y,d,r in((2,4,2,1),(1,4,2,1),(3,4,0,1),(8,0,2,1),(0,0,2,1),(7,0,2,1),(8,4,2,1),(4,0,2,1),(9,5,3,1),(0,5,1,1),(6,2,3,1),(5,4,2,2),(5,7,3,1)):ins(F if r==1 else L,x,y,d)
for k in range(4):
    y=8+3*k
    asm(0,y,'logistic-science-pack');asm(7,y,'logistic-science-pack')
    ins(F,3,y+1,3);ins(L,3,y+2,1);ins(L,6,y+1,1);ins(F,6,y+2,3)
add("transport-belt",5.5,6.5,direction=12)
for y in range(6,20):add("transport-belt",4.5,y+.5,direction=8)
for y in range(9,20):add("transport-belt",5.5,y+.5,direction=8)
P=[(add("medium-electric-pole",x+.5,y+.5),x,y) for x,y in((3,14),(3,17),(6,14),(1,0),(0,4),(6,3),(5,8))]
wires=[];done=[P[0]];rest=P[1:]
while rest:
    d,a,b=min((((a[1]-b[1])**2+(a[2]-b[2])**2)**.5,a,b) for a in done for b in rest)
    assert d<=9;wires.append([a[0],5,b[0],5]);done.append(b);rest.remove(b)
def src(x,y,n):add("infinity-chest",x+.5,y+.5,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":n,"count":1000,"mode":"exactly"}]})
src(0,-1,"copper-plate")
for x,y in((4,-1),(7,-1),(8,-1),(10,5),(-1,5)):src(x,y,"iron-plate")
add("loader",5.5,21,direction=8,type="input");add("steel-chest",5.5,22.5)
add("electric-energy-interface",3,21)
bp={"blueprint":{"item":"blueprint","version":562949954207746,"entities":es,"wires":wires}}
open('blueprint.txt','w').write("0"+base64.b64encode(zlib.compress(json.dumps(bp).encode(),9)).decode())
E
cat > sim.py <<'E'
import json,zlib,base64
from collections import Counter
rec=json.load(open('gamedata.json'))['recipe']
b=json.loads(zlib.decompress(base64.b64decode(open('blueprint.txt').read()[1:])))['blueprint']
es=b['entities'];V={0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}
SZ={'assembling-machine-2':(3,3),'electric-energy-interface':(2,2),'loader':(1,2)}
SC={'infinity-chest','steel-chest','loader','electric-energy-interface'}
occ={};cells={}
for e in es:
    w,h=SZ.get(e['name'],(1,1));x=e['position']['x']-w/2;y=e['position']['y']-h/2
    assert x==int(x) and y==int(y)
    cells[e['entity_number']]=c=[(int(x)+i,int(y)+j) for i in range(w) for j in range(h)]
    for q in c: assert q not in occ,(q,e);occ[q]=e
core=[c for e in es if e['name'] not in SC for c in cells[e['entity_number']]]
x0,x1=min(c[0] for c in core),max(c[0] for c in core);y0,y1=min(c[1] for c in core),max(c[1] for c in core)
print('footprint',x1-x0+1,y1-y0+1,Counter(e['name'] for e in es))
poles=[cells[e['entity_number']][0] for e in es if 'pole' in e['name']]
for e in es:
    if e['name'] in SC:assert not any(x0<=a<=x1 and y0<=c<=y1 for a,c in cells[e['entity_number']])
    if e['name'] in('assembling-machine-2','electric-energy-interface') or 'inserter' in e['name']:
        assert any(abs(a-p)<=3 and abs(c-q)<=3 for a,c in cells[e['entity_number']] for p,q in poles),e
adj={e['entity_number']:set() for e in es if 'pole' in e['name']}
for a,_,c,_ in b['wires']:adj[a].add(c);adj[c].add(a)
s=set();t=[next(iter(adj))]
while t:
    n=t.pop()
    if n not in s:s.add(n);t+=adj[n]
assert len(s)==len(adj)
# sim; belt lanes: lane 0 left,1 right; items [pos 0..31], spacing 8
belts={cells[e['entity_number']][0]:dict(d=V[e['direction']],l=[[],[]]) for e in es if e['name']=='transport-belt'}
nxt={c:(c[0]+B['d'][0],c[1]+B['d'][1]) for c,B in belts.items()}
order=[];
def vis(c):
    if c in order:return
    if nxt[c] in belts:
        n=belts[nxt[c]];side=n['d']!=belts[c]['d']
        if side:assert sum(v==nxt[c] for v in nxt.values())==1,'sideload'
        vis(nxt[c])
    order.append(c)
for c in belts:vis(c)
A={e['entity_number']:dict(r=rec[e['recipe']],i=Counter(),o=0,p=None,n=0) for e in es if 'recipe' in e}
for a in A.values():
    a['need']={z['name']:z['amount'] for z in a['r']['ingredients']};a['q']=a['r']['results'][0]['amount'];a['T']=a['r'].get('energy_required',.5)/.75*60;a['pr']=0.
I=[]
for e in es:
    if 'inserter' not in e['name']:continue
    r=2 if 'long' in e['name'] else 1;c=cells[e['entity_number']][0];d=V[e['direction']]
    I.append(dict(c=c,f=(c[0]+d[0]*r,c[1]+d[1]*r),t=(c[0]-d[0]*r,c[1]-d[1]*r),m=(-d[0],-d[1]),h=None,w=0,T={'inserter':36,'fast-inserter':13,'long-handed-inserter':25}[e['name']]))
    assert I[-1]['f'] in occ and I[-1]['t'] in occ,e
out=Counter();log=[];cons=Counter()
def wants(t,it):
    e=occ[t]
    if t in belts:return True
    if e['name']=='assembling-machine-2':
        a=A[e['entity_number']];return it in a['need'] and a['i'][it]<2*a['need'][it]
    return False
for tick in range(900*60):
    for c in order:
        B=belts[c]
        for k in(0,1):
            l=B['l'][k];n=nxt[c]
            lim=99
            for j,it in enumerate(l):
                np=it[0]+1
                if np>lim-8 and j:np=it[0]
                if j==0:
                    if n in belts:
                        nl=belts[n]['l'][k];cap=(nl[-1][0]+32-8) if nl else 99
                        if np>cap:np=it[0]
                    elif occ.get(n,{}).get('name')!='loader':np=min(np,31)
                it[0]=max(np,it[0]) if np!=it[0] else np;lim=it[0]
            if l and l[0][0]>=32:
                it=l.pop(0)
                if n in belts:it[0]-=32;belts[n]['l'][k].append(it)
                else:
                    out[it[1]]+=1
                    if tick>=36000:log.append(it[1])
    for a in A.values():
        if a['p'] is None and a['o']<2*a['q']+2 and all(a['i'][z]>=v for z,v in a['need'].items()):
            for z,v in a['need'].items():a['i'][z]-=v
            a['p']=1
        if a['p']:
            a['pr']+=1
            if a['pr']>=a['T']:a['pr']-=a['T'];a['o']+=a['q'];a['p']=None;a['n']+=1
    for s in I:
        if s['w']>0:s['w']-=1;continue
        if s['h'] is None:
            f=s['f'];e=occ[f]
            if f in belts:
                for k in(0,1):
                    g=[it for it in belts[f]['l'][k] if wants(s['t'],it[1])]
                    if g:belts[f]['l'][k].remove(g[0]);s['h']=g[0][1];break
            elif e['name']=='infinity-chest':
                n=e['infinity_settings']['filters'][0]['name']
                if wants(s['t'],n):s['h']=n;cons[n]+=1
            else:
                a=A[e['entity_number']];n=a['r']['name']
                if a['o'] and wants(s['t'],n):a['o']-=1;s['h']=n
            if s['h']:s['w']=s['T']
        else:
            t=s['t']
            if t in belts:
                B=belts[t];d=B['d'];cr=d[0]*s['m'][1]-d[1]*s['m'][0];assert cr
                l=B['l'][1 if cr>0 else 0]
                if any(abs(it[0]-16)<8 for it in l):continue
                l.append([16,s['h']]);l.sort(key=lambda z:-z[0])
            elif wants(t,s['h']) or 1:A[occ[t]['entity_number']]['i'][s['h']]+=1
            s['h']=None;s['w']=s['T']
print('out',dict(out),'rate',Counter(log),len(log)/300)
print([(a['r']['name'],round(a['n']/900,3)) for a in A.values()])
print({c:[Counter(i[1] for i in l) for l in belts[c]['l']] for c in((4,8),(4,19))})
E
python3 build.py && timeout 100 python3 sim.py

=== RESULT
footprint 10 20 Counter({'transport-belt': 26, 'fast-inserter': 20, 'assembling-machine-2': 13, 'long-handed-inserter': 9, 'medium-electric-pole': 7, 'infinity-chest': 6, 'loader': 1, 'steel-chest': 1, 'electric-energy-interface': 1})
out {'logistic-science-pack': 850} rate Counter({'logistic-science-pack': 301}) 1.0033333333333334
[('iron-gear-wheel', 1.499), ('inserter', 0.978), ('transport-belt', 0.518), ('electronic-circuit', 0.982), ('copper-cable', 1.476), ('logistic-science-pack', 0.122), ('logistic-science-pack', 0.121), ('logistic-science-pack', 0.119), ('logistic-science-pack', 0.119), ('logistic-science-pack', 0.118), ('logistic-science-pack', 0.117), ('logistic-science-pack', 0.116), ('logistic-science-pack', 0.114)]
{(4, 8): [Counter({'inserter': 1}), Counter({'transport-belt': 4})], (4, 19): [Counter(), Counter({'transport-belt': 4})]}

=== TEXT
The 10×20 design is saved and simulates at 1.0 pack/s. One more quick check on 10×19: does it work if raw plates can also come in on short belts?

=== CALL Bash
cd /work; python3 - <<'E'
s=open('s.py').read()
s=s.replace("raw={p:[i for i in ALL if not inside(i[3])","raw={p:[i for i in ALL if (not inside(i[3]) or i[3] in free)")
# picked-up cell must stay free of machines
s=s.replace("reqs=[(n,[q for q in l if q[0] not in occ],k)","reqs=[(n,[q for q in l if q[0] not in occ and (len(n)>2 or n in('EI','GI','GB') or q[3] not in occ)],k)")
s=s.replace("('CE1',","('CE1x',").replace("('CE2',","('CE2x',").replace("n in('EI','GI','GB')","n in('EI','GI','GB') ")
s=s.replace("cnt[2]+=1","cnt[2]+=1;print('CAND',dict(G=g,I=i,B=b,E=e,C=c),[(n,len(l)) for n,l,_ in reqs],next(assign(reqs,frozenset())))")
s=s.replace("('G1',","('G',").replace("('G2',","('G',").replace("('I0',","('I',").replace("('B0',","('B',").replace("('E0',","('E',").replace("('C0',","('C',")
open('u.py','w').write(s)
E
for h in 18 19;do for n in 3 4 5 6;do echo $h $n 4;done;done|xargs -P4 -I{} sh -c 'set -- {}; timeout 50 python3 u.py $1 $2 $3 40 > u_$1_$2'; for f in u_*;do [ $f = u.py ]||{ echo $f;grep -c CAND $f;tail -n1 $f|cut -c1-1200;};done

=== RESULT
u_18_3
0
end [0, 0, 0, 0, 0, 0] 0
u_18_4
0
end [2, 0, 0, 0, 0, 0] 0
u_18_5
0
end [0, 0, 0, 0, 0, 0] 0
u_18_6
0
end [0, 0, 0, 0, 0, 0] 0
u_19_3
0
end [1, 0, 0, 0, 0, 0] 0
u_19_4
112
FOUND 19 4 4 {'G': (7, 0), 'I': (6, 4), 'B': (3, 1), 'E': (0, 4), 'C': (0, 0), 'ins': [('C', ((3, 0), 3, 1, (4, 0), (2, 0))), ('EI', ((4, 4), 1, 2, (2, 4), (6, 4))), ('G', ((9, 3), 0, 1, (9, 4), (9, 2))), ('CE1x', ((1, 3), 2, 1, (1, 2), (1, 4))), ('G', ((5, 0), 1, 2, (3, 0), (7, 0))), ('CE2x', ((2, 3), 2, 1, (2, 2), (2, 4))), ('GI', ((7, 3), 2, 1, (7, 2), (7, 4))), ('GB', ((6, 2), 3, 1, (7, 2), (5, 2))), ('E', ((3, 6), 3, 1, (4, 6), (2, 6))), ('B', ((4, 0), 2, 1, (4, -1), (4, 1))), ('I', ((9, 5), 3, 1, (10, 5), (8, 5))), ('Io', ((5, 6), 3, 1, (6, 6), (4, 6))), ('Bo', ((5, 4), 2, 1, (5, 3), (5, 5)))], 'belt': [(5, 5), (4, 5), (4, 6), (4, 7), (4, 8), (4, 9), (4, 10), (4, 11), (4, 12), (4, 13), (4, 14), (4, 15), (4, 16), (4, 17), (4, 18)], 'poles': [(3, 13), (3, 16), (6, 13), (0, 3), (6, 0), (6, 3), (5, 7)]}
u_19_5
0
end [1, 0, 0, 0, 0, 0] 0
u_19_6
0
end [0, 0, 0, 0, 0, 0] 0

=== CALL Bash
cd /work; python3 - <<'E'
s=open('u.py').read()
i=s.index("def polecover")
s=s[:i]+'''
def assign2(reqs,used,picks):
  if not reqs: yield [],picks;return
  best=None
  for i,(n,cs,k) in enumerate(reqs):
    f=[c for c in cs if c[0] not in used and c[0] not in picks and (n not in 'GIBEC' or not inside(c[3]) or (c[3] not in used and picks.get(c[3],n=='C')==(n=='C')))]
    if not f:return
    if best is None or len(f)<len(best[1]):best=(i,f)
  i,f=best;n=reqs[i][0];rest=reqs[:i]+reqs[i+1:]
  for c in f:
    p=picks
    if n in 'GIBEC' and inside(c[3]):p={**picks,c[3]:n=='C'}
    for r,q in assign2(rest,used|{c[0]},p): yield [(n,c)]+r,q
def edge(c):return c[1]==0 or c[0] in(0,W-1)
def feed(picks,fc):
  # returns belt cells dict cell->mat or None (greedy BFS)
  bel={}
  for m in(True,False):
    todo=[p for p,x in picks.items() if x==m]
    todo.sort(key=lambda p:not edge(p))
    for p in todo:
      if p in bel:continue
      seen={p:None};q=[p];hit=None
      for c in q:
        if edge(c) or (c in bel and bel[c]==m):hit=c;break
        for d in D:
          z=(c[0]+d[0],c[1]+d[1])
          if z in seen or not(z in fc or bel.get(z)==m) or picks.get(z,m)!=m:continue
          seen[z]=c;q.append(z)
      if hit is None:return None
      while hit is not None:
        bel[hit]=m;hit=seen[hit]
  return bel
'''+s[i:]
s=s.replace("next(assign(reqs,frozenset())))","0,flush=True)")
s=s.replace("if next(assign(reqs,frozenset()),None) is None","if next(assign2(reqs,frozenset(),{}),None) is None")
s=s.replace("for a in itertools.islice(assign(reqs,cells|{z[0],y[0]}),20):","for a,pk in itertools.islice(assign2(reqs,cells|{z[0],y[0]},{}),400):")
s=s.replace("fc=free-occ-us\n","fc=free-occ-us;fb=feed(pk,fc)\n                if fb is None:continue\n                cnt[4]+=1;fc=fc-set(fb)\n")
s=s.replace("poles=pc)","poles=pc,feed=fb)")
s=s.replace("found>=3","found>=6")
# shard by placement index
s=s.replace("cnt[2]+=1;","cnt[2]+=1\n          if cnt[2]%4!=int(sys.argv[5]):continue\n          ")
s=s.replace("print('CAND'","0 and print('CAND'")
open('v.py','w').write(s)
E
for k in 0 1 2 3;do timeout 170 python3 v.py 19 4 4 160 $k > v_$k & done;wait;tail -n 2 v_?|cut -c1-1800

=== RESULT
[1]   Done                    timeout 170 python3 v.py 19 4 4 160 $k > v_$k
[3]-  Done                    timeout 170 python3 v.py 19 4 4 160 $k > v_$k
[4]+  Done                    timeout 170 python3 v.py 19 4 4 160 $k > v_$k
[2]+  Done                    timeout 170 python3 v.py 19 4 4 160 $k > v_$k
==> v_0 <==
42 458 572
end [844, 400, 240, 1200, 0, 0] 0

==> v_1 <==
42 458 572
end [844, 400, 240, 1200, 0, 0] 0

==> v_2 <==
42 458 572
end [844, 400, 240, 400, 0, 0] 0

==> v_3 <==
42 458 572
end [844, 400, 240, 400, 0, 0] 0

=== CALL Bash
cd /work; sed -i 's/{}),400)/{}),300000)/' v.py
for k in 0 1 2 3;do timeout 100 python3 v.py 19 4 4 90 $k > v_$k & done;wait;tail -n 2 v_?|cut -c1-1500

=== RESULT
[1]   Done                    timeout 100 python3 v.py 19 4 4 90 $k > v_$k
[3]-  Done                    timeout 100 python3 v.py 19 4 4 90 $k > v_$k
[4]+  Done                    timeout 100 python3 v.py 19 4 4 90 $k > v_$k
[2]+  Done                    timeout 100 python3 v.py 19 4 4 90 $k > v_$k
==> v_0 <==
42 458 572
end [844, 400, 240, 12384, 0, 0] 0

==> v_1 <==
42 458 572
end [844, 400, 240, 15840, 0, 0] 0

==> v_2 <==
FOUND 19 4 4 {'G': (7, 0), 'I': (6, 4), 'B': (3, 1), 'E': (1, 4), 'C': (0, 0), 'ins': [('EI', ((4, 4), 1, 2, (2, 4), (6, 4))), ('G', ((9, 3), 0, 1, (9, 4), (9, 2))), ('C', ((0, 3), 0, 1, (0, 4), (0, 2))), ('CE1x', ((1, 3), 2, 1, (1, 2), (1, 4))), ('CE2x', ((2, 3), 2, 1, (2, 2), (2, 4))), ('G', ((5, 0), 1, 2, (3, 0), (7, 0))), ('B', ((4, 0), 2, 1, (4, -1), (4, 1))), ('E', ((0, 6), 1, 1, (-1, 6), (1, 6))), ('GI', ((7, 3), 2, 2, (7, 1), (7, 5))), ('GB', ((6, 2), 3, 1, (7, 2), (5, 2))), ('I', ((9, 5), 3, 1, (10, 5), (8, 5))), ('Io', ((5, 6), 3, 1, (6, 6), (4, 6))), ('Bo', ((5, 4), 2, 1, (5, 3), (5, 5)))], 'belt': [(5, 5), (4, 5), (4, 6), (4, 7), (4, 8), (4, 9), (4, 10), (4, 11), (4, 12), (4, 13), (4, 14), (4, 15), (4, 16), (4, 17), (4, 18)], 'poles': [(0, 5), (6, 3), (3, 13), (6, 13), (3, 16), (5, 7)], 'feed': {(0, 4): True, (9, 4): False, (3, 0): False, (6, 0): False, (6, 1): False, (7, 1): False}}
end [844, 400, 240, 1735, 21, 0] 1

==> v_3 <==
FOUND 19 4 4 {'G': (0, 0), 'I': (1, 4), 'B': (4, 1), 'E': (6, 4), 'C': (7, 0), 'ins': [('EI', ((5, 4), 3, 2, (7, 
[... shortened]

=== TEXT
That check turned up a valid 10×19 layout. I'll build it, extend the simulator to handle the input loaders, and test it.

=== CALL Bash
cd /work; cp blueprint.txt bp200.txt; python3 - <<'E'
s=open('build.py').read()
a=s.index("for p,r in(((7,1)");b=s.index('F="fast');s=s[:a]+"for p,r in(((7,0),'iron-gear-wheel'),((6,4),'inserter'),((3,1),'transport-belt'),((1,4),'electronic-circuit'),((0,0),'copper-cable')):asm(*p,r)\n"+s[b:]
a=s.index("for x,y,d,r in(");b=s.index("for k in range(4)")
s=s[:a]+'''for x,y,d,r in((4,4,1,2),(9,3,0,1),(0,3,0,1),(1,3,2,1),(2,3,2,1),(5,0,1,2),(4,0,2,1),(0,6,1,1),(7,3,2,1),(6,2,3,1),(9,5,3,1),(5,6,3,1),(5,4,2,1)):ins(F if r==1 else L,x,y,d)
'''+s[b:]
s=s.replace("y=8+3*k","y=7+3*k").replace("5.5,6.5,direction=12)",'5.5,5.5,direction=12)\nadd("transport-belt",.5,4.5,direction=4);add("transport-belt",9.5,4.5,direction=12);add("transport-belt",3.5,.5,direction=8)')
s=s.replace("range(6,20)","range(5,19)").replace("range(9,20)","range(8,19)")
s=s.replace("((3,14),(3,17),(6,14),(1,0),(0,4),(6,3),(5,8))","((0,5),(6,3),(3,13),(6,13),(3,16),(5,7))")
a=s.index('src(0,-1');b=s.index('add("electric');s=s[:a]+'''src(-3,4,"copper-plate")
for x,y in((3,-3),(4,-1),(12,4),(10,5),(-1,6)):src(x,y,"iron-plate")
add("loader",-1,4.5,direction=4,type="output");add("loader",11,4.5,direction=12,type="output");add("loader",3.5,-1,direction=8,type="output")
add("loader",5.5,20,direction=8,type="input");add("steel-chest",5.5,21.5)
'''+s[b:].replace("3,21)","3,20)")
open('build19.py','w').write(s)
t=open('sim.py').read()
t=t.replace("w,h=SZ.get(e['name'],(1,1));","w,h=SZ.get(e['name'],(1,1))\n    if e['name']=='loader' and e['direction'] in(4,12):w,h=h,w\n    ")
t=t.replace("out=Counter();","""feeds=[]
for e in es:
    if e['name']=='loader':
        d=V[e['direction']];cs=cells[e['entity_number']];cs=sorted(cs,key=lambda c:c[0]*d[0]+c[1]*d[1])
        back=(cs[0][0]-d[0],cs[0][1]-d[1]);fr=(cs[1][0]+d[0],cs[1][1]+d[1])
        if e['type']=='output':
            assert belts[fr]['d']==d;feeds.append((fr,occ[back]['infinity_settings']['filters'][0]['name']))
        else:assert belts[back]['d']==d and occ[fr]['name']=='steel-chest'
print(feeds)
out=Counter();""",1)
t=t.replace("    for c in order:\n        B=belts[c]","""    for c,n in feeds:
        for l in belts[c]['l']:
            if not l or l[-1][0]>=8:l.append([0,n]);cons[n]+=1
    for c in order:
        B=belts[c]""")
open('sim.py','w').write(t)
E
python3 build19.py && timeout 100 python3 sim.py
python3 - <<'E'
import json,zlib,base64
b=json.loads(zlib.decompress(base64.b64decode(open('/work/blueprint.txt').read()[1:])))['blueprint']
g={}
for e in b['entities']:
    n=e['name'];p=e['position'];d={0:'N',4:'E',8:'S',12:'W'}.get(e.get('direction'),'')
    if n.startswith('ass'):
        for i in(-1,0,1):
            for j in(-1,0,1):g[int(p['x']-.5)+i,int(p['y']-.5)+j]=e['recipe'][:2]+' '
    elif 'x' in p and p['x']%1 and p['y']%1:
        import math;g[math.floor(p['x']),math.floor(p['y'])]={'t':'b','f':'f','l':'l','m':'P','i':'*','s':'O'}[n[0]]+d+' '
for y in range(-3,22):print('%3d '%y+''.join(g.get((x,y),'.').ljust(3) for x in range(-3,13)))
E

=== RESULT
footprint 10 19 Counter({'transport-belt': 29, 'fast-inserter': 19, 'assembling-machine-2': 13, 'long-handed-inserter': 10, 'medium-electric-pole': 6, 'infinity-chest': 6, 'loader': 4, 'steel-chest': 1, 'electric-energy-interface': 1})
[((0, 4), 'copper-plate'), ((9, 4), 'iron-plate'), ((3, 0), 'iron-plate')]
out {'logistic-science-pack': 869} rate Counter({'logistic-science-pack': 299}) 0.9966666666666667
[('iron-gear-wheel', 1.499), ('inserter', 0.997), ('transport-belt', 0.499), ('electronic-circuit', 0.998), ('copper-cable', 1.499), ('logistic-science-pack', 0.123), ('logistic-science-pack', 0.123), ('logistic-science-pack', 0.122), ('logistic-science-pack', 0.122), ('logistic-science-pack', 0.121), ('logistic-science-pack', 0.121), ('logistic-science-pack', 0.119), ('logistic-science-pack', 0.117)]
Traceback (most recent call last):
  File "/work/sim.py", line 125, in <module>
    print({c:[Counter(i[1] for i in l) for l in belts[c]['l']] for c in((4,8),(4,19))})
                                                ~~~~~^^^
KeyError: (4, 19)
 -3 .  .  .  .  .  .  *  .  .  .  .  .  .  .  .  .  
 -2 .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  
 -1 .  .  .  .  .  .  .  *  .  .  .  .  .  .  .  .  
  0 .  .  .  co co co bS fN lW .  ir ir ir .  .  .  
  1 .  .  .  co co co tr tr tr .  ir ir ir .  .  .  
  2 .  .  .  co co co tr tr tr fE ir ir ir .  .  .  
  3 .  .  .  fS fN fN tr tr tr P  fN .  fS .  .  .  
  4 *  .  .  bE el el el lW fN in in in bW .  .  *  
  5 .  .  .  P  el
[... shortened]

=== TEXT
I've built a 10 × 19 block (190 tiles) that should make 1 logistic science pack per second. It's saved in `/work/blueprint.txt`. I couldn't run Factorio here, so I tested it with a simulator I wrote instead.

**Simulated result:** after a 600 s warm-up, 299 packs arrived in the output chest over 300 s, or 0.997 per second. The pass mark is 0.95. The simulator reads the finished blueprint string and also checks for:
- overlapping entities
- pole coverage and wiring
- chests and loaders sitting outside the block

**Design:**
- **Machines:** there are 13 assembling-machine-2s. Five make gears, copper cable, circuits, inserters and transport belts, one machine each. The other eight make science packs.
- **Material flow:** the five part-making machines pass items straight to each other by inserter. One belt then carries inserters on one lane and transport belts on the other, between two rows of four science machines. A second belt takes the packs out to the chest.
- **Supplies:** plates enter from the edges, through three loaders and three chest-fed inserters.

**Where it's tight:** the gear, cable and science machines all have to run at full speed to reach 1 pack per second. The slack is therefore the 5% the pass mark allows, not spare machines.

**Size:** my searches found no working layout at 10 × 18 or 12 × 16. They only covered this style of layout, so a very different design could still be smaller.

I kept an earlier 10 × 20 version in `/work/bp200.txt`, which also simulated at 1.0 pack per second.
