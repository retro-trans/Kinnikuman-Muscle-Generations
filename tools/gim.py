from disc import *
from PIL import Image,ImageDraw
import numpy as np
def decode(b):
 fmt,sw,w,h,bits=struct.unpack_from('<5H',b,68)
 assert sw==1 and bits in (4,8)
 stride=max(16,w*bits//8)
 size=stride*max(8,h)
 raw=np.frombuffer(b,np.uint8,size,128).reshape(-1,stride//16,8,16).transpose(0,2,1,3).reshape(-1,stride)
 if bits==4:raw=np.stack((raw%16,raw>>4),2).reshape(len(raw),-1)
 pal=np.frombuffer(b,np.uint8,4<<bits,208+size).reshape(-1,4)
 return raw[:h,:w],pal
if __name__=='__main__':
 a=Image.new('RGB',(1024,9*280),'#565656')
 for j,(n,o,b) in enumerate(x for x in members(read(fed.replace('DAT','300'))) if x[0].startswith('Mm')):
  raw,pal=decode(b)
  im=Image.fromarray(pal[raw]);x=j%4*256;y=j//4*280
  ImageDraw.Draw(a).text((x,y),n)
  a.paste(im,(x,y+18),im)
 a.crop((0,0,1024,2240)).resize((768,1680)).save('work/source/mm.png')
