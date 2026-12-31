from disc import *
import re
from collections import Counter
b=read('/PSP_GAME/USRDIR/assets/niku_op.pmf')
spans=[]
buf=bytearray()
pts=[]
for i in range(2048,len(b),2048):
 p=i+14
 while p<i+2048:
  assert b[p:p+3]==b'\0\0\1',hex(p)
  end=p+6+int.from_bytes(b[p+4:p+6],'big')
  if b[p+3]==224:
   if b[p+7]&128:pts.append((len(buf),p,b[p+9:p+14].hex()))
   spans.append((p+9+b[p+8],end))
   buf.extend(b[p+9+b[p+8]:end])
  p=end
nals=[(m.start(),m[1][0]&31) for m in re.finditer(b'\0\0\0?\1(.)',buf,re.S)]
import bisect
frames=[p for p,t in nals if t==9]
def ticks(s):
 a,b,c,d,e=bytes.fromhex(s)
 return ((a&14)<<29)+(b<<22)+((c&254)<<14)+(d<<7)+(e>>1)
intervals=[(bisect.bisect_left(frames,x),x) for x,p,s in pts]+[(len(frames),len(buf))]
gops=[bisect.bisect_right(frames,x)-1 for x,t in nals if t==7]+[len(frames)]
assert all((i,frames[i]) in intervals for i in gops[:-1])
