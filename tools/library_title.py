"""Change only the PSP library display name in the fixed SFO slot."""
from disc import *
key='/PSP_GAME/PARAM.SFO'
title=b'Kinnikuman Muscle Generations\0'
def entries(b):
 magic,version,keys,values,count=struct.unpack_from('<5I',b)
 assert b[:4]==b'\0PSF'
 for i in range(count):
  entry=20+16*i
  k,fmt,n,size,v=struct.unpack_from('<HHIII',b,entry)
  assert n<=size and values+v+size<=len(b)
  yield b[keys+k:].split(b'\0')[0],entry,values+v,n,size
def generate():
 src=read(key)
 e,o,n,size,=next(x[1:] for x in entries(src) if x[0]==b'TITLE')
 assert n==58 and size==128 and not any(src[o+n:o+size])
 data=bytearray(src)
 struct.pack_into('<I',data,e+4,len(title))
 data[o:o+size]=title.ljust(size,b'\0')
 verify(bytes(data))
 return files[key].extent_location()*2048,bytes(data)
def verify(b):
 src=read(key)
 for (name,e,o,n,s),(k,p,q,m,t) in zip(entries(src),entries(b),strict=True):
  assert (name,e,o,s)==(k,p,q,t)
  if name==b'TITLE':
   assert b[o:o+m]==title and not any(b[o+m:o+s])
  else:assert n==m and b[o:o+s]==src[o:o+s]
if __name__=='__main__':print(generate()[0])
