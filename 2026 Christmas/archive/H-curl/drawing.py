"""Dimensioned orthographic CAD views from OpenCascade mesh export. Run after occ.py."""
from pathlib import Path
import json, base64,io
from math import *
import numpy as np
from PIL import Image
items=json.load(open('objects.json'))
ink='#163746';green='#136558';grey='#527079';paper='#f8fbfa'
W=1440;H=1530
s=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="{paper}"/>']
def line(x,y,u,v,color=grey,ww=1.5,d='none'):
 s.append(f'<path d="M{x} {y}L{u} {v}" stroke="{color}" stroke-width="{ww}" stroke-dasharray="{d}"/>')
def txt(x,y,label,size=22,col=ink,weight=500,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" fill="{col}" font-family="Helvetica,Arial,sans-serif" font-weight="{weight}" font-size="{size}" text-anchor="{anchor}">{label}</text>')
def dim(a,b,c,d,label,w=106):
 x,y=P(a);u,v=P(b)
 for pt,p0 in (([x,y],c),([u,v],d)):
  line(*pt,*P(p0),grey,1.5,'5 5')
  f=7/hypot(u-x,v-y);dx=(y-v)*f;dy=(u-x)*f
  line(pt[0]-dx,pt[1]-dy,pt[0]+dx,pt[1]+dy,green,2)
 line(x,y,u,v,green,1.7)
 X=(x+u)/2;Y=(y+v)/2
 s.append(f'<rect x="{X-w/2}" y="{Y-17}" width="{w}" height="34" rx="7" fill="{paper}"/>')
 txt(X,Y+8,label,25,green,700,'middle')
palette=dict(rear='213b4a',second='61b7a9',firA='178371',firB='78c8ab',bar='ed5846',base='d3e3ed',loop='213b4a',front='213b4a',chair='61b7a9')
def view(mode,x0,y0,w,h,center,scale,a,b):
 global P
 R=np.array([[cos(a),sin(a),0],[sin(b)*sin(a),-sin(b)*cos(a),-cos(b)],[sin(a)*cos(b),-cos(a)*cos(b),sin(b)]])
 def project(p):return ((np.array(p)-center)@R.T)[:2]*scale+[x0+w/2,y0+h/2]
 P=project
 aa=2;hh=h*aa;ww=w*aa
 z=np.full((hh,ww),-1e5,dtype=np.float32)
 pix=np.zeros((hh,ww,4),np.uint8);part=np.zeros((hh,ww),np.uint8)
 normals=np.zeros((hh,ww,3),np.float32)
 for idx,(name,group,box,vertices,triangles) in enumerate(items,1):
  move=[0,0,0]
  if mode==1:
   if not name.startswith('L ') or group not in ('bar','firA','firB'):continue
   if group=='bar':move=[0,0,39]
  if mode==2 and group not in ('front','chair'):continue
  if mode==3:
   if name not in ('Near leg','Far leg','Seat','Backrest'):continue
   if name.endswith('leg'):move=[0,0,36]
  color='e45642' if 'Load-' in name else 'ef9948' if 'leg' in name else '296e91' if 'ski' in name else 'ffc569' if 'torso' in name else palette[group]
  rgb=np.array(list(bytes.fromhex(color)))
  V=np.frombuffer(base64.b64decode(vertices),'<f4').reshape(-1,3)
  F=np.frombuffer(base64.b64decode(triangles),'<u2').reshape(-1,3)
  A=(V+move-center)@R.T*scale*aa+[ww/2,hh/2,0]
  T=A[F];N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
  keep=np.where(N[:,2]<-1e-7)[0]
  for j in keep:
   t=T[j];norm=-N[j]/np.linalg.norm(N[j])
   x1,y1=np.maximum(0,np.ceil(t[:,:2].min(0)).astype(int))
   x2,y2=np.minimum([ww,hh],np.floor(t[:,:2].max(0)).astype(int)+1)
   if x2<=x1 or y2<=y1:continue
   X0,Y0,Z0=t[0];D,E=t[1:]-t[0]
   X=np.arange(x1,x2)-X0;Y=np.arange(y1,y2)[:,None]-Y0
   p=(X*E[1]-Y*E[0])/N[j,2];q=(Y*D[0]-X*D[1])/N[j,2]
   Z=Z0+p*D[2]+q*E[2]
   r,c=np.where((p>=-1.e-6)&(q>=-1.e-6)&(p+q<=1.000001)&(Z>z[y1:y2,x1:x2]))
   if not len(r):continue
   pts=(r+y1,c+x1);z[pts]=Z[r,c];part[pts]=idx;normals[pts]=norm
   value=rgb
   if group=='bar' or 'Load-' in name:
    vec=V[F[j]];U=vec[0]+p[r,c,None]*(vec[1]-vec[0])+q[r,c,None]*(vec[2]-vec[0])
    phase=(U[:,1]+.58*U[:,2]) if group=='bar' else U[:,2]-.61*U[:,1]
    if 'Load-' in name:
     u=U[:,1]*(1 if group=='chair' else -1)+72
     altitude=U[:,2]-(138.884 if "--iso" in sys.argv else 141.58565)
     a=.27048375
     rx=u*cos(a)+(altitude-69)*sin(a)
     ry=-u*sin(a)+(altitude-69)*cos(a)
     theta=np.arctan2(ry,rx)
     theta=np.where(theta<0,theta+2*pi,theta)
     phase=np.where((ry>=0)|((rx<0)&(altitude>44)),17*theta+.58*(np.hypot(rx,ry)-17),ry+.58*(rx-17))
     phase=np.where((altitude<0)&(u<30),u*.92-.55*altitude-64,phase)
    f=(phase+1)%17
    value=np.where(((f<6)|((f>8)&(f<9.4)))[:,None],[255,248,225],rgb)
   shade=.79+np.dot(norm,[-.12,-.27,.21])
   pix[pts]=np.column_stack((np.broadcast_to(np.clip(value*shade,0,255),(len(r),3)),np.full(len(r),255)))
 edge=np.zeros_like(part,bool)
 for ax in [0,1]:
  alt=np.roll(part,1,ax)
  cut=(alt!=part)|((np.sum(np.roll(normals,1,ax)*normals,axis=2)<.85)&(part>0))
  edge|=cut|np.roll(cut,-1,ax)
 edge[0,:]=False;edge[-1,:]=False;edge[:,0]=False;edge[:,-1]=False
 pix[edge]=[25,54,64,255]
 out=io.BytesIO();Image.fromarray(pix).save(out,format='PNG')
 s.append(f'<image x="{x0}" y="{y0}" width="{w}" height="{h}" xlink:href="data:image/png;base64,'+base64.b64encode(out.getvalue()).decode()+'"/>')
import sys
if '--iso' in sys.argv:
 # Equal foreshortening on the three axes. Use a point on the shuttle path
 # that gives both chairs space between the trees in the projected view.
 s=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1440" height="1350" viewBox="0 0 1440 1350"><defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#c6d9da"/></pattern></defs><rect width="100%" height="100%" fill="#eaf2f2"/><rect width="100%" height="100%" fill="url(#dots)"/>']
 for item in items:
  if item[1] not in ('chair','front','second','rear'):continue
  pts=np.frombuffer(base64.b64decode(item[3]),'<f4').reshape(-1,3).copy()
  pick=np.abs(np.abs(pts[:,0])-75)<4.01 if item[1] in ('front','rear') else np.ones(len(pts),bool)
  pts[pick,0]+=(75-17)*(1 if item[1] in ('chair','front') else -1)
  pts[pick,2]+=47.1563674-50*sqrt(1-17**2/(220**2+50**2))
  item[3]=base64.b64encode(pts.tobytes()).decode()
 view(0,0,0,1440,1350,[0,0,153],2.4,pi/4,asin(1/sqrt(3)))
 s.append('</svg>')
 Path('Isometric-H.svg').write_text(''.join(s))
 sys.exit()
txt(52,62,'Alpine Express',40,ink,700)
txt(386,60,'Two chairs on one loop',26,grey)
txt(1388,58,'REV H    /    CENTIMETERS',18,green,700,'end')
line(52,89,1388,89)
view(0,105,110,1270,780,[0,0,153],1.89,.59,.175)
dim([-230,0,341],[230,0,341],[-230,0,305],[230,0,305],'46 cm centers',192)
dim([-305,0,-42],[305,0,-42],[-305,0,4],[305,0,4],'61 cm overall',183)
dim([-362,0,0],[-362,0,305],[-230,0,0],[-230,0,305],'30.5 cm',118)
txt(54,963,'Ø15 cm bases',24,ink,700)
txt(405,963,'21.7 cm deep',24,ink,700)
txt(727,963,'20 cm crossbars',24,ink,700)
txt(1386,963,'0.8 cm cookie thickness',24,ink,700,'end')
line(52,994,1388,994)
for x,title in [(52,'01   /   TWO-AXIS LOCK'),(527,'02   /   CURLED TIP'),(996,'03   /   LEG LOCATORS')]:txt(x,1038,title,20,green,700)
view(1,42,1056,440,336,[-230,0,290],1.98,1.02,.35)
view(2,504,1056,430,336,[-73,-75,174],2.28,1.29,.24)
view(3,970,1056,425,336,[-75,-78,161],4.27,1.31,.74)
for x in [494,956]:line(x,1019,x,1498,'#c0d4d0')
for x,top,bot in [(52,'The fork traps the bar front to back.','The key stops sideways movement.'),(527,'12.2 cm from hook to skis.','The foot curves under the seat.'),(996,'1.2 cm slots on 2 cm centers.','Drop the legs in and ice the hips.')]:
 txt(x,1444,top,21,ink,600);txt(x,1479,bot,21,grey)
s.append('</svg>')
Path('Review-H.svg').write_text(''.join(s))
