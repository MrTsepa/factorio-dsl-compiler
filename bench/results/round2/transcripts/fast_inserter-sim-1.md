
=== CALL Bash
cd /work; ls -la; python3 -c "
import json
d=json.load(open('gamedata.json'))
print(d.keys())
for k,v in d.items():
  s=json.dumps(v)
  print(k,s[:1500])
r=d.get('recipes',{})
for n in ['fast-inserter','inserter','electronic-circuit','copper-cable','iron-gear-wheel']:
  print(n, r.get(n) if isinstance(r,dict) else [x for x in r if x.get('name')==n])
"; which fsim; fsim --help | head -40

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 23:32 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 23:32 gamedata.json
dict_keys(['factorio_version', 'entity', 'recipe'])
factorio_version "2.0.76"
entity {"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"}, "chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position"
[... shortened]

=== CALL Bash
cd /work; python3 -c "
import json
d=json.load(open('gamedata.json'))
for n in ['fast-inserter','inserter','electronic-circuit','copper-cable','iron-gear-wheel']:
  print(n, d['recipe'].get(n))
for k,v in d['entity'].items(): print(k,json.dumps(v)[:900] if 'inserter' in k or 'pole' in k or 'belt' in k or 'machine-1' in k or 'station' in k else '')
"

=== RESULT
fast-inserter {'ingredients': [{'amount': 2, 'name': 'electronic-circuit', 'type': 'item'}, {'amount': 2, 'name': 'iron-plate', 'type': 'item'}, {'amount': 1, 'name': 'inserter', 'type': 'item'}], 'name': 'fast-inserter', 'results': [{'amount': 1, 'name': 'fast-inserter', 'type': 'item'}], 'type': 'recipe'}
inserter {'ingredients': [{'amount': 1, 'name': 'electronic-circuit', 'type': 'item'}, {'amount': 1, 'name': 'iron-gear-wheel', 'type': 'item'}, {'amount': 1, 'name': 'iron-plate', 'type': 'item'}], 'name': 'inserter', 'results': [{'amount': 1, 'name': 'inserter', 'type': 'item'}], 'type': 'recipe'}
electronic-circuit {'ingredients': [{'amount': 1, 'name': 'iron-plate', 'type': 'item'}, {'amount': 3, 'name': 'copper-cable', 'type': 'item'}], 'name': 'electronic-circuit', 'results': [{'amount': 1, 'name': 'electronic-circuit', 'type': 'item'}], 'type': 'recipe'}
copper-cable {'ingredients': [{'amount': 1, 'name': 'copper-plate', 'type': 'item'}], 'name': 'copper-cable', 'results': [{'amount': 2, 'name': 'copper-cable', 'type': 'item'}], 'type': 'recipe'}
iron-gear-wheel {'ingredients': [{'amount': 2, 'name': 'iron-plate', 'type': 'item'}], 'name': 'iron-gear-wheel', 'results': [{'amount': 1, 'name': 'iron-gear-wheel', 'type': 'item'}], 'type': 'recipe'}
assembling-machine-2 
chemical-plant 
electric-energy-interface 
electric-furnace 
infinity-chest 
infinity-pipe 
inserter {"collision_box": [[-0.15, -0.15], [0.15, 0.15]], "extension_speed": 0.035, "insert_position": [0, 1.
[... shortened]

=== CALL Bash
which g++ gcc clang rustc go node tcc; nproc; python3 -c "import numba"; cd /work; python3 -c "
import json
d=json.load(open('gamedata.json'))
for n in ['fast-inserter','medium-electric-pole','small-electric-pole','substation','electric-energy-interface']: print(d['entity'][n])"; cat $(which fsim)|head -20

=== RESULT
/usr/bin/g++
/usr/bin/gcc
/usr/bin/clang
/root/.cargo/bin/rustc
/usr/local/go/bin/go
/opt/node22/bin/node
4
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numba
ModuleNotFoundError: No module named 'numba'
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    for n in ['fast-inserter','medium-electric-pole','small-electric-pole','substation','electric-energy-interface']: print(d['entity'][n])
                                                                                                                            ~~~~~~~~~~~^^^
KeyError: 'fast-inserter'
#!/bin/sh
FACTORIO_DIR=/opt/bench/game exec python3 /opt/bench/score.py fast_inserter "${1:-/work/blueprint.txt}"

=== CALL Bash
mkdir -p /work/s; cd /work/s; cat > sa.cpp <<'E'
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 M;
int W,H,NP,sub; int N;
struct S{int s,d,f;}; // s/d: -1 outside ; f: need fast
// 0-2 C,3-4 E,5 G,6 I,7 F
vector<S> sl={{-1,0,1},{-1,1,1},{-1,2,1},{-1,3,1},{-1,4,1},{-1,5,1},{-1,6,0},{-1,7,1},{7,-1,0},{5,6,0},{6,7,0},
{0,3,1},{0,3,0},{2,4,1},{2,4,0},{1,3,1},{1,4,1},{3,7,1},{4,7,0},{4,6,0}};
int X[16],Y[16],sz[16]; int occ[24][24]; mt19937_64 rng;
int own[400]; vector<int> cand[32]; int vis[400],vs; int asg[32];
bool aug(int s){for(int t:cand[s])if(vis[t]!=vs){vis[t]=vs;if(own[t]<0||aug(own[t])){own[t]=s;return true;}}return false;}
double unif(){return (rng()>>11)*0x1p-53;}
int um;
double eval(){
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)occ[y][x]=-1;
 int ov=0;
 for(int i=0;i<N;i++)for(int a=0;a<sz[i];a++)for(int b=0;b<sz[i];b++){int&o=occ[Y[i]+a][X[i]+b];if(o>=0)ov++;o=i;}
 if(ov>0)return 1e9;
 double c=0;int R=sub?8:3; // coverage half-range in tiles
 auto cov=[&](int x0,int y0,int x1,int y1){for(int i=8;i<N;i++){int lx=X[i]-R,hx=X[i]+sz[i]-1+R,ly=Y[i]-R,hy=Y[i]+sz[i]-1+R;if(x1>=lx&&x0<=hx&&y1>=ly&&y0<=hy)return true;}return false;};
 for(int i=0;i<8;i++)if(!cov(X[i],Y[i],X[i]+2,Y[i]+2))c+=1;
 for(auto&v:cand)v.clear();
 static int id[9][9][2]; // unused
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(occ[y][x]<0){ if(!cov(x,y,x,y))continue;
  for(int L=1;L<=2;L++)for(int ax=0;ax<2;ax++){int dx=ax?0:L,dy=ax?L:0;
   auto g=[&](int xx,int yy){return xx<0||yy<0||xx>=W||yy>=H?-1:occ[yy][xx]<0||occ[yy][xx]>=8?-9:occ[yy][xx];};
   int a=g(x-dx,y-dy),b=g(x+dx,y+dy); if(a==-9||b==-9||a==b)continue;
   for(int k=0;k<(int)sl.size();k++){auto&s=sl[k];if(L==2&&s.f)continue;if((s.s==a&&s.d==b)||(s.s==b&&s.d==a))if(cand[k].empty()||cand[k].back()!=y*W+x)cand[k].push_back(y*W+x);}
  }}
 fill(own,own+W*H,-1);um=0;
 for(int k=0;k<(int)sl.size();k++){vs++;if(!aug(k)){um++;auto&s=sl[k];double d;
   if(s.s<0||s.d<0){int m=max(s.s,s.d);d=min(min(X[m],Y[m]),min(W-3-X[m],H-3-Y[m]));d=d==0?1:d-1;}
   else{int gx=abs(X[s.s]-X[s.d])-3,gy=abs(Y[s.s]-Y[s.d])-3;d=max(gx,gy)<1?1:max(gx,gy)-1; if(min(gx,gy)>=0)d+=min(gx,gy)+1;}
   c+=1+0.12*min(d,5.0);}}
 return c;}
int main(int c,char**v){W=atoi(v[1]);H=atoi(v[2]);NP=atoi(v[3]);sub=NP==0;if(sub)NP=1;double T=atof(v[4]);rng.seed(atoi(v[5]));
 N=8+NP;for(int i=0;i<N;i++)sz[i]=i<8?3:sub?2:1; auto t0=time(0);double best=1e9;int found=0;
 while(time(0)-t0<T){
  // init: random non overlapping
  for(int tr=0;;tr++){bool ok=true;static int o[24][24];memset(o,0,sizeof o);
   for(int i=0;i<N&&ok;i++){ok=false;for(int k=0;k<60;k++){int x=rng()%(W-sz[i]+1),y=rng()%(H-sz[i]+1);bool f=true;for(int a=0;a<sz[i];a++)for(int b=0;b<sz[i];b++)if(o[y+a][x+b])f=false;if(f){for(int a=0;a<sz[i];a++)for(int b=0;b<sz[i];b++)o[y+a][x+b]=1;X[i]=x;Y[i]=y;ok=true;break;}}}
   if(ok)break;}
  double cur=eval();int IT=1500000;
  for(int it=0;it<IT;it++){double te=0.9*pow(0.12/0.9,(double)it/IT);
   int sx[16],sy[16];memcpy(sx,X,sizeof X);memcpy(sy,Y,sizeof Y);
   int r=rng()%10,i=rng()%N;
   if(r<5){int n=1+(rng()%3==0);while(n--){int d=rng()%4;X[i]+=(d==0)-(d==1);Y[i]+=(d==2)-(d==3);i=rng()%N;}}
   else if(r<8){int a=rng()%8,b=rng()%8;swap(X[a],X[b]);swap(Y[a],Y[b]);}
   else if(r<9){X[i]=rng()%(W-sz[i]+1);Y[i]=rng()%(H-sz[i]+1);}
   else {int dx=rng()%3-1,dy=rng()%3-1;dx=(int)(rng()%3)-1;dy=(int)(rng()%3)-1;for(int j=0;j<N;j++)if(rng()%2){X[j]+=dx;Y[j]+=dy;}}
   bool ok=true;for(int j=0;j<N;j++)if(X[j]<0||Y[j]<0||X[j]+sz[j]>W||Y[j]+sz[j]>H)ok=false;
   double n=ok?eval():1e9;
   if(n<1e8&&(n<=cur||unif()<exp((cur-n)/te))){cur=n;}
   else{memcpy(X,sx,sizeof X);memcpy(Y,sy,sizeof Y);continue;}
   if(cur<best-1e-9||(cur==0)){best=cur;printf("%s %dx%d NP%d cost %.2f um %d\n",cur==0?"FOUND":"best",W,H,NP*(1-sub),cur,um);
     for(int y=0;y<H;y++){for(int x=0;x<W;x++){int o=occ[y][x];putchar(o>=0?"012EeGIFPPPPPP"[o]:own[y*W+x]>=0?'a'+own[y*W+x]:'.');}puts("");}
     if(cur==0){printf("J %d %d %d",W,H,sub);for(int j=0;j<N;j++)printf(" %d,%d",X[j],Y[j]);for(int t=0;t<W*H;t++)if(own[t]>=0)printf(" t%d,%d,%d",t%W,t/W,own[t]);puts("");fflush(stdout);return 0;}
     fflush(stdout);}
  }}
 printf("end %dx%d NP%d best %.2f\n",W,H,NP*(1-sub),best);}
E
g++ -O3 -march=native -o sa sa.cpp && for a in "13 9 0" "12 10 0" "11 11 0" "11 10 0"; do (timeout 100 ./sa $a 75 1 > o_${a// /_}; tail -14 o_${a// /_}) & done; wait

=== RESULT
..PP111EEE.
..PPb..EEE.
best 11x10 NP0 cost 4.60 um 4
cg.IIIjGGGf
222III.GGG.
222III.GGG.
222t.111000
.on.k111000
eeeeq111000
.eeeFFFpml.
.eeeFFFEEEd
..PPFFFEEE.
..PPih.EEE.
end 11x10 NP0 best 4.60
c..g...GGG.
best 11x11 NP0 cost 2.72 um 2
a..ih..IIIg
000FFFkIII.
000FFF.III.
000FFFseeee
.mlr...eee.
dEEE.PPeee.
.EEE.PPqon.
.EEEp111222
fGGG.111222
.GGG.111222
.GGG.b..c..
end 11x11 NP0 best 2.72
.222neee000.
.222.e..000.
best 12x10 NP0 cost 2.48 um 2
fGGGhjiIIIg.
.GGGFFFIII..
.GGGFFFIII..
....FFFrEEEd
b111PPstEEE.
.111PP..EEE.
.111qeeeml..
c222oeee000a
.222neee000.
.222.e..000.
end 12x10 NP0 best 2.48
EEE111FFFGGGf
EEE111FFFGGG.
d..b..ih.GGG.
best 13x9 NP0 cost 3.36 um 3
III..e...222c
IIIt.eeeo222.
III..eeen222.
iFFFseeeq111b
jFFF.....111.
hFFFrEEEp111.
GGGPPEEEm000a
GGGPPEEEl000.
GGG..d...000.
end 13x9 NP0 best 3.36
[1]   Done                    ( timeout 100 ./sa $a 75 1 > o_${a// /_}; tail -14 o_${a// /_} )
[2]   Done                    ( timeout 100 ./sa $a 75 1 > o_${a// /_}; tail -14 o_${a// /_} )
[3]-  Done                    ( timeout 100 ./sa $a 75 1 > o_${a// /_}; tail -14 o_${a// /_} )
[4]+  Done                    ( timeout 100 ./sa $a 75 1 > o_${a// /_}; tail -14 o_${a// /_} )

=== CALL Bash
cd /work/s; for a in "14 9 0" "13 10 0" "12 11 0" "15 9 0"; do (./sa $a 50 2 > "o_${a// /_}") & done; wait; for f in o_14* o_13_10* o_12_11* o_15*; do tail -16 $f; done

=== RESULT
[1]   Done                    ( ./sa $a 50 2 > "o_${a// /_}" )
[2]   Done                    ( ./sa $a 50 2 > "o_${a// /_}" )
[3]-  Done                    ( ./sa $a 50 2 > "o_${a// /_}" )
[4]+  Done                    ( ./sa $a 50 2 > "o_${a// /_}" )
ml....qs...III
EEEp111FFFkIII
EEE.111FFFGGGf
EEE.111FFFGGG.
d...b..ih.GGG.
best 14x9 NP0 cost 2.24 um 2
c222.e....IIIg
.222oeeet.III.
.222neeePPIII.
b111qeeePPkj..
.111..........
.111pEEEFFFGGG
a000mEEEFFFGGG
.000lEEEFFFGGG
.000.d..ih.f..
end 14x9 NP0 best 2.24
.000.eeetIII.
b111qeeeo222c
.111.eeen222.
.111.e...222.
best 13x10 NP0 cost 2.24 um 2
a000.PPi.GGGf
.000.PP..GGG.
.000.FFF.GGG.
.ml..FFF..j..
dEEErFFFk.III
.EEE.s....III
.EEE.eeet.III
b111qeeeo222c
.111.eeen222g
.111.e...222.
end 13x10 NP0 best 2.24
.GGGPP..000a
.GGGPPi.000.
........000.
best 12x11 NP0 cost 2.24 um 2
a..ih...GGGf
000FFFPPGGG.
000FFFPPGGG.
000FFFkIIIg.
.mlr...III..
dEEE.s.III..
.EEE...t....
.EEE.eeeo222
b111qeeen222
.111.eee.222
.111.e...c..
end 12x11 NP0 best 2.24
.111...........
.111pEEErFFFGGG
a000mEEE.FFFGGG
.000lEEE.FFFGGG
.000.d...ih.f..
best 15x9 NP0 cost 1.12 um 1
fGGGPP.ih..d...
.GGGPP.FFFrEEE.
.GGG...FFF.EEE.
gIII.k.FFF.EEE.
.III...s...pml.
.IIIteeeq111000
c222oeee.111000
.222neee.111000
.222.e...b..a..
end 15x9 NP0 best 1.12

=== CALL Bash
cd /work/s; python3 - <<'E'
s=open('sa.cpp').read()
s=s.replace("vector<int> cand[32]","vector<int> cand[64]").replace("int asg[32]","long ev=0")
s=s.replace("if(L==2&&s.f)continue;if((","if((")
s=s.replace("if(cand[k].empty()||cand[k].back()!=y*W+x)cand[k].push_back(y*W+x);}","{int t=y*W+x;if(L==1||!s.f)if(cand[k].empty()||cand[k].back()!=t)cand[k].push_back(t);if(s.f)if(cand[k+20].empty()||cand[k+20].back()!=t)cand[k+20].push_back(t);}}")
s=s.replace("um=0;\n for(int k","um=0;ev++;static int bk[400];\n for(int k")
# order: two-pass
s=s.replace("vs++;if(!aug(k)){um++;auto&s=sl[k];double d;","""vs++;if(!aug(k)){auto&s=sl[k];double d;double w=1;
   if(s.f){memcpy(bk,own,W*H*4);vs++;if(aug(k+20)){cand[k+40-0>63?63:k+40]=cand[k+20];vs++;if(aug(k+40))continue;w=0.5;memcpy(own,bk,W*H*4);}}
   um++;""").replace("cand[64]","cand[80]").replace("cand[k+40-0>63?63:k+40]","cand[k+40]")
s=s.replace("c+=1+0.12","c+=w+0.12*w")
s=s.replace("'a'+own[y*W+x]:","'a'+own[y*W+x]%20:").replace('printf("end','printf("ev %ld ",ev);printf("end')
open('sa.cpp','w').write(s)
E
g++ -O3 -march=native -o sa sa.cpp; for a in "15 9 0" "12 11 0" "12 12 0" "14 10 0"; do (./sa $a 50 2 > "o_${a// /_}") & done; wait; for f in o_15* o_12_1[12]* o_14_10*; do tail -16 $f; done

=== RESULT
[1]   Done                    ( ./sa $a 50 2 > "o_${a// /_}" )
[3]-  Done                    ( ./sa $a 50 2 > "o_${a// /_}" )
[4]+  Done                    ( ./sa $a 50 2 > "o_${a// /_}" )
[2]+  Done                    ( ./sa $a 50 2 > "o_${a// /_}" )
.mlp....s.tj222
dEEErrFFF...222
.EEE..FFFkIIIg.
.EEE..FFF.IIIc.
......ih..III..
best 15x9 NP0 cost 0.62 um 1
a...ddPPih.GGGf
000...PPFFFGGGc
000mEEErFFFGGG.
000lEEE.FFF.222
....EEE.s.kj222
....p.eee.o.222
bb111qeeetIIIg.
..111.eee.IIIc.
..111.e...III..
ev 7416062 end 15x9 NP0 best 0.62
fGGGjIII.000
.GGG.III.aa.
.GGG.g......
best 12x11 NP0 cost 0.56 um 1
....d...000a
bbPPEEEm000i
..PPEEEl000.
111pEEErrFFF
111......FFF
111qqeeesFFF
222oneee.k..
222n.eeetIII
222GGG.j.III
cfcGGGee.III
.f.GGG...g..
ev 7251789 end 12x11 NP0 best 0.56
222.ee...111
c........b..
FOUND 12x12 NP0 cost 0.00 um 0
f..ihh.000aa
GGG....000..
GGGFFF.000..
GGGFFF..ml..
.j.FFFrrEEEd
...k..PPEEE.
gIII.sPPEEE.
.III.....p..
.IIIteeeq111
c222oeee.111
.222neee.111
.222.e...b..
J 12 12 1 7,0 9,8 1,9 8,4 5,8 0,1 1,6 3,2 6,5 t0,0,5 t3,0,8 t4,0,47 t5,0,27 t10,0,40 t11,0,20 t8,3,12 t9,3,11 t1,4,9 t6,4,57 t7,4,37 t11,4,3 t3,5,10 t0,6,6 t5,6,18 t9,7,15 t4,8,19 t8,8,16 t0,9,2 t4,9,14 t4,10,13 t5,11,4 t9,11,1
.j..eee.111000
fGGGeee.111000
.GGGee..PPbaa.
.GGG....PPb...
FOUND 14x10 NP0 cost 0.00 um 0
.c.222ih..EEEd
gc.222FFFrEEE.
...222FFF.EEE.
III.koFFF.pml.
III.nns...pl..
IIIteeeq111000
.j..eee.111000
fGGGeee.111000
.GGGee..PPbaa.
.GGG....PPb...
J 14 10 1 11,5 8,5 3,0 10,0 4,5 
[... shortened]

=== CALL Bash
cd /work/s; cat > build.py <<'E'
import sys,json,zlib,base64
SL=[(-1,0),(-1,1),(-1,2),(-1,3),(-1,4),(-1,5),(-1,6),(-1,7),(7,-1),(5,6),(6,7),(0,3),(0,3),(2,4),(2,4),(1,3),(1,4),(3,7),(4,7),(4,6)]
REC=['copper-cable']*3+['electronic-circuit']*2+['iron-gear-wheel','inserter','fast-inserter']
def build(line,out):
    p=line.split()[1:];W,H,sub=map(int,p[:3]);pos=[];ins=[]
    for q in p[3:]:
        if q[0]=='t': ins.append(tuple(map(int,q[1:].split(','))))
        else: pos.append(tuple(map(int,q.split(','))))
    occ={}
    for i in range(8):
        for a in range(3):
            for b in range(3): occ[pos[i][0]+a,pos[i][1]+b]=i
    ents=[];wires=[]
    def add(name,x,y,**k):
        ents.append(dict(entity_number=len(ents)+1,name=name,position={'x':x,'y':y},**k));return len(ents)
    for i in range(8): add('assembling-machine-2',pos[i][0]+1.5,pos[i][1]+1.5,recipe=REC[i])
    poles=[]
    for x,y in pos[8:]:
        c=(x+1,y+1) if sub else (x+.5,y+.5); poles.append((add('substation' if sub else 'medium-electric-pole',*c),c))
    conn={0}
    while len(conn)<len(poles):
        d,i,j=min(((poles[i][1][0]-poles[j][1][0])**2+(poles[i][1][1]-poles[j][1][1])**2,i,j) for i in conn for j in range(len(poles)) if j not in conn)
        assert d<=81; conn.add(j); wires.append([poles[i][0],5,poles[j][0],5])
    chest={}
    def g(x,y): return occ.get((x,y),-9) if 0<=x<W and 0<=y<H else -1
    for x,y,k in ins:
        k%=20;s,d=SL[k];ok=False
        for L in (1,2):
            for dr,(dx,dy) in {0:(0,-1),4:(1,0),8:(0,1),12:(-1,0)}.items():
                a=(x+dx*L,y+dy*L);b=(x-dx*L,y-dy*L)
                if not ok and g(*a)==s and g(*b)==d:
                    ok=True;add('fast-inserter' if L==1 else 'long-handed-inserter',x+.5,y+.5,direction=dr)
                    if s==-1: it='copper-plate' if d<3 else 'iron-plate';assert chest.setdefault(a,it)==it
                    if d==-1: assert chest.setdefault(b,'OUT')=='OUT'
        assert ok,(x,y,k)
    for (x,y),it in chest.items():
        if it=='OUT': add('steel-chest',x+.5,y+.5)
        else: add('infinity-chest',x+.5,y+.5,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":it,"count":1000,"mode":"exactly"}]})
    r=9 if sub else 3.5
    for ex in range(-3,W+2):
        for ey in range(-3,H+2):
            if -2<ex<W and -2<ey<H: continue
            t={(ex+a,ey+b) for a in(0,1) for b in(0,1)}
            if t&set(chest): continue
            if any(abs(ex+1-c[0])<r+.7 and abs(ey+1-c[1])<r+.7 for _,c in poles):
                add('electric-energy-interface',ex+1,ey+1);break
        else: continue
        break
    else: assert 0,'no eei'
    s="0"+base64.b64encode(zlib.compress(json.dumps({"blueprint":{"item":"blueprint","version":562949954207746,"entities":ents,"wires":wires}}).encode())).decode()
    open(out,'w').write(s)
l=[l for l in open(sys.argv[1]) if l.startswith('J')][-1]
build(l,sys.argv[2])
E
for a in "14 9 0" "13 10 0" "12 11 0"; do (./sa $a 50 3 > "p_${a// /_}") & done
python3 build.py o_12_12_0 a.txt && python3 build.py o_14_10_0 /work/blueprint.txt && fsim /work/blueprint.txt; wait; for f in p_*; do tail -15 $f; done

=== RESULT
PASS  fast_inserter
  fast-inserter: 1.0/s delivered, target 1/s (first arrival 5 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  footprint 14x10 = 140 tiles, 8 machines, 50 entities
[1]   Done                    ( ./sa $a 50 3 > "p_${a// /_}" )
[2]-  Done                    ( ./sa $a 50 3 > "p_${a// /_}" )
[3]+  Done                    ( ./sa $a 50 3 > "p_${a// /_}" )
.GGG.III.aa.
.GGG.g......
best 12x11 NP0 cost 0.56 um 1
cfcGGG...g..
.f.GGGee.III
222GGG.j.III
222oneeetIII
222n.eee.k..
111qqeeesFFF
111......FFF
111pEEErrFFF
..PPEEEm000a
bbPPEEEl000i
....d...000.
ev 5593359 end 12x11 NP0 best 0.56
.eee.FFFEEEdd
...PPFFFEEE..
...PPih.EEE..
best 13x10 NP0 cost 0.62 um 1
bb...e...222c
...PPeeeo222.
111PPeeen222.
111qqeeesFFFi
111pEEErrFFFh
000mEEEt.FFF.
000lEEE..k...
000GGGjIII.g.
afaGGG.III...
.f.GGG.III...
ev 5517350 end 13x10 NP0 best 0.62
.mlp.FFF...222
dEEErFFFkIIIg.
.EEE.FFF.IIIc.
.EEE.ih..III..
best 14x9 NP0 cost 0.62 um 1
.i.PPe...222c.
...PPeeeo222b.
hFFFseeen222c.
.FFF.eeeqq111.
.FFFrrEEEp111.
000kmtEEE.111.
000IIIEEEGGGf.
000IIIdjdGGGb.
ag.III...GGGf.
ev 5399180 end 14x9 NP0 best 0.62

=== CALL Bash
cd /work/s; cat > sb.cpp <<'E'
#include <bits/stdc++.h>
using namespace std; typedef uint64_t U;
int W,H,NP,sub,N,NS;
struct S{int s,d,f;};
S sl[20]={{-1,0,1},{-1,1,1},{-1,2,1},{-1,3,1},{-1,4,1},{-1,5,1},{-1,6,0},{-1,7,1},{7,-1,0},{5,6,0},{6,7,0},
{0,3,1},{0,3,0},{2,4,1},{2,4,0},{1,3,1},{1,4,1},{3,7,1},{4,7,0},{4,6,0}};
enum{POLE=8,IB=9,CB=10,OB=11,FR=12,OUT=13};
struct St{int X[16],Y[16];int bx[6],by[6],bs[6],bt[6];bool ba[6];}s;
int sz[16];unsigned mk[14][14];int occ[40][40];
const unsigned FM=[]{unsigned m=0;for(int i=0;i<20;i++)if(sl[i].f)m|=1u<<i;return m;}();
uint64_t rs;inline uint64_t rng(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs>>3;}
double unif(){return (rng()&0xffffffff)/4294967296.0;}
U cf[20],ca[20];int nf,tx[200],ty[200];int own[64];U used,vis;U*cs(int k){return k<20?&cf[k]:&ca[k%20];}
// ids: 0-19 primary(fast if f), 20-39 alt any, 40-59 second alt any
bool aug(int k){U c=*cs(k)&~vis;U f=c&~used;if(f){int t=__builtin_ctzll(f);used|=1ull<<t;own[t]=k;return true;}
 while((c=*cs(k)&~vis)){int t=__builtin_ctzll(c);vis|=1ull<<t;if(aug(own[t])){own[t]=k;return true;}}return false;}
long ev=0;int um;
#define O(y,x) occ[(y)+4][(x)+4]
double eval(){
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)O(y,x)=FR;
 for(int i=0;i<N;i++)for(int a=0;a<sz[i];a++)for(int b=0;b<sz[i];b++){int&o=O(s.Y[i]+a,s.X[i]+b);if(o!=FR)return 1e9;o=min(i,8);}
 static const int DX[]={0,1,0,-1},DY[]={-1,0,1,0};
 double c=0;
 for(int i=0;i<NS;i++)if(s.ba[i]){int x=s.bx[i],y=s.by[i];int n=0;while(x>=0&&y>=0&&x<W&&y<H){int&o=O(y,x);if(o!=FR)return 1e9;o=IB+s.bt[i];x+=DX[s.bs[i]];y+=DY[s.bs[i]];if(++n>6)return 1e9;}}
 ev++;int R=sub?8:3;
 auto cov=[&](int x0,int y0,int x1,int y1){for(int i=8;i<N;i++)if(x1>=s.X[i]-R&&x0<=s.X[i]+sz[i]-1+R&&y1>=s.Y[i]-R&&y0<=s.Y[i]+sz[i]-1+R)return true;return false;};
 for(int i=0;i<8;i++)if(!cov(s.X[i],s.Y[i],s.X[i]+2,s.Y[i]+2))c+=1;
 memset(cf,0,sizeof cf);memset(ca,0,sizeof ca);nf=0;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(O(y,x)==FR){int a=O(y,x-1),b=O(y,x+1),e=O(y-1,x),f=O(y+1,x);
  unsigned m1=mk[a][b]|mk[b][a]|mk[e][f]|mk[f][e];a=O(y,x-2),b=O(y,x+2),e=O(y-2,x),f=O(y+2,x);
  unsigned m2=mk[a][b]|mk[b][a]|mk[e][f]|mk[f][e];if(!(m1|m2)||!cov(x,y,x,y))continue; if(nf>=64)return 1e9;
  U B=1ull<<nf;tx[nf]=x;ty[nf]=y;nf++;unsigned pr=m1|(m2&~FM);m2|=m1;for(;pr;pr&=pr-1)cf[__builtin_ctz(pr)]|=B;for(;m2;m2&=m2-1)ca[__builtin_ctz(m2)]|=B;}
 used=0;um=0;bool rel=false;int bk[64];
 static const int ord[20]={0,1,2,3,4,5,7,11,13,17,15,16,6,8,9,10,12,14,18,19};
 int fail[20],nfl=0;
 for(int q=0;q<20;q++){vis=0;if(!aug(ord[q]))fail[nfl++]=ord[q];}
 for(int q=0;q<nfl;q++){int k=fail[q];double w=1;vis=0;
  if(sl[k].f){U us=used;memcpy(bk,own,sizeof bk);if(aug(k+20)){vis=0;if(aug(k+40))continue;if((k==15||k==16)&&!rel){rel=true;continue;}w=.5;memcpy(own,bk,sizeof bk);used=us;}}
  um++;double d;auto&z=sl[k];
  if(z.s<0||z.d<0){int m=max(z.s,z.d);d=min(min(s.X[m],s.Y[m]),min(W-3-s.X[m],H-3-s.Y[m]));d=d==0?1:d-1;}
  else{int gx=abs(s.X[z.s]-s.X[z.d])-3,gy=abs(s.Y[z.s]-s.Y[z.d])-3;d=max(gx,gy)<1?1:max(gx,gy)-1;if(min(gx,gy)>=0)d+=min(gx,gy)+1;}
  c+=w*(1+.12*min(d,5.0));}
 return c;}
int main(int c,char**v){W=atoi(v[1]);H=atoi(v[2]);NP=atoi(v[3]);sub=NP==0;if(sub)NP=1;double T=atof(v[4]);rs=atoi(v[5])*7919+12345;NS=atoi(v[6]);double IT=atof(v[7]);for(int i=0;i<20;i++)rng();
 for(auto&r:occ)for(int&o:r)o=OUT;
 for(int k=0;k<20;k++){auto z=sl[k];unsigned b=1u<<k;mk[z.s<0?OUT:z.s][z.d<0?OUT:z.d]|=b;if(z.s<0)mk[z.d<3?CB:IB][z.d]|=b;if(z.d<0)mk[z.s][OB]|=b;}
 N=8+NP;for(int i=0;i<N;i++)sz[i]=i<8?3:sub?2:1;double best=1e9;auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};int runs=0;double sum=0;
 while(el()<T){for(int i=0;i<NS;i++)s.ba[i]=0;
  for(;;){bool ok=true;static int o[24][24];memset(o,0,sizeof o);
   for(int i=0;i<N&&ok;i++){ok=false;for(int k=0;k<60;k++){int x=rng()%(W-sz[i]+1),y=rng()%(H-sz[i]+1);bool f=true;for(int a=0;a<sz[i];a++)for(int b=0;b<sz[i];b++)if(o[y+a][x+b])f=false;if(f){for(int a=0;a<sz[i];a++)for(int b=0;b<sz[i];b++)o[y+a][x+b]=1;s.X[i]=x;s.Y[i]=y;ok=true;break;}}}
   if(ok)break;}
  double cur=eval(),rb=cur;double te=.9;
  for(long it=0;it<IT;it++){if(it%1000==0){te=.8*pow(.13/.8,it/IT);if(it%100000==0&&el()>T)break;}
   St o=s;int r=rng()%(NS?13:10),i=rng()%N;
   if(r<5){int n=1+(rng()%3==0);while(n--){int d=rng()%4;s.X[i]+=(d==0)-(d==1);s.Y[i]+=(d==2)-(d==3);i=rng()%N;}}
   else if(r<8){int a=rng()%8,b=rng()%8;if(a==b)continue;swap(s.X[a],s.X[b]);swap(s.Y[a],s.Y[b]);}
   else if(r<9){s.X[i]=rng()%(W-sz[i]+1);s.Y[i]=rng()%(H-sz[i]+1);}
   else if(r<10){int dx=(int)(rng()%3)-1,dy=(int)(rng()%3)-1;int h=rng()%4,p=rng()%max(W,H);for(int j=0;j<N;j++)if(h==0?s.X[j]>=p:h==1?s.X[j]<p:h==2?s.Y[j]>=p:s.Y[j]<p){s.X[j]+=dx;s.Y[j]+=dy;}}
   else{int j=rng()%NS;if(s.ba[j]&&rng()%2)s.ba[j]=0;else if(s.ba[j]&&rng()%2){int d=rng()%4;s.bx[j]+=(d==0)-(d==1);s.by[j]+=(d==2)-(d==3);if(s.bx[j]<0||s.by[j]<0||s.bx[j]>=W||s.by[j]>=H){s=o;continue;}}
     else{s.ba[j]=1;s.bs[j]=rng()%4;int dp=rng()%4;dp=rng()%(dp+1);int q=s.bs[j];s.bx[j]=q==1?W-1-dp:q==3?dp:rng()%W;s.by[j]=q==0?dp:q==2?H-1-dp:rng()%H;int t=rng()%5;s.bt[j]=t<3?0:t<4?1:2;}}
   bool ok=true;for(int j=0;j<N;j++)if(s.X[j]<0||s.Y[j]<0||s.X[j]+sz[j]>W||s.Y[j]+sz[j]>H)ok=false;
   double n=ok?eval():1e9;
   if(n<1e8&&(n<=cur||unif()<exp((cur-n)/te)))cur=n;else{s=o;continue;}
   rb=min(rb,cur);
   if(cur<best-1e-9){best=cur;printf("%s %dx%d NP%d cost %.2f um %d t %.0f\n",cur==0?"FOUND":"best",W,H,NP*(1-sub),cur,um,el());
     string g(W*H,'.');for(int y=0;y<H;y++)for(int x=0;x<W;x++)g[y*W+x]="012EeGIFP+=o."[O(y,x)];
     for(int t=0;t<nf;t++)if(used>>t&1)g[ty[t]*W+tx[t]]='a'+own[t]%20;
     for(int y=0;y<H;y++)puts(g.substr(y*W,W).c_str());
     if(cur==0){printf("J %d %d %d",W,H,sub);for(int j=0;j<N;j++)printf(" %d,%d",s.X[j],s.Y[j]);for(int t=0;t<nf;t++)if(used>>t&1)printf(" t%d,%d,%d",tx[t],ty[t],own[t]);for(int j=0;j<NS;j++)if(s.ba[j])printf(" b%d,%d,%d,%d",s.bx[j],s.by[j],s.bs[j],s.bt[j]);puts("");return 0;}}
  }runs++;sum+=rb;}
 printf("ev %ld runs %d avgbest %.2f end %dx%d NP%d NS%d best %.2f\n",ev,runs,sum/runs,W,H,NP*(1-sub),NS,best);}
E
g++ -O3 -march=native -o sb sb.cpp
r(){ while read a; do echo $a; done | xargs -P4 -I{} sh -c './sb {} > "q_$(echo {}|tr " " _)"'; }
printf '%s\n' "13 10 0 28 1 0 2e6" "12 11 0 28 1 0 2e6" "13 10 0 28 1 3 2e6" "12 11 0 28 1 3 2e6" "13 10 2 28 1 3 2e6" "12 11 3 28 1 3 2e6" "14 9 0 28 1 3 2e6" "14 9 3 28 1 3 2e6" | r; for f in q_*; do echo "$f"; tail -13 $f|cut -c1-90; done

=== RESULT
q_12_11_0_28_1_0_2e6
best 12x11 NP0 cost 0.56 um 1 t 7
....d...000a
i.PPEEEl000.
..PPEEEm000.
FFFrEEEp111b
FFF.....111.
FFFseeeq111.
k...eeeon222
IIIteeen.222
III.j.GGG222
III.eeGGGcfc
g.....GGG.f.
ev 4919467 runs 5 avgbest 0.60 end 12x11 NP0 NS0 best 0.56
q_12_11_0_28_1_3_2e6
FOUND 12x11 NP0 cost 0.00 um 0 t 2
+...d...000a
ihPPEEEl000.
h.PPEEEm000.
FFFrEEEp111b
FFF.....111.
FFFseeeq111.
k...eeeon222
IIIteeen.222
III.j.GGG222
III.eeGGGcfc
g.....GGG+f.
J 12 11 1 8,0 8,3 9,6 4,1 4,5 6,8 0,7 0,3 2,1 t4,0,3 t11,0,0 t0,1,8 t1,1,27 t7,1,11 t0,2,4
q_12_11_3_28_1_3_2e6
FOUND 12x11 NP3 cost 0.00 um 0 t 2
.111.EEEd+a.
.111.EEEl000
b111pEEEm000
...q...rP000
.e.eeesFFFih
.P.eee.FFFh.
.e.eee.FFF..
...not.kPGGG
cc222IIIjGGG
..222III.GGG
..222IIIg++f
J 12 11 0 9,1 1,0 2,8 5,0 3,4 9,7 5,8 7,4 8,3 1,5 8,7 t8,0,3 t10,0,0 t8,1,11 t0,2,1 t4,2,1
q_13_10_0_28_1_0_2e6
...PPe...222.
best 13x10 NP0 cost 0.56 um 1 t 7
cg.III.j.GGGf
222III.bbGGG.
222III...GGG.
222t...111000
.no..k.111000
eeee.q.111000
.eeesFFF.plm.
.eee.FFFrEEEd
...PPFFF.EEE.
...PPhi..EEE.
ev 4862057 runs 5 avgbest 0.58 end 13x10 NP0 NS0 best 0.56
q_13_10_0_28_1_3_2e6
.III.hi.=EEE.
FOUND 13x10 NP0 cost 0.00 um 0 t 3
.g.PPhi.=EEEd
...PPFFFrEEE.
.IIIkFFFbEEE.
.III.FFF.plm.
.III.s.111000
.j.t...111000
GGGeeeq111000
GGGeeeon222cc
GGGeeenb222aa
f..e....222++
J 13 10 1 10,4 7,4 8,7 9,0 3,6 0,6 1,2 5,1 3,0 t1,0,6 t5,0,7 t6,0,8 t12,0,3 t8,1,17 t4,2,1
q_13_10_2_28_1_3_2e6
..GGG.......=
best 13x10 NP2 cost 1.12 um 1 t 13
.........GGG.
.....III.G
[... shortened]

=== CALL Bash
cd /work/s; python3 - <<'E'
s=open('build.py').read()
s=s.replace("ins=[]","ins=[];bl=[]",1).replace("        else: pos.append","        elif q[0]=='b': bl.append(tuple(map(int,q[1:].split(','))))\n        else: pos.append")
s=s.replace("    def g(x,y): return","""    IT={};D=[(0,-1),(1,0),(0,1),(-1,0)];block=set()
    for x,y,sd,t in bl:
        dx,dy=D[sd];fd=(sd*4 if t==2 else (sd*4+8)%16)
        while 0<=x<W and 0<=y<H:
            occ[x,y]=IT_CODE[t]; add('transport-belt',x+.5,y+.5,direction=fd); x+=dx;y+=dy
        add('loader',x+.5+dx*.5,y+.5+dy*.5,direction=fd,type='input' if t==2 else 'output')
        block|={(x,y),(x+dx,y+dy)}
        chest[x+2*dx,y+2*dy]=['iron-plate','copper-plate','OUT'][t]
    def g(x,y): return""")
s=s.replace("def build","IT_CODE=['iron-plate','copper-plate','OUT']\ndef build",1)
s=s.replace("""                a=(x+dx*L,y+dy*L);b=(x-dx*L,y-dy*L)
                if not ok and g(*a)==s and g(*b)==d:""","""                a=(x+dx*L,y+dy*L);b=(x-dx*L,y-dy*L);ga=g(*a);gb=g(*b)
                it='copper-plate' if d<3 else 'iron-plate'
                if not ok and (ga==s or s==-1 and ga==it) and (gb==d or d==-1 and gb=='OUT'):""")
s=s.replace("if s==-1: it='copper-plate' if d<3 else 'iron-plate';assert","if s==-1 and ga==-1: assert").replace("if d==-1: assert","if d==-1 and gb==-1: assert")
s=s.replace("if t&set(chest)","if t&(set(chest)|block)").replace("    r=9 if sub","    assert not block&set(chest)\n    r=9 if sub")
s=s.replace("range(-3,W+2)","range(-5,W+4)").replace("range(-3,H+2)","range(-5,H+4)")
open('build.py','w').write(s)
E
cat > r.sh <<'E'
while read a; do echo $a; done | xargs -P4 -I{} sh -c './sb {} > "q_$(echo {}|tr " " _)"'
E
(printf '%s\n' "12 10 0 28 1 3 2e6" "11 11 0 28 1 3 2e6" "13 9 0 28 1 3 2e6" "13 9 3 28 1 3 2e6" "12 10 3 28 1 3 2e6" "11 11 3 28 1 3 2e6" "14 8 0 28 1 3 2e6"  "15 8 0 28 1 3 2e6"| sh r.sh)&
python3 build.py q_14_9_0_28_1_3_2e6 b.txt && fsim b.txt
python3 build.py q_14_9_3_28_1_3_2e6 c.txt && fsim c.txt; wait;  for f in $(ls -t q_*|head -8); do echo "$f"; tail -13 $f|cut -c1-90; done

=== RESULT
PASS  fast_inserter
  fast-inserter: 1.0/s delivered, target 1/s (first arrival 6 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'working': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  footprint 14x9 = 126 tiles, 8 machines, 48 entities
PASS  fast_inserter
  fast-inserter: 0.967/s delivered, target 1/s (first arrival 6 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'working': 1}
  machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  footprint 14x9 = 126 tiles, 8 machines, 52 entities
[1]+  Done                    ( printf '%s\n' "12 10 0 28 1 3 2e6" "11 11 0 28 1 3 2e6" "13 9 0 28 1 3 2e6" "13 9 3 28 1 3 2e6" "12 10 3 28 1 3 2e6" "11 11 3 28 1 3 2e6" "14 8 0 28 1 3 2e6" "15 8 0 28 1 3 2e6" | sh r.sh )
q_14_8_0_28_1_3_2e6
eeeeGGG111pEEE
=eeeGGG111.EEE
=eeefq.111.d.=
best 14x8 NP0 cost 1.36 um 1 t 1
cg.IIIPPih000a
222IIIPPh.000.
222IIIkFFF000.
222tj..FFF.lm.
.no.GGGFFFrEEE
eeeeGGG111pEEE
+eeeGGG111.EEE
.eeefq.111b=d.
ev 13220725 runs 15 avgbest 1.36 end 14x8 NP0 NS3 best 1.36
q_12_10_3_28_1_3_2e6
.+111h+hfGGG
best 12x10 NP3 cost
[... shortened]

=== CALL Bash
cd /work/s; cp b.txt ../blueprint.txt
(for f in q_15_8_0_28_1_3_2e6 q_11_11_3_28_1_3_2e6; do python3 build.py $f $f.bp && fsim $f.bp; done) &
cp sb.cpp sc.cpp; cp build.py build2.py; python3 - <<'E'
s=open('sc.cpp').read()
def r(a,b,n=None):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("S sl[20]=","S sl[24];int K=20,topo=0;const S base[20]=")
r("FR=12,OUT=13};","FR=12,OUT=13,BA=14,BB=15,B1=16};const int BUS=14;")
r("bool ba[6];}","bool ba[6];int ux,uy,ud,ul;}")
r("mk[14][14]","mk[17][17]")
r("const unsigned FM=[]{unsigned m=0;for(int i=0;i<20;i++)if(sl[i].f)m|=1u<<i;return m;}();","""unsigned FM;int ord_[24];
void setTopo(int t){topo=t;K=20;for(int i=0;i<20;i++)sl[i]=base[i];
 static const int rp[6]={0,17,18,19,9,10};
 if(t>=1&&t<=5){int k=rp[t];sl[K++]={BUS,sl[k].d,sl[k].f};sl[k].d=BUS;}
 if(t==6){sl[17]={3,BUS,1};sl[18]={4,BUS,1};sl[19]={BUS,6,0};sl[K++]={BUS,7,1};}
 if(t==7){sl[18]={4,BUS,1};sl[19]={BUS,6,0};sl[K++]={BUS,7,0};}
 if(t==8){sl[15]={1,BUS,1};sl[16]={1,BUS,0};sl[K++]={BUS,3,1};sl[K++]={BUS,4,1};}
 FM=0;for(int i=0;i<K;i++)if(sl[i].f)FM|=1u<<i;int n=0;for(int p=1;p>=0;p--)for(int i=0;i<K;i++)if(sl[i].f==p)ord_[n++]=i;
 memset(mk,0,sizeof mk);
 for(int k=0;k<K;k++){auto z=sl[k];unsigned b=1u<<k;
  if(z.s==BUS){mk[BB][z.d]|=b;mk[B1][z.d]|=b;continue;}if(z.d==BUS){mk[z.s][BA]|=b;mk[z.s][B1]|=b;continue;}
  mk[z.s<0?OUT:z.s][z.d<0?OUT:z.d]|=b;if(z.s<0)mk[z.d<3?CB:IB][z.d]|=b;if(z.d<0)mk[z.s][OB]|=b;}
}""")
r("U cf[20],ca[20]","U cf[24],ca[24]");r("k<20?&cf[k]:&ca[k%20]","k<24?&cf[k]:&ca[k%24]")
r(" ev++;"," if(topo)for(int i=0;i<s.ul;i++){int x=s.ux+DX[s.ud]*i,y=s.uy+DY[s.ud]*i;if(x<0||y<0||x>=W||y>=H||O(y,x)!=FR)return 1e9;O(y,x)=s.ul==1?B1:i==0?BA:i==s.ul-1?BB:OB+20;}\n ev++;")
# middle tile: use dedicated code
r("OB+20","17");r("mk[17][17]","mk[18][18]")
import re
i=s.index(" static const int ord[20]");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("int fail[20]","int fail[24]");r("for(int q=0;q<20;q++){vis=0;if(!aug(ord[q]))fail[nfl++]=ord[q];}","for(int q=0;q<K;q++){vis=0;if(!aug(ord_[q]))fail[nfl++]=ord_[q];}")
r("aug(k+20)","aug(k+24)");r("aug(k+40)","aug(k+48)");r("(k==15||k==16)&&!rel","(k==15||k==16)&&topo!=8&&!rel")
r("  else{int gx=abs(","  else if(z.s==BUS||z.d==BUS){int m=min(z.s,z.d),e=z.s==BUS?s.ul-1:0,x=s.ux+DX[s.ud]*e,y=s.uy+DY[s.ud]*e;d=max(1,max(abs(x-s.X[m]-1),abs(y-s.Y[m]-1))-2);}\n  else{int gx=abs(")
i=s.index(" for(int k=0;k<20;k++){auto z=sl[k]");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("while(el()<T){for(int i=0;i<NS;i++)s.ba[i]=0;","int tsel=atoi(v[8]);while(el()<T){for(int i=0;i<NS;i++)s.ba[i]=0;setTopo(tsel>=0?tsel:rng()%9);")
r("   if(ok)break;}","   if(ok&&topo){s.ud=0;s.ul=1;for(int k=0;k<99;k++){s.ux=rng()%W;s.uy=rng()%H;if(!o[s.uy][s.ux])break;}ok=!o[s.uy][s.ux];}\n   if(ok)break;}")
r("   if(r<5){int n","   if(topo&&rng()%10==0){int q=rng()%4;if(q<2){int d=rng()%4;s.ux+=(d==0)-(d==1);s.uy+=(d==2)-(d==3);}else if(q==2){s.ud=rng()%4;s.ul=1+rng()%3;}else{s.ux=rng()%W;s.uy=rng()%H;}}\n   else if(r<5){int n")
r('"012EeGIFP+=o."','"012EeGIFP+=o.*<>#-"');r("'a'+own[t]%20","'a'+own[t]%24")
r('printf("J %d %d %d",W,H,sub);','printf("topo %d\\nJ %d %d %d",topo,W,H,sub);if(topo){printf(" u%d,%d,%d,%d",s.ux,s.uy,s.ud,s.ul);}for(int k=0;k<K;k++)printf(" s%d,%d",sl[k].s,sl[k].d);')
r("cost %.2f um %d t","cost %.2f um %d topo %d t");r("cur,um,el()","cur,um,topo,el()")
r('runs++;sum+=rb;','runs++;sum+=rb;tb[topo][0]+=rb;tb[topo][1]=max(tb[topo][1],-rb+99);tb[topo][2]++;')
r("int main(","double tb[9][3];\nint main(")
r(' printf("ev',' for(int t=0;t<9;t++)if(tb[t][2])printf("T%d %.2f/%.2f ",t,tb[t][0]/tb[t][2],99-tb[t][1]);puts("");printf("ev')
open('sc.cpp','w').write(s)
b=open('build2.py').read()
b=b.replace("ins=[];bl=[]","ins=[];bl=[];SL=[];bus=None",1).replace("        elif q[0]=='b'","        elif q[0]=='s': SL.append(tuple(map(int,q[1:].split(','))))\n        elif q[0]=='u': bus=tuple(map(int,q[1:].split(',')))\n        elif q[0]=='b'")
b=b.replace("k%=20","k%=24").replace("    for x,y,sd,t in bl:","""    if bus:
        x,y,sd,n=bus
        for i in range(n):
            occ[x,y]='BUS1' if n==1 else 'BUSA' if i==0 else 'BUSB' if i==n-1 else 'mid'
            add('transport-belt',x+.5,y+.5,direction=sd*4);x+=D[sd][0];y+=D[sd][1]
    for x,y,sd,t in bl:""")
b=b.replace("(ga==s or","(ga==s or s==14 and ga in('BUS1','BUSB') or").replace("(gb==d or","(gb==d or d==14 and gb in('BUS1','BUSA') or").replace("it='copper-plate' if d<3","it='copper-plate' if d<3")
open('build2.py','w').write(b)
E
g++ -O3 -march=native -o sc sc.cpp && sed 's/sb/sc/;s/q_/w_/' r.sh > r2.sh
printf '%s\n' "13 9 0 50 1 3 1e6 -1" "12 10 0 50 1 3 1e6 -1" "14 8 0 50 1 3 1e6 -1" "13 9 3 50 1 3 1e6 -1" | sh r2.sh; wait; for f in w_*; do echo $f; tail -14 $f|cut -c1-150; done

=== RESULT
PASS  fast_inserter
  fast-inserter: 1.0/s delivered, target 1/s (first arrival 5 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'item_ingredient_shortage': 2}
  machines assembling-machine-2 / fast-inserter: {'working': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1}
  footprint 15x8 = 120 tiles, 8 machines, 46 entities
PASS  fast_inserter
  fast-inserter: 1.0/s delivered, target 1/s (first arrival 6 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  footprint 11x11 = 121 tiles, 8 machines, 53 entities
[1]+  Done                    ( for f in q_15_8_0_28_1_3_2e6 q_11_11_3_28_1_3_2e6;
do
    python3 build.py $f $f.bp && fsim $f.bp;
done )
w_12_10_0_50_1_3_1e6_-1
.222.e..PP..
FOUND 12x10 NP0 cost 0.00 um 0 topo 3 t 2
++PPd...000a
bbPPEEEl000i
111pEEEm000.
111.EEErrFFF
111qqeeesFFF
222oneee.FFF
222n.eee.k.h
222GGGtjIII+
cfcGGGeeIIIg
.f.GGG#uIII.
topo 3
J 12 10 1 u6,9,1,1 s-1,0 s-1,1 s-1,2 s-1,3 s-1,4 s-1,5 s-1,6 s-1,7 s7,-1 s5,6 s6,7 s0,3 s0,3 s2,4 s2,4 s1,3 s1,4 s3,7 s4,7 s4,14 s14,6 8,0 0,2 0,5 4,1
w_13_9_0_50_1_3_1e6
[... shortened]

=== CALL Bash
cd /work/s; (f=w_13_9_0_50_1_3_1e6_-1; python3 build2.py $f $f.bp && fsim $f.bp && cp $f.bp ../blueprint.txt;) &
printf '%s\n' "14 8 0 55 2 4 3e6 2" "14 8 3 55 2 4 2e6 2" "11 10 0 55 1 3 1e6 -1" "12 9 0 55 1 3 1e6 -1" | sh r2.sh; wait; for f in $(ls -t w_*|grep -v bp|head -4); do echo $f; tail -14 $f|cut -c1-190; done

=== RESULT
FAIL  fast_inserter
  fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s)
  machines assembling-machine-2 / copper-cable: {'working': 2, 'full_output': 1}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'working': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  footprint 13x9 = 117 tiles, 8 machines, 55 entities
[1]+  Exit 1                  ( f=w_13_9_0_50_1_3_1e6_-1; python3 build2.py $f $f.bp && fsim $f.bp && cp $f.bp ../blueprint.txt )
w_14_8_3_55_2_4_2e6_2
000lEEEp111222
000mEEEg111222
.a+dEEE.111c..
best 14x8 NP3 cost 1.12 um 1 topo 2 t 8
fi.FFFh+..eee.
GGGFFFu+#seeee
GGGFFFIIIteee.
GGGPjrIII.qno.
000.r.III.P222
000lEEEp111222
000mEEEg111222
aP+dEEE.111b=c
T2 1.93/1.12 
ev 13303373 runs 15 avgbest 1.93 end 14x8 NP3 NS4 best 1.12
w_12_9_0_55_1_3_1e6_-1
=222oeeeGGGh
c222.e..GGG.
best 12x9 NP0 cost 1.12 um 1 topo 5 t 19
c222.e..GGGf
=222neeeGGGi
b222oeeeGGG.
111PPeeesFFF
111PP..tjFFF
111pEEErrFFF
000lEEEIIIgu
000mEEEIIIhh
000a=d.IIIk#
T0 2.30/2.12 T1 2.88/2.24 T2 1.92/1.92 T3 2.27/1.68 T4 2.97/2.48 T5 1.68/1.12 T6 2.65/2.24 T7 2.81/2.30 T8 4.04/4.04 
ev 15408631 runs 37 avgbest 2.53 end 12x9 NP0 NS3 best 1.12
w_11_10_0_55_1_3_1e6_-1
.222PPb000+
best 11x10 NP0 cost 1.12 um 1 topo 2 t 23
a000lEEEfdf
c000gEEE.d.
.000mEEEGGG
222IIIjrGGG
222IIIprGGG
222IIIkFFFh
.not111FFFi
ceee111FFF.
eeee111uPP.
=eeebs.#PP.
T0 2.24/
[... shortened]

=== CALL Bash
cd /work/s; cp q_15_8_0_28_1_3_2e6.bp ../blueprint.txt
fsim --json w_13_9_0_50_1_3_1e6_-1.bp | head -c 2500 ; FACTORIO_DIR=/opt/bench/game python3 /opt/bench/score.py --json fast_inserter w_13_9_0_50_1_3_1e6_-1.bp | head -c 5000; grep -A12 FOUND w_13_9_0_50_1_3_1e6_-1; tail -2 w_13_9_0_50_1_3_1e6_-1

=== CALL Bash
cd /work/s; f=w_13_9_3_50_1_3_1e6_-1; g=w_12_10_0_50_1_3_1e6_-1; for q in $f $g; do (python3 build2.py $q $q.bp && fsim $q.bp) & done; wait

=== RESULT
usage: score.py [-h] [--json] task blueprint
score.py: error: the following arguments are required: blueprint
{"task": "fast_inserter", "passed": false, "rate_fraction": 0.9, "violations": [], "footprint": [13, 9], "area": 117, "entities": 55, "inside_supplies": 0, "machines": 8, "rates_per_s": {"fast-inserter": 0.9}, "target_per_s": {"fast-inserter": 1}, "first_item_s": {"fast-inserter": 6}, "stray_items": {}, "not_built": {}, "machine_status": {"assembling-machine-2 / iron-gear-wheel": {"working": 1}, "assembling-machine-2 / copper-cable": {"working": 2, "full_output": 1}, "assembling-machine-2 / electronic-circuit": {"working": 2}, "assembling-machine-2 / inserter": {"working": 1}, "assembling-machine-2 / fast-inserter": {"working": 1}}}
FOUND 13x9 NP0 cost 0.00 um 0 topo 2 t 1
fGGGj.III.ihh
aGGGPPIIIg+++
.GGGPPIIIkFFF
000lEEE#ruFFF
000mEEEtr.FFF
000.EEEsp.111
c222oneeeq111
a222ddeee.111
.222n.eeee+b.
topo 2
J 13 9 1 u7,3,1,1 s-1,0 s-1,1 s-1,2 s-1,3 s-1,4 s-1,5 s-1,6 s-1,7 s7,-1 s5,6 s6,7 s0,3 s0,3 s2,4 s2,4 s1,3 s1,4 s3,7 s4,14 s4,6 s14,7 0,3 10,5 1,6 4,3 6,6 1,0 6,0 10,2 4,1 t0,0,5 t4,0,9 t10,0,8 t11,0,31 t12,0,55 t0,1,24 t9,1,6 t9,2,10 t3,3,11 t8,3,41 t9,3,20 t3,4,12 t7,4,19 t8,4,65 t7,5,18 t8,5,39 t0,6,2 t4,6,14 t5,6,37 t9,6,16 t0,7,48 t4,7,27 t5,7,51 t4,8,61 t9,8,4 t11,8,1 b10,8,2,0 b10,1,1,0
topo 2
J 13 9 1 u7,3,1,1 s-1,0 s-1,1 s-1,2 s-1,3 s-1,4 s-1,5 s-1,6 s-1,7 s7,-1 s5,6 s6,7 s0,3 s0,3 s2,4 s2,4 s1,3 s1,4 s3,7 s4,14 s4,6 s14,7 0,3 10,5 1,6 4,3 6,6 1,0 6,0 10,2 4,1
[... shortened]

=== RESULT
FAIL  fast_inserter
  fast-inserter: 0.9/s delivered, target 1/s (first arrival 5 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1}
  footprint 13x9 = 117 tiles, 8 machines, 53 entities
[1]-  Exit 1                  ( python3 build2.py $q $q.bp && fsim $q.bp )
FAIL  fast_inserter
  fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1}
  footprint 12x10 = 120 tiles, 8 machines, 58 entities
[2]+  Exit 1                  ( python3 build2.py $q $q.bp && fsim $q.bp )

=== CALL Bash
cd /work/s; sed 's/&&topo!=8&&!rel/\&\&atoi(getenv("REL")?:"0")\&\&topo!=8\&\&!rel/' sc.cpp > sd.cpp; g++ -O3 -march=native -o sc sd.cpp; rm w_*
printf '%s\n' "13 9 0 25 5 3 1e6 2" "13 9 3 25 5 3 1e6 2" "13 9 0 25 6 4 1e6 7" "12 10 0 25 5 3 1e6 -1" "12 10 3 25 5 3 1e6 -1" "13 9 3 25 5 4 1e6 7" "11 10 0 25 5 4 1e6 2" "11 10 0 25 5 4 1e6 7" | sh r2.sh
for f in $(grep -l FOUND w_*); do echo "== $f"; grep -A12 FOUND $f|cut -c1-14; python3 build2.py $f $f.bp && fsim $f.bp|head -2; done;  for f in $(grep -L FOUND w_*|grep -v bp); do echo $f; tail -14 $f; done

=== RESULT
== w_12_10_3_25_5_3_1e6_-1
FOUND 12x10 NP
.GGG.jbIIIu#
dGGGb..IIIee
fGGG111IIIgt
EEEp111kPeee
EEEP111qqeee
EEErrFFFseee
dlm..FFFPno.
a000.FFF222c
+000.=ih222.
.000.=h.222.
topo 3
J 12 10 0 u11,
Traceback (most recent call last):
  File "/work/s/build2.py", line 72, in <module>
    build(l,sys.argv[2])
    ~~~~~^^^^^^^^^^^^^^^
  File "/work/s/build2.py", line 68, in build
    else: assert 0,'no eei'
                 ^
AssertionError: no eei
== w_13_9_3_25_5_3_1e6_2
FOUND 13x9 NP3
..b+eeeen222.
..b#seeed222a
111qqeeeo222c
111upPEEEl000
111.ptEEEP000
hFFFrrEEEm000
iFFFkIIIjGGGf
PFFF.IIIdGGGa
+++g.III.GGG.
topo 2
J 13 9 0 u3,1,
FAIL  fast_inserter
  fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s)
w_11_10_0_25_5_4_1e6_2
.PP#bs.eee.
best 11x10 NP0 cost 1.74 um 2 topo 2 t 0
fdfEEEl000a
.d.EEEg000+
GGGEEEm000.
GGGrjIII222
GGGr.III222
hFFFkIII222
iFFF111tnoc
.FFF111eee=
+PPu111eeee
.PP#bs.eee.
T2 2.26/1.74 
ev 7421034 runs 18 avgbest 2.26 end 11x10 NP0 NS4 best 1.74
w_11_10_0_25_5_4_1e6_7
cg.III.GGG.
best 11x10 NP0 cost 1.68 um 2 topo 7 t 5
cPPhi.=EEE=
cPPFFF=EEEd
222FFFrEEEa
222FFFbplm.
222u.111000
no<>k111000
eeet.111000
eeeIIIjGGGf
eeeIIIbGGGa
eg.III.GGG.
T7 2.23/1.68 
ev 8196976 runs 20 avgbest 2.23 end 11x10 NP0 NS4 best 1.68
w_12_10_0_25_5_3_1e6_-1
..PP#bs.eee.
best 12x10 NP0 cost 0.56 um 1 topo 4 t 16
..GGGf+egIII
bbGGGj#euIII
..GGGeeetIII
111qqeee.k..
111..eeesFFF
111pEEEorFFF
000lEEEr.FFF
000mEEE222ch
000PPdd222ih
a..PP..222c+
T0 1.12/1.12 T1 1.12/1.12 T2 1.12/
[... shortened]

=== CALL Bash
cd /work/s; python3 - <<'E'
b=open('build2.py').read()
b=b.replace("    ents=[];wires=[]","""    import os,random
    dk=int(os.environ.get('DROP','0'))
    if dk:
        L=[t for t in ins if t[2]%24==dk]
        if len(L)<2: sys.exit('nodrop')
        ins.remove(L[-1])
    sd=int(os.environ.get('SEED','0'))
    if sd: random.Random(sd).shuffle(ins)
    ents=[];wires=[]""")
b=b.replace("[l for l in open(sys.argv[1]) if l.startswith('J')][-1]","[l for l in open(sys.argv[1]) if l.startswith('J')][int(__import__('os').environ.get('IDX','-1'))]")
open('build2.py','w').write(b)
E
cat > v.sh <<'E'
# file drop seed
o=/work/s/v_$(basename $1)_$2_$3.bp
DROP=$2 SEED=$3 python3 /work/s/build2.py $1 $o 2>/dev/null >/dev/null && echo "$o $(fsim $o | egrep 'PASS|FAIL|delivered|foot|iolat' | tr '\n' ' ')" || true
E
f=w_13_9_3_25_5_3_1e6_2
date; printf "$f 15 0\n$f 16 0\n$f 0 1\n$f 0 2\n" | xargs -P4 -L1 sh v.sh; date

=== RESULT
Tue Dec 22 23:49:34 UTC 2026
/work/s/v_w_13_9_3_25_5_3_1e6_2_0_1.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s)   footprint 13x9 = 117 tiles, 8 machines, 58 entities 
/work/s/v_w_13_9_3_25_5_3_1e6_2_15_0.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s)   footprint 13x9 = 117 tiles, 8 machines, 57 entities 
/work/s/v_w_13_9_3_25_5_3_1e6_2_16_0.bp FAIL  fast_inserter   fast-inserter: 0.84/s delivered, target 1/s (first arrival 6 s)   footprint 13x9 = 117 tiles, 8 machines, 57 entities 
/work/s/v_w_13_9_3_25_5_3_1e6_2_0_2.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s)   footprint 13x9 = 117 tiles, 8 machines, 58 entities 
Tue Dec 22 23:50:58 UTC 2026

=== CALL Bash
cd /work/s; python3 - <<'E'
s=open('sd.cpp').read()
a=" ev++;int R="
assert a in s
s=s.replace(a,""" {auto isb=[&](int x,int y){int o=O(y,x);return (o>=IB&&o<=OB)||o>=14;};
  if(topo){int l=s.ul;if(isb(s.ux+DX[s.ud]*l,s.uy+DY[s.ud]*l))return 1e9;}
  for(int i=0;i<NS;i++)if(s.ba[i]&&s.bt[i]!=2&&isb(s.bx[i]-DX[s.bs[i]],s.by[i]-DY[s.bs[i]]))return 1e9;}
 ev++;int R=""")
s=s.replace('puts("");return 0;}}','puts("");fflush(stdout);best=1e9;break;}}')
# rel env cached
s=s.replace('atoi(getenv("REL")?:"0")','REL').replace("long ev=0;","long ev=0;int REL=atoi(getenv(\"REL\")?:\"0\");")
open('sd.cpp','w').write(s)
E
g++ -O3 -march=native -o sc sd.cpp; mkdir -p old; mv w_12_10_3* w_13_9_3_25_5_3* old/; rm w_*
(printf "old/w_12_10_0_50_1_3_1e6_-1 16 0\n" >/dev/null)
printf '%s\n' "13 9 0 40 7 3 1e6 2" "13 9 0 40 7 3 1e6 7" "13 9 3 40 7 4 1e6 2" "12 10 3 40 7 4 1e6 -1"| REL=0 sh r2.sh
for f in w_*; do echo "$f $(grep -c ^J $f)"; grep ^FOUND $f|sort|uniq -c|head -9;tail -2 $f; done

=== RESULT
w_12_10_3_40_7_4_1e6_-1 1
      1 FOUND 12x10 NP3 cost 0.00 um 0 topo 3 t 15
T0 1.12/1.12 T1 1.68/1.68 T2 1.12/1.12 T3 0.56/0.00 T4 1.12/1.12 T5 1.12/1.12 T6 1.55/1.36 T7 1.24/1.24 T8 2.09/1.68 
ev 5899047 runs 13 avgbest 1.38 end 12x10 NP3 NS4 best 1.12
w_13_9_0_40_7_3_1e6_2 0
T2 1.14/0.62 
ev 5867928 runs 13 avgbest 1.14 end 13x9 NP0 NS3 best 0.62
w_13_9_0_40_7_3_1e6_7 0
T7 1.22/0.62 
ev 5902625 runs 13 avgbest 1.22 end 13x9 NP0 NS3 best 0.62
w_13_9_3_40_7_4_1e6_2 1
      1 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 7
T2 0.94/0.00 
ev 5705292 runs 13 avgbest 0.94 end 13x9 NP3 NS4 best 0.56

=== CALL Bash
cd /work/s; a=w_13_9_3_40_7_4_1e6_2; (printf "$a 0 0\n$a 15 0\n" | xargs -P2 -L1 sh v.sh) &
sed 's/-P4/-P3/' r2.sh > r3.sh; printf '%s\n' "13 9 3 45 8 4 1e6 2"  "14 8 3 45 8 4 1e6 7" "11 10 3 45 8 4 1e6 2" | REL=1 sh r3.sh; wait
grep -A10 ^FOUND $a
for f in $(ls -t w_*|grep -v bp|head -3); do echo "$f $(grep -c ^J $f)"; grep ^FOUND $f|sort|uniq -c|head -9;tail -2 $f; done

=== RESULT
/work/s/v_w_13_9_3_40_7_4_1e6_2_15_0.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s)   footprint 13x9 = 117 tiles, 8 machines, 60 entities 
/work/s/v_w_13_9_3_40_7_4_1e6_2_0_0.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s)   footprint 13x9 = 117 tiles, 8 machines, 61 entities 
[1]+  Done                    ( printf "$a 0 0\n$a 15 0\n" | xargs -P2 -L1 sh v.sh )
FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 7
.GGG.IIIg+Ph.
aGGGdIIIkFFF=
fGGGjIII.FFFi
000lEEErrFFFb
000PEEEtp.111
000mEEEPpu111
c222neeeqq111
a222deees#b..
.222oeeeee+++
topo 2
w_11_10_3_45_8_4_1e6_2 0
T2 2.37/1.56 
ev 7873339 runs 19 avgbest 2.37 end 11x10 NP3 NS4 best 1.56
w_13_9_3_45_8_4_1e6_2 21
      1 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 11
      2 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 15
      1 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 16
      1 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 17
      1 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 19
      1 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 20
      1 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 22
      1 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 23
      1 FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 24
T2 0.32/0.00 
ev 6657319 runs 27 avgbest 0.32 end 13x9 NP3 NS4 best 4.04
w_14_8_3_45_8_4_1e6_7 0
T7 2.10/1.36 
ev 7826727 runs 18 avgbest 2.10 end 14x8 NP3 NS4 best 1.36

=== CALL Bash
cd /work/s; cat > v.sh <<'E'
# file drop seed idx
o=/work/s/v_$(basename $1)_$2_$3_$4.bp
IDX=${4:--1} DROP=$2 SEED=$3 python3 /work/s/build2.py $1 $o 2>/dev/null >/dev/null && echo "$o $(fsim $o | egrep 'PASS|FAIL|delivered|foot|iolat' | tr '\n' ' '|cut -c1-75)" || true
E
a=w_13_9_3_40_7_4_1e6_2; b=w_13_9_3_45_8_4_1e6_2; (printf "$a 16 0 0\n$b 0 0 0\n$b 0 0 5\n$b 0 0 10\n$b 0 0 15\n$b 0 0 20\n" | xargs -P4 -L1 sh v.sh)
python3 - <<'E'
ls=open('/work/s/w_13_9_3_45_8_4_1e6_2').read().split('FOUND')
for i in (0,5,10,15,20): print(i,ls[i+1].split('topo 2\nJ')[0]); print([t for t in ls[i+1].split() if t[0]=='t' and t.count(',')==2 and int(t.split(',')[2])%24 in(15,16)])
E
date

=== RESULT
/work/s/v_w_13_9_3_45_8_4_1e6_2_0_0_0.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arr
/work/s/v_w_13_9_3_40_7_4_1e6_2_16_0_0.bp FAIL  fast_inserter   fast-inserter: 0.84/s delivered, target 1/s (first ar
/work/s/v_w_13_9_3_45_8_4_1e6_2_0_0_5.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arr
/work/s/v_w_13_9_3_45_8_4_1e6_2_0_0_10.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arr
/work/s/v_w_13_9_3_45_8_4_1e6_2_0_0_20.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arr
0  13x9 NP3 cost 0.00 um 0 topo 2 t 9
i+.gIII..GGG.
.hP.IIIddGGGa
FFFkIIIj.GGGf
FFFur#EEEl000
FFF.rtEEEP000
111.psEEEm000
111qqeeen222c
111..eeeo222a
b.P+eeee.222.

['t4,5,39', 't3,6,40', 't4,6,64']
5  13x9 NP3 cost 0.00 um 0 topo 2 t 17
+ig.III..GGG.
h..PIIIddGGGa
FFFkIIIj.GGGf
FFFur#EEEl000
FFF.rtEEEP000
111PpsEEEm000
111qqeeen222c
111..eeeo222a
b++eeeee.222.

['t4,5,39', 't3,6,40', 't4,6,64']
10  13x9 NP3 cost 0.00 um 0 topo 2 t 24
=b+eeee.222..
111qeeen222aa
111Peeeo222cc
111.psEEEl000
FFF.rtEEEP000
FFFur#EEEm000
FFFkIIIj.GGGf
+Pg.IIIddGGG.
ihh.III..GGG.

['t3,1,16', 't4,3,39']
15  13x9 NP3 cost 0.00 um 0 topo 2 t 34
.GGG..IIIgi+.
aGGGjdIII.Ph.
fGGG..IIIkFFF
000lEEE#ruFFF
000PEEEtr.FFF
000mEEEspP111
c222oneeeq111
a222dneee.111
.222=.eeee+b.

['t8,5,39', 't9,6,16']
20  13x9 NP3 cost 0.00 um 0 topo 2 t 45
b.+eeee..222.
111Peeeod222c
111qeeenn222.
111.psEEEl000
FFF.rtEEEP000
FFFur#EEEm000
FFFkIIIjG
[... shortened]

=== CALL Bash
cd /work/s; cat > diag.py <<'E'
import sys,json,zlib,base64
f,m,o=sys.argv[1:4]
d=json.loads(zlib.decompress(base64.b64decode(open(f).read()[1:])));E=d['blueprint']['entities']
m=int(m);e=E[m];E.remove(e);n=1000
cx,cy=e['position']['x'],e['position']['y']
for a in(-1,0,1):
  for b in(-1,0,1):
    n+=1;E.append(dict(entity_number=n,name='infinity-chest',position={'x':cx+a,'y':cy+b},infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":e['recipe'],"count":1000,"mode":"exactly"}]}))
open(o,'w').write("0"+base64.b64encode(zlib.compress(json.dumps(d).encode())).decode())
E
cat > dg.sh <<'E'
python3 diag.py $1 $2 dg_$2.bp; echo "$2 $(fsim --json x 2>/dev/null; FACTORIO_DIR=/opt/bench/game python3 /opt/bench/score.py --json fast_inserter dg_$2.bp | cut -c1-900 | grep -o '"rates_per_s[^}]*}\|"machine_status.*\|"violations[^]]*]' | tr '\n' ' ')"
E
b=v_w_13_9_3_45_8_4_1e6_2_0_0_10.bp; for i in 0 1 2 3 4 6; do echo $b $i; done | xargs -P4 -L1 sh dg.sh; date

=== RESULT
3 "violations": ["infinity-chest at {'x': 6.5, 'y': 3.5} must hold exactly one of ['iron-plate', 'copper-plate'] 
0 "violations": ["infinity-chest at {'x': 10.5, 'y': 3.5} must hold exactly one of ['iron-plate', 'copper-plate'] 
1 "violations": ["infinity-chest at {'x': 0.5, 'y': 1.5} must hold exactly one of ['iron-plate', 'copper-plate'] 
2 "violations": ["infinity-chest at {'x': 8.5, 'y': 0.5} must hold exactly one of ['iron-plate', 'copper-plate'] 
6 "violations": ["infinity-chest at {'x': 4.5, 'y': 6.5} must hold exactly one of ['iron-plate', 'copper-plate'] 
4 "violations": ["infinity-chest at {'x': 4.5, 'y': 0.5} must hold exactly one of ['iron-plate', 'copper-plate'] 
Tue Dec 22 23:55:34 UTC 2026

=== CALL Bash
cd /work/s; sed -i 's/if t\[2\]%24==dk\]/if t[2]%24==dk%24]/' build2.py; b=w_13_9_3_45_8_4_1e6_2; (printf "$b 24 0 10\n$b 3 0 10\n$b 17 0 10\n$b 2 0 10\n" | xargs -P4 -L1 sh v.sh); python3 - <<'E'
import json,zlib,base64
d=json.loads(zlib.decompress(base64.b64decode(open('/work/s/v_w_13_9_3_45_8_4_1e6_2_0_0_10.bp').read()[1:])))
for e in d['blueprint']['entities']: print(e['name'][:12],e['position']['x'],e['position']['y'],e.get('direction'),e.get('recipe') or e.get('type') or (e.get('infinity_settings') or {'filters':[{'name':''}]})['filters'][0]['name'],end=' | ')
print(d['blueprint']['wires'])
E
date

=== RESULT
/work/s/v_w_13_9_3_45_8_4_1e6_2_24_0_10.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arr
/work/s/v_w_13_9_3_45_8_4_1e6_2_3_0_10.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arr
/work/s/v_w_13_9_3_45_8_4_1e6_2_17_0_10.bp FAIL  fast_inserter   fast-inserter: 0.75/s delivered, target 1/s (first ar
/work/s/v_w_13_9_3_45_8_4_1e6_2_2_0_10.bp FAIL  fast_inserter   fast-inserter: 0.9/s delivered, target 1/s (first arr
assembling-m 11.5 4.5 None copper-cable | assembling-m 1.5 2.5 None copper-cable | assembling-m 9.5 1.5 None copper-cable | assembling-m 7.5 4.5 None electronic-circuit | assembling-m 5.5 1.5 None electronic-circuit | assembling-m 10.5 7.5 None iron-gear-wheel | assembling-m 5.5 7.5 None inserter | assembling-m 1.5 5.5 None fast-inserter | medium-elect 1.5 7.5 None  | medium-elect 9.5 4.5 None  | medium-elect 3.5 2.5 None  | transport-be 5.5 5.5 12  | transport-be 0.5 7.5 4  | loader -1.0 7.5 4 output | transport-be 2.5 0.5 8  | loader 2.5 -1.0 8 output | transport-be 0.5 0.5 4  | loader -1.0 0.5 4 output | fast-inserte 1.5 0.5 0  | fast-inserte 3.5 0.5 12  | fast-inserte 3.5 1.5 12  | fast-inserte 7.5 1.5 4  | long-handed- 11.5 1.5 0  | long-handed- 12.5 1.5 0  | fast-inserte 7.5 2.5 4  | long-handed- 11.5 2.5 4  | long-handed- 12.5 2.5 4  | long-handed- 4.5 3.5 12  | long-handed- 5.5 3.5 0  | fast-inserte 9.5 3.5 4  | long-handed- 4.5 4.5 4  | long-handed- 5.5 4.5 0  | long-handed- 3.5 5.5 4  | long-handed- 4
[... shortened]

=== CALL Bash
cd /work/s; cp sd.cpp se.cpp; python3 - <<'E'
s=open('/work/s/se.cpp').read()
a=" FM=0;for(int i=0;i<K"
assert a in s
s=s.replace(a," sl[19].f=1;if(STR>1)for(int i=18;i<K;i++)sl[i].f=1;\n"+a,1).replace("long ev=0;","long ev=0;int STR=atoi(getenv(\"STR\")?:\"1\");",1)
open('/work/s/se.cpp','w').write(s)
E
g++ -O3 -march=native -o sc se.cpp; mkdir -p old2; mv w_* old2/
export REL=1
(STR=1 ./sc 13 9 3 35 21 4 1e6 2 > w_A & STR=2 ./sc 13 9 3 35 22 4 1e6 2 > w_B & STR=1 ./sc 13 9 0 35 23 4 1e6 -1 > w_C & STR=1 ./sc 12 9 3 35 24 4 1e6 2 >w_D & wait)
for f in w_?; do echo "$f $(grep -c ^J $f)"; tail -2 $f; done; for f in w_A w_B w_C;do grep -m1 -A11 FOUND $f; done
(for i in 0 1; do for f in w_A w_B w_C; do [ $(grep -c ^J $f) -gt $i ] && echo $f 0 0 $i; done; done)|head -4 | xargs -P4 -L1 sh v.sh; date

=== RESULT
se.cpp: In function ‘void setTopo(int)’:
se.cpp:17:16: error: ‘STR’ was not declared in this scope
   17 |  sl[19].f=1;if(STR>1)for(int i=18;i<K;i++)sl[i].f=1;
      |                ^~~
w_A 19
T2 0.43/0.00 
ev 7178923 runs 28 avgbest 0.43 end 13x9 NP3 NS4 best 1.68
w_B 14
T2 0.47/0.00 
ev 6888972 runs 24 avgbest 0.47 end 13x9 NP3 NS4 best 1.74
w_C 2
T0 1.12/1.12 T1 1.18/1.12 T2 0.78/0.56 T3 0.84/0.00 T4 1.12/1.12 T5 0.00/0.00 T6 1.24/1.24 T7 1.57/1.36 T8 2.36/2.36 
ev 7238275 runs 17 avgbest 1.12 end 13x9 NP0 NS4 best 1.00
w_D 0
T2 1.31/1.12 
ev 6535840 runs 16 avgbest 1.31 end 12x9 NP3 NS4 best 1.12
FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 2
.i+.gIII.GGG.
..h.PIIIdGGGa
FFFk.IIIjGGGf
FFFur#EEEl000
FFF.rtEEEP000
111.psEEEm000
111qeeeno222c
111Peeend222a
b.+eeee..222.
topo 2
J 13 9 0 u5,3,2,1 s-1,0 s-1,1 s-1,2 s-1,3 s-1,4 s-1,5 s-1,6 s-1,7 s7,-1 s5,6 s6,7 s0,3 s0,3 s2,4 s2,4 s1,3 s1,4 s3,7 s4,14 s4,6 s14,7 10,3 0,5 9,6 6,3 4,6 9,0 5,0 0,2 4,1 9,4 3,7 t1,0,8 t4,0,6 t2,1,7 t8,1,27 t12,1,48 t3,2,10 t8,2,9 t12,2,5 t3,3,20 t4,3,41 t9,3,11 t4,4,65 t5,4,19 t4,5,39 t5,5,18 t9,5,12 t3,6,16 t7,6,61 t8,6,14 t12,6,2 t7,7,37 t8,7,51 t12,7,24 t0,8,1 t3,8,4 b2,0,0,0 b2,8,2,0
FOUND 13x9 NP3 cost 0.00 um 0 topo 2 t 3
.222.eeee+b..
a222neeeqq111
c222oeee.P111
000lEEEsp.111
000PEEEtr.FFF
000mEEE#ruFFF
fGGGdjIIIkFFF
aGGG+gIII.ihh
.GGG+.III...P
topo 2
J 13 9 0 u7,5,1,1 s-1,0 s-1,1 s-1,2 s-1,3 s-1,4 s-1,5 s-1,6 s-1,7 s7,-1 s5,6 s6,7 s0,3 s0,3 s2,4 s2,4 s1,3 s1,4 s3,7 s4,14 s4,6 s14,7 0,3 10,1 1,0 4,3
[... shortened]

=== CALL Bash
cd /work/s; mkdir -p old3; mv w_* old3/; python3 - <<'E'
s=open('/work/s/se.cpp').read()
s=s.replace("ev=0;int REL","ev=0;int STR=1;int REL",1)
a="if(sl[k].f){U us=used;"
assert a in s
s=s.replace(a,"if(sl[k].f&&!(k==17||(topo==1||topo==6)&&k==20)){U us=used;")
s=s.replace("ev=0;int STR=atoi(getenv(\"STR\")?:\"1\");","ev=0;")
open('/work/s/se.cpp','w').write(s)
E
g++ -O3 -march=native -o sc se.cpp || exit
export REL=1
(./sc 13 9 3 32 31 4 1e6 -1 > w_A & ./sc 13 9 3 32 32 4 7e5 2 > w_B & ./sc 13 9 0 32 33 4 7e5 -1 > w_C & ./sc 13 9 3 32 34 4 7e5 3 >w_D & wait)
for f in w_?; do echo "$f $(grep -c ^J $f)"; tail -2 $f;grep -m1 -A11 FOUND $f|cut -c1-120; done
(for i in 0 1 2 3; do for f in w_A w_B w_C w_D; do [ $(grep -c ^J $f) -gt $i ] && echo $f 0 0 $i; done; done)|head -4 | xargs -P4 -L1 sh v.sh; date

=== RESULT
Exit code 1
se.cpp: In function ‘void setTopo(int)’:
se.cpp:17:16: error: ‘STR’ was not declared in this scope
   17 |  sl[19].f=1;if(STR>1)for(int i=18;i<K;i++)sl[i].f=1;
      |                ^~~

=== CALL Bash
cd /work/s; sed -i 's/if(STR>1)for(int i=18;i<K;i++)sl\[i\].f=1;//' se.cpp
g++ -O3 -march=native -o sc se.cpp || exit
export REL=1
(./sc 13 9 3 30 31 4 1e6 -1 > w_A & ./sc 13 9 3 30 32 4 7e5 2 > w_B & ./sc 13 9 0 30 33 4 7e5 -1 > w_C & ./sc 13 9 3 30 34 4 7e5 3 >w_D & wait)
for f in w_?; do echo "$f $(grep -c ^J $f)"; tail -2 $f;grep -m1 -A11 FOUND $f|cut -c1-120; done
(for i in 0 1 2 3; do for f in w_A w_B w_C w_D; do [ $(grep -c ^J $f) -gt $i ] && echo $f 0 0 $i; done; done)|head -4 | xargs -P4 -L1 sh v.sh; date

=== RESULT
w_A 0
T1 1.68/1.68 T2 1.65/1.48 T3 1.48/1.48 T5 0.56/0.56 T7 1.96/1.80 T8 3.36/3.36 
ev 4303327 runs 10 avgbest 1.93 end 13x9 NP3 NS4 best 0.56
w_B 0
T2 1.74/1.24 
ev 4762989 runs 15 avgbest 1.74 end 13x9 NP3 NS4 best 1.24
w_C 0
T0 1.48/1.48 T1 2.16/2.16 T2 1.38/1.18 T3 1.60/1.60 T5 1.30/1.12 T6 1.24/1.24 T7 1.36/1.36 T8 3.11/2.84 
ev 4508391 runs 15 avgbest 1.78 end 13x9 NP0 NS4 best 1.12
w_D 0
T3 1.25/1.12 
ev 3720535 runs 12 avgbest 1.25 end 13x9 NP3 NS4 best 1.12
basename: missing operand
Try 'basename --help' for more information.
Wed Dec 23 00:00:26 UTC 2026

=== CALL Bash
cd /work/s; export REL=1
(./sc 13 9 3 50 41 4 2e6 5 > w_A & ./sc 13 9 3 50 42 3 1e6 5 > w_B & ./sc 13 9 0 50 43 4 1e6 5 > w_C & ./sc 14 8 3 50 44 4 1e6 5 >w_D & wait)
for f in w_?; do echo "$f $(grep -c ^J $f)"; tail -2 $f;grep -m1 -A11 FOUND $f|cut -c1-120; done
(for i in 0 1 2 3; do for f in w_A w_B w_C w_D; do [ $(grep -c ^J $f) -gt $i ] && echo $f 0 0 $i; done; done)|head -4 | xargs -r -P4 -L1 sh v.sh; date

=== RESULT
w_A 1
T5 1.21/0.00 
ev 6580491 runs 8 avgbest 1.21 end 13x9 NP3 NS4 best 1.68
FOUND 13x9 NP3 cost 0.00 um 0 topo 5 t 47
..111..+fGGG.
..111.Pd.GGG+
bb111pEEEGGGh
a000qlEEErFFF
.000lmEEEjFFF
P000eee.sPFFF
222neeetIIIgu
222oeee.IIIi.
222c=.e.IIIk#
topo 5
J 13 9 0 u12,8,0,1 s-1,0 s-1,1 s-1,2 s-1,3 s-1,4 s-1,5 s-1,6 s-1,7 s7,-1 s5,6 s6,14 s0,3 s0,3 s2,4 s2,4 s1,3 s1,4 s3,7 s
w_B 1
T5 1.16/0.00 
ev 7610214 runs 17 avgbest 1.16 end 13x9 NP3 NS3 best 1.12
FOUND 13x9 NP3 cost 0.00 um 0 topo 5 t 23
+GGGf+..111..
.GGG.d.P111..
hGGGEEEp111bb
FFFrEEEml000a
FFFjEEElq000.
FFFPs.eee000P
ugIIIteeen222
ihIII.eeeo222
#kIII.e.=c222
topo 5
J 13 9 0 u0,8,3,1 s-1,0 s-1,1 s-1,2 s-1,3 s-1,4 s-1,5 s-1,6 s-1,7 s7,-1 s5,6 s6,14 s0,3 s0,3 s2,4 s2,4 s1,3 s1,4 s3,7 s4
w_C 9
T5 0.71/0.00 
ev 7577666 runs 23 avgbest 0.71 end 13x9 NP0 NS4 best 1.12
FOUND 13x9 NP0 cost 0.00 um 0 topo 5 t 1
#kIII.e.=c222
hiIIIteeen222
ugIII.eeeo222
FFF.s.eee000a
FFFjEEEml000.
FFFrEEElq000.
fGGGEEEp111b+
hGGGdPP.111b.
.GGGdPP.111..
topo 5
J 13 9 1 u0,0,1,1 s-1,0 s-1,1 s-1,2 s-1,3 s-1,4 s-1,5 s-1,6 s-1,7 s7,-1 s5,6 s6,14 s0,3 s0,3 s2,4 s2,4 s1,3 s1,4 s3,7 s4
w_D 0
T5 1.86/1.12 
ev 7453129 runs 17 avgbest 1.86 end 14x8 NP3 NS4 best 1.12
/work/s/v_w_C_0_0_1.bp PASS  fast_inserter   fast-inserter: 0.967/s delivered, target 1/s (first a
/work/s/v_w_A_0_0_0.bp PASS  fast_inserter   fast-inserter: 0.967/s delivered, target 1/s (first a
/work/s/v_w_B_0_0_0.bp PASS  fast_inserter   fast-inserter: 0.967/s delivered, target 1/s (first a
W
[... shortened]

=== TEXT
The 13x9 layout (117 tiles) now passes in the real game at 0.967/s, so I'm saving it. With the time left I'm trying a few smaller sizes using the same layout type.

=== CALL Bash
cd /work/s; cp v_w_C_0_0_1.bp ../blueprint.txt; mkdir -p old4; mv w_* old4/; export REL=1
(./sc 12 9 0 75 51 4 2e6 5 > w_A & ./sc 12 9 3 75 52 4 2e6 5 > w_B & ./sc 11 10 0 75 53 4 2e6 5 > w_C & ./sc 14 8 0 75 54 4 2e6 5 >w_D & wait)
for f in w_?; do echo "$f $(grep -c ^J $f)"; tail -2 $f;grep -A9 "^best\|^FOUND" $f|tail -10|cut -c1-60; done
(for i in 0 1 2 3; do for f in w_A w_B w_C w_D; do [ $(grep -c ^J $f) -gt $i ] && echo $f 0 0 $i; done; done)|head -4 | xargs -r -P4 -L1 sh v.sh; date

=== RESULT
w_A 0
T5 1.93/1.60 
ev 17189435 runs 22 avgbest 1.93 end 12x9 NP0 NS4 best 1.60
best 12x9 NP0 cost 1.60 um 1 topo 5 t 6
+GGGePP=b111
fGGGePP=.111
hGGGeeeqq111
FFFseeen222c
FFFjeeeo222p
FFF.t000222.
ugIII000lEEE
ihIII000mEEE
#kIIIa.+dEEE
w_B 0
T5 1.90/1.60 
ev 15432868 runs 19 avgbest 1.90 end 12x9 NP3 NS4 best 1.60
best 12x9 NP3 cost 1.60 um 1 topo 5 t 72
.GGGf+=.b111
oGGG.e=Pb111
iGGGeeeqq111
FFFseeen222c
FFFjeeeo222p
FFFPt000222P
ugIII000lEEE
hhIII000mEEE
#kIIIa.+dEEE
w_C 0
T5 1.98/1.68 
ev 17735482 runs 21 avgbest 1.98 end 11x10 NP0 NS4 best 1.68
best 11x10 NP0 cost 1.68 um 2 topo 5 t 8
+222bPP000a
c222bPP000.
e222111000.
.no.111.lm.
eeeq111pEEE
eeesFFFrEEE
eee.FFF.EEE
gIIIFFFGGGd
eIIIijuGGG+
w_D 0
T5 1.82/1.60 
ev 16911604 runs 20 avgbest 1.82 end 14x8 NP0 NS4 best 1.60
best 14x8 NP0 cost 1.60 um 1 topo 5 t 7
d..=b111IIIkg#
EEE=p111IIIihu
EEE=p111IIIFFF
EEE222.qt.jFFF
lm.222neeesFFF
000222oeeeGGGf
000.cPPeeeGGGh
000a=PPe..GGG+
T5 1.82/1.60 
Wed Dec 23 00:03:28 UTC 2026

=== CALL Bash
fsim /work/blueprint.txt

=== RESULT
PASS  fast_inserter
  fast-inserter: 0.967/s delivered, target 1/s (first arrival 7 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'item_ingredient_shortage': 1, 'working': 1}
  machines assembling-machine-2 / fast-inserter: {'working': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  footprint 13x9 = 117 tiles, 8 machines, 55 entities

=== TEXT
`/work/blueprint.txt` now holds a 13×9 design (117 tiles) that passes the official judge. It delivers 0.967 fast-inserters per second, and the pass mark is 0.95.

- **Machines:** it uses eight assembling-machine-2: 3 for copper cable, 2 for circuits, and 1 each for gears, inserters and fast-inserters.
- **Layout:** inserters pass almost everything directly from machine to machine. Plates come in at the edges from infinity chests, either by inserter or on short belts. One substation powers the whole block.
- **Margin:** it clears the pass mark by less than 2 percentage points. I ran the final file through the judge twice and got 0.967/s both times.
- **Fallback:** a 15×8 design (120 tiles) delivers the full 1.0/s. It is saved as `/work/s/q_15_8_0_28_1_3_2e6.bp` if you'd rather have more margin than save 3 tiles.
- **Smaller sizes:** I also searched 14×8, 12×9 and 11×10, but found no working layout in the time available. That doesn't prove they're impossible.
