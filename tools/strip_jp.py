"""Export English-only profile and hint JSON from local working files."""
from build import *
from hints import draft,path
def export(write):
 rows=list(table(next(b for n,o,b in members(read(fed)) if n=='Wresprofile.bin')))
 en=profiles(rows)
 hints=draft()
 assert all(x.isascii() for r in en for x in r)
 assert all(r['en'].replace('○','').isascii() and len(r['en'].encode('cp932'))<=r['length'] for r in hints.values())
 print(len(en),en[1])
 if write:
  save(path,hints)
  save(path.with_name('profiles.en.json'),en)
if __name__=='__main__':export('--write' in sys.argv)
