"""Preserve the four-byte player label insertions in the wireless prompts."""
from hints import *
def generate():
 d=Debug()
 g=d.call('game.status')['game']
 assert (g['id'],g['version'])==('ULJS00046','1.02')
 rows={}
 for a,n,s in [(0x89b8190,20,'You are 　　'),(0x89b81a4,20,'Your turn.'),(0x89b81b8,24,'　　 has control.'),(0x89b81e8,24,'Please wait.'),(0x89bf904,20,'You are 　　'),(0x89bf918,24,'　　 is choosing.'),(0x89bf930,24,'Please wait.'),(0x89bf948,24,'　　 has control.')]:
  b=d.read(a,n)
  t=s.encode('cp932')
  assert b[-1]==0 and not b.isascii() and len(t)<len(b)
  assert b.find(b'\x81\x40'*2)==t.find(b'\x81\x40'*2)
  rows[hex(a)]=dict(length=n-1,sha1=hashlib.sha1(b[:-1]).hexdigest(),en=s)
 print(len(rows))
 if '--write' in sys.argv:path.with_name('network.en.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':generate()
