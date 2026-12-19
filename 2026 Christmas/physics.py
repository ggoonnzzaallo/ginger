"""Quasi-static estimates from OpenCascade mass properties. All lengths in mm.
V is proportional to mass under the common-density assumption. g cancels.
The tower calculation is an ideal midspan check on a rigid level table.
"""
import json, math
from pathlib import Path
from alpine import LEVEL, HALF, SAG, BASE_R, PARK, DROP, RUN, BEND, STEMZ, SEAT_Z, T
m=json.loads(Path('moments.json').read_text())
names=[k for k in m if not k.startswith(('L ','R ','Return ')) and 'cord' not in k]
assert len(names)==8
M=sum(m[n][0] for n in names)
base=sum(v[0] for k,v in m.items() if k.startswith('L ') and 'Cord' not in k)
def cent(rows):
 return [sum(p[0]*p[k] for p in rows)/sum(p[0] for p in rows) for k in range(1,4)]
def tilt(sx=0,sy=0,extra=0,point=(0,0,0),cane=1):
 rows=[]
 for n in names:
  w,x,y,z=m[n];x-=PARK;y+=RUN;z-=SEAT_Z
  if n=='Load-bearing cane':w*=cane
  else:x+=sx;y+=sy
  rows.append([w,x,y,z])
 if extra:rows.append([M*extra,*point])
 x,y,z=cent(rows)
 # Side roll about the center of a circular inner hook. Pitch is a
 # point-pivot sensitivity. A flat 8 mm bearing can also carry a moment.
 d=LEVEL-DROP-SEAT_Z-z
 return [x,y,d,math.degrees(math.atan2(x,d)),math.degrees(math.atan2(y,STEMZ-z))]
print('OCCT cm^3 per chair / per tower',round(M/1000,3),round(base/1000,3))
print('Offsets X,Y,drop below line in mm / point pitch and free roll in degrees')
for label,kw in [('Nominal',{}),('Seat group 2 mm forward',dict(sx=2)),('Seat group 2 mm toward shank',dict(sy=2)),('Extra 5% chair mass on outer seat edge',dict(extra=.05,point=(0,-34,-4))),('Extra 5% chair mass near ski tips',dict(extra=.05,point=(40,-7,-24))),('Hanger 10% heavier',dict(cane=1.1))]:
 print(label,*[round(a,4) for a in tilt(**kw)])
assert max(map(abs,tilt()[-2:]))<.1
for n in [7,9,10]:
 path=Path('trial%d/moments.json'%n)
 if not path.exists():continue
 mm=json.loads(path.read_text())
 x,y,z=cent([mm[k] for k in names])
 drop=LEVEL+n-8-50*math.sqrt(1-PARK**2/((HALF-6-n/2)**2+50**2))-z
 print('Uniform',n,'mm / ideal pitch, roll',round(math.degrees(math.atan2(x-PARK,drop)),3),round(math.degrees(math.atan2(y+RUN,drop-math.sqrt(BEND**2-1)+1)),3))
# Distance from the tower center to the kink on the entering span is 6.
# Symmetric opposing equal loads give each tower one chair weight vertically.
h=HALF-6-T/2
# The staggered tips move the tree mass center slightly outboard.
towerX=cent([v for k,v in m.items() if k.startswith('L ') and 'Cord' not in k])[0]
lever=BASE_R-HALF-towerX
print('Tower lever to inside rim',round(lever,5),'mm')
rest=base/M*lever+(BASE_R-6)
print('At midspan with both chairs. Each run has two supporting slopes.')
print('Moment about inside base rim in units of one chair weight times mm')
for f in (50,100,120):
 H=h/f
 overturn=H*LEVEL
 print('Sag',f,'mm, net inward force / chair weight',round(H,3),'overturn',round(overturn,2),'restore',round(rest,2),'overturn / restore',round(overturn/rest,3),'ski height',round(SEAT_Z+DROP-f-20-T,2))
print('Nominal equal moments at sag (mm)',round(h*LEVEL/rest,2))
print('No adhesion, extra ballast, applied pull, slip or dynamic loading modeled.')
