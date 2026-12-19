"""Project the seated, partly lifted and exploded CAD meshes for the joint guide."""
import json
from pathlib import Path
import base64,numpy as np
source=Path('drawing.py').read_text().split('import sys')[0]
exec(source.replace('W=1440;H=1530','W=1410;H=910'))
source_items=[r for r in items if r[0].startswith('L ') and r[1] in ('firA','firB','base')]
txt(42,56,'Tree joint',36,ink,700)
txt(1364,53,'REV I   /   PANEL B LIFTS VERTICALLY',19,green,700,'end')
line(44,85,1364,85)
for x in [470,940]:line(x,114,x,866,'#c2d2d1')
for j,lift in enumerate([0,170,340]):
 items=[]
 for name,group,box,V,F in source_items:
  data=np.frombuffer(base64.b64decode(V),'<f4').reshape(-1,3).copy()
  if group=='firB':data[:,2]+=lift
  items.append((name,group,box,base64.b64encode(data.tobytes()).decode(),F))
 x=235+j*470
 top=max(300,288+lift)
 height=top*cos(.28)+150*sin(.28)+52
 view(7,x-205,160,410,637,[-230,0,top/2],min(410/196,637/height),.70,.28)
 txt(x,143,['Seated','Halfway','Separated'][j],25,green,700,'middle')
 txt(x,849,['Both feet sit on the base','17 cm lift','34 cm lift   /   4.8 cm gap'][j],21,ink,500,'middle')
s.append('</svg>')
Path('Joint-I.svg').write_text(''.join(s))
