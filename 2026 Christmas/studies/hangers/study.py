"""Single-cookie chair hanger study. Read Rev G without changing its files.
Run from the study directory with python3 study.py A (or B)."""
import os, sys, importlib, json
from pathlib import Path
from math import *
ROOT=Path(__file__).resolve().parent
base=ROOT.parent.parent/'archive/G-side'
if not (base/'alpine.py').exists():base=ROOT.parent/'v7'
sys.path.insert(0,str(base))
import alpine as d
from alpine import rounded, sample, area
def outline(kind,sy):
 w=16.; r,z,drop=(9.,69.,6.) if kind=='A' else (10.,66.,7.)
 tanpt=sy+30.
 if kind=='A':
  # Straight shank, tangent to the semicircle. Solve slope from the R6 landing.
  lo,hi=0,pi/4
  for _ in range(48):
   a=(lo+hi)/2
   if (r-6)/cos(a)+(z+2)*tan(a)<tanpt:lo=a
   else:hi=a
  # Inner heel fillet is tangent to the upper face of the foot.
  def intersect(rad,h):return rad/cos(a)+(z-h)*tan(a)
  lower=[(intersect(r+w,-24),-24,20)]
  inside=[(intersect(r,-8),-8,6)]
 else:
  # Offset the foot below the return, leaving a straight vertical upper shank.
  a=0.
  y=sy+36
  # Two reverse tangent arcs on the shank centerline, offset both ways by w/2.
  rise=33.;q=y-r;start=14.;angle=2*atan(q/rise);R=(q*q+rise*rise)/(4*q)
  g=tan(angle/4)
  lower=[(y+w,-24,16)]
  inside=[(y,-8,6)]
 nx,nz=cos(a),sin(a)
 def point(rad,side=1,ext=0):
  return (side*rad*nx+ext*nz,z+side*rad*nz-ext*nx)
 O=point(r+w);I=point(r)
 if kind=="B": O=(y+w,start);I=(y,start)
 foot=rounded([(sy-10,-8-9,4.4),(sy+17,-17,7),(sy+29,-24,7)]+lower+[(*O,0),(*I,0)]+inside+[(sy-10,-8,4.4)])
 k=foot.index(O);O=point(r+w);I=point(r);lower=foot[:k];upper=foot[k+2:]
 if kind=='B':
  lower.extend([(y+w,start,g),(y+w-(R+w/2)*(1-cos(angle)),start+(R+w/2)*sin(angle),-g),(r+w,start+rise)])
  upper=[(r,start+rise,g),(r+(R+w/2)*(1-cos(angle)),start+rise-(R+w/2)*sin(angle),-g),(y,start)]+upper
 hook=lower+[(*O,1),point(r+w,-1),(*point(r+w,-1,drop),1),point(r,-1,drop),(*point(r,-1),-1),I]+upper
 return hook,r,z,a
def setup(kind):
 def moment(sy):
  q=sample(outline(kind,sy)[0])
  m=sum((x+u)*(x*v-y*u) for (x,y),(u,v) in zip(q,q[1:]+q[:1]))/6
  return 47177*sy+8*m
 lo,hi=-12.,0.
 for _ in range(30):
  trial=(lo+hi)/2
  if moment(trial)<0:lo=trial
  else:hi=trial
 sy=round(trial,1)
 hook,r,z,a=outline(kind,sy)
 d.SY=sy;d.hook=hook;d.TANGENT=sy+30
 d.SEAT_Z=d.T-8+d.LEVEL-d.DROP+1-sqrt(r*r-1)-z
 print(kind,'offset',sy,'lean',degrees(a),'hanger volume',round(area(hook)*8))
 return dict(kind=kind,sy=sy,r=r,z=z,angle=a,seat=d.SEAT_Z)
if __name__=='__main__':
 kind=sys.argv[1];assert kind in ('A','B')
 target=ROOT/(kind if d.T==8 else kind+str(int(d.T)));target.mkdir(exist_ok=True)
 os.chdir(target);Path('export').mkdir(exist_ok=True)
 info=setup(kind)
 Path('info.json').write_text(json.dumps(info))
 d.build()
 exec(compile((base/'occ.py').read_text(),str(base/'occ.py'),'exec'),globals())
 exec(compile((base/'motion.py').read_text(),str(base/'motion.py'),'exec'),globals())
