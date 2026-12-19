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
reader=STEPControl_Reader();reader.ReadFile('export/Alpine-I.step');reader.TransferRoots()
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
assert checkdist('L Cord return','L Fir A top slot')>1
assert checkdist('L Cord return','L Fir B bottom slot')>=1.99
assert checkdist('Front cord','L Double cane')<1e-5
assert checkdist('Front cord','Load-bearing cane')<1e-5
assert checkdist('Seat','Load-bearing cane')<1e-5
assert checkdist('Seat','Backrest')<1e-5
assert checkdist('L Fir B bottom slot','L Double cane')<1e-5
for k in ('Near','Far'):
 for n in ('Seat','Head and torso',k+' ski'):
  assert checkdist(k+' leg',n)<1e-5
for n in ('Seat','Backrest'):assert checkdist('Head and torso',n)<1e-5
from alpine import PARK, DROP, T
assert checkdist('Rear cord','Return Load-bearing cane')<1e-5
assert checkdist('Rear cord','R Double cane')<1e-5
assert len(mesh)==28
for n in list(mesh):
 if n.startswith('Return '):
  assert abs(vol(mesh[n])-vol(mesh[n[7:]]))<1e-5
mass=0;mom=np.zeros(3)
for name,group,*_ in output:
 if group!='chair':continue
 p=mesh[name];g=GProp_GProps();BRepGProp.VolumeProperties_s(p,g)
 r=np.array(g.CentreOfMass().Coord())-[PARK,-72,0]
 print(name,round(g.Mass()),np.round(r,2))
 mom+=r*g.Mass();mass+=g.Mass()
print('Uniform-density assembly, volume in mm^3',round(mass),'CG relative to rope centerline X/Y and absolute Z',np.round(mom/mass,3))
from alpine import T
if T==8:assert max(abs(mom[:2]/mass))<0.25
for k in ('Near','Far'):
 assert checkdist(k+' leg','Seat')<1e-5
 assert checkdist(k+' leg','Load-bearing cane')>0.1
# Closest approach at the right end where both forward ski tips reach the tower.
from OCP.gp import gp_Trsf, gp_Vec
from alpine import SAG, HALF
import math
dz=DROP-SAG*math.sqrt(1-140**2/((HALF-6-T/2)**2+SAG**2))
tf=gp_Trsf();tf.SetTranslation(gp_Vec(140-PARK,0,dz))
for label in ('Near ski','Far ski'):
 p=mesh[label].Moved(TopLoc_Location(tf))
 d=BRepExtrema_DistShapeShape(p,mesh['R Fir B bottom slot']).Value()
 print(label,'distance to right tree B at X = 140 mm',round(d,2),'mm')
 assert d>0
# Assembly trial before threading. Lift vertically then try translating along the bar.
def shift(shape,x=0,y=0,z=0):
 tf=gp_Trsf();tf.SetTranslation(gp_Vec(x,y,z))
 return shape.Moved(TopLoc_Location(tf))
def overlap(p,q):
 result=BRepAlgoAPI_Common(p,q)
 assert result.IsDone()
 return abs(vol(result.Shape()))
from alpine import T,SLOT,SY,TANGENT
for side in ('L','R'):
 key=mesh[side+' Double cane'];cup=mesh[side+' Fir B bottom slot'];fork=mesh[side+' Fir A top slot']
 for fixed,axis,limit in ((cup,'y',2),(fork,'x',(SLOT-T)/2)):
  for d in (0,-limit+.01,limit-.01):
   for lift in (0,3,8,12,19,26):
    assert overlap(shift(key,**{axis:d},z=lift),fixed)<1e-4
  for d in (limit+.5,-limit-.5):
   assert overlap(shift(key,**{axis:d}),fixed)>1
  print(side,'bar drops in along Z and is captured along',axis,'with',limit,'mm per side.')
assert abs(TANGENT-(27+SY)-3)<1e-6
cane=mesh['Load-bearing cane']
assert overlap(shift(mesh['Seat'],y=2.99),cane)<1.e-4
assert overlap(shift(mesh['Seat'],y=4),cane)>0.01
print('3 mm extra flat before the R6 bend.')
for side in ('Near','Far'):
 leg=mesh[side+' leg']
 for dz in (0,1,4,8,12,16,21):
  assert overlap(shift(leg,z=dz),mesh['Seat'])<1e-4
 for yy in (-1,1):
  assert overlap(shift(leg,y=yy*((SLOT-T)/2+.5)),mesh['Seat'])>1e-3
 print(side,'shin fits by vertical insertion and locates laterally.')
 assert checkdist(side+' ski','Load-bearing cane')>.1
assert checkdist('Head and torso','Load-bearing cane')>2

print('Uniced hanging volume per pair in cm^3',round(mass/500,2))
print('Estimated volume change per chair vs F in percent',round((mass/86660-1)*100,1))
# Exact OCCT inertial properties for the static hanging and tipping checks.
values={}
for n,p in mesh.items():
 g=GProp_GProps();BRepGProp.VolumeProperties_s(p,g)
 values[n]=[g.Mass(),*g.CentreOfMass().Coord()]
with open('moments.json','w') as f:json.dump(values,f,indent=1)
# Same vertical path as the interactive Tree joint view, with the bar off.
for side in ('L','R'):
 a=mesh[side+' Fir A top slot']; b=mesh[side+' Fir B bottom slot']
 assert checkdist(side+' Fir A top slot',side+' Snow base')<1e-5
 assert checkdist(side+' Fir B bottom slot',side+' Snow base')<1e-5
 for lift in (0,1,4,20,50,85,120,155,190,225,260,292,320,340):
  assert overlap(a,shift(b,z=lift))<1e-4
 assert abs(box(shift(b,z=340))[2]-box(a)[5]-48)<1e-5
 print(side,'panels clear throughout 14 sampled vertical offsets. Full lift gives 48 mm air gap.')
