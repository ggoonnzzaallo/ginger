"""Rev E. Parallel projections of the same profiles used to extrude STEP parts."""
from alpine import *
W=1350;H0=830
ink='#18333e';teal='#146e69';muted='#4b6870';paper='#f7faf9'
g=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H0}" width="{W}" height="{H0}"><rect width="{W}" height="{H0}" fill="{paper}"/>']
g.append('<defs><pattern id="stripe" width="46" height="46" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><rect width="46" height="46" fill="#dd493d"/><path d="M0 0V46M46 0V46" stroke="#fff6e4" stroke-width="16"/><path d="M15 0V46" stroke="#fff6e4" stroke-width="4"/></pattern></defs>')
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
cookie=('#f8c477','#b87938');ginger=('#ed914c','#bd632f');mint=('#91cdbb','#4c9a91');cane=('url(#stripe)','#b44b3c');blue=('#559fbe','#245673')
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
txt(42,55,'Alpine Express',32,ink,700);txt(313,55,'Center boom and keyed crossbar',22)
txt(1306,53,'REV E    /    mm',16,teal,700,'end')
line(40,78,1308,78);line(558,100,558,795,1,'#b1c6c7')
title(40,118,'01    CHAIR   /   CENTER BOOM')
a=.86;b=.24;ox=253;oy=600;k=3.06
rope=LEVEL-SAG-SEAT_Z
def coord(x):return project((x-SX,-SY,rope+max(abs(x)-4,0)*SAG/190))
line(*coord(-48),*coord(0),5,ink)
solid(boom,(-SX,4,0),X,Z,8,cane)
solid(hook,(-4-SX,-SY,0),Y,Z,8,cane)
line(*coord(0),*coord(4),5,ink);line(*coord(4),*coord(112),5,ink)
skier()
label(project((4-SX,-18.8,STEMZ-13)),111,310,'35° curl','end')
label(project((4-SX,12,72)),356,346,'Cross-lap')
label(project((-30,-4,44)),121,417,'Boom','end')
txt(40,766,'The boom runs under the middle of the seat.',18,ink,600)
txt(40,792,'Both hanger pieces bake flat at 8 mm thick.',16,muted)
def outline(q,x,y,s,c):
 poly([(x+s*u,y-s*v) for u,v in sample(q)],c)
def dimension(x0,x1,y,t):
 line(x0,y,x1,y)
 for x in (x0,x1):line(x,y-5,x,y+5)
 txt((x0+x1)/2,y-9,t,16,muted,600,'middle')
title(596,118,'02    TOWER   /   EXPLODED')
x=950;y=255;s=3.4
outline(candy(),x,y,s,'#fa9b85')
dimension(x-340,x+340,151,'200 overall')
# Crop panel B in this diagram to show just the crown
g.append('<defs><clipPath id="crop"><rect x="730" y="285" width="440" height="126"/></clipPath></defs><g clip-path="url(#crop)">')
outline(fir(False),x,305+H*s,s,'#9ed5c1')
g.append('</g>')
for sign in (-1,1):
 u=x+sign*10*s
 line(u,258,u,342,1.2,teal,'4,4')
label((x+7*s,y-4*s),1054,249,'20 × 12 tongue')
label((x+11.5*s,329),1090,381,'23 × 14 notch')
line(891,157,891,214)
for u in (157,214):line(884,u,898,u)
txt(879,191,'17',16,ink,700,'end')
txt(596,448,'4 mm taller over the support. The top slopes down 4.8° to each curl.',17,ink,600)
line(596,478,1304,478,1,'#b1c6c7')
title(596,516,'03    SEAT   /   INSIDE BEND')
x=864;y=671;s=6.25
g.append('<defs><clipPath id="detail"><rect x="601" y="553" width="415" height="230"/></clipPath></defs><g clip-path="url(#detail)">')
outline(boom,x-SX*s,y,s,'#fa9b85')
outline(rect(26,4),x,y+2*s,s,'#98d4c2')
outline(rect(4,26),x-11*s,y-13*s,s,'#98d4c2')
g.append('</g>')
# Horizontal seat runout before the R6 bend
p=x-16*s;q=x-13*s
for u in (p,q):line(u,y+4*s,u,607,1,ink,'4,3')
line(p,619,q,619,1.6,ink)
line(p,614,p,624,2,ink);line(q,614,q,624,2,ink)
txt((p+q)/2,601,'3',17,ink,700,'middle')
label((x-20.24*s,y+2.24*s),649,633,'R6','end')
txt(1014,594,'3 mm flat beyond seat',19,ink,650)
txt(1014,627,'A little dough spread can',16,muted)
txt(1014,650,'fit before the curve starts.',16,muted)
txt(1014,700,'9 mm to the upright',19,ink,650)
txt(1014,733,'The bench rests on the flat',16,muted)
txt(1014,756,'foot of the boom.',16,muted)
g.append('</svg>')
Path('Review-E.svg').write_text(''.join(g))
