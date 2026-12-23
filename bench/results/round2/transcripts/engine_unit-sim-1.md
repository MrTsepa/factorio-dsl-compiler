
=== CALL Bash
cd /work; ls -la; head -c 1500 gamedata.json; python3 -c "
import json;d=json.load(open('gamedata.json'))
print(d.keys())
def f(o,p=''):
  if isinstance(o,dict):
    for k,v in o.items():
      if k in('engine-unit','pipe','iron-gear-wheel','assembling-machine-2','inserter','fast-inserter','long-handed-inserter','medium-electric-pole','small-electric-pole'):print(p,k,v)
      else:f(v,p+'/'+k)
f(d)"

=== RESULT
total 80
drwxr-xr-x  2 root root  4096 Dec 22 23:25 .
drwxr-xr-x 23 root root  4096 Dec 22 06:03 ..
-rw-r--r--  1 root root 72932 Dec 22 23:25 gamedata.json
{"factorio_version": "2.0.76",
"entity": {
"assembling-machine-2": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["basic-crafting", "crafting", "advanced-crafting", "crafting-with-fluid"], "crafting_speed": 0.75, "energy_usage": "150kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [0, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [0, 1]}], "production_type": "output", "volume": 1000}], "name": "assembling-machine-2", "selection_box": [[-1.5, -1.5], [1.5, 1.5]], "type": "assembling-machine"},
"chemical-plant": {"collision_box": [[-1.2, -1.2], [1.2, 1.2]], "crafting_categories": ["chemistry"], "crafting_speed": 1, "energy_usage": "210kW", "fluid_boxes": [{"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [-1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 0, "flow_direction": "input", "position": [1, -1]}], "production_type": "input", "volume": 1000}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [-1, 1]}], "production_type": "output", "volume": 100}, {"pipe_connections": [{"direction": 8, "flow_direction": "output", "position": [1, 1]}], "production_type": "output", "v
[... shortened]

=== CALL Bash
cd /work; cat > gen.py <<'E'
import json,zlib,base64
E=[];W=[]
def a(n,x,y,d=0,**k):
    e=dict(entity_number=len(E)+1,name=n,position=dict(x=x,y=y),**k)
    if d:e['direction']=d
    E.append(e);return e['entity_number']
def t(n,x,y,d=0,**k):return a(n,x+.5,y+.5,d,**k)
def m(x,y,r):t('assembling-machine-2',x+1,y+1,recipe=r)
def ch(x,y,i):t('infinity-chest',x,y,infinity_settings=dict(remove_unfiltered_items=True,filters=[dict(index=1,name=i,count=1000,mode='exactly')]))
def cap(i,n):return dict(circuit_enabled=True,circuit_condition=dict(first_signal=dict(name=i),constant=n,comparator='<'))
N,EA,S,WE=0,4,8,12
# loop: east on row 4, back west on row 5 through undergrounds
for x in range(1,13):
    k=dict(control_behavior=dict(circuit_read_hand_contents=True,circuit_contents_read_mode=2)) if x==7 else {}
    n=t('transport-belt',x,4,EA,**k)
    if x==7:R=n
t('transport-belt',13,4,S);t('transport-belt',13,5,WE)
for i,o in((12,7),(6,2)):
    t('underground-belt',i,5,WE,type='input');t('underground-belt',o,5,WE,type='output')
t('transport-belt',1,5,N)
for x in range(0,15,3):m(x,0,'engine-unit')
for i,o in((1,2),(4,5),(6,8),(9,10),(12,13)):
    t('inserter',i,3,S);t('inserter',o,3,N)
m(1,6,'pipe');m(4,6,'engine-unit');m(8,6,'engine-unit');m(11,6,'iron-gear-wheel')
for i,o in((4,5),(9,10)):
    t('inserter',i,5,N);t('inserter',o,5,S)
ch(-1,6,'iron-plate');t('fast-inserter',0,6,WE)
ch(15,6,'iron-plate');t('fast-inserter',14,6,EA)
ch(-1,4,'steel-plate')
for n in(t('fast-inserter',0,4,WE,control_behavior=cap('steel-plate',16)),
 t('fast-inserter',3,5,S,control_behavior=cap('pipe',32)),
 t('fast-inserter',11,5,S,control_behavior=cap('iron-gear-wheel',16))):W.append([R,1,n,1])
t('fast-inserter',14,4,WE,use_filters=True,filters=[dict(index=1,name='engine-unit',quality='normal',comparator='=')])
t('steel-chest',15,4)
p=[t('medium-electric-pole',x,3) for x in(0,3,11)]
W+=[[p[0],5,p[1],5],[p[1],5,p[2],5]]
a('electric-energy-interface',-1,2)
open('blueprint.txt','w').write('0'+base64.b64encode(zlib.compress(json.dumps(dict(blueprint=dict(item='blueprint',version=562949954207746,entities=E,wires=W))).encode(),9)).decode())
E
python3 gen.py; fsim blueprint.txt

=== RESULT
PASS  engine_unit
  engine-unit: 0.52/s delivered, target 0.5/s (first arrival 34 s)
  machines assembling-machine-2 / engine-unit: {'working': 7}
  machines assembling-machine-2 / iron-gear-wheel: {'working': 1}
  machines assembling-machine-2 / pipe: {'working': 1}
  footprint 15x9 = 135 tiles, 9 machines, 56 entities

=== TEXT
The design in `/work/blueprint.txt` passes the judge. It delivers 0.52 engine units per second against the 0.5 target, in a footprint of 15×9 = 135 tiles.

- **Machines:** there are nine assembling-machine-2s. Seven make engine units, one makes gears and one makes pipes. The judge reported all nine working.
- **Belt:** a single recirculating belt loop runs between the two rows of machines and carries gears, pipes, steel and finished engines. The return leg runs underground, beneath the inserters.
- **Clog prevention:** a circuit reads the loop and stops the steel, pipe and gear inserters once there are 16, 32 and 16 of those items on it.
- **Edges:** iron goes straight from chests outside the block into the gear and pipe machines. Steel comes in at one end of the loop, and a filtered inserter takes engines out at the other.

I also looked for a smaller layout and worked through a 14×9 one (126 tiles) on paper. I couldn't find a way to route the belt loop while leaving every machine enough inserter positions, so I kept the 135-tile design. I didn't build or test the smaller one, so I can't say for certain that it's impossible.

The script that generates the blueprint is `/work/gen.py`.
