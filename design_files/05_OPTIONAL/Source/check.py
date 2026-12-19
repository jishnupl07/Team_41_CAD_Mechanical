from pathlib import Path
from collections import Counter
import struct,ezdxf,csv
for f in Path('Trial41').rglob('*.dxf'):
 doc=ezdxf.readfile(f);assert doc.units==4 and not doc.audit().errors
 for e in doc.modelspace():assert e.dxftype()=='CIRCLE' or e.closed
 print(f,'closed paths')
for f in Path('Trial41').rglob('*.stl'):
 raw=f.read_bytes();e=Counter()
 n=struct.unpack_from('<I',raw,80)[0];assert len(raw)==84+n*50
 for i in range(n):
  p=[struct.unpack_from('<3f',raw,84+i*50+12+k*12) for k in range(3)]
  for a,b in zip(p,p[1:]+p[:1]):e[tuple(sorted((a,b)))]+=1
 if set(e.values())!={2}:print('mesh issues',f,Counter(e.values()))
print('meshes',len(list(Path('Trial41').rglob('*.stl'))))
