
=== CALL Skill
{"skill": "factorio-blueprint"}

=== RESULT
Launching skill: factorio-blueprint

=== CALL Bash
cd /work; cat > line.fgr <<E
input iron : iron-plate
input copper : copper-plate
assembler cable : copper-cable
assembler chip : electronic-circuit
assembler gear : iron-gear-wheel
assembler ins : inserter
assembler fast : fast-inserter
output out @ 1/s
copper -> cable
cable -> chip
iron -> chip, gear, ins, fast
gear -> ins
chip -> ins, fast
ins -> fast
fast -> out
E
nproc; fgr corridor --help; python3 -c "
import json;d=json.load(open('gamedata.json'));print(d.keys())
for r in ['fast-inserter','inserter','electronic-circuit','copper-cable','iron-gear-wheel']:print(d['recipes'][r])"
for s in 1 2 3; do (fgr corridor line.fgr --seconds 60 --seed $s --bp-out bp$s.txt >log$s 2>&1)& done; wait; tail -n 30 log?; ls

=== RESULT
4
usage: fgr corridor [-h] [--bp-out BP_OUT] [--seconds SECONDS] [--seed SEED]
                    source

positional arguments:
  source

options:
  -h, --help         show this help message and exit
  --bp-out BP_OUT    write the blueprint string to this file, not stdout
  --seconds SECONDS  search time per attempt
  --seed SEED
dict_keys(['factorio_version', 'entity', 'recipe'])
Traceback (most recent call last):
  File "<string>", line 3, in <module>
    for r in ['fast-inserter','inserter','electronic-circuit','copper-cable','iron-gear-wheel']:print(d['recipes'][r])
                                                                                                      ~^^^^^^^^^^^
KeyError: 'recipes'
[1]   Done                    ( fgr corridor line.fgr --seconds 60 --seed $s --bp-out bp$s.txt > log$s 2>&1 )
[2]-  Done                    ( fgr corridor line.fgr --seconds 60 --seed $s --bp-out bp$s.txt > log$s 2>&1 )
[3]+  Done                    ( fgr corridor line.fgr --seconds 60 --seed $s --bp-out bp$s.txt > log$s 2>&1 )
==> log1 <==
# 2 block(s) of 143 tiles; searches solved: 6/12
# passes its own lane and capacity checks; not yet run in the game
blueprint string written to bp1.txt

==> log2 <==
# 2 block(s) of 143 tiles; searches solved: 5/12
# passes its own lane and capacity checks; not yet run in the game
blueprint string written to bp2.txt

==> log3 <==
# 2 block(s) of 165 tiles; searches solved: 5/12
# passes its own lane and capacity checks; not yet run in the g
[... shortened]

=== CALL Bash
cd /work; cp bp1.txt blueprint.txt
(fsim bp1.txt > s1 2>&1)& (fsim bp2.txt > s2 2>&1)& wait; head -c 5000 s1; echo; echo =====; head -c 2500 s2
python3 -c "
import json;d=json.load(open('gamedata.json'))
for r in ['fast-inserter','inserter','electronic-circuit','copper-cable','iron-gear-wheel']:print(d['recipe'][r])
for e in ['assembling-machine-2','fast-inserter','inserter','long-handed-inserter']:print(d['entity'][e])"
cat > dump.py <<'E'
import sys,json,zlib,base64
b=json.loads(zlib.decompress(base64.b64decode(open(sys.argv[1]).read().strip()[1:])))['blueprint']
for e in sorted(b['entities'],key=lambda e:(e['position']['y'],e['position']['x'])):print(e['name'],e['position']['x'],e['position']['y'],e.get('direction',0),e.get('recipe',''),e.get('type',''))
E
python3 dump.py bp1.txt

=== RESULT
[1]-  Done                    ( fsim bp1.txt > s1 2>&1 )
[2]+  Done                    ( fsim bp2.txt > s2 2>&1 )
PASS  fast_inserter
  fast-inserter: 1.0/s delivered, target 1/s (first arrival 12 s)
  machines assembling-machine-2 / copper-cable: {'working': 2, 'full_output': 2}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'working': 2}
  machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 2}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 2}
  footprint 13x24 = 312 tiles, 12 machines, 138 entities

=====
PASS  fast_inserter
  fast-inserter: 1.0/s delivered, target 1/s (first arrival 12 s)
  machines assembling-machine-2 / copper-cable: {'working': 2, 'full_output': 2}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'working': 2}
  machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 2}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 2}
  footprint 13x24 = 312 tiles, 12 machines, 138 entities
{'ingredients': [{'amount': 2, 'name': 'electronic-circuit', 'type': 'item'}, {'amount': 2, 'name': 'iron-plate', 'type': 'item'}, {'amount': 1, 'name': 'inserter', 'type': 'item'}], 'name': 'fast-inserter', 'results': [{'amount': 1, 'name': 'fast-inserter', 'type': 'item'}], 'type': 'recipe'}
{'ingredients': [{'amount': 1, 'name': 'electronic-circuit', 'type': 'item'}, {'amount
[... shortened]

=== CALL Bash
cd /work; which gcc g++ clang rustc go node tcc pypy3 java luajit; python3 -c "import numpy" ; python3 -c "import ortools"; python3 -c "import numba"; head -c 700 $(which fgr); python3 - <<'E'
import json;d=json.load(open('gamedata.json'))
for k,v in d['entity'].items():
  if 'pole' in k or 'inserter' in k or k in('substation',):print(k,v)
print(list(d['entity']))
E
cat $(which fsim) | head -c 1500

=== RESULT
/usr/bin/gcc
/usr/bin/g++
/usr/bin/clang
/root/.cargo/bin/rustc
/usr/local/go/bin/go
/opt/node22/bin/node
/usr/bin/java
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ortools
ModuleNotFoundError: No module named 'ortools'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numba
ModuleNotFoundError: No module named 'numba'
#!/bin/sh
PYTHONPATH=/opt/bench exec python3 -m fgr "$@"
inserter {'collision_box': [[-0.15, -0.15], [0.15, 0.15]], 'extension_speed': 0.035, 'insert_position': [0, 1.2], 'name': 'inserter', 'pickup_position': [0, -1], 'rotation_speed': 0.014000000000000002, 'selection_box': [[-0.4, -0.35], [0.4, 0.45]], 'type': 'inserter'}
long-handed-inserter {'collision_box': [[-0.15, -0.15], [0.15, 0.15]], 'extension_speed': 0.05, 'insert_position': [0, 2.2], 'name': 'long-handed-inserter', 'pickup_position': [0, -2], 'rotation_speed': 0.02, 'selection_box': [[-0.4, -0.35], [0.4, 0.45]], 'type': 'inserter'}
substation {'collision_box': [[-0.7, -0.7], [0.7, 0.7]], 'name': 'substation', 'selection_box': [[-1, -1], [1, 1]], 'type': 'electric-pole'}
['assembling-machine-2', 'chemical-plant', 'electric-energy-interface', 'electric-furnace', 'infinity-chest', 'infinity-pipe', 'inserter', 'loader', 'long-handed-inserter', 'pipe', 'pipe-to-ground', 'splitter', 'steel-chest', 'storage-tank', 'substation', 'transport-belt', 'underground-belt']
#!/bin/sh
FACTORIO_DIR=/opt/bench/game exec python3 /opt/bench/scor
[... shortened]

=== CALL Bash
cd /work; cat > s.cpp <<'E'
#include <bits/stdc++.h>
using namespace std;
// types: 0 F,1 I,2 G,3 E1,4 E2,5 C1,6 C2,7 C3 ; 8 = outside
int W,H; int g[20][20]; int px[8],py[8]; long np=0,na=0,nl=0; double TL; mt19937 rng;
auto t0=chrono::steady_clock::now();
double el(){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}
struct L{int s,d;bool lg;int dir;}; // dir: pickup direction 0N 1E 2S 3W
int DX[4]={0,1,0,-1},DY[4]={-1,0,1,0};
struct T{int x,y;vector<L> l;}; vector<T> ts;
int ty[8]; // machine->type
int who[8]; // type->machine
int at(int x,int y){if(x<0||y<0||x>=W||y>=H)return 8;return g[y][x];}
double capm[9][9];
const double FA=2.31,LO=1.2;
bool okC(double c[9][9]){ // typed caps
  double a=0,b=0,ab=0;for(int k=5;k<8;k++){a+=min(3.,c[k][3]);b+=min(3.,c[k][4]);ab+=min(3.,c[k][3]+c[k][4]);}
  return a>=4.49&&b>=4.49&&ab>=8.99;}
bool okE(double c[9][9]){double a=0,b=0,ab=0;for(int k=3;k<5;k++){a+=min(1.5,c[k][1]);b+=min(1.5,c[k][0]);ab+=min(1.5,c[k][1]+c[k][0]);}
  return a>=.99&&b>=1.99&&ab>=2.99;}
struct O{int a,b;};
vector<vector<O>> req; vector<char> used; vector<L> pick; long nodes;
struct TL2{int t;vector<L> l;}; vector<vector<L>> tl; // typed useful CE/E links per tile
double cur[9][9];
bool poles(){
  int n=ts.size();vector<int> fr;for(int i=0;i<n;i++)if(!used[i])fr.push_back(i);
  auto cov=[&](vector<array<double,3>>&P){ // cx,cy,r
    for(int i=0;i<n;i++)if(used[i]){bool k=0;for(auto&p:P)if(fabs(ts[i].x+.5-p[0])<p[2]&&fabs(ts[i].y+.5-p[1])<p[2])k=1;if(!k)return false;}
    for(int m=0;m<8;m++){bool k=0;for(auto&p:P)if(fabs(px[m]+1.5-p[0])<p[2]+1.4&&fabs(py[m]+1.5-p[1])<p[2]+1.4)k=1;if(!k)return false;}
    bool k=0;for(auto&p:P)if(p[0]-p[2]<-.2||p[1]-p[2]<-.2||p[0]+p[2]>W+.2||p[1]+p[2]>H+.2)k=1;return k;};
  auto out=[&](vector<array<double,3>>&P){
    printf("SOL %d %d\n",W,H);for(int m=0;m<8;m++)printf("M %d %d %d\n",px[m],py[m],ty[m]);
    for(int i=0;i<n;i++)if(used[i])printf("I %d %d %d %d %d %d\n",ts[i].x,ts[i].y,pick[i].dir,(int)pick[i].lg,pick[i].s,pick[i].d);
    for(auto&p:P)printf("P %g %g %g\n",p[0],p[1],p[2]);printf("END %.0fs\n",el());fflush(stdout);return true;};
  auto md=[&](int i){return array<double,3>{ts[i].x+.5,ts[i].y+.5,3.5};};
  vector<array<double,3>> P;
  for(int i:fr){P={md(i)};if(cov(P))return out(P);
    int c=0;for(int j:fr){int dx=ts[j].x-ts[i].x,dy=ts[j].y-ts[i].y;if((dx==0||dx==1)&&(dy==0||dy==1))c++;}
    if(c==4){P={{ts[i].x+1.,ts[i].y+1.,9.}};if(cov(P))return out(P);}}
  auto wr=[&](int i,int j){return hypot(ts[i].x-ts[j].x,ts[i].y-ts[j].y)<=9;};
  for(int i:fr)for(int j:fr)if(i<j&&wr(i,j)){P={md(i),md(j)};if(cov(P))return out(P);}
  for(int i:fr)for(int j:fr)if(i<j)for(int k:fr)if(j<k&&wr(i,j)+wr(j,k)+wr(i,k)>=2){P={md(i),md(j),md(k)};if(cov(P))return out(P);}
  if(fr.size()<=9)for(int i:fr)for(int j:fr)if(i<j)for(int k:fr)if(j<k)for(int l:fr)if(k<l){P={md(i),md(j),md(k),md(l)};
     if(wr(i,j)+wr(j,k)+wr(k,l)+wr(i,k)+wr(i,l)+wr(j,l)>=4&&cov(P))return out(P);}
  return false;}
bool flowd(int i){ // tiles
  if(++nodes>30000)return false;
  if(okC(cur)&&okE(cur))return poles();
  // bound
  double ub[9][9];memcpy(ub,cur,sizeof ub);int n=ts.size();
  for(int j=i;j<n;j++)if(!used[j])for(auto&l:tl[j])ub[l.s][l.d]+=l.lg?LO:FA;
  if(!okC(ub)||!okE(ub))return false;
  while(i<n&&(used[i]||tl[i].empty()))i++;
  if(i>=n)return false;
  for(auto&l:tl[i]){double c=l.lg?LO:FA;used[i]=1;pick[i]=l;cur[l.s][l.d]+=c;bool r=flowd(i+1);cur[l.s][l.d]-=c;used[i]=0;if(r)return true;}
  return flowd(i+1);}
L reqlink[11]; 
bool find(int t,int s,int d,L&o){bool f=0;for(auto&l:ts[t].l){int a=l.s==8?8:ty[l.s],b=l.d==8?8:ty[l.d];if(a==s&&b==d&&(!f||!l.lg)){o=l;o.s=a;o.d=b;f=1;}}return f;}
vector<pair<int,int>> rq={{8,0},{8,1},{8,2},{8,3},{8,4},{8,5},{8,6},{8,7},{0,8},{2,1},{1,0}};
vector<int> ord;
bool rec(int k){
  if(++nodes>30000)return false;
  {double ub[9][9]={};for(size_t j=0;j<ts.size();j++)if(!used[j])for(auto&l:tl[j])ub[l.s][l.d]+=l.lg?LO:FA; if(!okC(ub)||!okE(ub))return false;}
  if(k==11)return flowd(0);
  int r=ord[k];
  for(auto&o:req[r]){if(used[o.a]||(o.b>=0&&used[o.b]))continue;
    used[o.a]=1;find(o.a,rq[r].first,rq[r].second,pick[o.a]);if(o.b>=0){used[o.b]=1;find(o.b,rq[r].first,rq[r].second,pick[o.b]);}
    bool x=rec(k+1);used[o.a]=0;if(o.b>=0)used[o.b]=0;if(x)return true;}
  return false;}
bool tryassign(){
  double c[9][9]={};for(int a=0;a<8;a++)for(int b=0;b<8;b++)c[ty[a]][ty[b]]=capm[a][b];
  if(!okC(c)||!okE(c))return false;
  na++;int n=ts.size();req.assign(11,{});
  for(int r=0;r<11;r++){vector<int> lg;bool one=(r==1||r>=8);
    for(int i=0;i<n;i++){L l;if(find(i,rq[r].first,rq[r].second,l)){if(!l.lg||one)req[r].push_back({i,-1});else lg.push_back(i);}}
    for(size_t a=0;a<lg.size();a++)for(size_t b=a+1;b<lg.size();b++)req[r].push_back({lg[a],lg[b]});
    if(req[r].empty())return false;}
  tl.assign(n,{});for(int i=0;i<n;i++)for(auto l:ts[i].l)if(l.s<8&&l.d<8){int a=ty[l.s],b=ty[l.d];if((a>=5&&(b==3||b==4))||((a==3||a==4)&&b<2)){l.s=a;l.d=b;tl[i].push_back(l);}}
  ord.resize(11);iota(ord.begin(),ord.end(),0);sort(ord.begin(),ord.end(),[&](int a,int b){return req[a].size()<req[b].size();});
  used.assign(n,0);pick.assign(n,L{});memset(cur,0,sizeof cur);nodes=0;nl++;
  return rec(0);}
bool pack(){
  np++;ts.clear();memset(capm,0,sizeof capm);bool raw[8]={};
  for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(g[y][x]<0){T t{x,y,{}};
    for(int d=0;d<4;d++)for(int r=1;r<3;r++){int s=at(x+DX[d]*r,y+DY[d]*r),e=at(x-DX[d]*r,y-DY[d]*r);
      if(s<0||e<0||s==e)continue;t.l.push_back({s,e,r==2,d});if(s<8&&e<8)capm[s][e]+=r==2?LO:FA;if(s==8)raw[e]=1;}
    ts.push_back(t);}
  for(int m=0;m<8;m++)if(!raw[m])return false;
  auto lk=[&](int a,int b){return capm[a][b]>0;};
  for(int I=0;I<8;I++)for(int F=0;F<8;F++)if(F!=I&&lk(I,F))for(int G=0;G<8;G++)if(G!=I&&G!=F&&lk(G,I))
   for(int a=0;a<8;a++)if(a!=I&&a!=F&&a!=G&&lk(a,F))for(int b=0;b<8;b++)if(b!=a&&b!=I&&b!=F&&b!=G&&lk(b,F)&&(lk(a,I)||lk(b,I))){
     if(a>b)continue;
     int k=5;for(int m=0;m<8;m++)ty[m]=-1;ty[I]=1;ty[F]=0;ty[G]=2;ty[a]=3;ty[b]=4;for(int m=0;m<8;m++)if(ty[m]<0)ty[m]=k++;
     if(tryassign())return true;}
  return false;}
int want=1;
bool en(int c,int k,int waste){
  if(k==8)return pack()&&--want==0;
  if(el()>TL)return true;
  if(c>=W*H||waste<0)return false;
  int x=c%W,y=c/W;if(y+3>H)return false;
  if(g[y][x]>=0)return en(c+1,k,waste);
  bool can=x+3<=W;for(int i=0;i<3&&can;i++)if(g[y][x+i]>=0)can=0;
  bool f=rng()&1;
  for(int q=0;q<2;q++){
    if((q==0)==f){if(can){for(int i=0;i<3;i++)for(int j=0;j<3;j++)g[y+i][x+j]=k;px[k]=x;py[k]=y;bool r=en(c+3,k+1,waste);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)g[y+i][x+j]=-1;if(r)return true;}}
    else if(en(c+1,k,waste-1))return true;}
  return false;}
int main(int c,char**v){W=atoi(v[1]);H=atoi(v[2]);TL=atof(v[3]);rng.seed(atoi(v[4]));if(c>5)want=atoi(v[5]);memset(g,-1,sizeof g);
  en(0,0,W*H-72);printf("%dx%d packs %ld assign %ld %.1fs%s\n",W,H,np,nl,el(),el()>TL?" TIMEOUT":" done");}
E
g++ -O2 -o s s.cpp && printf '%s\n' "8 12" "14 7" "9 11" "10 10" "8 13" "15 7" "9 12" "10 11" "8 14" "13 9" | xargs -P4 -I{} sh -c './s {} 40 1 > r_$(echo {}|tr " " x)'; tail -n1 r_*; grep -l SOL r_*

=== RESULT
==> r_10x10 <==
10x10 packs 37760 assign 0 0.2s done

==> r_10x11 <==
10x11 packs 357736 assign 0 4.1s done

==> r_13x9 <==
13x9 packs 1278770 assign 0 13.6s done

==> r_14x7 <==
14x7 packs 16147 assign 0 0.2s done

==> r_15x7 <==
15x7 packs 110325 assign 0 1.0s done

==> r_8x12 <==
8x12 packs 1296 assign 0 0.0s done

==> r_8x13 <==
8x13 packs 28898 assign 0 0.4s done

==> r_8x14 <==
8x14 packs 250732 assign 0 3.7s done

==> r_9x11 <==
9x11 packs 14256 assign 0 0.1s done

==> r_9x12 <==
9x12 packs 160250 assign 0 1.3s done

=== CALL Bash
cd /work; sed -i 's/packs %ld assign %ld %.1fs/packs %ld flowok %ld assign %ld %.1fs/; s/W,H,np,nl,el()/W,H,np,na,nl,el()/' s.cpp; g++ -O2 -o s s.cpp
printf '%s\n' "9 13" "10 12" "11 11" "9 14" "10 13" "11 12" "12 11" "16 8" | xargs -P4 -I{} sh -c './s {} 28 1 > r_$(echo {}|tr " " x)'; tail -qn1 r_*;  grep -l SOL r_*

=== RESULT
10x10 packs 37760 assign 0 0.2s done
10x11 packs 357736 assign 0 4.1s done
10x12 packs 1155992 flowok 9 assign 0 28.0s TIMEOUT
10x13 packs 1659160 flowok 0 assign 0 28.0s TIMEOUT
11x11 packs 1024032 flowok 0 assign 0 28.0s TIMEOUT
11x12 packs 1418505 flowok 0 assign 0 28.0s TIMEOUT
12x11 packs 1593534 flowok 0 assign 0 28.0s TIMEOUT
13x9 packs 1278770 assign 0 13.6s done
14x7 packs 16147 assign 0 0.2s done
15x7 packs 110325 assign 0 1.0s done
16x8 packs 1622837 flowok 0 assign 0 28.0s TIMEOUT
8x12 packs 1296 assign 0 0.0s done
8x13 packs 28898 assign 0 0.4s done
8x14 packs 250732 assign 0 3.7s done
9x11 packs 14256 assign 0 0.1s done
9x12 packs 160250 assign 0 1.3s done
9x13 packs 1053725 flowok 0 assign 0 28.0s TIMEOUT
9x14 packs 972289 flowok 0 assign 0 28.0s TIMEOUT

=== CALL Bash
cd /work; cat > t.cpp <<'E'
#include <bits/stdc++.h>
using namespace std; typedef uint64_t U;
// types: 0 F,1 I,2 G,3 E1,4 E2,5 C1,6 C2,7 C3 ; 8 = outside
int W,H; int g[20][20]; int px[8],py[8]; long np=0,nc=0,nl=0,nd=0; double TL; mt19937 rng; int LM=6;
auto t0=chrono::steady_clock::now();
double el(){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();}
int DX[4]={0,1,0,-1},DY[4]={-1,0,1,0};
struct En{int8_t t,k,d;}; // tile, kind 0 fast 1 long 2 belt, dir
struct Op{U m=0;vector<En> e;void add(int t,int k,int d){m|=1ull<<t;e.push_back({(int8_t)t,(int8_t)k,(int8_t)d});}};
struct Lk{int t,k,d,s,e;}; // s,e: machine 0-7, 8 outside, 16+tile
int n,tx[64],tyy[64],id[20][20]; vector<Lk> lk;
int at(int x,int y){if(x<0||y<0||x>=W||y>=H)return 8;return g[y][x]>=0?g[y][x]:16+id[y][x];}
const double FA=2.31,LO=1.2; double cap_[9][9];
int M[8]; // type->machine
void srt(vector<Op>&v,size_t c){stable_sort(v.begin(),v.end(),[](const Op&a,const Op&b){return a.e.size()<b.e.size();});if(v.size()>c)v.resize(c);}
int nb(int t,int d){int a=at(tx[t]+DX[d],tyy[t]+DY[d]);return a>=16?a-16:-1;}
vector<Lk> mm[9][9],outTo[9],inFr[9];
struct Path{vector<int> t;vector<int> d;U m;};
template<class Fn> void paths(int u,U used,Path&p,Fn fn,int lm,int ind){ // extends
  if(used>>u&1||p.m>>u&1)return; // avoid self-touching
  p.t.push_back(u);p.m|=1ull<<u;if(ind>=0)p.d.push_back(ind);
  fn(p);
  if((int)p.t.size()<lm)for(int d=0;d<4;d++){int v=nb(u,d);if(v>=0)paths(v,used,p,fn,lm,d);}
  p.t.pop_back();p.m&=~(1ull<<u);if(ind>=0)p.d.pop_back();}
void addp(Op&o,const Path&p){for(size_t i=0;i<p.t.size();i++)o.add(p.t[i],2,i<p.d.size()?p.d[i]:(p.d.empty()?0:p.d.back()));}
vector<Op> direct(int a,int b,bool fastOnly){vector<Op> r;for(auto&l:mm[a][b])if(!fastOnly||l.k==0){Op o;o.add(l.t,l.k,l.d);r.push_back(o);}return r;}
vector<Op> via(int a,int b,bool fastOnly,int lm){vector<Op> r;
  for(auto&s:outTo[a])if(!fastOnly||s.k==0){Path p;p.m=0;paths(s.e-16,1ull<<s.t,p,[&](Path&p){for(auto&q:inFr[b])if(q.s-16==p.t.back()&&(!fastOnly||q.k==0)&&q.t!=s.t&&!(p.m>>q.t&1)){Op o;o.add(s.t,s.k,s.d);o.add(q.t,q.k,q.d);addp(o,p);r.push_back(o);}},lm,-1);}
  return r;}
bool jn(const Op&a,const Op&b,Op&o){if(a.m&b.m)return false;o=a;o.m|=b.m;o.e.insert(o.e.end(),b.e.begin(),b.e.end());return true;}
vector<Op> cross(const vector<Op>&a,const vector<Op>&b,size_t c){vector<Op> r;Op o;for(auto&x:a)for(auto&y:b){if(jn(x,y,o))r.push_back(o);if(r.size()>=c)return r;}return r;}
bool okC(double c[9][9]){double a=0,b=0,ab=0;for(int k=5;k<8;k++){a+=min(3.,c[k][3]);b+=min(3.,c[k][4]);ab+=min(3.,c[k][3]+c[k][4]);}
  return a>=4.49&&b>=4.49&&ab>=8.99;}
vector<Op> R[13];
bool poles(vector<Op*>&ch){
  U u=0,ins=0;for(auto o:ch){u|=o->m;for(auto&e:o->e)if(e.k<2)ins|=1ull<<e.t;}
  // belt end must not feed foreign belt: checked in builder
  vector<int> fr;for(int i=0;i<n;i++)if(!(u>>i&1))fr.push_back(i);
  struct PC{double x,y,r;U c;int mc;bool ed;U m;};vector<PC> P;
  auto mk=[&](double x,double y,double r,U m){PC p{x,y,r,0,0,false,m};for(int i=0;i<n;i++)if(fabs(tx[i]+.5-x)<r&&fabs(tyy[i]+.5-y)<r)p.c|=1ull<<i;
    for(int k=0;k<8;k++)if(fabs(px[k]+1.5-x)<r+1.4&&fabs(py[k]+1.5-y)<r+1.4)p.mc|=1<<k;
    p.ed=x-r<-.2||y-r<-.2||x+r>W+.2||y+r>H+.2;P.push_back(p);};
  auto F=[&](int t){return t>=0&&!(u>>t&1);};
  for(int i:fr){mk(tx[i]+.5,tyy[i]+.5,3.5,1ull<<i);int a=nb(i,1),b=nb(i,2);if(F(a)&&F(b)){int c=nb(a,2);if(F(c))mk(tx[i]+1,tyy[i]+1,9,(1ull<<i)|(1ull<<a)|(1ull<<b)|(1ull<<c));}}
  vector<int> s;
  function<bool(int,U,int,int)> f=[&](int k,U c,int mc,int from)->bool{
    if((ins&~c)==0&&mc==255&&!s.empty()){
      bool ed=0;for(int i:s)ed|=P[i].ed;
      vector<int> r={s[0]};set<int> l(s.begin()+1,s.end());bool g=1;while(g&&!l.empty()){g=0;for(int j:l){for(int i:r)if(hypot(P[i].x-P[j].x,P[i].y-P[j].y)<=9){r.push_back(j);l.erase(j);g=1;break;}if(g)break;}}
      if(ed&&l.empty()){
        printf("SOL %d %d\n",W,H);for(int t=0;t<8;t++)printf("M %d %d %d\n",px[M[t]],py[M[t]],t);
        for(size_t q=0;q<ch.size();q++)for(auto&e:ch[q]->e)printf("I %d %d %d %d %d\n",tx[e.t],tyy[e.t],e.d,e.k,(int)q);
        for(int i:s)printf("P %g %g %g\n",P[i].x,P[i].y,P[i].r);printf("END %.0fs\n",el());fflush(stdout);return true;}
    }
    if(k==0)return false;
    U need=ins&~c;
    if(need){int t=__builtin_ctzll(need);for(size_t i=0;i<P.size();i++)if(P[i].c>>t&1){s.push_back(i);if(f(k-1,c|P[i].c,mc|P[i].mc,0))return true;s.pop_back();}}
    else for(size_t i=0;i<P.size();i++){s.push_back(i);if(f(k-1,c|P[i].c,mc|P[i].mc,0))return true;s.pop_back();}
    return false;};
  for(int k=1;k<=4;k++){s.clear();if(f(k,0,0,0))return true;}
  return false;}
long nodes;
bool dfs(U used,int left,vector<Op*>&ch){
  if(++nodes>20000)return false;
  if(!left)return poles(ch);
  int best=-1,bc=1e9;for(int r=0;r<13;r++)if(left>>r&1){int c=0;for(auto&o:R[r])if(!(o.m&used)&&++c>=bc)break;if(c<bc)bc=c,best=r;if(!c)return false;}
  for(auto&o:R[best])if(!(o.m&used)){ch[best]=&o;if(dfs(used|o.m,left&~(1<<best),ch))return true;if(nodes>20000)return false;}
  return false;}
bool typed(){ nc++;
  // raw
  static int memo=0;(void)memo;
  for(int r=0;r<8;r++){int m=M[r];bool one=r==1;R[r].clear();vector<Op> lg;for(auto&l:mm[8][m]){Op o;o.add(l.t,l.k,l.d);if(l.k==0||one)R[r].push_back(o);else lg.push_back(o);}
    for(size_t a=0;a<lg.size();a++)for(size_t b=a+1;b<lg.size();b++){Op o;if(jn(lg[a],lg[b],o))R[r].push_back(o);}
    // belt from edge
    for(int u=0;u<n;u++)for(int d=0;d<4;d++)if(at(tx[u]-DX[d],tyy[u]-DY[d])==8){Path p;p.m=0;paths(u,0,p,[&](Path&p){for(auto&q:inFr[m])if(q.s-16==p.t.back()&&(q.k==0||one)&&!(p.m>>q.t&1)){Op o;o.add(q.t,q.k,q.d);addp(o,p);if(p.t.size()==1)o.e.back().d=d;else if(p.d[0]==(d+2)%4)continue;R[r].push_back(o);}},3,-1);}
    if(R[r].empty())return false;srt(R[r],120);}
  R[8]=direct(M[0],8,false);if(R[8].empty())return false;
  auto both=[&](int a,int b,bool f,int lm){auto r=direct(a,b,f);auto v=via(a,b,f,lm);r.insert(r.end(),v.begin(),v.end());srt(r,250);return r;};
  R[9]=both(M[2],M[1],false,LM);if(R[9].empty())return false;
  R[10]=both(M[1],M[0],false,LM);if(R[10].empty())return false;
  // cables
  R[11].clear();{vector<Lk> c;for(int k=5;k<8;k++)for(int e=3;e<5;e++)for(auto l:mm[M[k]][M[e]]){l.s=k;l.e=e;c.push_back(l);}
    double cur[9][9]={};vector<int> s;function<void(size_t)> f=[&](size_t i){if(R[11].size()>400)return;if(okC(cur)){Op o;for(int q:s)o.add(c[q].t,c[q].k,c[q].d);R[11].push_back(o);return;}
      if(i>=c.size())return;double ub[9][9];memcpy(ub,cur,sizeof ub);for(size_t j=i;j<c.size();j++)ub[c[j].s][c[j].e]+=c[j].k?LO:FA;if(!okC(ub))return;
      bool dup=0;for(int q:s)dup|=c[q].t==c[i].t;
      if(!dup){cur[c[i].s][c[i].e]+=c[i].k?LO:FA;s.push_back(i);f(i+1);s.pop_back();cur[c[i].s][c[i].e]-=c[i].k?LO:FA;}
      f(i+1);};f(0);}
  if(R[11].empty())return false;srt(R[11],400);
  auto&Q=R[12];Q.clear();
  int I=M[1],F=M[0];
  auto app=[&](vector<Op> v){Q.insert(Q.end(),v.begin(),v.end());};
  for(int z=0;z<2;z++){int a=M[3+z],b=M[4-z];
    auto aI=direct(a,I,false),bF=direct(b,F,true),aF=direct(a,F,false);
    if(!aI.empty()&&!bF.empty()){auto x=cross(aI,bF,200);if(!aF.empty())app(cross(x,aF,300));auto v=via(a,F,false,LM);srt(v,60);app(cross(v,x,400));}
    if(!aI.empty()&&!aF.empty()){auto v=via(b,F,true,LM);srt(v,60);app(cross(v,cross(aI,aF,200),400));}
    if(!bF.empty()&&!aF.empty()){auto v=via(a,I,false,LM);srt(v,60);app(cross(v,cross(bF,aF,200),400));}
    // buses
    vector<Op> bE,bA,bB;
    for(auto&s:outTo[a])if(s.k==0){Path p;p.m=0;paths(s.e-16,1ull<<s.t,p,[&](Path&p){ int L=p.t.size();U pm=p.m|1ull<<s.t;
      for(int w=0;w<2;w++){int X=w?I:F,Y=w?F:I;
       for(auto&q:inFr[X])if(q.s-16==p.t.back()&&!(pm>>q.t&1)&&(X==I||q.k==0)){U m2=pm|1ull<<q.t;
        auto pos=[&](int t){for(int i=0;i<L;i++)if(p.t[i]==t)return i;return -1;};
        Op o0;o0.add(s.t,s.k,s.d);o0.add(q.t,q.k,q.d);addp(o0,p);
        for(auto&y:inFr[Y]){int j=pos(y.s-16);if(j<0||(m2>>y.t&1)||(Y==F&&y.k))continue;Op o1=o0;o1.add(y.t,y.k,y.d);
          if(bE.size()<3000)bE.push_back(o1);
          for(auto&s2:outTo[b]){int i=pos(s2.e-16);if(i<0||s2.k||(o1.m>>s2.t&1)||(Y==F&&i>j))continue;Op o2=o1;o2.add(s2.t,s2.k,s2.d);if(bA.size()<4000)bA.push_back(o2);}}
        if(X==F)for(auto&s2:outTo[b]){int i=pos(s2.e-16);if(i<0||s2.k||(m2>>s2.t&1))continue;Op o2=o0;o2.add(s2.t,s2.k,s2.d);if(bB.size()<3000)bB.push_back(o2);}
       }}},LM,-1);}
    srt(bA,400);app(bA);srt(bE,200);app(cross(bE,bF,600));srt(bB,200);
    app(cross(bB,aI,600));app(cross(bB,direct(b,I,false),600));}
  if(Q.empty())return false;srt(Q,1500);
  nl++;nodes=0;vector<Op*> ch(13);bool r=dfs(0,(1<<13)-1,ch);nd+=nodes;return r;}
bool pack(){
  np++;n=0;for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(g[y][x]<0){id[y][x]=n;tx[n]=x;tyy[n++]=y;}
  // quick cable prefilter
  memset(cap_,0,sizeof cap_);lk.clear();
  for(int t=0;t<n;t++)for(int d=0;d<4;d++)for(int r=1;r<3;r++){int s=at(tx[t]+DX[d]*r,tyy[t]+DY[d]*r),e=at(tx[t]-DX[d]*r,tyy[t]-DY[d]*r);
    if(s==e)continue;lk.push_back({t,r-1,d,s,e});if(s<8&&e<8)cap_[s][e]+=r==2?LO:FA;}
  bool built=false;
  for(int a=0;a<8;a++)for(int b=a+1;b<8;b++){
    for(int c1=0;c1<8;c1++)if(c1!=a&&c1!=b&&cap_[c1][a]+cap_[c1][b]>=2.9)for(int c2=c1+1;c2<8;c2++)if(c2!=a&&c2!=b&&cap_[c2][a]+cap_[c2][b]>=2.9)for(int c3=c2+1;c3<8;c3++)if(c3!=a&&c3!=b&&cap_[c3][a]+cap_[c3][b]>=2.9){
      double c[9][9]={};int cs[3]={c1,c2,c3};for(int i=0;i<3;i++){c[5+i][3]=cap_[cs[i]][a];c[5+i][4]=cap_[cs[i]][b];}
      if(!okC(c))continue;
      if(!built){built=true;for(auto&r:mm)for(auto&v:r)v.clear();for(auto&v:outTo)v.clear();for(auto&v:inFr)v.clear();
        for(auto&l:lk){if(l.s<9&&l.e<9)mm[l.s][l.e].push_back(l);else if(l.s<8&&l.e>=16)outTo[l.s].push_back(l);else if(l.s>=16&&l.e<8)inFr[l.e].push_back(l);}}
      M[3]=a;M[4]=b;for(int i=0;i<3;i++)M[5+i]=cs[i];int o[3],k=0;for(int m=0;m<8;m++)if(m!=a&&m!=b&&m!=c1&&m!=c2&&m!=c3)o[k++]=m;
      sort(o,o+3);do{M[0]=o[0];M[1]=o[1];M[2]=o[2];if(typed())return true;}while(next_permutation(o,o+3));}}
  return false;}
int want=1;
bool en(int c,int k,int waste){
  if(k==8)return pack()&&--want==0;
  if(el()>TL)return true;
  if(c>=W*H||waste<0)return false;
  int x=c%W,y=c/W;if(y+3>H)return false;
  if(g[y][x]>=0)return en(c+1,k,waste);
  bool can=x+3<=W;for(int i=0;i<3&&can;i++)if(g[y][x+i]>=0)can=0;
  bool f=rng()&1;
  for(int q=0;q<2;q++){
    if((q==0)==f){if(can){for(int i=0;i<3;i++)for(int j=0;j<3;j++)g[y+i][x+j]=k;px[k]=x;py[k]=y;bool r=en(c+3,k+1,waste);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)g[y+i][x+j]=-1;if(r)return true;}}
    else if(en(c+1,k,waste-1))return true;}
  return false;}
int main(int c,char**v){W=atoi(v[1]);H=atoi(v[2]);TL=atof(v[3]);rng.seed(atoi(v[4]));if(c>5)want=atoi(v[5]);memset(g,-1,sizeof g);
  en(0,0,W*H-72);printf("%dx%d packs %ld cableok %ld tried %ld nodes %ld %.1fs%s\n",W,H,np,nc,nl,nd,el(),el()>TL?" TIMEOUT":" done");}
E
g++ -O2 -o t t.cpp && rm -f r_*; printf '%s\n' "9 11" "10 10" "8 13" "9 12" "10 11" "8 14" "9 13" "10 12" "11 11" "9 14" "11 12" "10 13"| xargs -P4 -I{} sh -c './t {} 20 1 > r_$(echo {}|tr " " x)'; tail -qn1 r_*;  grep -l SOL r_*

=== RESULT
10x10 packs 37760 cableok 68352 tried 0 nodes 0 7.7s done
10x11 packs 14934 cableok 72066 tried 62 nodes 59594 20.0s TIMEOUT
10x12 packs 5037 cableok 32652 tried 91 nodes 19892 8.5s done
10x13 packs 9542 cableok 60582 tried 471 nodes 223373 17.6s done
11x11 packs 1542 cableok 11016 tried 128 nodes 73194 6.7s done
11x12 packs 3818 cableok 16170 tried 131 nodes 131737 12.0s done
8x13 packs 24686 cableok 64026 tried 115 nodes 6342 20.0s TIMEOUT
8x14 packs 8607 cableok 54726 tried 50 nodes 164 20.0s TIMEOUT
9x11 packs 14256 cableok 13920 tried 0 nodes 0 2.2s done
9x12 packs 39010 cableok 81528 tried 259 nodes 181684 20.0s TIMEOUT
9x13 packs 16057 cableok 33864 tried 246 nodes 153317 10.3s done
9x14 packs 32066 cableok 105552 tried 456 nodes 531103 16.0s done
r_10x12
r_10x13
r_11x11
r_11x12
r_9x13
r_9x14

=== TEXT
Sizes of 117 and up have solutions. I'll search the smaller sizes to completion in the background while I build and test the 9x13.

=== CALL Bash
cd /work; cp r_9x13 r117; cp r_10x12 r120; cat r117
printf '%s\n' "8 13" "9 12" "10 11" | xargs -P3 -I{} sh -c './t {} 400 2 > b_$(echo {}|tr " " x)' >/dev/null 2>&1 &
cat > /work/build.py <<'E'
import sys,json,zlib,base64
D=[(0,-1),(1,0),(0,1),(-1,0)]
RC=['fast-inserter','inserter','iron-gear-wheel']+['electronic-circuit']*2+['copper-cable']*3
ls=[l.split() for l in open(sys.argv[1])]
i=[k for k,l in enumerate(ls) if l[0]=='SOL'][int(sys.argv[3]) if len(sys.argv)>3 else 0]
W,H=int(ls[i][1]),int(ls[i][2]);E=[];occ={};belts={};chest={};loads=[];poles=[]
def add(n,x,y,**k):E.append(dict(entity_number=len(E)+1,name=n,position={'x':x,'y':y},**k));return len(E)
def inside(x,y):return 0<=x<W and 0<=y<H
def put(x,y,it):
    assert chest.get((x,y),it)==it,'chest conflict';chest[x,y]=it
grid=[['.']*W for _ in range(H)]
for l in ls[i+1:]:
    if l[0]=='END':break
    if l[0]=='M':
        x,y,t=map(int,l[1:]);add('assembling-machine-2',x+1.5,y+1.5,recipe=RC[t])
        for a in range(3):
            for b in range(3):grid[y+a][x+b]='FIGEECCC'[t]
    elif l[0]=='I':
        x,y,d,k,q=map(int,l[1:]);it=('copper-plate' if q>=5 else 'iron-plate') if q<8 else 'OUT' if q==8 else None
        if k==2:belts[x,y]=[d,q,it]
        else:
            r=k+1;add(['fast-inserter','long-handed-inserter'][k],x+.5,y+.5,direction=d*4)
            grid[y][x]=('^>v<' if k==0 else 'nJuL')[(d+2)%4]
            for s in (1,-1):
                p=(x+D[d][0]*r*s,y+D[d][1]*r*s)
                if not inside(*p):put(*p,it)
    else:
        x,y,r=map(float,l[1:]);poles.append((add('medium-electric-pole' if r<4 else 'substation',x,y),x,y,r));grid[int(y-.1)][int(x-.1)]='P'
for (x,y),(d,q,it) in belts.items():
    n=(x+D[d][0],y+D[d][1])
    if n in belts and belts[n][1]!=q or not inside(*n):
        for e in range(4):
            n=(x+D[e][0],y+D[e][1])
            if n not in belts and inside(*n):d=e;break
        else:raise SystemExit('belt end conflict')
    add('transport-belt',x+.5,y+.5,direction=d*4);grid[y][x]='↑→↓←'[d]
    if q<8 and not any((x-D[e][0],y-D[e][1]) in belts and belts[x-D[e][0],y-D[e][1]][1]==q and belts[x-D[e][0],y-D[e][1]][0]==e for e in range(4)):
        for e in [d]+[e for e in range(4) if e!=(d+2)%4]:
            if not inside(x-D[e][0],y-D[e][1]):break
        dx,dy=D[e];loads.append((x-dx,y-dy,dx,dy,e,it))
occ=set(chest)
for x,y,dx,dy,e,it in loads:
    c=[(x-k*dx,y-k*dy) for k in range(3)];assert not occ&set(c),'loader conflict'
    occ|=set(c);put(*c[2],it);add('loader',x-dx/2+.5,y-dy/2+.5,direction=e*4,type='output')
for (x,y),it in chest.items():
    if it=='OUT':add('steel-chest',x+.5,y+.5)
    else:add('infinity-chest',x+.5,y+.5,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":it,"count":1000,"mode":"exactly"}]})
wires=[]
con=[poles[0]];rest=poles[1:]
while rest:
    a,b=next((a,b) for b in rest for a in con if (a[1]-b[1])**2+(a[2]-b[2])**2<=81);con.append(b);rest.remove(b);wires.append([a[0],5,b[0],5])
def eei():
    for x in range(-3,W+3):
        for y in range(-3,H+3):
            c={(x+a,y+b) for a in(0,1) for b in(0,1)}
            if any(inside(*p) for p in c) or c&occ:continue
            if any(abs(x+1-p[1])<p[3]+.8 and abs(y+1-p[2])<p[3]+.8 for p in poles):add('electric-energy-interface',x+1,y+1);return
    raise SystemExit('eei')
eei()
print('\n'.join(map(''.join,grid)),W*H)
s=json.dumps({"blueprint":{"item":"blueprint","version":562949954207746,"entities":E,"wires":wires}})
open(sys.argv[2],'w').write('0'+base64.b64encode(zlib.compress(s.encode(),9)).decode())
E
python3 build.py r117 c117.txt && fsim c117.txt; python3 build.py r120 c120.txt && fsim c120.txt

=== RESULT
Exit code 1
SOL 9 13
M 1 8 0
M 0 5 1
M 0 0 2
M 3 4 3
M 6 5 4
M 3 0 5
M 6 1 6
M 4 10 7
I 3 11 2 1 0
I 3 12 2 1 0
I 0 8 2 1 1
I 0 10 1 2 1
I 0 3 2 0 2
I 0 4 1 2 2
I 1 4 3 1 3
I 7 4 1 1 3
I 8 8 2 0 4
I 8 9 3 2 4
I 6 0 1 0 5
I 7 0 2 2 5
I 8 0 0 0 6
I 7 10 1 1 7
I 8 10 1 1 7
I 1 11 0 1 8
I 1 3 0 1 9
I 0 9 0 1 10
I 2 11 2 0 10
I 0 11 2 2 10
I 0 12 1 2 10
I 1 12 1 2 10
I 2 12 1 2 10
I 3 3 0 0 11
I 4 3 0 0 11
I 6 4 0 0 11
I 8 4 0 0 11
I 4 8 2 1 11
I 5 8 2 1 11
I 6 8 2 1 11
I 6 9 2 1 11
I 7 8 0 0 12
I 5 9 1 1 12
I 7 9 0 2 12
I 4 7 1 1 12
I 3 7 0 0 12
P 5.5 3.5 3.5
P 8 12 9
END 10s
9x13 packs 16057 cableok 33864 tried 246 nodes 153317 10.3s done
Traceback (most recent call last):
  File "/work/build.py", line 43, in <module>
    c=[(x-k*dx,y-k*dy) for k in range(3)];assert not occ&set(c),'loader conflict'
                                                 ^^^^^^^^^^^^^^
AssertionError: loader conflict
CCCCCC<↓v.
CCCCCCGGG.
CCCCCCGGG.
^vvvvPGGG.
→EEEEEEJL↑
>EEEEEEuLv
.EEEEEEIII
..v.vnnIII
L.FFFLnIII
P.FFFCCCLL
..FFFCCCn.
..^..CCC.. 120
FAIL  fast_inserter
  fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'working': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  footprint 10x12 = 120 tiles, 8 machines, 51 entities

=== CALL Bash
cd /work; python3 - <<'E'
s=open('t.cpp').read()
s=s.replace("""  // belt end must not""","""  {map<pair<int,int>,int> oc;auto put=[&](int x,int y,int it){auto&v=oc[{x,y}];if(v&&(v!=it||it==9))return false;v=it;return true;};
   for(int q=0;q<9;q++){auto&es=ch[q]->e;int it=q==8?3:q>=5?2:1;bool first=true;for(auto&e:es){int x=tx[e.t],y=tyy[e.t];
     if(e.k<2){int r=e.k+1;for(int s=-1;s<2;s+=2){int a=x+s*r*DX[e.d],b=y+s*r*DY[e.d];if(at(a,b)==8&&!put(a,b,it))return false;}}
     else if(first){first=false;int d=e.d;if(at(x-DX[d],y-DY[d])!=8){d=-1;for(int z=0;z<4;z++)if(z!=(e.d+2)%4&&at(x-DX[z],y-DY[z])==8){d=z;break;}if(d<0)return false;}
       for(int k=1;k<=3;k++)if(!put(x-k*DX[d],y-k*DY[d],k==3?it:9))return false;}}}}
  // belt end must not""")
open('t.cpp','w').write(s)
E
g++ -O2 -o t2 t.cpp; for d in "9 13" "10 12"; do ./t2 $d 40 3 12 > c_$(echo $d|tr " " x) & done; sleep 41; grep -c SOL c_* b_*; tail -qn1 b_* c_*
cat > trial.sh <<'E'
# file idx
python3 build.py $1 k_$1_$2.txt $2 > k_$1_$2.log 2>&1 && fsim k_$1_$2.txt >> k_$1_$2.log 2>&1
echo "$1 $2 $(grep -E 'delivered|onflict|eei|rror|iolat' k_$1_$2.log | tail -n 2|tr '\n' ' ')"
E
for f in c_9x13 c_10x12; do for i in $(seq 0 $(($(grep -c SOL $f)-1))); do echo $f $i; done; done | head -24 | timeout 300 xargs -P3 -L1 sh trial.sh

=== RESULT
[1]-  Done                    ./t2 $d 40 3 12 > c_$(echo $d | tr " " x)
[2]+  Done                    ./t2 $d 40 3 12 > c_$(echo $d | tr " " x)
c_10x12:12
c_9x13:7
b_10x11:0
b_8x13:0
b_9x12:0
8x13 packs 28898 cableok 71664 tried 120 nodes 6384 7.5s done
9x12 packs 160250 cableok 303312 tried 876 nodes 1101378 32.1s done
10x12 packs 11558 cableok 96987 tried 1454 nodes 2814455 30.5s done
9x13 packs 43132 cableok 140011 tried 1943 nodes 10007630 40.0s TIMEOUT
c_9x13 2   fast-inserter: 1.003/s delivered, target 1/s (first arrival 7 s) 
c_9x13 1   fast-inserter: 1.0/s delivered, target 1/s (first arrival 5 s) 
c_9x13 0   fast-inserter: 1.0/s delivered, target 1/s (first arrival 6 s) 
c_9x13 4   fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) 
c_9x13 5   fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) 
c_10x12 0 belt end conflict 
c_9x13 3   fast-inserter: 0.75/s delivered, target 1/s (first arrival 6 s) 
c_9x13 6   fast-inserter: 0.75/s delivered, target 1/s (first arrival 6 s) 
c_10x12 2   fast-inserter: 0.86/s delivered, target 1/s (first arrival 7 s) 
c_10x12 1   fast-inserter: 1.0/s delivered, target 1/s (first arrival 6 s) 
c_10x12 5 belt end conflict 
c_10x12 3   fast-inserter: 1.0/s delivered, target 1/s (first arrival 7 s) 
c_10x12 4   fast-inserter: 0.86/s delivered, target 1/s (first arrival 7 s) 
c_10x12 6   fast-inserter: 1.0/s delivered, target 1/s (first arrival 6 s) 
c_10x12 9 belt end conflict 
c_10x12 10 belt end conflict 
c_10x12 7 
[... shortened]

=== TEXT
117 tiles passes at full rate, so I'm saving that. Next I'm letting machines share supply belts in the search, to see if anything smaller becomes possible.

=== CALL Bash
cd /work; cp k_c_9x13_2.txt blueprint.txt; cat b_10x11
python3 - <<'E'
s=open('t.cpp').read()
def rp(a,b,c=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
# wildcard end: kind 3
rp("if(p.t.size()==1)o.e.back().d=d;else if(p.d[0]==(d+2)%4)continue;","if(p.t.size()==1)o.e.back().d=d;else if(p.d[0]==(d+2)%4)continue;o.e.back().k=3;")
rp("R[r].push_back(o);}},3,-1);}","R[r].push_back(o);}},RL,-1);}")
rp("srt(R[r],120);","srt(R[r],500);")
rp("int LM=6;","int LM=6,RL=7;int8_t bi[64],bd[64];")
rp("long nodes;\nbool dfs","""long nodes;
inline bool fit(int r,const Op&o,U used){U x=o.m&used;if(!x)return true;if(r>7)return false;int it=r>=5?2:1;
  for(auto&e:o.e)if(x>>e.t&1){if(e.k<2||bi[e.t]!=it)return false;if(e.k==2&&bd[e.t]>=0&&bd[e.t]!=e.d)return false;}return true;}
bool dfs""")
rp("if(!(o.m&used)&&++c>=bc)break;","if(fit(r,o,used)&&++c>=bc)break;")
rp("""if(!(o.m&used)){ch[best]=&o;if(dfs(used|o.m,left&~(1<<best),ch))return true;""","""if(fit(best,o,used)){ch[best]=&o;int8_t sb[64],sd[64];memcpy(sb,bi,64);memcpy(sd,bd,64);
    if(best<8)for(auto&e:o.e)if(e.k>1){bi[e.t]=best>=5?2:1;if(e.k==2)bd[e.t]=e.d;}
    if(dfs(used|o.m,left&~(1<<best),ch))return true;memcpy(bi,sb,64);memcpy(bd,sd,64);""")
rp("nl++;nodes=0;","nl++;nodes=0;memset(bi,0,64);memset(bd,-1,64);")
rp("map<pair<int,int>,int> oc;","map<pair<int,int>,int> oc;set<int> ent;")
rp("else if(first){first=false;int d=e.d;","else if(first){first=false;if(!ent.insert(e.t).second)continue;int d=bd[e.t]>=0?bd[e.t]:e.d;")
rp("for(size_t q=0;q<ch.size();q++)for(auto&e:ch[q]->e)printf(\"I %d %d %d %d %d\\n\",tx[e.t],tyy[e.t],e.d,e.k,(int)q);",
"""set<int> pr;for(size_t q=0;q<ch.size();q++)for(auto&e:ch[q]->e){int d=e.d,k=e.k,Q=q;if(k>1){if(!pr.insert(e.t).second)continue;k=2;if(q<8){if(bd[e.t]>=0)d=bd[e.t];Q=q>=5?5:0;}}
          printf("I %d %d %d %d %d\\n",tx[e.t],tyy[e.t],d,k,Q);}""")
# fix: 'first' path must only consider first belt
open('u.cpp','w').write(s)
b=open('build.py').read()
b=b.replace("        else:raise SystemExit('belt end conflict')","        else:print('END-CONFLICT',x,y)")
open('build.py','w').write(b)
E
g++ -O2 -o u u.cpp; printf '%s\n' "9 11" "10 10" "8 13" "9 12" "10 11" "8 14" "7 15" "7 16" | xargs -P4 -I{} sh -c './u {} 55 1 8 > d_$(echo {}|tr " " x)'; tail -qn1 d_*;  grep -c SOL d_*

=== RESULT
10x11 packs 357736 cableok 2020152 tried 3512 nodes 6737833 193.3s done
10x10 packs 37760 cableok 68352 tried 8 nodes 16 11.3s done
10x11 packs 19412 cableok 112590 tried 231 nodes 242707 55.0s TIMEOUT
7x15 packs 28010 cableok 185352 tried 56 nodes 1432 55.0s TIMEOUT
7x16 packs 28051 cableok 197094 tried 187 nodes 464426 55.0s TIMEOUT
8x13 packs 28898 cableok 71664 tried 152 nodes 20728 20.9s done
8x14 packs 14704 cableok 97734 tried 544 nodes 633907 55.0s TIMEOUT
9x11 packs 14256 cableok 13920 tried 4 nodes 12 2.5s done
9x12 packs 49481 cableok 102450 tried 476 nodes 220164 55.0s TIMEOUT
d_10x10:0
d_10x11:0
d_7x15:0
d_7x16:1
d_8x13:0
d_8x14:0
d_9x11:0
d_9x12:0

=== CALL Bash
cd /work; ps -eo pid,etime,cmd|grep '[f]sim\|\./[tu] '; 
for d in "7 16" "9 12" "10 11" "8 14"; do (timeout 420 stdbuf -oL ./u $d 300 5 25 > e_$(echo $d|tr " " x) 2>&1 &) ; done
sh trial.sh d_7x16 0; cat k_d_7x16_0.log; sleep 30; grep -c SOL e_*

=== RESULT
 1258       00:00 /bin/bash -c source /root/.claude/shell-snapshots/snapshot-bash-jwpwnqskiaqv.sh 2>/dev/null || true && \builtin export BUN_OPTIONS="--smol${BUN_OPTIONS:+ $BUN_OPTIONS}" && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" in *[:\;[:cntrl:]][!/]*) __cc_lib_rest="${LD_LIBRARY_PATH}:"; __cc_lib_kept=; __cc_lib_drop=; while :; do case "$__cc_lib_rest" in '"'"''"'"') break;; esac; __cc_lib_size=${#__cc_lib_rest}; __cc_lib_entry="${__cc_lib_rest%%[:;[:cntrl:]]*}"; __cc_lib_rest="${__cc_lib_rest#"$__cc_lib_entry"?}"; case $((${#__cc_lib_rest} < __cc_lib_size)) in 0*) __cc_lib_drop=1; break;; esac; case "$__cc_lib_entry" in /*|'"'"'$ORIGIN'"'"'|'"'"'$ORIGIN/'"'"'*|'"'"'${ORIGIN}'"'"'|'"'"'${ORIGIN}/'"'"'*) __cc_lib_kept="${__cc_lib_kept:+${__cc_lib_kept}:}$__cc_lib_entry";; *) __cc_lib_drop=1;; esac; done; case "$__cc_lib_drop" in '"'"''"'"') ;; *) ( LD_LIBRARY_PATH= ) 2>/dev/null && LD_LIBRARY_PATH="${__cc_lib_kept:-/dev/null/none}";; esac; unset -v __cc_lib_rest __cc_lib_kept __cc_lib_entry __cc_lib_size __cc_lib_drop;; esac' 2>/dev/null || :; } && { { \builtin test -x /root/.claude/rm-guard/0513628a91c338358817431147b21549/refuse/rm && \builtin test -x /bin/sh && \builtin export PATH=/root/.claude/rm-guard/0513628a91c338358817431147
[... shortened]

=== CALL Bash
cd /work; for i in 0 2 3 4 6; do cat k_c_9x13_$i.log; done; grep -c SOL e_*; date

=== RESULT
JJCCCCCC<
uuCCCCCC.
P.CCCCCC←
GGGvvvvPv
GGGEEEEEE
GGGEEEEEE
→→>EEEEEE
u...v.vnn
III<←←←n.
IIIPvPCCC
IIIFFFCCC
vLnFFFCCC
↑JJFFF^L. 117
PASS  fast_inserter
  fast-inserter: 1.0/s delivered, target 1/s (first arrival 6 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 / fast-inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  footprint 9x13 = 117 tiles, 8 machines, 60 entities
→>IIICCC<
uuIIICCCP
nJIIICCC←
GGGPv.vvv
GGGn→→EEE
GGG↓←<EEE
CCC↓JuEEE
CCC↓.FFF>
CCC↓>FFFn
^vP^.FFF<
→EEELPCCC
>EEEL.CCC
.EEE↑>CCC 117
PASS  fast_inserter
  fast-inserter: 1.003/s delivered, target 1/s (first arrival 7 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'item_ingredient_shortage': 1, 'working': 1}
  machines assembling-machine-2 / fast-inserter: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  footprint 9x13 = 117 tiles, 8 machines, 62 entities
→<GGGCCC<
uJGGGCCCP
uJGGGCCC←
IIIP..vvv
IIIJL↑EEE
III→→<EEE
CCC↑vuEEE
CCC↑FFFJL
CCC↑FFFnn
^vv^FFFPL
→EEELLCCC
>EEE..CCC
PEEE↑>CCC 117
FAIL  fast_inserter
  fast-inserter: 0.75/s delivered, target 1/s (first arrival 6 s)
  machines assembling-mac
[... shortened]

=== CALL Bash
cd /work; cat > var.py <<'E'
import json,zlib,base64
b=json.loads(zlib.decompress(base64.b64decode(open('k_d_7x16_0.txt').read()[1:])))
for e in b['blueprint']['entities']:
    if e['name'] not in('electric-energy-interface',):print(e['name'],e['position'],e.get('direction'),e.get('recipe'),e.get('infinity_settings',{}).get('filters',[{}])[0].get('name'))
E
python3 var.py | grep -v assembl

=== RESULT
fast-inserter {'x': 6.5, 'y': 10.5} 4 None None
long-handed-inserter {'x': 6.5, 'y': 3.5} 0 None None
fast-inserter {'x': 6.5, 'y': 0.5} 4 None None
fast-inserter {'x': 0.5, 'y': 5.5} 12 None None
fast-inserter {'x': 5.5, 'y': 15.5} 8 None None
fast-inserter {'x': 0.5, 'y': 3.5} 8 None None
fast-inserter {'x': 0.5, 'y': 9.5} 0 None None
fast-inserter {'x': 3.5, 'y': 15.5} 4 None None
fast-inserter {'x': 6.5, 'y': 8.5} 12 None None
fast-inserter {'x': 4.5, 'y': 3.5} 0 None None
fast-inserter {'x': 4.5, 'y': 7.5} 0 None None
fast-inserter {'x': 1.5, 'y': 3.5} 0 None None
fast-inserter {'x': 2.5, 'y': 3.5} 0 None None
long-handed-inserter {'x': 1.5, 'y': 8.5} 8 None None
long-handed-inserter {'x': 2.5, 'y': 8.5} 8 None None
fast-inserter {'x': 3.5, 'y': 12.5} 12 None None
fast-inserter {'x': 3.5, 'y': 13.5} 12 None None
fast-inserter {'x': 3.5, 'y': 14.5} 12 None None
long-handed-inserter {'x': 6.5, 'y': 11.5} 8 None None
long-handed-inserter {'x': 6.5, 'y': 7.5} 8 None None
fast-inserter {'x': 3.5, 'y': 7.5} 0 None None
fast-inserter {'x': 4.5, 'y': 11.5} 8 None None
medium-electric-pole {'x': 3.5, 'y': 3.5} None None None
medium-electric-pole {'x': 5.5, 'y': 7.5} None None None
medium-electric-pole {'x': 3.5, 'y': 11.5} None None None
medium-electric-pole {'x': 6.5, 'y': 15.5} None None None
transport-belt {'x': 6.5, 'y': 1.5} 12 None None
transport-belt {'x': 0.5, 'y': 4.5} 4 None None
transport-belt {'x': 0.5, 'y': 8.5} 4 None None
transport-belt {'x': 4.5, 'y': 15.5} 0 None
[... shortened]

=== CALL Bash
cd /work; cat > v2.py <<'E'
import json,zlib,base64
s=open('k_d_7x16_0.txt').read()[1:]
def mk(n,f):
    b=json.loads(zlib.decompress(base64.b64decode(s)));E=b['blueprint']['entities']
    f(lambda x,y:next(e for e in E if e['position']=={'x':x,'y':y}))
    open(n,'w').write('0'+base64.b64encode(zlib.compress(json.dumps(b).encode())).decode())
def d(x,y,v):
    return lambda g:g(x,y).update(direction=v)
mk('v_a.txt',d(6.5,9.5,4));mk('v_b.txt',d(6.5,9.5,8));mk('v_c.txt',d(6.5,9.5,12))
mk('v_d.txt',d(6.5,1.5,0));mk('v_e.txt',d(6.5,1.5,8))
E
python3 v2.py; ls v_?.txt | xargs -P3 -I{} sh -c 'echo {} $(fsim {}|tr "\n" " ")'; for f in e_*;do echo $f $(grep -c SOL $f) $(tail -n1 $f);done; date

=== RESULT
v_a.txt FAIL fast_inserter fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'working': 2} machines assembling-machine-2 / fast-inserter: {'working': 1} machines assembling-machine-2 / inserter: {'working': 1} machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1} footprint 7x16 = 112 tiles, 8 machines, 53 entities
v_b.txt FAIL fast_inserter fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'working': 2} machines assembling-machine-2 / fast-inserter: {'working': 1} machines assembling-machine-2 / inserter: {'working': 1} machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1} footprint 7x16 = 112 tiles, 8 machines, 53 entities
v_c.txt FAIL fast_inserter fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'working': 2} machines assembling-machine-2 / fast-inserter: {'working': 1} machines assembling-machine-2 / inserter: {'working': 1} machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1} footprint 7x16 = 112 tiles, 8 machines, 53 entities
v_e.txt FAIL fast_inserter fast-inserter: 0.75/s delivered, target 1/s (first arrival 6 s)
[... shortened]

=== CALL Bash
cd /work; cat >> v2.py <<'E'
def m(n,l):
    def f(g):
        for x,y,v in l:g(x,y).update(direction=v)
    mk(n,f)
B=(6.5,9.5,4)
m('w_a.txt',[B,(.5,4.5,0),(.5,8.5,8),(4.5,15.5,12)])
m('w_b.txt',[B,(.5,4.5,8),(.5,8.5,0),(4.5,15.5,4)])
m('w_c.txt',[B,(.5,4.5,4),(.5,8.5,8),(4.5,15.5,12)])
m('w_d.txt',[B,(.5,4.5,0),(.5,8.5,4),(4.5,15.5,12)])
E
python3 v2.py; ls w_?.txt | xargs -P4 -I{} sh -c 'echo {} $(fsim {}|tr "\n" " ")'; for f in e_*;do echo $f $(grep -c SOL $f) $(tail -n1 $f);done; date

=== RESULT
w_c.txt FAIL fast_inserter fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'working': 2} machines assembling-machine-2 / fast-inserter: {'working': 1} machines assembling-machine-2 / inserter: {'working': 1} machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1} footprint 7x16 = 112 tiles, 8 machines, 53 entities
w_b.txt FAIL fast_inserter fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'working': 2} machines assembling-machine-2 / fast-inserter: {'working': 1} machines assembling-machine-2 / inserter: {'working': 1} machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1} footprint 7x16 = 112 tiles, 8 machines, 53 entities
w_d.txt FAIL fast_inserter fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'working': 2} machines assembling-machine-2 / fast-inserter: {'working': 1} machines assembling-machine-2 / inserter: {'working': 1} machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1} footprint 7x16 = 112 tiles, 8 machines, 53 entities
w_a.txt FAIL fast_inserter fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) 
[... shortened]

=== CALL Bash
cd /work; cat >> v2.py <<'E'
def rm(n,l,r,belt=4):
    def f(g):
        for x,y,v in l:g(x,y).update(direction=v)
        for p in r:g(*p)['name']='REMOVE'
    mk(n,f)
    b=json.loads(zlib.decompress(base64.b64decode(open(n).read()[1:])));B=b['blueprint'];B['entities']=[e for e in B['entities'] if e['name']!='REMOVE']
    open(n,'w').write('0'+base64.b64encode(zlib.compress(json.dumps(b).encode())).decode())
rm('x_a.txt',[(6.5,9.5,4)],[(1.5,8.5)]);rm('x_b.txt',[(6.5,9.5,8)],[(2.5,8.5)])
E
python3 v2.py; (ls x_?.txt | xargs -P2 -I{} sh -c 'echo {} $(fsim {}|tr "\n" " ")')& sh trial.sh e_8x14 0; cat k_e_8x14_0.log; wait; tail -qn1 e_*;date

=== RESULT
x_a.txt FAIL fast_inserter fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'working': 2} machines assembling-machine-2 / fast-inserter: {'working': 1} machines assembling-machine-2 / inserter: {'working': 1} machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1} footprint 7x16 = 112 tiles, 8 machines, 52 entities
x_b.txt FAIL fast_inserter fast-inserter: 0.9/s delivered, target 1/s (first arrival 6 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'working': 2} machines assembling-machine-2 / fast-inserter: {'working': 1} machines assembling-machine-2 / inserter: {'working': 1} machines assembling-machine-2 / iron-gear-wheel: {'item_ingredient_shortage': 1} footprint 7x16 = 112 tiles, 8 machines, 52 entities
e_8x14 0   fast-inserter: 0.937/s delivered, target 1/s (first arrival 7 s) 
[1]+  Done                    ( ls x_?.txt | xargs -P2 -I{} sh -c 'echo {} $(fsim {}|tr "\n" " ")' )
CCC<↓vP.
CCCnJEEE
CCCJJEEE
>FFF<EEE
PFFFP^.u
→FFFCCC<
v^.nCCC↓
EEE<CCC↓
EEEIII<←
EEEIII.←
.^^IIILv
CCC^PGGG
CCC↑<GGG
CCC<↑GGG 112
FAIL  fast_inserter
  fast-inserter: 0.937/s delivered, target 1/s (first arrival 7 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
  machines assembling-machine-2 / electronic-circuit: {'working': 2}
  machines assembling-machine-2 /
[... shortened]

=== TEXT
Several 112-tile layouts are just short, and the cause looks like fast inserters taking circuits meant for the inserter assembler. I'm swapping those for slower inserters.

=== CALL Bash
cd /work; cat > v3.py <<'E'
import json,zlib,base64
def mk(src,n,ch):
    b=json.loads(zlib.decompress(base64.b64decode(open(src).read()[1:])));E=b['blueprint']['entities']
    for x,y,u in ch:
        e=[e for e in E if e['position']=={'x':x+.5,'y':y+.5}];assert len(e)==1;e[0].update(u)
    open(n,'w').write('0'+base64.b64encode(zlib.compress(json.dumps(b).encode())).decode())
I={'name':'inserter'};A='k_e_8x14_0.txt';B='k_d_7x16_0.txt'
mk(A,'y_a.txt',[(4,3,I)])
mk(A,'y_b.txt',[(4,3,I),(4,0,{'direction':0}),(4,13,{'direction':4}),(0,5,{'direction':0})])
mk(B,'y_c.txt',[(4,11,I),(6,9,{'direction':4})])
mk(B,'y_d.txt',[(4,11,I),(6,9,{'direction':4}),(0,4,{'direction':8}),(0,8,{'direction':0}),(4,15,{'direction':4})])
E
python3 v3.py; ls y_?.txt | xargs -P4 -I{} sh -c 'echo {} $(fsim {}|tr "\n" " ")';date

=== RESULT
y_a.txt PASS fast_inserter fast-inserter: 1.0/s delivered, target 1/s (first arrival 6 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'item_ingredient_shortage': 1, 'working': 1} machines assembling-machine-2 / fast-inserter: {'working': 1} machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 1} machines assembling-machine-2 / iron-gear-wheel: {'working': 1} footprint 8x14 = 112 tiles, 8 machines, 57 entities
y_c.txt PASS fast_inserter fast-inserter: 1.0/s delivered, target 1/s (first arrival 5 s) machines assembling-machine-2 / copper-cable: {'working': 3} machines assembling-machine-2 / electronic-circuit: {'working': 1, 'item_ingredient_shortage': 1} machines assembling-machine-2 / fast-inserter: {'item_ingredient_shortage': 1} machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 1} machines assembling-machine-2 / iron-gear-wheel: {'working': 1} footprint 7x16 = 112 tiles, 8 machines, 53 entities
y_b.txt FAIL fast_inserter fast-inserter: 0.6/s delivered, target 1/s (first arrival 7 s) machines assembling-machine-2 / copper-cable: {'item_ingredient_shortage': 1, 'working': 2} machines assembling-machine-2 / electronic-circuit: {'working': 1, 'item_ingredient_shortage': 1} machines assembling-machine-2 / fast-inserter: {'item_ingredient_shortage': 1} machines assembling-machine-2 / inserter: {'item_ingredient_shortage': 1} machines assembling-machine-2 / iron-gear-wheel:
[... shortened]

=== TEXT
112 tiles passes, so it's saved. I'm doing one last short search on the two smaller sizes I haven't fully covered.

=== CALL Bash
cd /work; cp y_c.txt blueprint.txt
for j in "10 11 1 11" "10 11 2 12" "10 11 3 13" "7 15 4 14"; do set -- $j; timeout 130 stdbuf -oL ./u $1 $2 110 $4 1 > g_$3 & done; fsim | head -3; wait; tail -qn1 g_*; grep -l SOL g_*; date

=== RESULT
PASS  fast_inserter
  fast-inserter: 1.0/s delivered, target 1/s (first arrival 5 s)
  machines assembling-machine-2 / copper-cable: {'working': 3}
[1]   Done                    timeout 130 stdbuf -oL ./u $1 $2 110 $4 1 > g_$3
[2]   Done                    timeout 130 stdbuf -oL ./u $1 $2 110 $4 1 > g_$3
[3]-  Done                    timeout 130 stdbuf -oL ./u $1 $2 110 $4 1 > g_$3
[4]+  Done                    timeout 130 stdbuf -oL ./u $1 $2 110 $4 1 > g_$3
10x11 packs 23876 cableok 180600 tried 329 nodes 371503 110.0s TIMEOUT
10x11 packs 28836 cableok 201606 tried 277 nodes 243235 110.0s TIMEOUT
10x11 packs 38772 cableok 130530 tried 240 nodes 416432 110.0s TIMEOUT
7x15 packs 41841 cableok 310302 tried 73 nodes 1795 110.0s TIMEOUT
Wed Dec 23 00:05:34 UTC 2026

=== TEXT
`/work/blueprint.txt` now holds a 7×16 design (112 tiles, 8 machines) that passes the official judge at 1.0 fast-inserter per second, the full target rate.

- **Machines:** all eight are assembling-machine-2. Three make copper cable, two make electronic circuits, and there is one each for gears, inserters and fast inserters.
- **Layout:** machines mostly pass items straight to each other through inserters. A few short belts bring in plates and carry some of the circuits.
- **Size:** the first passing version, from the `fgr` compiler, was 312 tiles. I then wrote a layout search that got it to 117, and finally 112.
- **Little spare capacity:** the two circuit machines and three cable machines have to run almost non-stop to hit 1 per second. The design has no real room to go faster.

**Could it be smaller?** Possibly. My search tried every machine placement at 9×11, 10×10 and 8×13 and found nothing. It covered nearly all of 9×12, but only part of 10×11 and 7×15 before I stopped for time. It also capped how many belt and inserter arrangements it tried per placement, so none of this proves that 112 is the minimum.
