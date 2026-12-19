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
reader=STEPControl_Reader();reader.ReadFile('export/Alpine-E.step');reader.TransferRoots()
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
assert checkdist('Seat','Center boom')<1e-5
assert checkdist('Seat','Backrest')<1e-5
assert checkdist('L Fir B bottom slot','L Double cane')<1e-5
for k in ('Near','Far'):
 for n in ('Seat','Head and torso',k+' ski'):
  assert checkdist(k+' leg',n)<1e-5
for n in ('Seat','Backrest'):assert checkdist('Head and torso',n)<1e-5
mass=0;mom=np.zeros(3)
for name,group,*_ in output:
 if group!='chair':continue
 p=mesh[name];g=GProp_GProps();BRepGProp.VolumeProperties_s(p,g)
 r=np.array(g.CentreOfMass().Coord())-[0,-72,0]
 print(name,round(g.Mass()),np.round(r,2))
 mom+=r*g.Mass();mass+=g.Mass()
print('Uniform-density assembly, volume in mm^3',round(mass),'CG relative to rope centerline X/Y and absolute Z',np.round(mom/mass,3))
assert abs(mom[0]/mass)<1 and abs(mom[1]/mass)<1
for k in ('Near','Far'):
 assert checkdist(k+' leg','Seat')<1e-5
 assert checkdist(k+' leg','Center boom')>0.1
# Closest approach at the right end where both forward ski tips reach the tower.
from OCP.gp import gp_Trsf, gp_Vec
from alpine import SAG, HALF
import math
dz=SAG*(1-math.sqrt(1-120**2/((HALF-10)**2+SAG**2)))
tf=gp_Trsf();tf.SetTranslation(gp_Vec(120,0,dz))
for label in ('Near ski','Far ski'):
 p=mesh[label].Moved(TopLoc_Location(tf))
 d=BRepExtrema_DistShapeShape(p,mesh['R Fir B bottom slot']).Value()
 print(label,'distance to right tree B at X = 120 mm',round(d,2),'mm')
 assert d>0
# Assembly trial before threading. Lift vertically then try translating along the bar.
def shift(shape,x=0,y=0,z=0):
 tf=gp_Trsf();tf.SetTranslation(gp_Vec(x,y,z))
 return shape.Moved(TopLoc_Location(tf))
def overlap(p,q):
 result=BRepAlgoAPI_Common(p,q)
 assert result.IsDone()
 return abs(vol(result.Shape()))
for side in ('L','R'):
 key=mesh[side+' Double cane'];cup=mesh[side+' Fir B bottom slot']
 for y in (0,-1.49,1.49):
  for lift in (0,1,3,6,9,12,15):
   assert overlap(shift(key,y=y,z=lift),cup)<1e-4
 for y in (-2,2):
  assert overlap(shift(key,y=y),cup)>1
 print(side,'key clears during insertion at 0 and +/-1.49 mm lateral offset. +/-2 mm blocked when seated.')
from alpine import INNER, SX, TANGENT
assert abs((SX-13)-INNER-9)<1e-6 and abs(SX-13-TANGENT-3)<1e-6
cane=mesh['Center boom']
for x in (0,-2.99):
 assert overlap(shift(mesh['Seat'],x=x),cane)<1.e-4
assert overlap(shift(mesh['Seat'],x=-4),cane)>0.01
print('Seat clears with 2.99 mm shift toward bend. At 4 mm the radius interferes as expected.')
assert checkdist('Load-bearing cane','Center boom')<1e-5
for z in (0,1,3,6,9,12,14):
 assert overlap(shift(cane,z=z),mesh['Load-bearing cane'])<1e-5
assert overlap(shift(cane,z=-1),mesh['Load-bearing cane'])>1
print('Gravity seats the cross-lap. Raise boom 14 mm to separate before mounting rider.')
