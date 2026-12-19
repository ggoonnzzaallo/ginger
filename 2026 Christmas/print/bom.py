from place import *
import csv
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as col
names=['Round snow base','Tree A   /   top slot','Tree B   /   bottom slot','Double-cane crossbar','Slotted seat','Head and torso','Ski','Chair hook and shelf','Bent leg','Sleigh backrest']
qty=[2,2,2,2,2,2,4,2,4,2]
plate={t[0]:j for j,L in enumerate(layouts,1) for t in L}
rows=[]
for i,f in files.items():
 p,_=shape(i);x,y=np.ptp(p,axis=0)/10
 rows.append([f'{i:02}',names[i-1],plate[i],1,qty[i-1],round(x,2),round(y,2)])
assert len(rows)==10 and sum(qty)==24
with open('Alpine-I-BOM.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['ID','Part','Plate','Print cutters','Cut cookies','Width (cm)','Height (cm)']);w.writerows(rows)
c=Canvas('Alpine-I-BOM.pdf',pagesize=(612,792));c.setTitle('Alpine Express | Print and bake checklist')
ink='#15363b';green='#086957';red='#a53822';mut='#446066';white='#ffffff'
def rect(x,y,w,h,color,r=0):
 c.setFillColor(col(color));c.roundRect(x,792-y-h,w,h,r,stroke=0,fill=1)
def txt(x,y,t,size=10,color=ink,b=False,right=False):
 c.setFont('Helvetica-Bold' if b else 'Helvetica',size);c.setFillColor(col(color));(c.drawRightString if right else c.drawString)(x,792-y,t)
rect(0,0,612,8,green)
txt(34,34,'ALPINE EXPRESS    /    CHRISTMAS 2026',10,green,True);txt(578,34,'REV I     /     P1S',10,mut,True,True)
txt(34,69,'Print & bake checklist',26,ink,True);txt(578,67,'10 cutters    /    24 cookies',13,red,True,True)
txt(34,91,'Print each plate once. Clear the bed between jobs. Turn the cutters over to use the thin edge.',11)
for j,L in enumerate(layouts):
 x=34+j*185;rect(x,107,174,163,'#eaf3f0',7);txt(x+12,126,'PLATE  0'+str(j+1),10,green,True)
 txt(x+162,126,str(len(L))+' cutters',10,mut,False,True)
 for t in L:
  p,h=placed(*t)
  for path,color in [(offset(p,h),green),(p,'#eaf3f0')]:
   poly=c.beginPath()
   for k,(u,v) in enumerate(path):
    (poly.lineTo if k else poly.moveTo)(x+23+.5*v,792-262+.5*u)
   poly.close();c.setFillColor(col(color));c.setStrokeColor(col(green));c.setLineWidth(.36);c.drawPath(poly,fill=1,stroke=1)
txt(34,292,'P1S    /    PLA Basic    /    0.4 mm nozzle    /    0.20 mm layers    /    Textured PEI    /    100% scale',10,green,True)
rect(34,308,544,24,ink,3)
for x,t in zip([43,77,260,322,390,436,488],['ID','Cookie','Plate','Size in cm','Print','Cut','Baked']):txt(x,324,t,10,white,True)
for j,row in enumerate(sorted(rows,key=lambda r:r[2])):
 idx,name,pl,pr,q,w,h=row;y=332+25*j
 if j%2==0:rect(34,y,544,25,'#f1f6f4')
 for k,(x,t) in enumerate(zip([43,77,270,314,400,443],[idx,name,str(pl),f'{w:.1f} x {h:.1f}',str(pr),str(q)])):
  txt(x,y+16,t,10 if k!=5 else 12,red if k==5 else ink,k in (1,5))
 for a in range(q):
  c.setStrokeColor(col(green));c.setLineWidth(.8);c.rect(489+a*19,792-y-17,10,10,fill=0,stroke=1)
rect(34,582,544,26,'#dcece7');txt(77,599,'TOTAL',10,green,True);txt(397,599,'10',11,green,True);txt(440,599,'24',12,red,True)
txt(34,636,'Before you bake',14,ink,True)
for j,line in enumerate(['Aim for 8 mm baked thickness. Test one piece first. Keep slots 12 mm wide and trim them while warm.',
 'Keep PLA off the food. Press through intact food wrap, remove it and finish the cuts with a kitchen knife.',
 'Optional spares for breakage go beyond the 24 above. Start with one hook, one crossbar and two skis.']):
 txt(34,655+15*j,line,10)
txt(34,713,'For assembly',14,ink,True)
for j,line in enumerate(['Use stiff royal icing, a rigid serving board at least 65 x 25 cm and one 1.5 m length of 2 mm kitchen twine.',
 'Set tree centers 46 cm apart. Ice both bases to the board and let them harden before hanging the chairs.',
 'Keep the cord slack. Reverse before the fixed curls, which block a full lap. Remove the cord before serving.']):
 txt(34,732+j*15,line,10)
c.save()
