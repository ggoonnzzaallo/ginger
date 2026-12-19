from cutters import *
from PIL import Image,ImageDraw
def placed(i,x,y,a):
 p,h=shape(i);a=radians(a);p=p@np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])
 q=offset(p,h);d=np.array([x,y])-(q.min(0)+q.max(0))/2
 return p+d,h
layouts=[[(2,128,128,45.48),(5,47,51,0),(9,214,201,0),(7,190,237,0)],[(3,128,128,45.27),(6,52,62,0),(10,193,216,0)],[(1,128,91,0),(4,128,210,0),(8,122,91,0)]]
def gap(p,q):
 a=p[:,None,:];b=q[None,:,:];d=np.roll(b,1,axis=1)-b
 s=np.clip(((a-b)*d).sum(axis=2)/(d*d).sum(axis=2),0,1)
 return norm(a-b-s[:,:,None]*d).min()
