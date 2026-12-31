"""Fixed-size PSP 4bpp interface title lettering."""
from quotes import *
def pack4(r):
 h,w=r.shape
 data=r[:,0::2] | (r[:,1::2]<<4)
 return data.reshape(h//8,8,w//32,16).transpose(0,2,1,3).tobytes()
def generate(preview=False):
 rows=Path('work/translation/en/banners.txt').read_text(encoding='ascii').splitlines()
 glyphs=json.loads(subprocess.check_output(['pwsh','-NoProfile','-File','tools/type_banners.ps1']))
 assert len(rows)==len(glyphs)==19
 glyph=[]
 for row,f in zip(rows,glyphs,strict=True):
  label,width=row.split('|')
  assert label==f['label'] and f['scale']>.6
  mask=np.asarray(Image.open(io.BytesIO(base64.b64decode(f['glyphs']))).convert('RGBA'))
  assert mask.shape==(32,256,4) and not mask[:,int(width):,3].any() and not mask[[0,31],:,3].any(),label
  glyph.append(mask)
 edits=[]
 result=dict(labels=rows,textures={})
 for s,arc in [(101,'A00'),(102,'300')]:
  name=f'cm_{s}.gim'
  k=fed.replace('DAT',arc)
  o,b=next((o,b) for n,o,b in members(read(k)) if n==name)
  for path,off,src in [(k,o,b),(loose(name),0,read(loose(name)))]:
   ids=list(range(16)) if s==101 else [8,9,10,16,17,18,14,15]
   if s==101 and not off:ids[13]=18
   raw,p=decode(src)
   assert pack4(raw)==src[128:128+raw.size//2]
   plane=np.vstack([glyph[i] for i in ids])
   a=plane[:,:,3].astype(int)
   g=plane[:,:,1].astype(int)
   assert p[9,3]==0 and p[0,0]>220 and p[0,1]<60 and p[15,3]==255
   aa=np.abs(np.arange(256)[:,None]-p[None,9:,3]).argmin(1)+9
   ink=np.abs(np.arange(256)[:,None]-np.r_[p[:9,1],255][None,:]).argmin(1)
   ink[ink==9]=15
   mapped=np.where(a<255,aa[a],ink[g]).astype(np.uint8)
   payload=pack4(mapped)
   out=src[:128]+payload+src[128+len(payload):]
   assert np.array_equal(decode(out)[0],mapped) and len(out)==len(src)
   pos=files[path].extent_location()*2048+off
   edits.append((pos+128,payload))
   result['textures'][path]=dict(member=name,offset=off,size=len(src),ids=ids,source=hashlib.sha256(src).hexdigest(),target=hashlib.sha256(out).hexdigest())
   if preview:
    im=Image.fromarray(p[mapped])
    bg=Image.new('RGB',im.size,'#163365')
    bg.paste(im,mask=im)
    bg.save(f'work/source/headers{s}-{int(bool(off))}.png')
 print('Banner rows',sum(len(t['ids']) for t in result['textures'].values()))
 return edits,result
def verify(f,result):
 for path,row in result['textures'].items():
  f.seek(files[path].extent_location()*2048+row['offset'])
  assert hashlib.sha256(f.read(row['size'])).hexdigest()==row['target']
if __name__=='__main__':generate('--preview' in sys.argv)
