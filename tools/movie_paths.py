from debug import *
d=Debug()
base=0x89a0000
data=d.read(base,0x39000)
for word in [b'niku_op',b'niku_ed',b'.pmf']:
 i=data.find(word)
 while i>=0:
  print(hex(base+i),data[i-15:i+18])
  i=data.find(word,i+1)
