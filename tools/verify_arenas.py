"""Check every indexed stage texture in the installed image and all seven PACK copies."""
import hashlib,json
from arena_tga import embedded,pictures,files,read,members,gzip,re,struct,np,io,Image,ImageDraw
from prepare import ROOT,OUT,BUILD,TARGET,sha
source=OUT/(BUILD+'.iso')
report=ROOT/'work/ui'/BUILD/'arena-audit'
def digest(b):return hashlib.sha256(b).hexdigest()
def textures(model):
 for a,b in embedded(model):yield 'T',a,b
 for m in re.finditer(rb'MIG\.00\.1PSP',model):
  a=m.start()
  yield 'G',a,model[a:a+16+struct.unpack_from('<I',model,a+20)[0]]
def blocks(model):
 # Compare against the GMO image payload records independently of TGA/GIM signatures.
 for m in re.finditer(rb'\x13\x80\x00\x00',model):
  o=m.start()
  size,n=struct.unpack_from('<II',model,o+4)
  if 12+n<=size<16+n and o+size<=len(model):yield o+12,n
def sheet(frames):
 atlas=Image.new('RGB',(960,((len(frames)+11)//12)*88),'gray')
 for i,(name,im) in enumerate(frames.items()):
  x=i%12*80
  y=i//12*88
  assert im.width<=80 and im.height<=74
  atlas.paste(im,(x,y+14))
  ImageDraw.Draw(atlas).text((x,y),name)
 atlas.save(report/'frames.png')
def audit():
 assert sha(source)==TARGET
 report.mkdir(exist_ok=True,parents=True)
 labels=json.loads((ROOT/'work/translation/en/arena.en.json').read_text())
 keys={'G':{},'T':{}}
 rows=[]
 packed={}
 frames={}
 with source.open('rb') as f:
  def installed(k):
   f.seek(files[k].extent_location()*2048)
   return f.read(files[k].data_length)
  for n in range(1,8):
   archive=f'/PSP_GAME/USRDIR/all/KM{n}.bin.gz'
   src=gzip.decompress(read(archive))
   dst=gzip.decompress(installed(archive))
   assert len(src)==len(dst)
   for name,o,b in members(dst):
    if name.endswith('.gmo'):
     k=f'/PSP_GAME/USRDIR/assets/model/KM{n}/'+name
     if k not in files:
      shared='/PSP_GAME/USRDIR/assets/model/'+name
      if shared not in files:
       assert name=='KM5T_200.gmo' and b==src[o:o+len(b)]
       packed[k]=b
       continue
      assert src[o:o+len(b)]==read(shared)==installed(shared)==b,shared
      continue
     assert k not in packed and src[o:o+len(b)]==read(k)
     packed[k]=b
  for k in sorted(files)+sorted(set(packed)-set(files)):
   if '/model/' not in k or not k.endswith('.gmo'):continue
   src=read(k) if k in files else packed[k]
   dst=installed(k) if k in files else packed[k]
   if '/model/KM' in k:assert packed.pop(k)==dst,k
   expected=bytearray(src)
   directory=sorted((a,len(b)) for _,a,b in textures(src))
   assert sorted(blocks(src))==directory==sorted(blocks(dst)),k
   for kind,a,b in textures(src):
    current=dst[a:a+len(b)]
    i=keys[kind].setdefault(b,len(keys[kind]))
    code=kind+str(i)
    boxes=[r[1:5] for r in labels if r[0]==i] if kind=='T' else []
    assert (current!=b)==bool(boxes),(code,k)
    if kind=='T':
     im=Image.open(io.BytesIO(current),formats=['TGA'])
     w,h=im.size
     assert current[:-w*h]==b[:-w*h]
     diff=np.frombuffer(b[-w*h:],np.uint8).reshape(h,w)[::-1]!=np.asarray(im)
     for x,y,width,height in boxes:
      inside=diff[y:y+height,x:x+width]
      assert inside.shape==(height,width) and inside.any()
      inside[:]=False
     assert not diff.any(),code
     if boxes or i in (49,99) or k not in files:im.save(report/(code+'.png'))
    else:
     layers=list(pictures(current))
     assert layers,code
     if len(layers)>1:
      for j,(_,_,plane,colors) in enumerate(layers):
       frames[f'{code}-{j}']=Image.fromarray(colors[plane])
     _,_,r,pal=layers[0]
     h,w=r.shape
    expected[a:a+len(b)]=current
    rows.append(dict(id=code,model=k,offset=a,width=w,height=h,frames=len(layers) if kind=='G' else 1,original=digest(b),installed=digest(current),regions=boxes))
   assert dst==expected,k
 assert not packed
 sheet(frames)
 print(len(frames),'frames in animated textures')
 assert {r['id'] for r in rows if r['regions']}=={'T'+str(l[0]) for l in labels}
 (report/'textures.json').write_text(json.dumps(rows,indent=1))
 for kind in keys:print(kind,len(keys[kind]),'unique,',sum(r['id'].startswith(kind) for r in rows),'instances')
 print('Edited instances',sum(bool(r['regions']) for r in rows))
if __name__=='__main__':audit()



