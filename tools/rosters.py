"""Read aligned fighter labels from the four additional roster tables."""
from hints import *
import re
def prepare():
 d=Debug()
 game=d.call('game.status')['game']
 assert (game['id'],game['version'])==('ULJS00046','1.02')
 ref=json.loads(path.with_name('menus.en.json').read_text())
 names=[v['en'] for k,v in ref.items() if 0x89c0968<=int(k,16)<0x89c0c70]
 assert len(names)==51
 out={}
 for start,end in [(0x89a22a0,0x89a25f8),(0x89baa90,0x89baddc),(0x89bae4c,0x89bb154),(0x89bb30c,0x89bb614)]:
  block=d.read(start,end-start)
  for i,(m,name) in enumerate(zip(re.finditer(rb'[^\x00]+',block),names,strict=True),1):
   src=m[0].decode('cp932')
   assert not src.isascii() and m.start()%4==0
   size=(len(m[0])+4)//4*4
   slot=block[m.start():m.start()+size]
   assert slot==m[0].ljust(size,bytes(1))
   if len(name)>=size:print(i,size,name)
   out[hex(start+m.start())]=dict(length=size-1,sha1=hashlib.sha1(slot[:-1]).hexdigest(),en=name,profile=i)
 print(len(out),list(out.items())[:1])
 if '--write' in sys.argv:
  assert all(len(x['en'])<=x['length'] for x in out.values())
  path.with_name('rosters.en.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':prepare()
