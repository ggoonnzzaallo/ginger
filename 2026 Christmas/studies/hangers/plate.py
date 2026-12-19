"""Unstriped silhouette comparison and parallel CAD views."""
from study import ROOT,base
from pathlib import Path
import sys
code=(base/'drawing.py').read_text().split('txt(52,62,')[0]
# Use the existing CAD projection and disable the icing pattern.
code=code.replace("items=json.load(open('objects.json'))","items=[]").replace("W=1440;H=1530","W=1440;H=1050").replace("if group=='bar' or 'Load-' in name:","if group=='bar':").replace("'e45642'","'5b7381'")
exec(code,globals())
from alpine import sample
def outline(path):
 d=path.read_text().splitlines()
 seq=list(zip(d[::2],d[1::2]))
 X,Y,B=([float(v) for k,v in seq if k==key] for key in ('10','20','42'))
 return sample([(x,y,b) if b else (x,y) for x,y,b in zip(X,Y,B)])
txt(46,54,'Candy cane hangers',35,ink,700)
txt(1394,53,'SAME SCALE    /    NO ICING',18,green,700,'end')
line(45,79,1395,79)
for x in (482,958):line(x,109,x,1008,'#c0d4d0')
for i,(name,label,stamp) in enumerate([('G','Rev G','Previous arch'),('A','A    /    Straight cane','A straight stem tilted 15.4°'),('B','B    /    Offset cane','Upright hook with a curved stem')]):
 path=base if i==0 else ROOT/name
 x=244+476*i
 txt(x,132,label,25,green,700,'middle')
 poly=outline(path/'export/08-Chair-hook.dxf')
 k=2.99;dx=x-k*(min(u for u,v in poly)+max(u for u,v in poly))/2
 pts=' '.join(f'{dx+u*k:.2f},{459-v*k:.2f}' for u,v in poly)
 s.append(f'<polygon points="{pts}" fill="#183340"/>')
 txt(x,580,stamp,21,grey,500,'middle')
 items=json.loads((path/'objects.json').read_text())
 bench=next(a[2][5] for a in items if a[0]=='Seat')
 view(2,x-215,610,430,390,[-74,-76,bench+32],2.79,1.21,.19)
s.append('</svg>')
Path('Hangers.svg').write_text(''.join(s))
