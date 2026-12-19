"""Dimensioned orthographic sections through CAD profiles, in mm."""
from alpine import *
W=1200;H0=740
ink='#153941';teal='#0c776b';muted='#507179';red='#d74f39';peach='#ff9c81';paper='#f8fbfb'
g=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H0}" width="{W}" height="{H0}"><rect width="{W}" height="{H0}" fill="{paper}"/>']
def line(x,y,x2,y2,w=1.3,c=muted,d='none'):
 g.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}"/>')
def txt(x,y,t,sz=16,c=ink,b=500,anchor='start'):
 g.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Helvetica,Arial,sans-serif" font-size="{sz}" font-weight="{b}" text-anchor="{anchor}">{t}</text>')
def geom(q,x,y,k,col,st=ink,w=1.7):
 pts=' '.join('%.2f,%.2f'%(x+k*a,y-k*b) for a,b in sample(q))
 g.append(f'<polygon points="{pts}" fill="{col}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round"/>')
def circ(x,y,r,c):
 g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def dim(x1,x2,y,t):
 line(x1,y,x2,y)
 for x in [x1,x2]:line(x,y-5,x,y+5)
 txt((x1+x2)/2,y-9,t,15,muted,600,'middle')
def title(x,y,t):txt(x,y,t,16,teal,700)
txt(38,51,'Alpine Express',32,ink,700);txt(294,50,'Cane guides and chair hook',22)
txt(1163,49,'REV C    /    mm',16,teal,700,'end')
line(38,72,1162,72);line(738,98,738,702,1,'#b1c6c7')
title(38,114,'01    TOWER   /   END VIEW')
x=387;z=251;k=3.08
# Show the carrier panel as a partial elevation.
geom([(-26,-36),(26,-36),(23,12),(-23,12)],x,z,k,'#a7d8c9')
geom(rect(8,16),x,z+28*k,k,'#61af9f')
geom(candy(),x,z,k,peach)
dim(x-k*100,x+k*100,153,'200 overall')
for sign in [-1,1]:
 xx=x+sign*k*RUN;yy=z+(H+10-12-LEVEL)*k
 circ(xx,yy,k,ink)
 line(xx,yy,xx-sign*23,yy+61,1.4,ink)
 line(xx-sign*23,yy+61,xx-sign*54,yy+61,1.4,ink)
txt(254,348,'Ø2 cord',16,ink,600,'middle')
txt(520,348,'Ø2 cord',16,ink,600,'middle')
txt(38,395,'The last 60° of each curl turns back up to retain the rope.',18)
txt(38,424,'The taller tree panel carries the bar. The shorter panel clears the return.',16,muted)
line(38,449,705,449,1,'#b1c6c7')
title(38,482,'02    SINGLE ROPE   /   PLAN')
xx=383;yy=610;k=1.06
for sign in [-1,1]:
 x=xx+sign*170*k
 geom(rect(8,100),x,yy,k,'#a7d8c9')
 geom(rect(94,8),x,yy,k,'#a7d8c9')
 geom(rect(12,200),x,yy,k,peach)
 geom(end_path(),xx,yy,k*sign,ink,ink,.35)
for sign in [-1,1]:
 line(xx-175*k,yy+sign*72*k,xx+175*k,yy+sign*72*k,2.8,ink)
dim(xx-170*k,xx+170*k,573,'340 between trunks')
txt(xx,614,'Pull to shuttle the chair',17,ink,600,'middle')
line(xx-110*k,651,xx+110*k,651,2,teal)
for sign in [-1,1]:
 for u in [-1,1]:line(xx+sign*110*k,651,xx+sign*(110*k-10),651+u*5,2,teal)
geom(rect(62,26),xx,yy+72*k,k,'#efc575')
geom(rect(8,43),xx,yy+72*k,k,peach)
title(775,114,'03    CHAIR   /   SIDE VIEW')
x=968;z=515;k=2.94
geom(hook,x,z,k,peach)
y=z-k*(LEVEL-SAG-SEAT_Z)
circ(x,y,k,ink)
line(x,y,1075,y,1.4,ink);txt(1084,y+6,'Ø2 cord',16,ink,600)
line(x+20*k,z-74*k,1075,z-74*k,1.3,ink);txt(1084,z-74*k+6,'8 thick',16,ink,600)
def box(a,b,w,h,col):geom(rect(w,h),x+k*a,z-k*b,k,col)
box(0,-2,26,4,'#eabc77');box(11,13,4,26,'#eabc77')
box(-2,9,22,18,'#e6eaeb')
box(-15,17.5,4,69,'#ce884a');box(-15,-19,78,4,teal)
line(x-16*k,z-36*k,812,z-36*k);txt(803,z-36*k+5,'Skier',16,ink,600,'end')
line(x+10*k,z+9*k,1076,z+9*k);txt(1085,z+9*k+5,'Foot',16,ink,600)
dim(x-54*k,x+24*k,609,'78 ski')
txt(775,655,'The cane cradles the seat from below.',18)
txt(775,686,'Lift it across by hand to switch runs.',16,muted)
g.append('</svg>')
Path('Review-C.svg').write_text(''.join(g))
