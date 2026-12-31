from arena_tga import *
import zlib
def exact_gzip(original,data):
 # Keep the tail compressed, matching the source DEFLATE layout more closely.
 assert gzip.compress(gzip.decompress(original),6,mtime=0)[10:]==original[10:]
 end=struct.pack('<II',zlib.crc32(data),len(data))
 for step in [24,16,12,8,6,4,28,32,20,18,14,10,7,5,3]:
  co=zlib.compressobj(6,zlib.DEFLATED,-15)
  cut=65536
  start=original[:10]+co.compress(data[:-cut])
  for i in range(0,cut-512,step):
   start+=co.compress(data[-cut+i:-cut+i+step])+co.flush(zlib.Z_BLOCK)
   if i%(step*64)==0 or abs(gap)<600:
    snap=co.copy()
    trial=start+snap.compress(data[-cut+i+step:])+snap.flush()+end
    gap=len(original)-len(trial)
    if gap==0:return trial
    if gap < -64:break
 raise ValueError('cannot match archive')
from pathlib import Path
from PIL import ImageFont,ImageColor
import json
def label(w,h,rot,lines):
 if rot:w,h=h,w
 im=Image.new('L',(w,h))
 for j,line in enumerate(lines):
  font=ImageFont.truetype('arialbd.ttf',50)
  mask=Image.new('L',(1100,90))
  ImageDraw.Draw(mask).text((0,0),line,font=font,fill=255)
  mask=mask.crop(mask.getbbox())
  row=h//len(lines)
  hh=max(5,min(row-2,int(row*.72)))
  ww=min(w-2,round(hh*mask.width/mask.height))
  im.paste(mask.resize((ww,hh),Image.Resampling.LANCZOS),((w-ww)//2,j*row+(row-hh)//2))
 return np.asarray(im.rotate(-90,expand=True) if rot else im)
def generate():
 rows=json.loads(Path('work/translation/en/arena.en.json').read_text())
 keys=list(dict.fromkeys(b for k,a,b in pics()))
 assert len(keys)==147
 out={}
 for i,x,y,w,h,rot,bg,fg,lines in rows:
  b=keys[i]
  raw=out.setdefault(b,bytearray(b))
  W,H=struct.unpack_from('<HH',b,12)
  stride=b[7]//8
  pal=np.frombuffer(b,np.uint8,int.from_bytes(b[5:7],'little')*stride,18).reshape(-1,stride)
  pix=np.frombuffer(raw,np.uint8,W*H,len(raw)-W*H).reshape(H,W)[::-1]
  colors=np.linspace(ImageColor.getrgb(bg),ImageColor.getrgb(fg),256)
  dist=((colors[:,None,:]-pal[:,2::-1])**2).sum(2)
  if stride==4:dist[:,pal[:,3]<200]=1e8
  pix[y:y+h,x:x+w]=dist.argmin(1)[label(w,h,rot,lines)]
  if __name__=='__main__':Image.open(io.BytesIO(raw),formats=['TGA']).save(f'work/source/arena{i}.png')
 edits=[]
 models={}
 for k,a,b in pics():
  if b not in out:continue
  blob=models.setdefault(k,bytearray(read(k)))
  blob[a:a+len(b)]=out[b]
 for k,b in models.items():
  assert len(b)==files[k].data_length
  edits.append((files[k].extent_location()*2048,bytes(b)))
 for stage in sorted({k.split('/')[-2] for k in models}):
  path='/PSP_GAME/USRDIR/all/'+stage+'.bin.gz'
  src=read(path)
  raw=bytearray(gzip.decompress(src))
  found=set()
  for n,o,b in members(bytes(raw)):
   k='/PSP_GAME/USRDIR/assets/model/'+stage+'/'+n
   if k in models:
    assert read(k)==b
    raw[o:o+len(b)]=models[k]
    found.add(k)
  assert found=={k for k in models if k.split('/')[-2]==stage}
  print(stage,len(src)-len(gzip.compress(bytes(raw),6,mtime=0)))
  packed=exact_gzip(src,bytes(raw))
  assert len(packed)==len(src) and gzip.decompress(packed)==raw
  edits.append((files[path].extent_location()*2048,packed))
 return edits
if __name__=='__main__':print(len(generate()))

