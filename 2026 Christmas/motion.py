"""Check both chairs against the towers and each other at 1 mm intervals."""
import json, math
from alpine import PARK, DROP, SAG, HALF, T
items=json.load(open('export/manifest.json'))
moving=[p for p in items if p['group'] in ('chair','second')]
fixed=[p for p in items if p['group'] in ('base','firA','firB','bar')]
def distance(p,q):
 return math.sqrt(sum(max(0,p[i]-q[i+3],q[i]-p[i+3])**2 for i in range(3)))
assert len(moving)==16
h=HALF-6-T/2
a=math.hypot(h,SAG)
nearest=passing=1e6
for x in range(-140,141):
 drop=SAG*math.sqrt(1-(x/a)**2)
 legs=math.hypot(h+x,drop)+math.hypot(h-x,drop)
 assert abs(legs-2*a)<1e-8
 rows=[[],[]]
 for obj in moving:
  rear=obj['group']=='second'
  p=[v+s for v,s in zip(obj['box'],[(PARK-x if rear else x-PARK),0,DROP-drop]*2)]
  rows[rear].append(p)
  for station in fixed:
   sep=distance(p,station['box'])
   if sep<nearest:nearest=sep;pair=(x,obj['name'],station['name'])
   assert sep>0,(x,obj['name'],station['name'])
 passing=min(passing,min(distance(p,q) for p in rows[0] for q in rows[1]))
assert passing>0
print('281 paired positions checked, front X = -140 to +140 mm and rear X = -front X.')
print('Minimum box clearance to fixed parts',round(nearest,2),'mm',pair)
print('Minimum box clearance between chairs',round(passing,2),'mm')
print('Sloped length per run %.2f mm. Drop at either limit %.2f mm.'%(2*a,drop))
print('Translation only. No slip, turns, free swing or force simulation.')
