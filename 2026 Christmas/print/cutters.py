"""Build P1S plates from the approved Rev I DXFs in ../export, dimensions in mm."""
import math,struct,zipfile,collections,itertools,io
from math import *
from pathlib import Path
import numpy as np
def read(f):
 lines=f.read_text().splitlines()
 assert lines.count('LWPOLYLINE')==1
 a=lines.index('LWPOLYLINE');lines=lines[lines.index('10',a):-4]
 q=[tuple(map(float,lines[i+1:i+6:2])) for i in range(0,len(lines),6)]
 pts=[];maxrim=[]
 for (x,y,b),(u,v,_) in zip(q,q[1:]+q[:1]):
  if not b:pts.append((x,y));maxrim.append(3.6);continue
  dx=u-x;dy=v-y;k=(1-b*b)/(4*b)
  cx=x+dx/2-dy*k;cy=y+dy/2+dx*k;r=hypot(x-cx,y-cy)
  arc=4*atan(b); count=ceil(abs(arc)/min(.21,2*acos(1-.018/r)))
  for j in range(count):
   t=arc*j/count
   pts.append((cx+(x-cx)*cos(t)-(y-cy)*sin(t),cy+(x-cx)*sin(t)+(y-cy)*cos(t)))
   maxrim.append(min(3.6,.77*r) if b<0 else 3.6)
 p=np.array(pts);limits=np.minimum(maxrim,np.roll(maxrim,1))
 return p,limits
files={int(f.name[:2]):f for f in sorted(Path('../export').glob('*.dxf'))}
files[6]=Path("06-Head-torso.dxf")
def norm(a):return np.linalg.norm(a,axis=-1)
def offset(p,h):
 d=p-np.roll(p,1,0);d=d/norm(d)[:,None]
 m=d+np.roll(d,-1,0)
 return p+(m[:,::-1]*[1,-1])*((np.ones(len(p))*h)/(d*m).sum(axis=1))[:,None]
def check(p,q):
 a=q[:,None];u=(np.roll(q,-1,0)-q)[:,None];b=a.transpose((1,0,2));v=u.transpose((1,0,2))
 def cr(a,b):return a[:,:,0]*b[:,:,1]-a[:,:,1]*b[:,:,0]
 f=cr(u,b-a);g=cr(u,b+v-a)
 cross=(f*g<-1e-10)
 dot=np.sum((np.roll(p,-1,0)-p)*(np.roll(q,-1,0)-q),axis=1)
 assert (dot>0).all(),(np.where(dot<=0)[0],p[dot<=0][:3])
 assert not (cross&cross.T).any(),np.where(cross&cross.T)[0][:8]
def shape(i):
 p,h=read(files[i])
 for _ in range(len(h)):
  old=h.copy()
  for j in [1,-1]:h=np.minimum(h,np.roll(h,j)+.55*norm(p-np.roll(p,j,0)))
  if (old==h).all():break
 for d in [.48,.86,h]:check(p,offset(p,d))
 return p,h
if __name__=='__main__':
 for i in files:
  try:
   p,h=shape(i);q=offset(p,h)
   c=sqrt(.5);d=q@np.array([[c,c],[-c,c]])
   print(i,len(q),h.min(),np.ptp(q,axis=0).round(2),d.min(axis=0).round(2),d.max(axis=0).round(2),np.ptp(d,axis=0).round(2))
  except Exception as e:print(i,e)
