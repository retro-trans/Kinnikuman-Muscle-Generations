"""Fit localized PSP shell PNGs in place with a private ancillary padding chunk."""
from disc import files,read
from pathlib import Path
import struct,subprocess,io,zlib
from PIL import Image
root=Path('work/source')
mc='/PSP_GAME/USRDIR/assets/mc/'
keys=['/PSP_GAME/ICON0.PNG',mc+'icon0.png',mc+'Ms_Bg03.png']
def inspect_png(b):
 with Image.open(io.BytesIO(b)) as im:
  assert im.format=='PNG' and im.mode=='RGB'
  im.verify()
 with Image.open(io.BytesIO(b)) as im:
  im.load()
  return im.size,im.tobytes()
def generate():
 assert read(keys[0])==read(keys[1])
 for k in keys:
  (root/('check'+k.split('/')[-1].lower())).write_bytes(read(k))
 subprocess.run(['pwsh','-NoProfile','-File','tools/type_save.ps1'],check=True)
 edits=[]
 for k,name in zip(keys,['Icon','Icon','BG']):
  b=(root/('english'+name+'.png')).read_bytes()
  src=read(k)
  n=len(src)-len(b)-12
  assert n>=0 and b[-8:-4]==b'IEND'
  data=b'paDd'+bytes(n)
  payload=b[:-12]+struct.pack('>I',n)+data+struct.pack('>I',zlib.crc32(data))+b[-12:]
  assert len(payload)==len(src) and inspect_png(payload)==inspect_png(b)
  assert inspect_png(payload)[0]==inspect_png(src)[0] and src!=payload
  edits.append((files[k].extent_location()*2048,payload))
 return edits
if __name__=='__main__':
 from patch_codec import apply
 from disc import iso,members
 from hashlib import sha256
 out=Path('work/output')
 src=Path(iso).read_bytes()
 expected=bytearray(apply(src,(out/'KMG-0.1.30.xdelta').read_bytes()))
 for off,b in generate():
  print(off,len(b),inspect_png(b)[0])
  expected[off:off+len(b)]=b
 assert sha256(expected).hexdigest()=='8ca1ec103651adb7a611bba8ffc01c8a72a681d21e755c7f10559796892476c5'
 new=apply(src,(out/'KMG-0.1.32.xdelta').read_bytes())
 copies=[]
 for k,r in files.items():
  name='T_Help04.gim'
  if k.endswith('/'+name):
   offset,size=0,r.data_length
  elif '/all/FE' in k and k.endswith('.bin'):
   options=[(o,len(b)) for n,o,b in members(read(k)) if n==name]
   if not options:continue
   (offset,size),=options
  else:continue
  pos=r.extent_location()*2048+offset
  data=new[pos:pos+size]
  assert sha256(expected[pos:pos+size]).hexdigest()=='5b9cbb42a443f9391e8fea1310734d51257dc872fd68298e91d6519e20436e14'
  assert expected[pos:pos+size]!=data
  expected[pos:pos+size]=data
  copies.append(data)
  print(k,pos,size)
 assert len(copies)==2 and copies[0]==copies[1] and expected==new
