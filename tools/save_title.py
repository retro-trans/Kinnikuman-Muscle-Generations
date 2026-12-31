from debug import *
d=Debug()
data=d.read(0x8800000,0x1800000)
for enc in ('cp932','utf8','utf-16-le'):
 key='キン肉マン'.encode(enc)
 i=data.find(key)
 while i!=-1:
  print(enc,hex(0x8800000+i),data[i:i+96].split(bytes(1))[0].decode(enc,'replace')[:38])
  i=data.find(key,i+1)
