"""Alpine Express I • editable mm model. Run python3 alpine.py. No dependencies."""
from math import *
import os, collections, json
from pathlib import Path
# Change measured dimensions here. Fit dimensions refer to FINISHED cookies.
T=float(os.getenv('COOKIE_MM','8'))    # finished thickness for every cookie
SLOT=12.                    # fixed width, including clearance
H=280.0                     # height above base
SPAN=460.0                  # center-to-center
SAG=50.0                    # center drop at rest for the example pose
RUN=72.0                    # offset of each strand from tree center
HALF=SPAN/2
LEVEL=H+T-12-sqrt(12**2-4**2)+1
# Seat center relative to the overhead contact, estimated for uniform cookie density.
SX=-0.7
SY=-7.2
# The saddle stays flat until 3 mm past the far edge of the seat.
EXTRA=3.
FILLET=6.
WEB=16.
FOOT=9.
BEND=9.
STEMZ=69.
TURN=34.
TOWER_RISE=4.
CROWN=27.       # half-width over the support
KEY=20.         # integral tongue width
INSERT=12.      # insertion depth
PLAY=2.        # per-side clearance
BOTTOM=3.       # slot depth allowance
ROOT_R=3.
BASE_R=75.
FORK_H=H+12.
PARK=-75.
DROP=SAG*sqrt(1-PARK**2/((HALF-6-T/2)**2+SAG**2))
SEAT_Z=T-8+LEVEL-DROP+1-sqrt(BEND**2-1)-STEMZ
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
  q=self.e("PRODUCT('Alpine I','Alpine I','',("+p+"))")
  f=self.e("PRODUCT_DEFINITION_FORMATION('I','',"+q+")")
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
  rep=e("SHAPE_REPRESENTATION('Alpine I',("+loc+"),"+self.ctx+")")
  e("SHAPE_DEFINITION_REPRESENTATION("+self.prod+","+rep+")")
  for i,(solid,key) in enumerate(zip(self.solids,self.names)):
   p=e("PRODUCT('"+key+"','"+key+"','',("+self.pc+"))")
   f=e("PRODUCT_DEFINITION_FORMATION('I','',"+p+")")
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
  path.write_text("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('Alpine I'),'2;1');\nFILE_NAME('Alpine-I.step','2026-12-19T12:00:00',('Alpine'),('Workshop'),'Alpine I','Python','');\nFILE_SCHEMA(('AUTOMOTIVE_DESIGN'));\nENDSEC;\nDATA;\n"+'\n'.join(self.lines)+"\nENDSEC;\nEND-ISO-10303-21;\n")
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
# Reverse slots. Four millimetres of overlap in the empty region at the root.
def fir(top):
 s=SLOT/2
 # The same slot straddles B below and the crossbar above.
 crown=FORK_H if top else H
 def flank(side):
  # Millimetre offsets of branch ends from the trunk. Vary the tier heights
  # between the two perpendicular panels so the boughs read in depth.
  v=(1 if top else -1)*side
  a=(0 if top else 4)+side*2
  b=(0 if top else -5)-side*3
  c=(0 if top else 5)+side*2
  e=(0 if top else -4)-side*2
  return [(26,0,1),(26,9,5),(20,53+a,7),
   (43,49+a,20),(82+v,33+a,3.8),(49,67+a,68),(34,109+b,5),
   (71-v,92+b,3.5),(42,126+b,59),(30,161+c,4.2),
   (60+v,147+c,3.3),(34,180+c,48),(24,211+e,4),
   (51-v,198+e,3.1),(26 if top else 29,232+e,52),(23.3 if top else 26.8,258,24),
   (23 if top else CROWN,crown,1.5)]
 w=KEY/2+PLAY
 d=crown-INSERT-BOTTOM
 notch=[(w,crown,ROOT_R),(w,d,ROOT_R),(-w,d,ROOT_R),(-w,crown,ROOT_R)]
 fork=[(s,crown,2),(s,H/2-2,2),(-s,H/2-2,2),(-s,crown,2)]
 q=flank(1)+(fork if top else notch)+[(-x,y,r) for x,y,r in flank(-1)[::-1]]
 if not top:q.extend([(-s,0,1),(-s,H/2+2,2),(s,H/2+2,2),(s,0,1)])
 return rounded(q)
def candy():
 # Inner and outer arcs share the same center. Return 60 degrees beyond bottom.
 m=RUN+3
 g=tan(pi/12);c=cos(pi/6)
 h=KEY/2;g90=tan(pi/8);r=ROOT_R
 key=[(-h-r,12,-g90),(-h,12-r),(-h,12-INSERT+r,g90),(-h+r,12-INSERT),
      (h-r,12-INSERT,g90),(h,12-INSERT+r),(h,12-r,-g90),(h+r,12)]
 return [(-m,12)]+key+[(m,12,-1),(m,-12,-g),(m-12*c,-6,1),
         (m-25*c,-12.5,g),(m,-25,1),(m,25),(CROWN,25+TOWER_RISE),(-CROWN,25+TOWER_RISE),(-m,25,1),
         (-m,-25,g),(-m+25*c,-12.5,1),(-m+12*c,-6,-g),(-m,-12,-1)]
# Unit axes on the rider: X forward, Y across the seat, Z upward.
# Head, arms and torso stand upright against the backrest. Flat hip joint.
torso=symround([(14,0,1.5),(14,8,2),(11,13,2),(19,8,3),(23,15,3.5),
                (14,23,3),(4,24,3),(11,30,4),(11,38,4),(6,43,4)])
# Keep full-size slot clearance and vertical space above skis.
LEG_PITCH=20
LEG_T=T
HIP=-16+2*T
SKI_CX=16+HIP
leg=rounded([(0,0,0),(12,0,2.5),(12,-20,2),(25,-20,2),(25,-13,3),
             (20,-13,1.5),(20,9,4),(0,9,0)])
ski=rounded([(-28,-5,2),(28,-5,4.9),(28,5,4.9),(-28,5,2)])
seat=rounded([(-27,-18,5),(-16,-18,2),(-16,-5,3),(-4,-5,3),(-4,-18,2),
              (4,-18,2),(4,-5,3),(16,-5,3),(16,-18,2),(27,-18,5),(27,16,2),(-27,16,2)])
back=symround([(25,0,1),(25,16,4),(30,25,5),(26,31,3),(20,31,3),
               (16,23,4),(10,22,3),(4,25,3)])
# Straight hanger A. Continue the concentric arcs past 180 degrees.
# The round tip is normal to the curled end of the centerline.
def chair_cane(sy,turn=TURN):
 lo,hi=0,pi/4
 for _ in range(48):
  a=(lo+hi)/2
  if (BEND-FILLET)/cos(a)+(STEMZ+8-FILLET)*tan(a)<sy+27+EXTRA:lo=a
  else:hi=a
 def intersect(rad,h):return rad/cos(a)+(STEMZ-h)*tan(a)
 def P(rad,theta):return (rad*cos(theta),STEMZ+rad*sin(theta))
 r=BEND;R=r+WEB
 O=P(R,a);I=P(r,a)
 foot=rounded([(sy-10,-8-FOOT,4.4),(sy+17,-17,7),(sy+29,-24,7),
               (intersect(R,-24),-24,20),(*O,0),(*I,0),
               (intersect(r,-8),-8,FILLET),(sy-10,-8,4.4)])
 k=foot.index(O);b=a+pi;end=b+radians(turn);g=tan(radians(turn)/4)
 return foot[:k]+[(*O,1),(*P(R,b),g),(*P(R,end),1),(*P(r,end),-g),
                  (*P(r,b),-1)]+foot[k+1:],a
TANGENT=SY+27+EXTRA
hook,LEAN=chair_cane(SY)
parts={};bodies=[];S=Step()
def body(name,loops,o,u,v,h,group,key=None):
 if group=='chair':
  o=add(o,(PARK,0,0))
  def halfturn(a):return (-a[0],-a[1],a[2])
  body('Return '+name,loops,halfturn(o),halfturn(u),halfturn(v),h,'second')
 if key:parts[key]=loops
 dz=mul(unit(cross(u,v)),h)
 for q in loops:assert area(q)>0,name
 P=[add(o,add(mul(u,x),mul(v,y))) for x,y in sample(loops[0])]
 P=P+[add(p,dz) for p in P]
 limits=[round(f(q),4) for f in (min,max) for q in zip(*P)]
 bodies.append(dict(name=name,group=group,box=limits,volume=round((area(loops[0])-sum(area(q) for q in loops[1:]))*h,4)))
 S.solid(name,loops,o,u,v,h)
# Thread around the outer cheek of the raised fork. Local centerline has
# a short straight through either curl, then a gentle dogleg and a flat at the fork.
RETURN_X=32.
RUN_IN=64.
RUN_OUT=7.
def end_path():
 x=HALF+5;y=RUN-2;g=tan(pi/8)
 # Offset both sides of the 2 mm ribbon at the four mitered bends.
 d=RETURN_X-7;h=RUN_IN-RUN_OUT;b=d/(hypot(d,h)+h)
 return [(x,-y-3,g),(x+3,-y),(x+3,-RUN_IN-b),
         (HALF+RETURN_X+1,-RUN_OUT-b),(HALF+RETURN_X+1,RUN_OUT+b),
         (x+3,RUN_IN+b),(x+3,y,g),(x,y+3),
         (x,y+1,-g),(x+1,y),(x+1,RUN_IN-b),
         (HALF+RETURN_X-1,RUN_OUT-b),(HALF+RETURN_X-1,-RUN_OUT+b),
         (x+1,-RUN_IN+b),(x+1,-y,-g),(x,-y-1)]
def build():
 for sign,tag in [(-1,'L'),(1,'R')]:
  cx=sign*HALF
  body(tag+' Snow base',[circle(BASE_R)],(cx,0,0),X,Y,T,'base','01-Base')
  orient=-sign
  body(tag+' Fir A top slot',[fir(True)],(cx,orient*T/2,T),mul(X,orient),Z,T,'firA','02-Tree-A')
  body(tag+' Fir B bottom slot',[fir(False)],(cx-orient*T/2,0,T),mul(Y,orient),Z,T,'firB','03-Tree-B')
  body(tag+' Double cane',[candy()],(cx-T/2,0,H+T-12),Y,Z,T,'bar','04-Double-cane')
  body(tag+' Cord return',[end_path()],(0,0,LEVEL-1),mul(X,sign),mul(Y,sign),2,'loop')
 # Four contiguous sections represent one unbroken length, including both turns.
 q=[(-HALF-5,0),(-HALF+6,0),(PARK-T/2,-DROP),(PARK+T/2,-DROP),(HALF-6,0),(HALF+5,0)]
 ribbon=[(x,z-1) for x,z in q]+[(x,z+1) for x,z in reversed(q)]
 body('Front cord',[ribbon],(0,-RUN+1,LEVEL),X,Z,2,'front')
 body('Rear cord',[ribbon],(0,RUN-1,LEVEL),mul(X,-1),Z,2,'rear')
 cy=-RUN+SY;cz=SEAT_Z
 body('Seat',[seat],(SX,cy,cz-T),Y,(-1,0,0),T,'chair','05-Seat')
 body('Backrest',[back],(SX-16,cy,cz),Y,Z,T,'chair','10-Sleigh-back')
 body('Head and torso',[torso],(SX-16+T,cy,cz),Y,Z,T,'chair','06-Head-torso')
 for k,label in [(-1,'Near'),(1,'Far')]:
  yy=cy+k*LEG_PITCH/2
  body(label+' leg',[leg],(SX+HIP,yy+LEG_T/2,cz),X,Z,LEG_T,'chair','09-Bent-leg')
  body(label+' ski',[ski],(SX+SKI_CX,yy,cz-20-T),X,Y,T,'chair','07-Ski')
 body('Load-bearing cane',[hook],(-T/2,-RUN,cz+8-T),Y,Z,T,'chair','08-Chair-hook')
 S.write(ROOT/'Alpine-I.step')
 for key,loops in parts.items():dxf(ROOT/(key+'.dxf'),loops)
 (ROOT/'manifest.json').write_text(json.dumps(bodies,indent=1))
 L=2*(2*(RUN-2)+2*pi)+2*(22+T+2*hypot(HALF-6-T/2,SAG))
 L+=4*(hypot(RETURN_X-7,RUN_IN-RUN_OUT)-(RUN_IN-RUN_OUT))
 print(len(bodies),'bodies,',len(parts),'profiles, nominal cord centerline',round(L,2))
 print('Station level, seat height',LEVEL,SEAT_Z)
if __name__=='__main__':build()
