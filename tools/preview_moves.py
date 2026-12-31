from commands import *
from debug import Debug
def relocate(b,a):
 data=bytearray(b)
 for j in range(53):
  off=struct.unpack_from('<I',b,j*4)[0]
  for p in [j*4,*range(off,off+192,4)]:
   struct.pack_into('<I',data,p,a+struct.unpack_from('<I',b,p)[0])
 return bytes(data)
d=Debug()
assert d.call('game.status')['game']['id']=='ULJS00046'
a=int(sys.argv[1],0)
image=max((root.parents[1]/'output').glob('KMG-*.iso'),key=lambda p:p.stat().st_mtime)
with image.open('rb') as f:
 f.seek(files[key].extent_location()*2048)
 b=f.read(files[key].data_length)
x=d.read(a,len(b))
src=relocate(b,a)
diff=[i for i in range(len(x)) if x[i]!=src[i]]
print(len(diff),diff[:15],diff[-12:])
if diff:
 for i in diff[:2]:print(i,x[i:i+32],src[i:i+32])
candidate=relocate(generate()[0][1],a)
if '--write' in sys.argv:
 assert not diff
 d.write(a,candidate)
 assert d.read(a,len(candidate))==candidate
