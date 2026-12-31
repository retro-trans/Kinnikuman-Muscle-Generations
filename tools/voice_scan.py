from debug import *
from disc import *
d=Debug()
base=0x8800000
data=d.read(base,0x1800000)
for k in sorted(files):
 if not k.endswith('.at3') or '/bgm/' in k:continue
 b=read(k)
 for offset in [32,256,2048]:
  where=data.find(b[offset:offset+96])
  if where>=0:
   print(k.split('/')[-1],hex(where-offset+base),offset)
   break
