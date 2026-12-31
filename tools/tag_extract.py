"""Extract the roster-indexed tag calls, including shared lines and actor conditions."""
from debug import *
import re,struct
d=Debug()
game=d.call('game.status')['game']
assert (game['id'],game['version'])==('ULJS00046','1.02')
base,end=0x89a25f8,0x89a4c10
b=d.read(base,end-base)
rows={}
for m in re.finditer(rb'[^\0]+',b):
 raw=m[0]
 a=base+m.start()
 n=(len(raw)+4)//4*4
 s=raw.decode('cp932')
 assert a%4==0 and b[m.start():m.start()+n]==raw.ljust(n,b'\0') and not s.isascii()
 rows[a]=dict(address=hex(a),length=n-1,jp=s,uses=[])
table=0x89cc5d0
data=d.read(table,431*12+4+204)
profiles=json.loads((ROOT/'work/translation/en/profiles.en.json').read_text())[1:]
starts=struct.unpack_from('<51I',data,431*12+4)
for i,a in enumerate(starts):
 end=starts[i+1] if i<50 else table+431*12
 for p in range(a,end,12):
  delay,who,x,y,z,ptr=struct.unpack_from('<I4BI',data,p-table)
  assert (who==255)==(p==end-12)
  if who==255:
   assert ptr==0x89a26fc and b[ptr-base]==0
   continue
  assert who<=51
  rows[ptr]['uses'].append(dict(actor=i+1,voice=profiles[i][0],partner=who,condition=[delay,x,y,z],entry=hex(p)))
print(len(rows),sum(len(x['uses']) for x in rows.values()),[x['address'] for x in rows.values() if not x['uses']])
if '--write' in sys.argv:
 (ROOT/'work/source/tag.json').write_text(json.dumps(list(rows.values()),ensure_ascii=False,indent=2),encoding='utf8')
