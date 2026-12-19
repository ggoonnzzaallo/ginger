"""Alpine Express B • editable mm model. Run python3 alpine.py. No dependencies."""
from math import *
import os, collections, json
from pathlib import Path
# Change measured dimensions here. Fit dimensions refer to FINISHED cookies.
T=8.0                       # baked panel thickness
GAP=1.5                     # total lateral slot clearance
H=262.0                     # tree height above base
SPAN=340.0                  # distance between vertical axles
AXLE=8.0                    # measured pretzel diameter
R=90.0                      # cable drum radius
LIP=2.0
CORD=2.0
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
  q=self.e("PRODUCT('Alpine B','Alpine B','',("+p+"))")
  f=self.e("PRODUCT_DEFINITION_FORMATION('B','',"+q+")")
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
  rep=e("SHAPE_REPRESENTATION('Alpine B',("+loc+"),"+self.ctx+")")
  e("SHAPE_DEFINITION_REPRESENTATION("+self.prod+","+rep+")")
  for i,(solid,key) in enumerate(zip(self.solids,self.names)):
   p=e("PRODUCT('"+key+"','"+key+"','',("+self.pc+"))")
   f=e("PRODUCT_DEFINITION_FORMATION('B','',"+p+")")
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
  path.write_text("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('Alpine B'),'2;1');\nFILE_NAME('Alpine-B.step','2026-12-19T12:00:00',('Alpine'),('Workshop'),'Alpine B','Python','');\nFILE_SCHEMA(('AUTOMOTIVE_DESIGN'));\nENDSEC;\nDATA;\n"+'\n'.join(self.lines)+"\nENDSEC;\nEND-ISO-10303-21;\n")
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
def capsule(r):
 l=SPAN/2
 return [(-l,-r),(l,-r,1),(l,r),(-l,r,1)]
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
 side=[(26,0,1),(26,44,5),(65,37,3),(29,123,5),(48,117,3),(24,198,5),(37,194,3),(23,H,1)]
 q=side+([ (s,H,1),(s,H/2-1,1.5),(-s,H/2-1,1.5),(-s,H,1)] if top else [])+[(-x,y,r) for x,y,r in side[::-1]]
 if not top:q.extend([(-s,0,1),(-s,H/2+1,1.5),(s,H/2+1,1.5),(s,0,1)])
 return rounded(q)
def candy():
 # Flat double hook lying across wheel. Overall length 162, shaft 14.
 return [(-58,-2),(58,-2,-1),(58,-20,1),(58,-34,1),(58,12),(-58,12,1),(-58,-34,1),(-58,-20,-1)]
# end tips sweep inward, main bows outward
rider=symround([(4.5,17,4.2),(4.5,0,2),(16,0,2),(12,19,5),(12,32,4),(23,26,3),(28,35,4),(17,44,4),(5,46,4),(13,54,4),(13,63,5),(7,69,5)])
ski=rounded([(-39,-5,2),(39,-5,4.9),(39,5,4.9),(-39,5,2)])
seat=rect(62,26)
# Flattened candy cane behind chair, hook faces outward.
hook=[(-5,0),(5,0),(5,63,1),(-21,63,1),(-11,63,-1),(-5,63)]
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
def rod(name,a,b,r):
 w=unit(sub(b,a));u=unit(cross(w,X if abs(w[0])<.9 else Y));v=unit(cross(w,u))
 body(name,[circle(r)],a,u,v,dist(a,b),'chair')
def build():
 z=10+H; rp=R+CORD/2; cablez=z+23+CORD/2
 for sign,tag in [(-1,'L'),(1,'R')]:
  cx=sign*SPAN/2
  def horiz(name,q,b,t,group,key):body(tag+' '+name,q,(cx,0,b),X,Y,t,group,key)
  horiz('Snow base',[circle(100)],0,10,'base','01-Base')
  body(tag+' Fir A top slot',[fir(True)],(cx,T/2,10),X,Z,T,'firA','02-Tree-A')
  body(tag+' Fir B bottom slot',[fir(False)],(cx-T/2,0,10),Y,Z,T,'firB','03-Tree-B')
  horiz('Axle socket',[rect(60,60),circle((AXLE+.6)/2)],z,12,'socket','04-Socket')
  horiz('Pretzel pin',[circle(AXLE/2)],z,28,'pin',None)
  horiz('Thrust washer',[circle(15),circle((AXLE+4)/2)],z+12,4,'washer','05-Washer')
  horiz('Lower flange',[circle(R+LIP),circle((AXLE+3)/2)],z+16,7,'flange','06-Flange')
  horiz('Rope drum',[circle(R),circle((AXLE+3)/2)],z+23,7,'drum','07-Drum')
  horiz('Peppermint crossbar',[candy()],z+30,5,'stripe','08-Crossbar')
 # A single endless rope, rectangular envelope to show the clearance at the lip.
 body('Closed cord - nominal',[capsule(R+CORD),capsule(R)],(0,0,cablez-CORD/2),X,Y,CORD,'loop')
 cy=-(R+LIP+2);cz=cablez-110
 body('Seat',[seat],(0,cy,cz-4),Y,(-1,0,0),4,'chair','09-Seat-back')
 body('Backrest',[seat],(-13,cy,cz+13),Y,Z,4,'chair','09-Seat-back')
 body('Marshmallow spacer',[rect(22,16)],(2,cy,cz),X,Y,18,'chair')
 body('Gingerbread skier',[rider],(13,cy,cz-17),Y,Z,4,'chair','10-Skier')
 for k in [-1,1]:
  body('Ski '+str(k),[ski],(15,cy+10*k,cz-21),X,Y,4,'chair','11-Ski')
 body('Candy hanger trim',[hook],(-16,cy-3,cz+12),Y,Z,3,'chair','12-Hook')
 joint=(0,cy,cablez-.3)
 rod('Outboard tie',(0,-rp,cablez),joint,.65)
 for k in [-1,1]:
  a=(-13.7,cy+k*26,cz-4.7);b=(13.7,cy+k*26,cz-4.7)
  rear=(-13.7,cy+k*26,cz+26.7);front=(13.7,cy+k*26,cz+.7)
  rod('Rear wrap '+str(k),a,rear,.5);rod('Front wrap '+str(k),b,front,.5)
  rod('Sling rear '+str(k),rear,joint,.5);rod('Sling front '+str(k),front,joint,.5)
  rod('Under seat '+str(k),a,b,.5)
 S.write(ROOT/'Alpine-B.step')
 for key,loops in parts.items():dxf(ROOT/(key+'.dxf'),loops)
 (ROOT/'manifest.json').write_text(json.dumps(bodies,indent=1))
 print(len(bodies),'bodies,',len(parts),'profiles, loop length',2*SPAN+2*pi*rp)
if __name__=='__main__':build()
