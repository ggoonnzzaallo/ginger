"""Check the nominal travel by sampling the actual STEP meshes. Run occ.py first."""
import numpy as np, json,base64,math
from alpine import R,SPAN,H,LIP,CORD
data=json.load(open('objects.json'))
parts={n:(g,np.frombuffer(base64.b64decode(v),dtype='<f4').reshape(-1,3).astype(float)) for n,g,b,v,t in data}
# Check the minimum separation from conservative radial tree envelopes.
# For each rigid body, include every branch spanning its complete Z range.
from alpine import fir,sample
f=np.array(sample(fir(True)));f[:,1]+=10
def radius(z0,z1):
 r=[]
 for a,b in zip(f,np.roll(f,1,axis=0)):
  if min(a[1],b[1])<=z1 and max(a[1],b[1])>=z0:
   r.extend([abs(a[0]),abs(b[0])])
 return math.hypot(max(r,default=0),4)
rp=R+CORD/2
for name,(group,p) in parts.items():
 if group!='chair':continue
 # A point at local y <= -m is at least m from either axis on a tangent
 # or the adjacent semicircle. Opposite tower is more than a span away.
 margin=-max(p[:,1])-radius(min(p[:,2]),max(p[:,2]))
 print(name, 'tree radial margin lower estimate (mm)',round(margin,2))
 assert margin>0
# also sample the entire closed course at 1 mm or finer, checking skirt clearance
P=np.concatenate([v for n,(g,v) in parts.items() if g=='chair' and n!='Outboard tie'])
P=P[P[:,2]>H+26]
L=2*SPAN+2*math.pi*rp
best=999
for s in np.linspace(0,L,math.ceil(L)+1):
 if s<SPAN:x,y,a=s-SPAN/2,-rp,0
 elif s<SPAN+math.pi*rp:
  a=(s-SPAN)/rp;x,y=SPAN/2+rp*math.sin(a),-rp*math.cos(a)
 elif s<2*SPAN+math.pi*rp:x,y,a=SPAN*1.5+math.pi*rp-s,rp,math.pi
 else:
  a=math.pi+(s-2*SPAN-math.pi*rp)/rp;x,y=-SPAN/2+rp*math.sin(a),-rp*math.cos(a)
 xx=x+P[:,0]*math.cos(a)-(P[:,1]+rp)*math.sin(a)
 yy=y+P[:,0]*math.sin(a)+(P[:,1]+rp)*math.cos(a)
 best=min(best,min(np.hypot(abs(xx)-SPAN/2,yy))-R-LIP)
print('Minimum sampled clearance at wheel OD, excluding attachment to cord (mm)',round(best,3))
assert best>1.0
