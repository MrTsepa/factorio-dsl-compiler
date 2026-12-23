
=== CALL Skill
{"skill": "factorio-blueprint"}

=== RESULT
Launching skill: factorio-blueprint

=== CALL Bash
cd /work; ls -la; which fsim fgr; head -c 1500 gamedata.json

=== RESULT
total 84
drwxr-xr-x  3 root root  4096 Dec 22 23:10 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
drwxr-xr-x  3 root root  4096 Dec 22 23:10 .claude
-rw-r--r--  1 root root 72932 Dec 22 23:10 gamedata.json
/opt/bench/bin/fsim
/opt/bench/bin/fgr
{"factorio_version": "2.0.76",
"entity": {
"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"},
"chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direct
[... shortened]

=== CALL Bash
cd /work; cat > line.fgr <<E
input     iron   : iron-plate
input     copper : copper-plate
assembler cable  : copper-cable
assembler chip   : electronic-circuit
assembler gear   : iron-gear-wheel
assembler ins    : inserter
assembler belt   : transport-belt
assembler sci    : logistic-science-pack
output    out @ 1/s

copper -> cable
cable  -> chip
iron   -> chip, gear, ins, belt
gear -> ins, belt
chip   -> ins
ins -> sci
belt -> sci
sci -> out
E
fgr corridor --help | head -40; nproc
for s in 1 2 3; do (timeout 280 fgr corridor line.fgr --seed $s --seconds 60 --bp-out c$s.txt >o$s 2>&1; tail -15 o$s)& done; wait
for s in 1 2 3; do [ -f c$s.txt ] && fsim c$s.txt; done

=== RESULT
usage: fgr corridor [-h] [--bp-out BP_OUT] [--seconds SECONDS] [--seed SEED]
                    source

positional arguments:
  source

options:
  -h, --help         show this help message and exit
  --bp-out BP_OUT    write the blueprint string to this file, not stdout
  --seconds SECONDS  search time per attempt
  --seed SEED
4
# 1 block(s) of 240 tiles; searches solved: 6/10
# passes its own lane and capacity checks; not yet run in the game
blueprint string written to c2.txt
# 1 block(s) of 240 tiles; searches solved: 4/10
# passes its own lane and capacity checks; not yet run in the game
blueprint string written to c1.txt
[1]   Done                    ( timeout 280 fgr corridor line.fgr --seed $s --seconds 60 --bp-out c$s.txt > o$s 2>&1; tail -15 o$s )
[2]-  Done                    ( timeout 280 fgr corridor line.fgr --seed $s --seconds 60 --bp-out c$s.txt > o$s 2>&1; tail -15 o$s )
# 1 block(s) of 240 tiles; searches solved: 6/10
# passes its own lane and capacity checks; not yet run in the game
blueprint string written to c3.txt
[3]+  Done                    ( timeout 280 fgr corridor line.fgr --seed $s --seconds 60 --bp-out c$s.txt > o$s 2>&1; tail -15 o$s )
PASS  green_science
  logistic-science-pack: 1.003/s delivered, target 1/s (first arrival 27 s)
  machines assembling-machine-2 / copper-cable: {'working': 1}
  machines assembling-machine-2 / electronic-circuit: {'item_ingredient_shortage': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines 
[... shortened]

=== CALL Bash
cd /work; cp c2.txt blueprint.txt
cat > show.py <<'E'
import sys,json,zlib,base64
b=json.loads(zlib.decompress(base64.b64decode(open(sys.argv[1]).read().strip()[1:])))['blueprint']
g={}
A={0:'^',4:'>',8:'v',12:'<'}
for e in b['entities']:
    x,y=e['position']['x'],e['position']['y'];n=e['name'];d=e.get('direction',0)
    if 'assembling' in n:
        for i in range(-1,2):
            for j in range(-1,2): g[int(x//1)+i,int(y//1)+j]=' ##'
        for k in range(3): g[int(x//1)-1+k,int(y//1)]=' '+e['recipe'][k*2:k*2+2]
        continue
    c={'transport-belt':'b','underground-belt':'u'+e.get('type','')[:1],'splitter':'S','inserter':'i','long-handed-inserter':'l','fast-inserter':'f'}.get(n,n[:2])
    g[int(x//1),int(y//1)]=(c+(A[d] if 'pole' not in n else '')).rjust(3)
    if len(sys.argv)>2 or 'pole' in n or n in('loader','infinity-chest','steel-chest','electric-energy-interface'):print(n,x,y,d,e.get('type'),str(e.get('infinity_settings',{}).get('filters',''))[:50])
xs=[p[0] for p in g];ys=[p[1] for p in g]
print('    '+''.join('%3d'%x for x in range(min(xs),max(xs)+1)))
for y in range(min(ys),max(ys)+1): print('%3d '%y+''.join(g.get((x,y),'  .') for x in range(min(xs),max(xs)+1)))
E
python3 show.py c2.txt; python3 show.py c1.txt|tail -14; fsim --help | head -30; cat o2|head -30

=== RESULT
loader -1.0 5.5 12 input 
steel-chest -2.5 5.5 0 None 
loader 25.0 3.5 12 output 
infinity-chest 26.5 3.5 0 None [{'count': 1000, 'index': 1, 'mode': 'exactly', 'n
loader 25.0 6.5 12 output 
infinity-chest 26.5 6.5 0 None [{'count': 1000, 'index': 1, 'mode': 'exactly', 'n
medium-electric-pole 12.5 5.5 0 None 
medium-electric-pole 5.5 3.5 0 None 
medium-electric-pole 17.5 3.5 0 None 
medium-electric-pole 2.5 6.5 0 None 
medium-electric-pole 5.5 6.5 0 None 
medium-electric-pole 14.5 4.5 0 None 
electric-energy-interface -1.0 3.0 0 None 
     -3 -2 -1  0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26
  0   .  .  . ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## f> ## ## ##  .  .  .  .  .
  1   .  .  . lo gi st lo gi st lo gi st lo gi st tr an sp el ec tr f> co pp er  .  .  .  .  .
  2   .  .  . ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##  . ## ## ##  .  .  .  .  .
  3   .  .el^ fv l^  . fv l^ me fv l^  . fv l^  . f^ lv  . lv f^ me  . fv  .  . bv b<  .lo<in^
  4   .  .  . b< b< b< b< b< b< b< b< b< b< b< b< b< b< me b< b< b< b< b< b< b< b< b<  .  .  .
  5 st^  .lo< b< b< b< b< b< b< b< b< b< b< b<  . me b< b< b< b< b< b< b< b< b< b< b<  .  .  .
  6   .  .  . l^ fv me l^ fv me l^ fv  . l^ fv  .  . lv f^ l^  . f^ f^ fv  .  . b^ b<  .lo<in^
  7   .  .  . ## ## ## ## ## ## ## ## ## ## ## ##  . ## ## ##  . ## ## ##  .  .  .  .  .  .  .
  8   .  .  . lo gi st lo gi st lo gi st lo gi st  . in se rt  . ir on -g  .  .  .  .  .  .  .
  9   .  
[... shortened]

=== CALL Bash
cd /work; cat > bp.py <<'E'
import json,zlib,base64
N,E,S,W=0,4,8,12
class BP:
    def __init__(s): s.e=[];s.w=[]
    def add(s,n,x,y,d=0,**k):
        s.e.append(dict(entity_number=len(s.e)+1,name=n,position=dict(x=x,y=y),direction=d,**k));return len(s.e)
    def t(s,n,x,y,d=0,**k): return s.add(n,x+.5,y+.5,d,**k)
    def b(s,x,y,d): s.t('transport-belt',x,y,d)
    def ui(s,x,y,d): s.t('underground-belt',x,y,d,type='input')
    def uo(s,x,y,d): s.t('underground-belt',x,y,d,type='output')
    # inserter given DROP direction
    def ins(s,k,x,y,to): s.t({'i':'inserter','l':'long-handed-inserter','f':'fast-inserter'}[k],x,y,(to+8)%16)
    def m(s,x,y,r): s.add('assembling-machine-2',x+1.5,y+1.5,0,recipe=r)
    def inf(s,x,y,item): s.t('infinity-chest',x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":item,"count":1000,"mode":"exactly"}]})
    def pole(s,x,y,n='medium-electric-pole'): return s.t(n,x,y)
    def wire(s,*p):
        for a,b in zip(p,p[1:]): s.w.append([a,5,b,5])
    # loader occupying (x,y),(x2,y2)
    def ld(s,x,y,d,typ):
        if d in(E,W): s.add('loader',x+1,y+.5,d,type=typ)
        else: s.add('loader',x+.5,y+1,d,type=typ)
    def save(s,f):
        j={"blueprint":{"item":"blueprint","version":562949954207746,"entities":s.e,"wires":s.w}}
        open(f,'w').write('0'+base64.b64encode(zlib.compress(json.dumps(j).encode(),9)).decode())
E
cat > t1.py <<'E'
from bp import *
b=BP()
# iron flows W: entry 13 -> exit 9, entry 8 -> exit 3 ; copper flows E interleaved
b.inf(17,4,'iron-plate');b.ld(15,4,W,'output');b.b(14,4,W);b.ui(13,4,W);b.uo(9,4,W);b.ui(8,4,W);b.uo(3,4,W);b.b(2,4,N);b.b(2,3,W);b.b(1,3,W);b.ld(-1,3,W,'input');b.t('steel-chest',-2,3)
b.inf(1,-1,'copper-plate');b.ld(1,0,S,'output')
b.b(1,2,W);b.b(0,2,W);b.b(-1,2,W) if 0 else None
b.save('t1.txt')
E
# simpler: copper line starts x=1 row4 from below
cat > t1.py <<'E'
from bp import *
b=BP()
b.inf(17,4,'iron-plate');b.ld(15,4,W,'output');b.b(14,4,W);b.ui(13,4,W);b.uo(9,4,W);b.ui(8,4,W);b.uo(3,4,W);b.b(2,4,N);b.b(2,3,N);b.ld(2,1,N,'input');b.t('steel-chest',2,0)
b.inf(-2,4,'copper-plate');b.ld(-1,4,E,'output');b.ui(1,4,E);b.uo(5,4,E);b.ui(6,4,E);b.uo(10,4,E);b.b(11,4,S);b.b(11,5,S);b.ld(11,6,S,'input');b.t('steel-chest',11,8)
b.save('t1.txt')
E
python3 t1.py; time fsim t1.txt

=== RESULT
Exit code 1
FAIL  green_science
  logistic-science-pack: 0.0/s delivered, target 1/s (first arrival never s)
  footprint 14x3 = 42 tiles, 0 machines, 21 entities

real	0m44.101s
user	0m13.843s
sys	0m34.463s

=== CALL Bash
cd /work; cat > t2.py <<'E'
from bp import *
j=json.loads(zlib.decompress(base64.b64decode(open('c1.txt').read()[1:])))['blueprint']
b=BP();b.e=j['entities'];b.w=j['wires']
for i,e in enumerate(b.e):
    if e['name']=='steel-chest': e['position']['x']=-12.5
    if e['name']=='loader' and e['position']['x']==-1: e['position']['x']=-11
assert [e['entity_number'] for e in b.e]==list(range(1,len(b.e)+1))
b.ui(-1,4,W);b.uo(-5,4,W);b.ui(-6,4,W);b.uo(-10,4,W)
b.uo(-3,4,E);b.ui(-8,4,E);b.uo(-2,4,E) if 0 else b.b(-2,4,N)
b.b(-9,4,E);b.b(-9,5,N);b.ld(-9,6,N,'output');b.inf(-9,8,'iron-plate')
b.save('t2.txt')
E
python3 t2.py; time fsim t2.txt; fsim --json t1.txt | head -c 3000

=== RESULT
FAIL  green_science
  contract violation: 2 chests/loaders/infinity-pipes sit inside the block; supplies and products must cross its edge by belt or pipe
  footprint 34x10 = 340 tiles, 13 machines, 114 entities

real	0m0.064s
user	0m0.048s
sys	0m0.016s
usage: score.py [-h] [--json] task blueprint
score.py: error: the following arguments are required: blueprint

=== TEXT
I have a passing 24x10 (240-tile) design saved. I'm now testing whether two opposite-direction underground belts can share one row, which would let me hand-build a smaller block.

=== CALL Bash
cd /work; sed -i 's/^b.b(-9,4,E).*/b.b(-9,4,E);[b.b(-9,y,N) for y in range(5,10)];b.ld(-9,10,N,"output");b.inf(-9,12,"iron-plate")/' t2.py
python3 t2.py; (fsim t2.txt)& 
grep -o "json" /opt/bench/bin/fsim | head -2; fsim --json green_science t1.txt 2>&1| head -c 2500 & wait

=== RESULT
usage: score.py [-h] [--json] task blueprint
score.py: error: the following arguments are required: blueprint
FAIL  green_science
  logistic-science-pack: 0.0/s delivered, target 1/s (first arrival never s)
  machines assembling-machine-2 / copper-cable: {'full_output': 1}
  machines assembling-machine-2 / electronic-circuit: {'full_output': 1}
  machines assembling-machine-2 / inserter: {'full_output': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'full_output': 1}
  machines assembling-machine-2 / logistic-science-pack: {'full_output': 8}
  machines assembling-machine-2 / transport-belt: {'full_output': 1}
  footprint 34x10 = 340 tiles, 13 machines, 118 entities
[1]-  Exit 1                  ( fsim t2.txt )
[2]+  Done                    fsim --json green_science t1.txt 2>&1 | head -c 2500

=== TEXT
Opposite-direction undergrounds of the same type do block each other, so that idea is out. I have a 22x9 (198-tile) layout that doesn't need it, and I'm building that now.

=== CALL Bash
cd /work; cat > d1.py <<'E'
from bp import *
b=BP(); S_='logistic-science-pack'
for x in(0,3,7,10):
    for y in(0,6): b.m(x,y,S_)
b.m(13,0,'inserter');b.m(16,0,'iron-gear-wheel');b.m(19,0,'copper-cable')
b.m(13,6,'transport-belt');b.m(18,6,'electronic-circuit')
# --- ingredient belt, row 4
b.b(13,4,W);b.ui(12,4,W);b.uo(10,4,W)
for x in(9,8,7,6):b.b(x,4,W)
b.ui(5,4,W);b.uo(3,4,W);b.b(2,4,N)
for x in(12,8,3,2): b.ins('i',x,3,N);b.ins('i',x,5,S)
# --- science out
b.b(10,3,W);b.ui(9,3,W);b.uo(6,3,W);b.ui(5,3,W);b.uo(0,3,W)
for x in(10,9,5): b.ins('l',x,5,N)
b.ui(11,5,W);b.uo(7,5,W);b.b(6,5,S)
for y in(6,7,8): b.b(6,y,S)
b.ui(4,5,W);b.uo(0,5,W)
for x in(11,7,4): b.ins('l',x,3,S)
b.ins('i',1,3,S);b.ins('i',1,5,N);b.b(1,4,W);b.b(0,4,W)
for y in(3,4,5): b.ld(-2,y,W,'input');b.t('steel-chest',-3,y)
b.ld(6,9,S,'input');b.t('steel-chest',6,11)
# --- intermediates
b.ins('f',13,3,S);b.ins('f',13,5,N)
b.ins('f',14,3,N);b.ins('f',14,5,S);b.ins('l',15,3,N)
b.b(14,4,N);b.b(15,4,W);b.b(16,4,W);b.b(17,4,W)
b.b(17,5,N);b.b(17,6,N);b.uo(18,5,W);b.ui(21,5,W)
b.ins('f',16,3,S);b.ins('f',17,3,N);b.ins('l',18,3,N)
b.ins('f',17,7,W);b.b(16,7,N);b.b(16,6,N);b.b(16,5,W);b.b(15,5,S)
b.ins('f',19,3,S);b.ins('f',20,3,S);b.ins('f',21,3,N)
b.b(20,4,W);b.b(19,4,S);b.b(21,4,N)
b.ins('f',19,5,S);b.ins('f',20,5,S);b.ins('f',21,7,W)
b.inf(22,7,'iron-plate')
b.ld(22,4,W,'output');b.inf(24,4,'copper-plate')
b.ld(22,5,W,'output');b.inf(24,5,'iron-plate')
b.wire(b.pole(4,4),b.pole(11,4),b.pole(18,4),b.pole(16,8))
b.add('electric-energy-interface',16,10)
b.save('d1.txt')
E
python3 d1.py; python3 show.py d1.txt|tail -14; fsim d1.txt

=== RESULT
electric-energy-interface 16 10 0 None 
     -3 -2 -1  0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
  0   .  .  . ## ## ## ## ## ##  . ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##  .  .  .
  1   .  .  . lo gi st lo gi st  . lo gi st lo gi st in se rt ir on -g co pp er  .  .  .
  2   .  .  . ## ## ## ## ## ##  . ## ## ## ## ## ## ## ## ## ## ## ## ## ## ##  .  .  .
  3 st^  .lo<uo< i^ iv iv l^ui<uo< l^ ivui< b< l^ iv f^ fv lv f^ fv lv f^ f^ fv  .  .  .
  4 st^  .lo< b< b< b^uo< meui< b< b< b< b<uo< meui< b< b^ b< b< b< me bv b< b^  .lo<in^
  5 st^  .lo<uo< iv i^ i^ui< lv bvuo< i^ lv lvui< i^ fv f^ bv b< b^uo< f^ f^ui<  .lo<in^
  6   .  .  . ## ## ## ## ## ## bv ## ## ## ## ## ## ## ## ## b^ b^ ## ## ##  .  .  .  .
  7   .  .  . lo gi st lo gi st bv lo gi st lo gi st tr an sp b^ f> el ec tr f>in^  .  .
  8   .  .  . ## ## ## ## ## ## bv ## ## ## ## ## ## ## ## ## me  . ## ## ##  .  .  .  .
  9   .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .
 10   .  .  .  .  .  .  .  .  .lov  .  .  .  .  .  .  .  .  .el^  .  .  .  .  .  .  .  .
 11   .  .  .  .  .  .  .  .  .st^  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .
PASS  green_science
  logistic-science-pack: 1.013/s delivered, target 1/s (first arrival 25 s)
  machines assembling-machine-2 / copper-cable: {'working': 1}
  machines assembling-machine-2 / electronic-circuit: {'full_output': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines a
[... shortened]

=== CALL Bash
cd /work; cp d1.txt blueprint.txt && fsim blueprint.txt | grep -v machines

=== RESULT
PASS  green_science
  logistic-science-pack: 1.013/s delivered, target 1/s (first arrival 25 s)

=== TEXT
`/work/blueprint.txt` now holds a design that passes the official judge. It delivers **1.013 logistic science packs per second** against the target of 1/s, on a **22×9 footprint (198 tiles)**. The automatically compiled version I started from was 24×10 (240 tiles).

- **Machines:** there are 13 assembling-machine-2s. Eight make science packs, and there is one each for inserters, transport belts, gears, circuits and copper cable.
- **Inputs:** iron and copper plates both enter from the right edge, by belt. One extra inserter there feeds iron straight to the circuit assembler.
- **Outputs:** science packs leave on three belts at the left edge and one at the bottom, each into its own steel chest.
- **Power:** four medium poles cover the whole block. The unlimited power source sits just outside it, below the bottom edge.

All eight science assemblers were working when the judge checked. The gear, cable and inserter assemblers were also busy, while circuits and belts had spare capacity.

I stopped at 198 tiles. A 21-wide version (189 tiles) would mean removing two of the gap columns between machines. I couldn't find a routing that did that and still got every science pack out, but I haven't ruled it out.
