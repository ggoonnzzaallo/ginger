"""Rev C nominal shuttle. Millimetres. No dynamics, slip or material assumptions."""
import json, math
from alpine import SPAN, SAG, HALF, LEVEL, RUN, SEAT_Z
items=json.load(open('export/manifest.json'))
c=[p for p in items if p['group']=='chair']
travel=110
half=HALF-10
a=math.hypot(half,SAG)
for x in range(-travel,travel+1):
 drop=SAG*math.sqrt(1-(x/a)**2)
 legs=math.hypot(half+x,drop)+math.hypot(half-x,drop)
 assert abs(legs-2*a)<1e-8
 for obj in c:
  lo,hi=obj['box'][:3],obj['box'][3:]
  # Every rigid cookie remains in front of A and on the inboard side of B and its cap.
  assert hi[1] < -4 and hi[2]+SAG-drop < LEVEL+13
  assert max(abs(lo[0]+x),abs(hi[0]+x)) < HALF-6
  assert lo[2]+SAG-drop>10
print('221 chair positions checked at 1 mm spacing, X = -110 to +110.')
print('Front sloping lengths sum to %.2f mm. Drop at either limit %.2f mm.'%(2*a,drop))
print('Rigid XYZ translation only. No automatic turns or force simulation.')
print('Rope level %.2f, centered seat %.2f, centered drop %.2f.'%(LEVEL,SEAT_Z,SAG))
