from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID,TopAbs_FACE,TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.TopLoc import TopLoc_Location
from OCP.BRep import BRep_Tool
import numpy as np,json,base64
reader=STEPControl_Reader();reader.ReadFile('export/Alpine-C.step');reader.TransferRoots()
S=reader.OneShape()
def subs(p,t):
 it=TopExp_Explorer(p,t)
 while it.More():yield it.Current();it.Next()
def vol(p):
 g=GProp_GProps();BRepGProp.VolumeProperties_s(p,g);return g.Mass()
def box(p):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(p,b,False,False);return np.array(b.Get())
def tess(p):
 BRepMesh_IncrementalMesh(p,.045,False,.15,True)
 V=[];T=[]
 for f in subs(p,TopAbs_FACE):
  l=TopLoc_Location()
  t=BRep_Tool.Triangulation_s(TopoDS.Face_s(f),l)
  offset=len(V)-1
  for j in range(1,t.NbNodes()+1):V.append(t.Node(j).Transformed(l.Transformation()).Coord())
  for j in range(1,t.NbTriangles()+1):
   a,b,c=t.Triangle(j).Get()
   if f.Orientation()==TopAbs_REVERSED:b,c=c,b
   T.append([a+offset,b+offset,c+offset])
 return np.array(V,dtype='<f4'),np.array(T,dtype='<u2')
bodies=json.load(open('export/manifest.json'))
mesh={};output=[];bounds={}
for p in subs(S,TopAbs_SOLID):
 b=box(p)
 part=min(bodies,key=lambda obj:np.linalg.norm(b-obj['box']))
 diff=max(abs(b-part['box']));bodies.remove(part)
 print(part['name'], round(diff,2),round(vol(p)/part['volume'],4),'valid',BRepCheck_Analyzer(p).IsValid())
 mesh[part['name']]=p;bounds[part['name']]=b
 v,t=tess(p)
 output.append([part['name'],part['group'],part['box'],base64.b64encode(v.tobytes()).decode(),base64.b64encode(t.tobytes()).decode()])
assert not bodies
open('objects.json','w').write(json.dumps(output))
for i,(name,p) in enumerate(mesh.items()):
 for n,q in list(mesh.items())[:i]:
  a=bounds[name];b=bounds[n]
  if (a[:3]>=b[3:]-1e-6).any() or (b[:3]>=a[3:]-1e-6).any():continue
  c=BRepAlgoAPI_Common(p,q).Shape()
  if vol(c)>.0001:raise ValueError('interference',name,n,round(vol(c),5))
assert all(BRepCheck_Analyzer(p).IsValid() for p in mesh.values())
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
def checkdist(n,q):
 d=BRepExtrema_DistShapeShape(mesh[n],mesh[q]).Value()
 print(n,'to',q,round(d,4),'mm')
 return d
assert checkdist('L Cord return','L Fir A top slot')>8
assert checkdist('L Cord return','L Fir B bottom slot')>=1.99
assert checkdist('L Cord return','L Double cane')<1e-5
assert checkdist('Front cord','Load-bearing cane')<1e-5
assert checkdist('Seat','Load-bearing cane')<1e-5
assert checkdist('Seat','Backrest')<1e-5
assert checkdist('L Fir B bottom slot','L Double cane')<1e-5
