"""Check all loose and packed non-stage GMO files, including animated frames."""
from verify_arenas import source,sha,TARGET,files,read,blocks,gzip,members,report,digest,json,pictures,Image,ImageDraw,io
assert sha(source)==TARGET
report.mkdir(exist_ok=True,parents=True)
raws={}
counts={'loose':0,'packed':0}
def collect(k,b):
 for a,s in blocks(b):
  x=b[a:a+s]
  raws.setdefault(x,[]).append((k,a))
with source.open('rb') as stream:
 def installed(k):
  stream.seek(files[k].extent_location()*2048)
  return stream.read(files[k].data_length)
 for k in sorted(files):
  if k.endswith('.gmo') and '/model/' not in k:
   assert installed(k)==read(k),k
   counts['loose']+=1
   collect(k,installed(k))
 for k in sorted(files):
  if '/all/' not in k or not k.endswith(('.gz','.bin')):continue
  def unpack(b):return gzip.decompress(b) if k.endswith('.gz') else b
  def models(b):
   return [(n,o,x) for n,o,x in members(unpack(b)) if n.endswith('.gmo') and not n.startswith(('KM','ROPE'))]
  packed=models(installed(k))
  assert packed==models(read(k)),k
  for n,o,x in packed:
   counts['packed']+=1
   collect(k+'/'+n,x)
print(counts,len(raws),'distinct textures')
(report/'other.json').write_text(json.dumps([dict(id=i,sha256=digest(b),locations=r) for i,(b,r) in enumerate(raws.items())],indent=1))
ims=[]
for j,(x,refs) in enumerate(raws.items()):
 if x.startswith(b'MIG'):
  layers=list(pictures(x))
  for _,_,p,pal in layers:ims.append((j,Image.fromarray(pal[p])))
 else:ims.append((j,Image.open(io.BytesIO(x),formats=['TGA'])))
print(len(ims))
for page in range(0,len(ims),80):
 s=Image.new('RGB',(1120,10*130),'gray')
 for i,(j,im) in enumerate(ims[page:page+80]):
  im.thumbnail((138,110))
  x=i%8*140;y=i//8*130
  s.paste(im,(x,y+16))
  ImageDraw.Draw(s).text((x,y),str(j))
 s.save(report/f'other{page//80}.png')
