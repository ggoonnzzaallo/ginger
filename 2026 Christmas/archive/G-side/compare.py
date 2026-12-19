"""Compare the real hanger profiles on one common scale."""
from pathlib import Path
from alpine import sample
def profile(file):
 d=file.read_text().splitlines()
 seq=list(zip(d[::2],d[1::2]))
 X,Y,B=([float(v) for k,v in seq if k==key] for key in ('10','20','42'))
 return sample([(x,y,b) if b else (x,y) for x,y,b in zip(X,Y,B)])
f=Path('archive/F-side/export/08-Chair-hook.dxf')
if not f.exists():f=Path('../v6/export/08-Chair-hook.dxf')
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="625" viewBox="0 0 1100 625"><rect width="1100" height="625" fill="#f8fbfa"/>']
ink='#183643';green='#0e665d'
def label(x,y,t,sz=21,c=ink,weight=600):
 s.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="{sz}" font-weight="{weight}" fill="{c}">{t}</text>')
def line(x,y,u,v,d='none'):
 s.append(f'<path d="M{x} {y} L{u} {v}" fill="none" stroke="#577678" stroke-width="1.5" stroke-dasharray="{d}"/>')
label(275,46,'REV F    /    PREVIOUS',20,'#527079')
label(825,46,'REV G    /    COMPACT',20,green)
line(550,26,550,599);line(55,522,1045,522,'4 5')
k=3.04
for file,x,c,web,subtitle in [(f,308,'#a7c3cc',9,'14.15 cm tall'),(Path('export/08-Chair-hook.dxf'),845,'#ef6551',16,'10.7 cm tall')]:
 q=profile(file)
 bottom=min(y for u,y in q);top=max(y for u,y in q)
 y0=522+bottom*k;mx=max(u for u,y in q)
 pts=' '.join(f'{x+u*k:.2f},{y0-y*k:.2f}' for u,y in q)
 s.append(f'<polygon points="{pts}" fill="{c}" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>')
 y=y0-k*19;lo=x+(mx-web)*k;hi=x+mx*k
 line(lo-10,y,hi+10,y)
 for j in (lo,hi):line(j,y-8,j,y+8)
 label(lo-74,y+7,f'{web/10} cm',22)
 end=x-196;yt=y0-k*top
 line(end,yt,x,yt,'4 5');line(end,yt,end,522)
 for yy in (yt,522):line(end-7,yy,end+7,yy)
 label(x-30,563,subtitle,26)
label(550,604,'Same scale   /   0.8 cm dough thickness on both',19,'#45656a',500)
s.append('</svg>')
Path('Cane-G.svg').write_text(''.join(s))
