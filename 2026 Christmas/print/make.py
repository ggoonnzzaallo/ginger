from place import *
import json,os
def mesh(p,h):
 sections=[(0,0),(h,0),(h,1.4),(.86,2.8),(.86,11.2),(.48,12),(.48,13.2),(0,13.2)]
 V=np.vstack([np.c_[offset(p,w),np.full(len(p),z)] for w,z in sections]).round(5)
 a=np.arange(len(V));b=(a//len(p))*len(p)+(a+1)%len(p);c=(b+len(p))%len(V);d=(a+len(p))%len(V)
 F=np.vstack([np.c_[a,b,c],np.c_[a,c,d]])
 tri=V[F]
 e=collections.Counter((x,y) for face in F for x,y in zip(face,np.roll(face,1)))
 assert len(np.unique(V,axis=0))==len(V) and all(n==1 and e[y,x]==1 for (x,y),n in e.items())
 assert norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])).min()>1e-6
 volume=np.linalg.det(tri).sum()/6
 assert volume>0
 for z in np.arange(.1,13.2,.2):
  if z<1.4:w=h
  elif z<2.8:w=h+(.86-h)*(z-1.4)/1.4
  elif z<11.2:w=.86
  else:w=max(.48,.86-.38*(z-11.2)/.8)
  if z<.2 or 1.4<z<2.8 or 11.1<z<12.2:check(p,offset(p,w))
 return V,F
def stl(f,t):
 n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);n/=norm(n)[:,None]
 with f.open('wb') as g:
  g.write(bytes(80)+struct.pack('<I',len(t)))
  for x,y in zip(n,t):g.write(struct.pack('<12fH',*x,*y.flatten(),0))
def config():
 return json.loads(Path('P1S.json').read_text())
def project(plates,name):
 xml=['<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021"><metadata name="Application">BambuStudio-02.09.02.65</metadata><metadata name="BambuStudio:3mfVersion">1</metadata><resources>']
 cfg=['<?xml version="1.0" encoding="UTF-8"?><config>'];pl=[];build=[]
 for j,(n,V,F) in enumerate(plates):
  k=j+1;title='Alpine-I-P'+str(n)
  shift=(V.min(0)+V.max(0))/2
  x,y,z=shift;x+=307.2*(j%2);y-=307.2*(j//2)
  xml.append(f'<object id="{k}" type="model" name="{title}"><mesh><vertices>')
  xml.extend('<vertex x="%.5f" y="%.5f" z="%.5f"/>'%tuple(v) for v in V-shift)
  xml.append('</vertices><triangles>')
  xml.extend('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(f) for f in F)
  xml.append('</triangles></mesh></object>')
  build.append(f'<item objectid="{k}" transform="1 0 0 0 1 0 0 0 1 {x:.6f} {y:.6f} {z:.6f}" printable="1"/>')
  cfg.append(f'<object id="{k}"><metadata key="name" value="{title}"/><metadata key="extruder" value="1"/><metadata face_count="{len(F)}"/><part id="{k}" subtype="normal_part"><metadata key="name" value="{title}"/><metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/><mesh_stat face_count="{len(F)}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/></part></object>')
  pl.append(f'<plate><metadata key="plater_id" value="{k}"/><metadata key="plater_name" value="{title}"/><metadata key="locked" value="false"/><model_instance><metadata key="object_id" value="{k}"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="{k}"/></model_instance></plate>')
 with zipfile.ZipFile(name,'w',8) as out:
  out.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
  out.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  out.writestr('3D/3dmodel.model','\n'.join(xml+['</resources><build>']+build+['</build></model>']))
  out.writestr('Metadata/model_settings.config','\n'.join(cfg+pl+['</config>']))
  out.writestr('Metadata/slice_info.config','<config><header><header_item key="X-BBL-Client-Type" value="slicer"/><header_item key="X-BBL-Client-Version" value="02.09.02.65"/></header></config>')
  out.writestr('Metadata/project_settings.config',json.dumps(config(),indent=2))
if __name__=='__main__':
 Path('stl').mkdir(exist_ok=True);plates=[]
 assert sorted(t[0] for l in layouts for t in l)==list(range(1,11))
 for num,layout in enumerate(layouts,1):
  vs=[];fs=[];qs=[]
  for t in layout:
   p,h=placed(*t);q=offset(p,h)
   assert (q>3).all() and (q<253).all() and ((q[:,0]>21)|(q[:,1]>31)).all()
   for other in qs:assert min(gap(q,other),gap(other,q))>8
   qs.append(q)
   v,f=mesh(p,h)
   # Mirror across the bed diagonal. Turning the cutter over restores DXF handedness.
   v=v[:,[1,0,2]];f=f[:,[0,2,1]]
   assert ((v[:,0]>21)|(v[:,1]>31)).all()
   stl(Path('stl')/(files[t[0]].stem+'.stl'),v[f])
   fs.append(f+sum(map(len,vs)));vs.append(v)
  V,F=np.vstack(vs),np.vstack(fs)
  print(num,len(V),len(F),round(np.linalg.det(V[F]).sum()/6000*1.24,2),'g')
  plates.append((num,V,F))
  project(plates[-1:],f'Alpine-I-P{num}.3mf')
 project(plates,'Alpine-I-P1S.3mf')
