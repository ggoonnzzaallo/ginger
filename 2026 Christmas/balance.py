"""Rev I front projection and gravity calculation. Run after occ.py."""
from alpine import *
from pathlib import Path
import json
m=json.load(open('moments.json'))
keys=[n for n in m if not n.startswith(('L ','R ','Return ')) and 'cord' not in n]
cg=[sum(m[n][j]*m[n][0] for n in keys)/sum(m[n][0] for n in keys) for j in (1,2,3)]
h=LEVEL-DROP-SEAT_Z
A=310;B=510;K=4.35
ink='#173544';green='#086b61';line='#4e6a77';snow='#f8fbfa'
g=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1170" height="700" viewBox="0 0 1170 700"><rect width="1170" height="700" fill="{snow}"/>']
def txt(x,y,t,size=20,c=ink,b=500,align='start'):
 g.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Helvetica,Arial,sans-serif" font-weight="{b}" text-anchor="{align}" font-size="{size}">{t}</text>')
def seg(x,y,u,v,c=line,w=1.6,d='none'):
 g.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}"/>')
def disk(x,y,r,c):
 g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def pos(y,z):return (A+K*y,B-K*z)
def shape(q,o,z,fill):
 pts=' '.join('%.2f,%.2f'%pos(y+o,v+z) for y,v in sample(q))
 g.append(f'<polygon points="{pts}" fill="{fill}" stroke="{ink}" stroke-width="2"/>')
txt(43,50,'Chair balance',33,ink,700)
txt(1125,48,'REV I    /    FRONT VIEW',18,green,700,'end')
seg(43,77,1127,77);seg(574,108,574,652,'#bccfca')
shape(back,SY,0,'#7fbfaa')
shape(torso,SY,0,'#fac379')
shape(hook,0,0,'#f7745a')
shape(rect(54,8),SY,-4,'#87cfb9')
for j in (-1,1):
 y=SY+10*j
 shape(rect(10,8),y,-24,'#5f9dbd')
 shape(rounded([(-4,-20,1.5),(4,-20,1.5),(4,9,1.5),(-4,9,1.5)]),y,0,'#ed994b')
x,y=pos(0,h);cx,cy=pos(cg[1]+RUN,cg[2]-SEAT_Z)
seg(x,y,x,628,'#ffffff',4);seg(x,y,x,633,ink,2,'6 5')
disk(x,y,K,ink);disk(cx,cy,12,ink);disk(cx,cy,8,'#fff');disk(cx,cy,4,ink)
seg(x-7,y,63,y);seg(cx-14,cy,63,cy)
seg(74,y,74,cy)
for yy in [y,cy]:seg(65,yy,83,yy,ink,2)
txt(17,307,'6.32',20,green,700);txt(17,333,'cm',18,green,600)
seg(x+6,y,417,y)
txt(428,y+6,'Rope',18,ink,600)
seg(cx+13,cy,481,cy)
txt(489,cy-4,'Center',18,ink,600);txt(489,cy+18,'of mass',18,ink,600)
txt(619,133,'01    /    CURLED TIP',18,green,700)
txt(619,180,'34° past a half turn',31,ink,700)
txt(619,222,'The stem stays 1.6 cm wide. The tip clears',21)
txt(619,252,'the rider by about 5 mm at nominal thickness.',21)
seg(619,286,1120,286,'#bccfca')
txt(619,331,'02    /    ESTIMATED LEAN AT REST',18,green,700)
for i,(l,r) in enumerate([('Uniform, uniced cookies','&lt; 0.1°'),('Bench 2 mm to one side','1.4°'),('5% extra mass on one seat edge','1.6°')]):
 y0=385+51*i;txt(619,y0,l,21);txt(1114,y0,r,23,ink,700,'end')
seg(619,526,1120,526,'#bccfca')
txt(619,575,'Hang each chair low over a tray first.',22,ink,700)
txt(619,611,'Adjust the bench before the icing sets.',21)
txt(619,641,'Rope friction and cookie warp can change the tilt.',18,line)
g.append('</svg>')
Path('Balance-I.svg').write_text(''.join(g))
