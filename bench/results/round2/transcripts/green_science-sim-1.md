
=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
E=[];N,Ea,S,W=0,4,8,12
def e(n,x,y,**k):
    E.append(dict(entity_number=len(E)+1,name=n,position={"x":x,"y":y},**k));return len(E)
def t(n,x,y,d=None,**k):
    if d is not None:k['direction']=d
    return e(n,x+.5,y+.5,**k)
def asm(x,y,r): e('assembling-machine-2',x+1.5,y+1.5,recipe=r)
F,L,I='fast-inserter','long-handed-inserter','inserter'
def inf(x,y,i): t('infinity-chest',x,y,infinity_settings={"remove_unfiltered_items":True,"filters":[{"index":1,"name":i,"count":1000,"mode":"exactly"}]})
fe,cu='iron-plate','copper-plate'
asm(1,0,'copper-cable');asm(5,0,'electronic-circuit');asm(1,3,'transport-belt');asm(1,7,'iron-gear-wheel');asm(5,7,'inserter')
inf(-1,1,cu);t(F,0,1,W)
t(F,4,1,W);t(F,4,2,W)
inf(-1,7,fe);inf(-1,8,fe);t(F,0,7,W);t(F,0,8,W)
inf(-1,4,fe);t(I,0,4,W);t(I,2,6,S);t(F,4,5,W);t(F,4,8,W)
inf(4,-3,fe);e('loader',4.5,-1,direction=S,type='output')
t('underground-belt',4,0,S,type='input');t('underground-belt',4,3,S,type='output')
t('transport-belt',4,4,Ea);t('transport-belt',5,4,N);t('transport-belt',6,4,Ea)
t(F,5,3,S);t(F,6,3,N);t(L,5,6,N);t(L,6,6,N);t(F,7,6,S)
for x in range(5,20):t('transport-belt',x,5,Ea)
for x in range(8,20):t('transport-belt',x,4,Ea)
for k in range(4):
    x=8+3*k
    asm(x,0,'logistic-science-pack');asm(x,7,'logistic-science-pack')
    a,b=(x+1,x+2) if k==2 else (x,x+1)
    t(L,a,3,S);t(I,b,3,N)
    a,b=(x+1,x+2) if k==3 else (x,x+1)
    t(I,a,6,N);t(L,b,6,S)
e('loader',21,4.5,direction=Ea,type='input');t('steel-chest',22,4)
e('electric-energy-interface',-2,3)
p=[t('medium-electric-pole',*q) for q in [(0,3),(3,6),(7,3),(14,3),(17,6),(10,6)]]
w=[[p[a],5,p[b],5] for a,b in [(0,1),(1,2),(2,3),(3,4),(2,5)]]
s=json.dumps({"blueprint":{"item":"blueprint","version":562949954207746,"entities":E,"wires":w}})
open('/work/blueprint.txt','w').write('0'+base64.b64encode(zlib.compress(s.encode(),9)).decode())
E
python3 gen.py; fsim blueprint.txt

=== RESULT
PASS  green_science
  logistic-science-pack: 1.0/s delivered, target 1/s (first arrival 21 s)
  machines assembling-machine-2 / copper-cable: {'working': 1}
  machines assembling-machine-2 / electronic-circuit: {'working': 1}
  machines assembling-machine-2 / inserter: {'working': 1}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  machines assembling-machine-2 / logistic-science-pack: {'working': 8}
  machines assembling-machine-2 / transport-belt: {'working': 1}
  footprint 20x10 = 200 tiles, 13 machines, 90 entities

=== TEXT
`/work/blueprint.txt` holds a design that passes the official judge. It delivers 1.0 logistic-science-pack per second against a target of 1/s, in a 20×10 footprint (200 tiles).

- **Machines:** 13 assembling-machine-2, one each for copper cable, circuits, gears, inserters and belts, plus eight for science. The judge reported all 13 as working at the end of the run.
- **Feeding:** parts mostly pass straight from one machine to the next by inserter. Plates come from infinity-chests outside the block, and one short underground belt brings iron to the circuit and inserter machines.
- **Science section:** the eight science machines sit in two rows of four. Between them, one belt carries the inserters and belts in, and a second carries the packs out to the steel chest.

**Smaller footprint:** I worked through several 19-wide layouts on paper. Each one ran out of space for the inserters a machine needed, so I stopped at 200 tiles. I didn't build or simulate any of them, so 200 isn't proven to be the minimum.

**Spare capacity:** the gear and cable machines run at exactly 100% of what 1 pack per second needs, so this block can't go faster without adding machines.

The script that generates the blueprint is `/work/gen.py`, if you want to adjust the layout.
