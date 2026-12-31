from debug import *
from tables import pack,struct
def preview(ids,write):
 d=Debug()
 assert d.call('game.status')['game']['id']=='ULJS00046'
 a=0x981d040
 src=pack(json.loads((ROOT/'work/translation/en/profiles.en.json').read_text()))
 src=bytearray(src)
 for k in range(0,208,4):
  off=struct.unpack_from('<I',src,k)[0]
  for p in [k,*range(off,off+36,4)]:
   struct.pack_into('<I',src,p,a+struct.unpack_from('<I',src,p)[0])
 src=bytes(src)
 assert d.read(a,len(src))==src
 for j in ids:
  assert 1<=j<=51
  print(j,src[j*4:j*4+4].hex(),flush=True)
  if not write:continue
  try:
   d.write(a+4,src[j*4:j*4+4]*51)
   d.press('right')
   time.sleep(1.15)
   d.shot(f'preview{j:02d}')
  finally:
   d.write(a+4,src[4:208])
   assert d.read(a,208)==src[:208]
if __name__=='__main__':preview([int(i) for i in sys.argv[1:] if i.isdigit()],'--write' in sys.argv)


