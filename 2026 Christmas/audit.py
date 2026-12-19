from pathlib import Path
import math
for file in sorted(Path('export').glob('*.dxf')):
 s=file.read_text().splitlines();tags=list(zip(s[::2],s[1::2]))
 assert ('70','4') in tags
 loops=[i for i,t in enumerate(tags) if t==('0','LWPOLYLINE')]
 assert len(loops)==(2 if file.name[:2] in ['04','05','06','07'] else 1)
 for i in loops:
  j=next(k for k in range(i+1,len(tags)) if tags[k][0]=='0')
  tags1=tags[i:j];n=int(dict(tags1)['90'])
  assert ('70','1') in tags1 and n==sum(a=='10' for a,b in tags1)==sum(a=='20' for a,b in tags1)==sum(a=='42' for a,b in tags1)
  assert all(math.isfinite(float(b)) for a,b in tags1 if a in ('10','20','42'))
 print(file.name,len(loops),'closed profiles')
