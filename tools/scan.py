from debug import *
import re
d=Debug()
base=0x08800000
data=d.read(base,0x260000)
for m in re.finditer(rb'[^\0]{4,}\0',data):
 try:s=m[0][:-1].decode('cp932')
 except UnicodeError:continue
 if re.search('[ぁ-ヿ]{2}',s) and s.isprintable():
  print(hex(base+m.start()),s)
