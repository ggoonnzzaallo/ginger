"""Alpine Express C • editable mm model. Run python3 alpine.py. No dependencies."""
from math import *
import os, collections, json
from pathlib import Path
# Change measured dimensions here. Fit dimensions refer to FINISHED cookies.
T=8.0                       # baked panel thickness
GAP=1.5                     # total lateral slot clearance
H=280.0                     # height above base
SPAN=340.0                  # center-to-center
SAG=36.0                    # center drop at rest for the example pose
RUN=72.0                    # offset of each strand from tree center
HALF=SPAN/2
LEVEL=H+10-12-sqrt(12**2-6**2)+1
SEAT_Z=LEVEL-SAG+1-sqrt(13**2-1)-90
ROOT=Path('export'); ROOT.mkdir(exist_ok=True)
X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
def add(a,b): return tuple(i+j for i,j in zip(a,b))
def mul(a,k): return tuple(i*k for i in a)
def sub(a,b):return add(a,mul(b,-1))
def dot(a,b):return sum(i*j for i,j in zip(a,b))
def cross(a,b):return tuple(a[i-2]*b[i-1]-b[i-2]*a[i-1] for i in range(3))
def unit(a):return mul(a,1/sqrt(dot(a,a)))
def rnd(a):return tuple(round(i,8) for i in a)
def n(k):
 s=('%.9f'%k).rstrip('0')
 return '0.' if s=='-0.' else s
def vec(a):return '('+','.join(n(i) for i in a)+')'
def refs(a):return '('+','.join(a)+')'
class Step:
 def __init__(self):
  self.lines=[];self.solids=[];self.memo={};self.names=[]
  a=self.e("APPLICATION_CONTEXT('automotive design')")
  self.e("APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,"+a+")")
  p=self.e("PRODUCT_CONTEXT('',"+a+",'mechanical')")
  q=self.e("PRODUCT('Alpine C','Alpine C','',("+p+"))")
  f=self.e("PRODUCT_DEFINITION_FORMATION('C','',"+q+")")
  ctx=self.e("PRODUCT_DEFINITION_CONTEXT('part definition',"+a+",'design')")
  d=self.e("PRODUCT_DEFINITION('design','',"+f+","+ctx+")")
  self.pc,self.dc,self.parent=p,ctx,d
  self.prod=self.e("PRODUCT_DEFINITION_SHAPE('','',"+d+")")
  u=self.e("(LENGTH_UNIT()NAMED_UNIT(*)SI_UNIT(.MILLI.,.METRE.))")
  v=self.e("(NAMED_UNIT(*)PLANE_ANGLE_UNIT()SI_UNIT($,.RADIAN.))")
  w=self.e("(NAMED_UNIT(*)SI_UNIT($,.STERADIAN.)SOLID_ANGLE_UNIT())")
  tol=self.e("UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-6),"+u+",'distance_accuracy_value','')")
  self.ctx=self.e("(GEOMETRIC_REPRESENTATION_CONTEXT(3)GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT(("+tol+"))GLOBAL_UNIT_ASSIGNED_CONTEXT("+refs([u,v,w])+")REPRESENTATION_CONTEXT('','3D'))")
 def e(self,s,cache=False):
  if cache and s in self.memo:return self.memo[s]
  id='#'+str(len(self.lines)+1);self.lines.append(id+'='+s+';')
  if cache:self.memo[s]=id
  return id
 def pt(self,v):return self.e("CARTESIAN_POINT('',"+vec(v)+")",True)
 def dr(self,v):return self.e("DIRECTION('',"+vec(unit(v))+")",True)
 def axis(self,o,z,x):return self.e("AXIS2_PLACEMENT_3D('',"+','.join([self.pt(o),self.dr(z),self.dr(x)])+")",True)
 def write(self,path):
  e=self.e
  loc=self.axis((0,0,0),Z,X)
  rep=e("SHAPE_REPRESENTATION('Alpine C',("+loc+"),"+self.ctx+")")
  e("SHAPE_DEFINITION_REPRESENTATION("+self.prod+","+rep+")")
  for i,(solid,key) in enumerate(zip(self.solids,self.names)):
   p=e("PRODUCT('"+key+"','"+key+"','',("+self.pc+"))")
   f=e("PRODUCT_DEFINITION_FORMATION('C','',"+p+")")
   d=e("PRODUCT_DEFINITION('design','',"+f+","+self.dc+")")
   shape=e("PRODUCT_DEFINITION_SHAPE('','',"+d+")")
   orig=e("AXIS2_PLACEMENT_3D('',"+','.join([self.pt((0,0,0)),self.dr(Z),self.dr(X)])+")")
   subrep=e("ADVANCED_BREP_SHAPE_REPRESENTATION('"+key+"',("+orig+","+solid+"),"+self.ctx+")")
   e("SHAPE_DEFINITION_REPRESENTATION("+shape+","+subrep+")")
   instance=e("NEXT_ASSEMBLY_USAGE_OCCURRENCE('"+str(i+1)+"','"+key+"','',"+self.parent+","+d+",$)")
   rel=e("PRODUCT_DEFINITION_SHAPE('','',"+instance+")")
   tf=e("ITEM_DEFINED_TRANSFORMATION('','',"+orig+","+loc+")")
   link=e("(REPRESENTATION_RELATIONSHIP('','',"+subrep+","+rep+")REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION("+tf+")SHAPE_REPRESENTATION_RELATIONSHIP())")
   e("CONTEXT_DEPENDENT_SHAPE_REPRESENTATION("+link+","+rel+")")
  path.write_text("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('Alpine C'),'2;1');\nFILE_NAME('Alpine-C.step','2026-12-19T12:00:00',('Alpine'),('Workshop'),'Alpine C','Python','');\nFILE_SCHEMA(('AUTOMOTIVE_DESIGN'));\nENDSEC;\nDATA;\n"+'\n'.join(self.lines)+"\nENDSEC;\nEND-ISO-10303-21;\n")
 def solid(self,name,loops,o,u,v,h):
  # CCW outlines. Optional third coordinate is DXF bulge to next vertex.
  normal=unit(cross(u,v));dz=mul(normal,h);e=self.e;V={};F=[];counts=collections.Counter()
  assert abs(dot(u,v))<1e-7 and h>0
  def vertex(p):
   if rnd(p) not in V:V[rnd(p)]=e("VERTEX_POINT('',"+self.pt(p)+")")
   return V[rnd(p)]
  def edge(a,b,c=None):
   if c is None:geo=e("LINE('',"+self.pt(a)+","+e("VECTOR('',"+self.dr(sub(b,a))+",1.)",True)+")")
   else:
    center,axis,r=c
    geo=e("CIRCLE('',"+self.axis(center,axis,unit(sub(a,center)))+","+n(r)+")")
   return e("EDGE_CURVE('',"+vertex(a)+","+vertex(b)+","+geo+",.T.)")
  def boundary(edges,out=True):
   for a,b in edges:counts[a,b]+=1
   path=refs([e("ORIENTED_EDGE('',*,*,"+k+(","+".T." if sign else ",.F.")+")") for k,sign in edges])
   return e(("FACE_OUTER_BOUND" if out else "FACE_BOUND")+"('',"+e("EDGE_LOOP('',"+path+")")+",.T.)")
  def flip(path):return [(a,not b) for a,b in path[::-1]]
  def face(bounds,geom,rev=False):
   F.append(e("ADVANCED_FACE('',"+refs(bounds)+","+geom+(",.F.)" if rev else ",.T.)")))
  def plane(p,z,x):return e("PLANE('',"+self.axis(p,z,x)+")")
  tops=[];bottoms=[]
  for li,loop in enumerate(loops):
   inner=li>0;P=[add(o,add(mul(u,p[0]),mul(v,p[1]))) for p in loop]
   U=[edge(a,add(a,dz)) for a in P];bottom=[];top=[]
   for i,a in enumerate(P):
    j=(i+1)%len(P);b=P[j];ab=sub(b,a);g=loop[i][2] if len(loop[i])>2 else 0
    if abs(g)>1e-9:
     center=add(mul(add(a,b),.5),mul(cross(normal,ab),(1-g*g)/(4*g)))
     r=dist(center,a);ax=normal if g>0 else mul(normal,-1)
     low=edge(a,b,(center,ax,r));high=edge(add(a,dz),add(b,dz),(add(center,dz),ax,r))
     geom=e("CYLINDRICAL_SURFACE('',"+self.axis(center,normal,unit(sub(a,center)))+","+n(r)+")")
    else:
     low=edge(a,b);high=edge(add(a,dz),add(b,dz));geom=plane(a,cross(ab,normal),ab)
    path=[(low,True),(U[j],True),(high,False),(U[i],False)]
    face([boundary(flip(path) if inner else path)],geom,inner^(g<0))
    bottom.append((low,True));top.append((high,True))
   tops.append(boundary(flip(top) if inner else top,not inner))
   bottoms.append(boundary(bottom if inner else flip(bottom),not inner))
  face(tops,plane(add(o,dz),normal,u));face(bottoms,plane(o,mul(normal,-1),u))
  assert all(counts[k,not sign]==m==1 for (k,sign),m in counts.items())
  s=e("MANIFOLD_SOLID_BREP('"+name+"',"+e("CLOSED_SHELL('',"+refs(F)+")")+")")
  self.solids.append(s);self.names.append(name)
def rect(w,d):
 return [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]
def circle(r):return [(r,0,1),(-r,0,1)]
def mirrored(p):return p+[(-x,y) for x,y in p[::-1]]
def rounded(points):
 # x,y,r at each vertex
 out=[]
 for i,(x,y,r) in enumerate(points):
  if not r:out.append((x,y));continue
  a,b=points[i-1][:2];c,d=points[(i+1)%len(points)][:2]
  u,v=unit((x-a,y-b));w,t=unit((c-x,d-y));theta=atan2(u*t-v*w,u*w+v*t)
  k=r*abs(tan(theta/2));out.extend([(x-u*k,y-v*k,tan(theta/4)),(x+w*k,y+t*k)])
 return out
def symround(q):return rounded(q+[(-x,y,r) for x,y,r in q[::-1]])
def offsetpath(q,x,y):return [(a[0]+x,a[1]+y,*a[2:]) for a in q]
def sample(q):
 pts=[]
 for i,a in enumerate(q):
  x,y=a[:2];pts.append((x,y))
  if len(a)==3:
   b=a[2];dx,dy=sub(q[(i+1)%len(q)][:2],(x,y));m=(1-b*b)/(4*b)
   cx=x+dx/2-dy*m;cy=y+dy/2+dx*m
   for j in range(1,80):
    th=4*atan(b)*j/80;pts.append((cx+(x-cx)*cos(th)-(y-cy)*sin(th),cy+(x-cx)*sin(th)+(y-cy)*cos(th)))
 return pts
def area(q):
 pts=sample(q)
 return sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))/2
def dxf(path,loops):
 data=[]
 def d(*args):data.extend(str(k) for k in args)
 d(0,'SECTION',2,'HEADER',9,'$ACADVER',1,'AC1015',9,'$INSUNITS',70,4,9,'$MEASUREMENT',70,1,0,'ENDSEC',0,'SECTION',2,'ENTITIES')
 for i,q in enumerate(loops):
  d(0,'LWPOLYLINE',5,format(i+32,'X'),100,'AcDbEntity',8,'BORE' if i else 'PROFILE',100,'AcDbPolyline',90,len(q),70,1)
  for a in q:d(10,n(a[0]),20,n(a[1]),42,n(a[2] if len(a)==3 else 0))
 d(0,'ENDSEC',0,'EOF')
 path.write_text('\n'.join(data)+'\n')
# Reverse slots. Two millimetres of overlap in the empty region at the root.
def fir(top):
 s=(T+GAP)/2
 # Clear the transverse return under the double cane. Slot roots remain matched.
 crown=H-32 if top else H
 side=[(26,0,1),(26,44,5),(65,37,3),(29,123,5),(48,117,3),(24,198,5),(37,194,3),(23,crown,1)]
 q=side+([ (s,crown,1),(s,H/2-1,1.5),(-s,H/2-1,1.5),(-s,crown,1)] if top else [])+[(-x,y,r) for x,y,r in side[::-1]]
 if not top:q.extend([(-s,0,1),(-s,H/2+1,1.5),(s,H/2+1,1.5),(s,0,1)])
 return rounded(q)
def candy():
 # Inner and outer arcs share the same center. Return 60 degrees beyond bottom.
 m=RUN+3
 g=tan(pi/12);c=cos(pi/6)
 return [(-m,12),(m,12,-1),(m,-12,-g),(m-12*c,-6,1),
         (m-25*c,-12.5,g),(m,-25,1),(m,25),(-m,25,1),
         (-m,-25,g),(-m+25*c,-12.5,1),(-m+12*c,-6,-g),(-m,-12,-1)]
rider=symround([(4.5,17,4.2),(4.5,0,2),(16,0,2),(12,19,5),(12,32,4),(23,26,3),(28,35,4),(17,44,4),(5,46,4),(13,54,4),(13,63,5),(7,69,5)])
ski=rounded([(-39,-5,2),(39,-5,4.9),(39,5,4.9),(-39,5,2)])
seat=rect(62,26)
# Chair cane in YZ. Its lower foot carries the seat in compression.
hook=[(-8,-14),(23,-14,tan(pi/8)),(25,-12),(25,90,1),(-25,90,1),(-13,90,-1),(13,90),(13,-4),(-8,-4,tan(pi/8)),(-10,-6),(-10,-12,tan(pi/8))]
parts={};bodies=[];S=Step()
def body(name,loops,o,u,v,h,group,key=None):
 if key:parts[key]=loops
 dz=mul(unit(cross(u,v)),h)
 for q in loops:assert area(q)>0,name
 P=[add(o,add(mul(u,x),mul(v,y))) for x,y in sample(loops[0])]
 P=P+[add(p,dz) for p in P]
 limits=[round(f(q),4) for f in (min,max) for q in zip(*P)]
 bodies.append(dict(name=name,group=group,box=limits,volume=round((area(loops[0])-sum(area(q) for q in loops[1:]))*h,4)))
 S.solid(name,loops,o,u,v,h)
def end_path():
 # Nominal 2 x 2 cord, radius 2 at the bend centerline
 x=HALF+5;y=RUN-2;g=tan(pi/8)
 return [(x,-y-3,g),(x+3,-y),(x+3,y,g),(x,y+3),
         (x,y+1,-g),(x+1,y),(x+1,-y,-g),(x,-y-1)]
def build():
 for sign,tag in [(-1,'L'),(1,'R')]:
  cx=sign*HALF
  body(tag+' Snow base',[circle(100)],(cx,0,0),X,Y,10,'base','01-Base')
  body(tag+' Fir A top slot',[fir(True)],(cx,T/2,10),X,Z,T,'firA','02-Tree-A')
  body(tag+' Fir B bottom slot',[fir(False)],(cx-T/2,0,10),Y,Z,T,'firB','03-Tree-B')
  body(tag+' Double cane',[candy()],(cx-6,0,H+10-12),Y,Z,12,'bar','04-Double-cane')
  body(tag+' Cord return',[end_path()],(0,0,LEVEL-1),mul(X,sign),mul(Y,sign),2,'loop')
 # Four contiguous sections represent one unbroken length, including both turns.
 q=[(-HALF-5,0),(-HALF+6,0),(-4,-SAG),(4,-SAG),(HALF-6,0),(HALF+5,0)]
 ribbon=[(x,z-1) for x,z in q]+[(x,z+1) for x,z in reversed(q)]
 body('Front cord',[ribbon],(0,-RUN+1,LEVEL),X,Z,2,'front')
 body('Rear cord',[rect(SPAN+10,2)],(0,RUN,LEVEL-1),X,Y,2,'loop')
 cy=-RUN;cz=SEAT_Z
 body('Seat',[seat],(0,cy,cz-4),X,Y,4,'chair','05-Seat-back')
 body('Backrest',[seat],(0,cy+13,cz+13),X,Z,4,'chair','05-Seat-back')
 body('Marshmallow spacer',[rect(16,22)],(0,cy-2,cz),X,Y,18,'chair')
 body('Gingerbread skier',[rider],(0,cy-13,cz-17),X,Z,4,'chair','06-Skier')
 for k in [-1,1]:
  body('Ski '+str(k),[ski],(10*k,cy-15,cz-21),mul(Y,-1),X,4,'chair','07-Ski')
 body('Load-bearing cane',[hook],(-4,cy,cz),Y,Z,8,'chair','08-Chair-hook')
 S.write(ROOT/'Alpine-C.step')
 for key,loops in parts.items():dxf(ROOT/(key+'.dxf'),loops)
 (ROOT/'manifest.json').write_text(json.dumps(bodies,indent=1))
 L=SPAN+10+2*(2*(RUN-2)+2*pi)+30+2*hypot(HALF-10,SAG)
 print(len(bodies),'bodies,',len(parts),'profiles, nominal cord centerline',round(L,2))
 print('Station level, seat height',LEVEL,SEAT_Z)
if __name__=='__main__':build()
