"""List each indexed picture and frame of a PSP GIM, including palette-first layouts."""
from disc import *
import numpy as np
from PIL import Image,ImageDraw
def pictures(b):
 assert b.startswith(b'MIG.00.1PSP')
 cursor=16
 chunks={}
 while cursor<len(b):
  t,_,size,step,start=struct.unpack_from('<HHIII',b,cursor)
  assert step>=16 and cursor+size<=len(b)
  if t==3:chunks={}
  if t in (4,5):
   fmt,sw,w,h,bits=struct.unpack_from('<5H',b,cursor+20)
   count=struct.unpack_from('<H',b,cursor+62)[0]
   offsets=[cursor+start+x for x in struct.unpack_from('<'+str(count)+'I',b,cursor+64)]
   chunks[t]=(sw,w,h,bits,offsets)
   if len(chunks)==2:
    sw,w,h,bits,offsets=chunks[4]
    assert bits in (4,8) and chunks[5][3]==32
    for o,p in zip(offsets,chunks[5][-1],strict=True):
     stride=((w*bits+127)//128)*16
     r=np.frombuffer(b,np.uint8,stride*((h+7)//8*8),o)
     if sw:r=r.reshape(-1,stride//16,8,16).transpose(0,2,1,3)
     r=r.reshape(-1,stride)
     if bits==4:r=np.stack((r%16,r>>4),2).reshape(len(r),-1)
     yield o,p,r[:h,:w],np.frombuffer(b,np.uint8,4<<bits,p).reshape(-1,4)
  cursor+=step
if __name__=='__main__':
 atlas=Image.new('RGB',(1050,2300),'#62626f')
 draw=ImageDraw.Draw(atlas)
 x=y=row=0
 for k in sorted(files):
  if '/info/' not in k or not k.endswith('.gim'):continue
  for i,(o,p,r,pal) in enumerate(pictures(read(k))):
   im=Image.fromarray(pal[r])
   width=max(im.width,80)+6
   if x+width>atlas.width:x=0;y+=row;row=0
   draw.text((x,y),k.split('/')[-1].split('.')[0]+'-'+str(i))
   atlas.paste(im,(x,y+15),im)
   row=max(row,im.height+22)
   x+=width
 atlas.crop((0,0,1050,y+row)).save('work/source/info.png')
