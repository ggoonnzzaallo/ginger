"""Rev D. Parallel projections of the same profiles used to extrude STEP parts."""
from alpine import *
W=1320;H0=810
ink='#18333e';teal='#146e69';muted='#4b6870';paper='#f7faf9'
g=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H0}" width="{W}" height="{H0}"><rect width="{W}" height="{H0}" fill="{paper}"/>']
def line(x,y,x2,y2,w=1.3,c=muted,d='none'):
 g.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}"/>')
def txt(x,y,t,sz=16,c=ink,b=500,anchor='start'):
 g.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Helvetica,Arial,sans-serif" font-size="{sz}" font-weight="{b}" text-anchor="{anchor}">{t}</text>')
def poly(q,col,st=ink,w=1.6):
 pts=' '.join('%.2f,%.2f'%(a,b) for a,b in q)
 g.append(f'<polygon points="{pts}" fill="{col}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round"/>')
def title(x,y,t):txt(x,y,t,16,teal,700)
def dotp(x,y):
 g.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{ink}"/>')
def label(p,x,y,t,side='start'):
 e=x+(-9 if side=='start' else 9)
 line(*p,e,y-6,1.5,ink);dotp(*p);txt(x,y,t,16,ink,600,side)
# View from +X, -Y and above. Local origin is top center of the bench.
def project(p):
 x,y,z=p
 return ox+k*(cos(a)*x+sin(a)*y),oy+k*(sin(b)*(sin(a)*x-cos(a)*y)-cos(b)*z)
def solid(q,o,u,v,d,colors):
 p=sample(q);normal=cross(u,v)
 eye=(sin(a)*cos(b),-cos(a)*cos(b),sin(b))
 P=[add(o,add(mul(u,x),mul(v,y))) for x,y in p]
 F=[add(x,mul(normal,d)) for x in P]
 # front-facing edge bands with exact silhouette breaks
 visible=[dot(cross(sub(y,x),normal),eye)>1e-7 for x,y in zip(P,P[1:]+P[:1])]
 start=visible.index(False);run=[]
 for j in range(1,len(P)+1):
  i=(start+j)%len(P)
  if visible[i]:
   if not run:run.append(i)
   run.append((i+1)%len(P))
  elif run:
   poly([project(P[t]) for t in run]+[project(F[t]) for t in run[::-1]],colors[1])
   run=[]
 poly([project(x) for x in (F if dot(normal,eye)>0 else P)],colors[0])
cookie=('#f8c477','#b87938');ginger=('#ed914c','#bd632f');mint=('#91cdbb','#4c9a91');cane=('#f47b66','#b6483c');blue=('#559fbe','#245673')
def skier(separate=False):
 dy=12 if separate else 0;dx=20 if separate else 0
 for side in [1,-1]:
  yy=side*(8+dy)
  solid(ski,(23+dx,yy,-26-(14 if separate else 0)),X,Y,4,blue)
 solid(seat,(0,0,-4),Y,(-1,0,0),4,mint)
 solid(seat,(-13,0,13),Y,Z,4,mint)
 solid(torso,(-9,0,38 if separate else 0),Y,Z,6,cookie)
 for side in [1,-1]:
  solid(leg,(dx,side*(8+dy)+3.5,7 if separate else 0),X,Z,7,ginger)
def arrow(p,q):
 x,y=p;u,v=q;line(x,y,u,v,2.3,teal)
 for s in [-1,1]:line(u,v,u-13*cos(.32)+s*5*sin(.32),v-13*sin(.32)-s*5*cos(.32),2.3,teal)
txt(40,50,'Alpine Express',31,ink,700);txt(294,50,'Seated skier',23)
txt(1279,49,'REV D    /    mm',16,teal,700,'end')
line(40,73,1280,73);line(640,98,640,775,1,'#b1c6c7')
title(40,113,'01    CHAIR   /   ASSEMBLED')
a=.81;b=.32;ox=281;oy=558;k=3.53
rope=LEVEL-SAG-SEAT_Z
base=-SX
def coord(x):return project((x+base,-SY,rope+max(abs(x)-4,0)*SAG/160))
line(*coord(-49),*coord(0),6,ink)
solid(hook,(-4-SX,-SY,0),Y,Z,8,cane)
line(*coord(0),*coord(4),6,ink);line(*coord(4),*coord(93),6,ink)
skier()
label(project((8,37,76)),499,295,'Side cane')
label(project((-9,-28,22)),145,382,'Backrest','end')
arrow((424,511),(558,555))
txt(40,755,'Skis and seat face right along the rope.',20,ink,600)
title(675,113,'02    RIDER   /   EXPLODED')
a=.86;b=.31;ox=895;oy=460;k=3.38
skier(True)
label(project((-3,6,77)),1098,190,'Head + torso')
label(project((32,23.5,14)),1140,366,'2 bent legs')
label(project((53,24,-36)),1170,548,'2 skis')
line(674,681,1278,681,1,'#b1c6c7')
txt(675,715,'Each hip has a 7 × 10 mm icing face.',19,ink,600)
txt(675,745,'Set the thighs on the seat, 16 mm apart on center.',17,muted)
txt(675,770,'Ice the flat soles to the skis once the hips hold.',17,muted)
g.append('</svg>')
Path('Review-D.svg').write_text(''.join(g))
