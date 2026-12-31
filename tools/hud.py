"""Indexed HUD font and length-preserving repacking of battle artwork."""
from info_gim import *
import results,signs,shop_labels,effect_labels
import hashlib,zlib,sys
from pathlib import Path
font={
'O':[14,17,17,17,17,17,14],
'A':[14,17,17,31,17,17,17],'B':[30,17,17,30,17,17,30],
'D':[30,17,17,17,17,17,30],'E':[31,16,16,30,16,16,31],
'F':[31,16,16,30,16,16,16],'G':[15,16,16,23,17,17,15],
'M':[17,27,21,21,17,17,17],'I':[31,4,4,4,4,4,31],'N':[17,25,25,21,19,19,17],
'P':[30,17,17,30,16,16,16],'R':[30,17,17,30,20,18,17],
'S':[15,16,16,14,1,1,30],'T':[31,4,4,4,4,4,4],
'U':[17,17,17,17,17,17,14],'W':[17,17,17,21,21,21,10],
'Y':[17,17,10,4,4,4,4],'!':[4,4,4,4,4,0,4],
' ':[0]*7}
def draw(slot,text,ink,paper,edge=None):
 slot[:]=paper
 mask=np.zeros((7,len(text)*6-1),bool)
 for i,c in enumerate(text):
  for j,b in enumerate(font[c]):
   mask[j,6*i:6*i+5]=[(b>>x)&1 for x in range(4,-1,-1)]
 h,w=slot.shape
 e=int(edge!=None)
 width=w-e*2
 height=h-e*2
 y=np.arange(height)*7//height
 x=np.arange(width)*mask.shape[1]//width
 mark=np.zeros_like(slot,bool)
 mark[e:h-e,e:w-e]=mask[y[:,None],x]
 if e:
  for a in (-1,0,1):
   for b in (-1,0,1):slot[np.roll(mark,(a,b),(0,1))]=edge
 slot[mark]=ink
def encode(r,bits,sw):
 h,w=r.shape
 if bits==4:
  r=np.pad(r,((0,0),(0,-w%32)))
  r=r[:,::2]|(r[:,1::2]<<4)
 if sw:r=r.reshape(h//8,8,-1,16).transpose(0,2,1,3)
 return r.tobytes()
def glyphs(name,src,preview):
 out=bytearray(src)
 changed={}
 for i,(o,p,orig,pal) in enumerate(pictures(src)):
  r=orig.copy()
  if name in effect_labels.labels:
   if not effect_labels.paint(name,i,r,pal):continue
  elif name=='Gi_All.gim':
   if i in [15,16,17]:
    draw(r[1:11,1:11],'SGF'[i-15],2,13)
   elif i==6:
    r[:]=0
    draw(r[1:15,4:60],'TEAM PWR!',15,0,6)
   elif i==7:
    draw(r[1:15,:20],'GUT',15,14,0)
    draw(r[1:15,20:],'S',15,14,0)
   else:continue
  elif name=='CS_001.gim':
   for n,(ink,bg) in enumerate([(23,169),(42,152),(54,218)]):
    x=17+16*n
    draw(r[33:45,x:x+12],'SGF'[n],ink,bg)
  elif name=='op_013.gim':
   r[:22]=9
   draw(r[1:21,2:52],'TYPE',0,9,15)
  elif name=='Sg_00.gim':
   results.paint(name,r)
  elif name in shop_labels.names:shop_labels.paint(name,r,pal)
  elif name in signs.names:signs.paint(name,r,pal)
  elif name in results.names:results.paint(name,r)
  elif name=='cm_701.gim':
   for x in (21,84):draw(r[46:61,x:x+35],'TAP',15,0,3)
  else:raise ValueError(name)
  bits=4 if len(pal)==16 else 8
  def packed(a):return encode(a,bits,name!='cm_701.gim')
  data=packed(r)
  assert packed(orig)==src[o:o+len(data)]
  out[o:o+len(data)]=data
  changed[i]=r
  if preview:
   Image.fromarray(pal[r]).resize((r.shape[1]*3,r.shape[0]*3),0).save(f'work/source/test{name}{i}.png')
 for i,(_,_,r,_) in enumerate(pictures(bytes(out))):
  if i in changed:assert np.array_equal(r,changed[i])
 assert changed
 return bytes(out)
def exact_gzip(original,data):
 # Use the source compressor settings. Vary only the spacing of
 # DEFLATE block boundaries in the tail to keep both lengths unchanged.
 assert gzip.compress(gzip.decompress(original),compresslevel=6,mtime=0)[10:]==original[10:]
 end=struct.pack('<II',zlib.crc32(data),len(data))
 co=zlib.compressobj(6,zlib.DEFLATED,-15)
 cut=min(16384,len(data))
 start=original[:10]+co.compress(data[:-cut])
 tail=data[-cut:]
 for step in [24,32,40,16,48,64]:
  stream=co.copy()
  head=start
  for i in range(0,cut-step,step):
   head+=stream.compress(tail[i:i+step])+stream.flush(zlib.Z_BLOCK)
   snap=stream.copy()
   trial=head+snap.compress(tail[i+step:])+snap.flush()+end
   if len(trial)==len(original):
    assert gzip.decompress(trial)==data
    print('deflate spacing',step,i)
    return trial
   if len(trial)>len(original)+48:break
 raise ValueError('cannot preserve gzip length')
def sha(b):return hashlib.sha256(b).hexdigest()
def generate(preview=False):
 labels=set(effect_labels.labels)|shop_labels.names|signs.names|results.names|{'Sg_00.gim','CS_001.gim','Gi_All.gim','op_013.gim','cm_701.gim'}
 edits=[]
 result={}
 for k in sorted(files):
  name=k.split('/')[-1]
  archive=name in ('GAME.bin.gz','cmn.bin.gz','FE300.bin','FE400.bin','FE900.bin','FE650.bin','FE500.bin','FE620.bin','FE631.bin','FE700.bin','FEA00.bin','FE600.bin','FE800.bin','FE200.bin')
  if not archive and name not in labels:continue
  src=read(k)
  raw=gzip.decompress(src) if k.endswith('.gz') else src
  packed=bytearray(raw)
  touched={}
  for n,o,b in (members(raw) if archive else [(name,0,raw)]):
   if n not in labels:continue
   new=glyphs(n,b,preview)
   assert len(new)==len(b)
   packed[o:o+len(b)]=new
   touched[n]=sha(new)
   if not k.endswith('.gz'):edits.append((files[k].extent_location()*2048+o,new))
  assert touched
  out=bytes(packed)
  if k.endswith('.gz'):
   out=exact_gzip(src,out)
   edits.append((files[k].extent_location()*2048,out))
  assert len(out)==len(src)
  result[k]=dict(source=sha(src),target=sha(out),members=touched)
  print(name,list(touched),len(out))
 assert len(result)==34+len(signs.names)+len(shop_labels.names)+len(effect_labels.labels)
 return edits,result
def verify(f,records):
 for k,row in records.items():
  f.seek(files[k].extent_location()*2048)
  data=f.read(files[k].data_length)
  if k.endswith(('/FE300.bin','/FEA00.bin')):
   # The independent cm_102 title edit also shares this pack.
   src=read(k)
   _,off,old=next(x for x in members(src) if x[0]==('cm_102.gim' if k.endswith('FE300.bin') else 'cm_101.gim'))
   data=data[:off]+old+data[off+len(old):]
  assert sha(data)==row['target'],k
  if k.endswith('.gz'):
   data=gzip.decompress(data)
   clean=gzip.decompress(read(k))
   assert len(clean)==len(data)
   for n,o,b in members(clean):
    if n not in row['members']:assert data[o:o+len(b)]==b
  if '/all/' in k:
   actual={n:sha(b) for n,o,b in members(data) if n in row['members']}
   assert row['members']==actual
if __name__=='__main__':generate('--preview' in sys.argv)


