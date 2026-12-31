"""Inventory each installed GIM frame and compare loose and packed image copies."""
from info_gim import *
from prepare import ROOT,OUT,BUILD,TARGET,sha
import hashlib,json,re,collections
iso_path=OUT/(BUILD+'.iso')
assert sha(iso_path)==TARGET
out=ROOT/'work/ui'/BUILD/'gim-audit'
out.mkdir(parents=True,exist_ok=True)
records=[]
tiles=collections.defaultdict(list)
render={}
variants=collections.defaultdict(set)
def digest(b):return hashlib.sha256(b).hexdigest()
def add(k,n,o,src,installed):
 assert len(src)==len(installed)
 key=(n,digest(src))
 variants[key].add(digest(installed))
 frames=[]
 for j,(offset,p,r,pal) in enumerate(pictures(installed)):
  rgb=pal[r]
  h,w=r.shape
  if (w,h)==(32,256) and '/assets/' in k:
   group,index=n[:-4].rsplit('_',1)
   tiles[group].append((int(index),rgb))
  fingerprint=digest(rgb.tobytes())
  frames.append(dict(index=j,width=w,height=h,rgba=fingerprint))
  render.setdefault((w,h,fingerprint),(n[:-4],j,Image.fromarray(rgb)))
 assert frames,n
 records.append(dict(file=k,name=n,offset=o,source=key[1],target=digest(installed),frames=frames))
with iso_path.open('rb') as f:
 for k in sorted(files):
  loose=k.endswith('.gim')
  if not loose and not ('/all/' in k and k.endswith(('.gz','.bin'))):continue
  f.seek(files[k].extent_location()*2048)
  dst=f.read(files[k].data_length)
  src=read(k)
  if loose:add(k,k.split('/')[-1],0,src,dst);continue
  if k.endswith('.gz'):src,dst=gzip.decompress(src),gzip.decompress(dst)
  for (n,o,b),(m,a,x) in zip(members(src),members(dst),strict=True):
   if not b.startswith(b'MIG.00.1PSP'):continue
   assert (m,a)==(n,o)
   add(k,n,o,b,x)
print('locations',len(records),'unique frames',len(render),'total',sum(len(r['frames']) for r in records))
print('divergent copies',[n for (n,_),v in variants.items() if len(v)>1])
assert all(len(v)==1 for v in variants.values())
assert len(records)==2307 and sum(len(r['frames']) for r in records)==2550
for page in range(0,len(tiles),10):
 atlas=Image.new('RGB',(960,1380),'#414144')
 for j,(group,parts) in enumerate(sorted(tiles.items())[page:page+10]):
  x=j%2*480
  y=j//2*276
  im=Image.fromarray(np.hstack([part for _,part in sorted(parts)]))
  atlas.paste(im,(x,y+17),im)
  ImageDraw.Draw(atlas).text((x,y),group)
 atlas.save(out/f'joined{page//10}.png')
(out/'manifest.json').write_text(json.dumps(records,indent=1))
groups=collections.defaultdict(list)
for name,i,im in sorted(render.values(),key=lambda row:row[:2]):
 group='figures' if name.startswith('KK_') else 'faces' if name.startswith('Ws_') else 'tiles' if im.width==32 and im.height>=256 else 'misc'
 groups[group].append((name,i,im))
for group,rows in groups.items():
 print(group,len(rows))
 w,h,cols=(85,86,12) if group in ['figures','faces'] else (160,106,7)
 step=cols*10
 for start in range(0,len(rows),step):
  atlas=Image.new('RGB',(cols*w,10*h),'#494951')
  d=ImageDraw.Draw(atlas)
  for j,(name,i,im) in enumerate(rows[start:start+step]):
   x=j%cols*w;y=j//cols*h
   im.thumbnail((w-3,h-16))
   atlas.paste(im,(x,y+14),im)
   d.text((x,y),name+('.'+str(i) if i else ''))
  atlas.save(out/f'{group}{start//step}.png')
