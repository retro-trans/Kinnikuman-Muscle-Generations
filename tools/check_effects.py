"""Compare 0.1.33 against a reconstructed 0.1.32 and check uploaded texture pixels."""
from info_gim import *
from prepare import apply,ROOT,OUT,sha,TARGET
from effect_labels import arrows,labels
from hashlib import sha256
import sys
new=OUT/'KMG-0.1.36.iso'
assert sha(new)==TARGET
old=bytearray(apply(open(iso,'rb').read(),(OUT/'KMG-0.1.32.xdelta').read_bytes()))
assert sha256(old).hexdigest()=='410425e3e31b830fd8d65f61e83bff4c1ae7568c21e6088bc26322e4aa6f80b0'
buf=new.read_bytes()
atlas=Image.new('RGB',(600,810),'#45424b')
d=ImageDraw.Draw(atlas)
count=0
if '--ram' in sys.argv:
 from debug import Debug
 client=Debug()
 assert client.call('game.status')['game']['id']=='ULJS00046'
 ram=client.read(0x08800000,0x1800000)
for n,entries in labels.items():
 k='/PSP_GAME/USRDIR/assets/effect/'+n
 pos=files[k].extent_location()*2048
 sl=slice(pos,pos+files[k].data_length)
 found=[]
 for j,(a,b) in enumerate(zip(pictures(bytes(old[sl])),pictures(buf[sl]),strict=True)):
  o,p,r,pal=a
  u,v,t,colors=b
  assert o==u and p==v and np.array_equal(pal,colors) and r.shape==t.shape
  assert (not np.array_equal(r,t))==(str(j) in entries)
  if str(j) not in entries:continue
  if n=='c_00.gim':assert np.array_equal(r[:,arrows[j]:],t[:,arrows[j]:])
  h,w=t.shape
  s=slice(pos+o,pos+o+w*h)
  border=max(pal[t,3][[0,-1]].max(),pal[t,3][:,[0,-1]].max())
  assert border==0,(n,j,border)
  old[s]=buf[s]
  x=count%4*150
  y=count//4*135
  im=Image.fromarray(pal[t])
  im.thumbnail((145,113))
  atlas.paste(im,(x+(150-im.width)//2,y+17),im)
  d.text((x,y),n[:-4]+' '+str(j)+' '+entries[str(j)])
  count+=1
  if '--ram' in sys.argv:
   at=ram.find(t.tobytes())
   if at<0:at=ram.find(buf[s])
   if at>=0:found.append((j,hex(0x08800000+at)))
 if '--ram' in sys.argv:print(n,found)
assert count==22 and old==buf
atlas.save(ROOT/'work/ui/KMG-0.1.36/effect-proof.png')
print(count,'frames. All other bytes identical.')

