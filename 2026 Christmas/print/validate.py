"""Audit both the combined 3MF and the three standalones at print resolution."""
import xml.etree.ElementTree as ET
from make import *
for n in range(4):
 with zipfile.ZipFile('Alpine-I-P'+(str(n) if n else '1S')+'.3mf') as z:
  root=ET.fromstring(z.read('3D/3dmodel.model'))
  for obj,item in zip(root.findall('.//{*}object'),root.findall('.//{*}item'),strict=True):
   i=int(obj.get('name')[-1]);L=layouts[i-1];assert not n or i==n
   x,y,z0=map(float,item.get('transform').split()[-3:])
   if not n:x-=307.2*((i-1)%2);y+=307.2*((i-1)//2)
   v=np.array([[float(t.get(k)) for k in ('x','y','z')] for t in obj.findall('.//{*}vertex')])+[x,y,z0]
   f=np.array([[int(t.get(k)) for k in ('v1','v2','v3')] for t in obj.findall('.//{*}triangle')]);T=v[f]
   data=np.vstack([np.fromfile('stl/'+files[a[0]].stem+'.stl',offset=84,dtype=[('n','<3f4'),('v','<3,3f4'),('attr','<u2')])['v'] for a in L])
   assert np.max(np.abs(data-T))<.00002
   assert v[:,:2].min()>3 and v[:,:2].max()<253
   assert np.all((v[:,0]>21)|(v[:,1]>31))
   for layer in range(66):
    h=.1+layer*.2
    edges=[]
    for a in range(3):
     b=(a+1)%3
     mask=(T[:,a,2]<h)!=(T[:,b,2]<h)
     edges.extend(zip(np.flatnonzero(mask),map(tuple,np.sort(f[mask][:,[a,b]],axis=1))))
    meshmap=collections.defaultdict(list)
    for tr,e in edges:meshmap[e].append(tr);meshmap[tr].append(e)
    assert meshmap and all(len(es)==2 for es in meshmap.values())
    loops=0
    while meshmap:
     loops+=1;queue=[next(iter(meshmap))]
     while queue:queue.extend(meshmap.pop(queue.pop(),[]))
    assert loops==len(L)*2
   print(n,i,len(L),'cutters, 66 layer sections OK, matches STL')
