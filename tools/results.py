"""Map typeset English interface labels into the original indexed pixel planes."""
import numpy as np,subprocess,io,json,base64
from PIL import Image
from functools import lru_cache
names={'Bt_004.gim','Mm_018.gim'}|{f'T_Help0{i}.gim' for i in range(1,6)}|{f're_00{i}.gim' for i in (1,2,3,5,6,7,8)}
@lru_cache(None)
def masks():
 data=json.loads(subprocess.check_output(['pwsh','-NoProfile','-File','tools/type_results.ps1']))
 return {x['label']:np.asarray(Image.open(io.BytesIO(base64.b64decode(x['glyphs']))).convert('RGBA'))[:,:,3] for x in data}
def expand(mask,n):
 result=np.zeros_like(mask)
 for y in range(-n,n+1):
  for x in range(-n,n+1):
   if x*x+y*y<=n*n+1:result|=np.roll(mask,(y,x),(0,1))
 return result
def paint(name,r):
 m=masks()
 labels=list(m)
 def line(text,y,x=None,ink=3):
  a=m[text]
  h,w=a.shape
  if x is None:x=(r.shape[1]-w)//2
  slot=r[y:y+h,x:x+w]
  slot[a>=100]=ink
 if name.startswith('re_'):
  i=int(name[3:6])
  a=m[labels[i-1-int(i>4)]]
  assert a.shape==r.shape
  face=a>=110
  r[:]=0
  r[expand(face,3)]=2 if i<4 else 1
  r[expand(face,2)]=15 if i==3 else 5
  r[expand(face,1)]=2 if i==3 else 7
  y=np.linspace(0,1,len(r))
  shades={1:[15,13,15,10,7],2:[15,13,15,11,9],3:[15,11,13,7,3]}.get(i,[15,12,9,7])
  colors=np.interp(y,np.linspace(0,1,len(shades)),shades).round().astype('uint8')
  r[face]=np.broadcast_to(colors[:,None],r.shape)[face]
 elif name=='Sg_00.gim':
  r[35:61,23:105]=0
  a=m['RANDOM']
  slot=r[36:60,17:111]
  slot[expand(a>=100,2)]=0
  slot[a>=100]=255
 elif name.startswith('T_Help'):
  i=int(name[6:8])
  if i in (3,4):
   margin=18 if i==3 else 1
   r[1:13,margin:-margin]=15
   line(labels[7 if i==3 else 12],1)
  else:
   r[2:41,17:111]=15
   r[15:41,4:122]=15
   r[7:49,90:124]=15
   if i!=2:line(labels[7],2)
   idx={1:8,2:10,5:13}[i]
   line(labels[idx],16)
   line(labels[idx+1],29)
 elif name=='Bt_004.gim':
  for j in range(5):
   for x,color in ((0,4),(16,3)):
    y=j*24
    r[y+1:y+23,x+1:x+15]=color
    line(str(j+1),y+2,x+1,15)
 elif name=='Mm_018.gim':
  r[9:87,14:37]=14
  for i,c in enumerate('BEVERLY PARK'):
   if c!=' ':line(c,10+i*6,19,1)
 else:raise ValueError(name)

