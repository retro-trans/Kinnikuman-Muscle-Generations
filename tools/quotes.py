from gim import decode
from disc import *
from PIL import Image
import numpy as np
from pathlib import Path
import subprocess,base64,io,json,hashlib,sys
tops=[168,168,182,182,194,168,182,194,150,182,150,164,182,149,140,136,130,151,113,149,168,182,166]
def loose(n):return '/PSP_GAME/USRDIR/assets/fe/texture/'+n
def source(j):
 k=fed.replace('DAT',str(100+j))
 tiles=list(members(read(k)))
 assert len(tiles)==15
 return k,tiles
def sheet(tiles):
 return Image.fromarray(np.hstack([p[r] for _,_,b in tiles for r,p in [decode(b)]]))
def swizzle(raw):
 return raw.reshape(32,8,2,16).transpose(0,2,1,3).tobytes()
def patch(b,top,plane):
 r,p=decode(b)
 assert r.shape==(256,32) and swizzle(r)==b[128:8320] and p.tobytes()==b[8400:9424]
 assert np.all(p[:,3]==255)
 # Leave every palette index used by the upper illustration intact.
 new=r.copy()
 colors=p.copy()
 fixed=np.zeros(256,bool)
 fixed[r[:top]]=True
 lut=np.zeros(8,np.uint8)
 for i in [0,5,7,2,4,1,3,6]:
  if i not in plane:continue
  target=([0,0,0],[54,55,61],[102,104,109],[155,157,162],[207,208,212],[255]*3,[141,107,47],[255,199,65])[i]
  err=((colors[:,:3].astype(int)-target)**2).sum(axis=1)
  idx=err.argmin()
  if err[idx]>0 and not fixed.all():
   idx=np.where(fixed,999999,err).argmin()
   colors[idx,:3]=target
  lut[i]=idx
  fixed[idx]=True
 new[top:]=lut[plane]
 out=b[:128]+swizzle(new)+b[8320:8400]+colors.tobytes()+b[9424:]
 rr,pp=decode(out)
 assert len(out)==len(b) and np.array_equal(rr,new) and np.array_equal(pp,colors)
 assert np.array_equal(pp[rr[:top]],p[r[:top]])
 return out
def generate(preview=False):
 lines=Path('work/translation/en/quotes.txt').read_text(encoding='ascii').splitlines()
 fonts=json.loads(subprocess.check_output(['pwsh','-NoProfile','-File','tools/type_quotes.ps1']))
 assert len(lines)==len(fonts)==23
 records={}
 edits=[]
 for j,(line,font,top) in enumerate(zip(lines,fonts,tops,strict=True),1):
  speaker,*words=line.split('|')
  assert 0<font['width']<=460 and all(words) and 1<=len(words)<=5
  glyph=np.asarray(Image.open(io.BytesIO(base64.b64decode(font['glyphs']))))[:,:,0].astype(int)
  assert not glyph[:,[0,-1]].any()
  h=256-top
  y=(h-21-len(words)*16)//2
  assert y>=3
  plane=np.zeros((h,480),np.uint8)
  plane[:2]=7
  end=len(words)*16
  plane[y:y+end]=(glyph[:end]*5+127)//255
  plane[-21:-3]=np.select([glyph[101:119]>155,glyph[101:119]>45],[7,6],default=0)
  plane[-13,48:138]=plane[-13,342:432]=6
  k,t=source(j)
  new=[]
  for i,(n,o,b) in enumerate(t):
   out=patch(b,top,plane[:,32*i:32*i+32])
   new.append((n,o,out))
   assert read(loose(n))==b
   bases=[files[k].extent_location()*2048+o,files[loose(n)].extent_location()*2048]
   # Store only changed rows of swizzled pixels and the palette.
   for start,stop in [(128+top//8*256,8320),(8400,9424)]:
    if b[start:stop]!=out[start:stop]:edits.extend((base+start,out[start:stop]) for base in bases)
  records[f'Q{j:02d}']=dict(speaker=speaker,lines=words,archive=k,loose_files=[loose(n) for n,o,b in t],source_sha256=hashlib.sha256(read(k)).hexdigest(),top=top,width=font['width'],result_sha256=hashlib.sha256(b''.join(b for n,o,b in new)).hexdigest())
  if preview:
   sheet(t).save(f'work/source/ws{j}.png')
   sheet(new).save(f'work/source/q{j}.png')
 print('Quotes',len(records),'tiles',len(records)*15,'edit bytes',sum(len(b) for _,b in edits))
 return edits,records
def verify(f,records):
 for row in records.values():
  r=files[row['archive']]
  f.seek(r.extent_location()*2048)
  t=list(members(f.read(r.data_length)))
  for n,o,b in t:
   r=files[loose(n)]
   f.seek(r.extent_location()*2048)
   assert f.read(r.data_length)==b
  assert len(t)==15 and hashlib.sha256(b''.join(b for n,o,b in t)).hexdigest()==row['result_sha256']
if __name__=='__main__':generate('--preview' in sys.argv)
