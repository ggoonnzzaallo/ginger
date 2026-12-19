"""Rev D nominal shuttle in mm. Chair always faces +X, including on reverse."""
import json, math
from alpine import SPAN, SAG, HALF, LEVEL, RUN, SEAT_Z
items=json.load(open('export/manifest.json'))
moving=[p for p in items if p['group']=='chair']
fixed=[p for p in items if p['group'] in ('base','firA','firB','bar')]
travel=110
a=math.hypot(HALF-10,SAG)
nearest=1e6
for x in range(-travel,travel+1):
 drop=SAG*math.sqrt(1-(x/a)**2)
 legs=math.hypot(HALF-10+x,drop)+math.hypot(HALF-10-x,drop)
 assert abs(legs-2*a)<1e-8
 for obj in moving:
  p=[v+s for v,s in zip(obj['box'],[x,0,SAG-drop]*2)]
  for station in fixed:
   q=station['box']
   sep=math.sqrt(sum(max(0,p[i]-q[i+3],q[i]-p[i+3])**2 for i in range(3)))
   if sep<nearest:nearest=sep;pair=(x,obj['name'],station['name'])
   assert sep>0,(x,obj['name'],station['name'])
print('221 chair positions checked at 1 mm spacing, X = -110 to +110.')
print('Minimum bounding-box separation to fixed parts at sampled positions',round(nearest,2),'mm',pair)
print('Sloping lengths sum to %.2f mm. Drop at either limit %.2f mm.'%(2*a,drop))
print('Translation only. No slip, turns, free swing or force simulation.')
