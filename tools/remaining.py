"""Report remaining character strings from an overlay-enabled game session."""
from debug import *
import re
d=Debug()
assert d.call('game.status')['game']['id']=='ULJS00046'
base=0x89a0000
data=d.read(base,0x36000)
res={}
end=0
for at in range(0,len(data),4):
 if at<end:continue
 z=data.find(bytes(1),at,at+512)
 if z<at+2:continue
 for enc in ('cp932','utf8'):
  try:s=data[at:z].decode(enc)
  except UnicodeError:continue
  if any(ord(c)<32 and c not in '\n\r' for c in s):continue
  if re.search('[ぁ-ヿ一-龠Ａ-Ｚａ-ｚ０-９]',s):
   res[hex(base+at)]=s
   end=z
   break
print(len(res))
for a,s in res.items():
 if int(a,16)>0x89a4db0 and int(a,16)<0x89d0000:print(a,s)
if '--write' in sys.argv:(ROOT/'work/source/remaining.json').write_text(json.dumps(res,ensure_ascii=False),encoding='utf8')
