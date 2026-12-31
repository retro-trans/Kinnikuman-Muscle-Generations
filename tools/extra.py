from hints import *
d=Debug()
g=d.call('game.status')['game']
assert (g['id'],g['version'])==('ULJS00046','1.02')
rows={}
for a,s in [(0x89a2298,'Test'),(0x89ac7b0,'Enter the Dream Tag Tournament with this team.'),(0x89ad118,'You need 2 Kinkeshi for this battle.'),(0x89ad2d8,'You need 3 Kinkeshi for this battle.'),(0x89ad550,'You need 3 Kinkeshi for this battle.'),(0x89ae5f8,'Now Loading...')]:
 b=d.read(a,96).split(bytes(1))[0]
 assert not b.isascii() and len(s)<=len(b)
 b.decode('cp932')
 rows[hex(a)]=dict(length=len(b),sha1=hashlib.sha1(b).hexdigest(),en=s)
if '--write' in sys.argv:path.with_name('extra.en.json').write_text(json.dumps(rows,indent=2)+'\n')
