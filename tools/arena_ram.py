from arena_tga import *
from debug import Debug,ROOT
import sys
d=Debug()
buf=d.read(0x08800000,0x1800000)
matches=[]
with open(ROOT/'work/output/KMG-0.1.36.iso','rb') as f:
 for k,a,b in pics():
  f.seek(files[k].extent_location()*2048+a)
  out=f.read(len(b))
  if out==b:continue
  w,h=struct.unpack_from('<HH',b,12)
  raw=np.frombuffer(out[-w*h:],np.uint8).reshape(h,w)[::-1].tobytes()
  i=buf.find(raw)
  if i>=0:
   matches.append(k)
   print(k,hex(i+0x08800000))
assert matches

