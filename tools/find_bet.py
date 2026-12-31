from debug import *
import re
d=Debug()
base=0x89a0000
data=d.read(base,0x36000)
end=0
for i in range(0,len(data),4):
 if i<end:continue
 z=data.find(b'\0',i,i+512)
 if z<i+2:continue
 for enc in ['cp932','utf8']:
  try:s=data[i:z].decode(enc)
  except UnicodeError:continue
  if any(ord(c)<32 and c not in '\n\r' for c in s):continue
  if re.search('[ぁ-ヿ一-龠Ａ-Ｚａ-ｚ０-９]',s):
   print(hex(base+i),enc,repr(s))
   end=z
   break
