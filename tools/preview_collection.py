from collection import *
from debug import Debug
addr=0x9a5e610
def relocate(rows):
 b=bytearray(pack(rows))
 for k in range(0,len(rows)*4,4):
  off=struct.unpack_from('<I',b,k)[0]
  for p in [k,*range(off,off+48,4)]:
   struct.pack_into('<I',b,p,addr+struct.unpack_from('<I',b,p)[0])
 return bytes(b)
d=Debug()
orig=next(b for n,o,b in members(read(fed)) if n=='kinkesitext.bin')
source=relocate(list(table(orig)))
rec,translated=entries()
target=relocate(translated)
assert len(target)<=len(source)
snapshot=d.read(addr,len(source))
print('original',snapshot==source,'differences',sum(x!=y for x,y in zip(source,snapshot)))
if '--write' in sys.argv:
 old=list(table(orig))
 for k,r in json.loads((folder/'collection.en.json').read_text()).items():
  j=int(k[1:])-1
  old[j]=[r['name'],r['rarity'],r['power'],r['origin']]+r['lines']+['']*(8-len(r['lines']))
 previous=relocate(old)
 assert (snapshot==source or snapshot.startswith(previous)) and d.call('game.status')['game']['id']=='ULJS00046'
 d.write(addr,target)
 assert d.read(addr,len(target))==target

