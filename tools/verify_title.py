"""Verify English sign pixels, palette stability and copies in front-end archives."""
from hud import *
from title_screen import letters
from collections import defaultdict
import json
out=Path('work/output/KMG-0.1.36.iso')
root=Path('work/ui')/out.stem
target={f'tt_{j:02}.gim' for j in range(1,16)}|shop_labels.names
copies=defaultdict(list)
names=sorted(target)
tiles=[]
with out.open('rb') as f:
 def get(k):
  f.seek(files[k].extent_location()*2048)
  return f.read(files[k].data_length)
 for k in files:
  if '/all/FE' not in k or not k.endswith('.bin'):continue
  for n,o,b in members(get(k)):
   if n in target:copies[n].append((k,b))
 for name in names:
  k,=[k for k in files if k.endswith('/'+name)]
  src=read(k)
  new=get(k)
  assert len(src)==len(new) and src!=new
  assert copies[name] and all(b==new for archive,b in copies[name]),name
  (a,p,r,pal),=pictures(src)
  (aa,pp,rr,pal2),=pictures(new)
  assert (a,p)==(aa,pp) and np.array_equal(pal,pal2)
  if name.startswith('tt_'):
   x=len(tiles)*32
   untouched=letters()[:,x:x+32,3]==0
   assert np.array_equal(r[untouched],rr[untouched])
   tiles.append(pal[rr])
  else:
   unchanged=np.ones_like(r,dtype=bool)
   for n,x,y,w,h,*_ in shop_labels.entries:
    if n==name:unchanged[y:y+h,x:x+w]=False
   assert np.array_equal(r[unchanged],rr[unchanged])
   Image.fromarray(pal[rr]).save(root/(name+'.png'))
  print(name,len(copies[name]),int((r!=rr).sum()))
  assert glyphs(name,src,False)==new
 assert len(tiles)==15
 im=Image.fromarray(np.hstack(tiles))
 im.save(root/'TitleTexture.png')
 print('verified',len(target),sum(map(len,copies.values())))
