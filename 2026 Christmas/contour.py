from pathlib import Path
from alpine import fir,sample,area
import json
prev=Path('archive/H-curl/export')
if not prev.exists():prev=Path('../v8/export')
def old(n):
 d=next(prev.glob(n+'-*.dxf')).read_text().splitlines()
 seq=list(zip(d[::2],d[1::2]))
 return [(x,y,b) if b else (x,y) for x,y,b in zip(*[[float(v) for k,v in seq if k==key] for key in ('10','20','42')])]
g=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 932" width="1440" height="932"><rect width="100%" height="100%" fill="#f5f9f8"/>']
def txt(x,y,t,s=21,c='#193b43',w=600,align='start'):
 g.append(f'<text font-family="Helvetica,Arial,sans-serif" x="{x}" y="{y}" font-weight="{w}" font-size="{s}" fill="{c}" text-anchor="{align}">{t}</text>')
def line(x,y,u,v):
 g.append(f'<path stroke="#a1bbb9" fill="none" stroke-width="1.5" d="M{x} {y}L{u} {v}"/>')
txt(44,55,'Alpine Express',36);txt(345,55,'Fir profiles',25,'#45656a',500)
txt(1396,53,'SAME SCALE    /    CENTIMETERS',18,'#177160',700,'end');line(44,82,1396,82);line(720,112,720,898)
for i,(n,c) in enumerate([('02','#9eb7b9'),('02','#138475'),('03','#9eb7b9'),('03','#4aab91')]):
 x=196+348*i;p=fir(n=='02') if i%2 else old(n)
 pts=sample(p)
 print(i,round(area(p)),round(max(z[0] for z in pts)-min(z[0] for z in pts),2))
 data=' '.join(f'{x+u*2.16:.2f},{820-v*2.16:.2f}' for u,v in pts)
 g.append(f'<polygon points="{data}" fill="{c}" stroke="#173846" stroke-linejoin="round" stroke-width="2.3"/>')
 txt(x,874,'Rev I' if i%2 else 'Rev H',23,'#175f56' if i%2 else '#6c8287',600,'middle')
txt(368,142,'A   /   Top slot    ·    29.2 cm',24,'#163f46',600,'middle')
txt(1071,142,'B   /   Bottom slot    ·    28 cm',24,'#163f46',600,'middle')
g.append('</svg>')
Path('Fir-I.svg').write_text(''.join(g))
