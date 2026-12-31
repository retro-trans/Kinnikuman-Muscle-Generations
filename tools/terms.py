"""Build Kinkeshi term references from reviewed records, without dialogue."""
import json,sys
from collection import entries,folder
from build import save
from tables import table,members,read,fed
def glossary(drafts,rows):
 src=list(table(next(b for n,o,b in members(read(fed)) if n=='kinkesitext.bin')))
 canonical=json.loads((folder.parents[1]/'glossary/profiles.json').read_text(encoding='utf8'))
 terms={}
 for key in drafts:
  i=int(key[1:])-1
  for col,kind in [(0,'title'),(3,'origin')]:
   jp=src[i][col]
   if jp=='-':continue
   en=rows[i][col]
   term=terms.setdefault(jp,dict(en=canonical.get(jp,en),uses={}))
   if en!=term['en'] and (jp,en)!=('ハラボテ星','Harabote'):
    raise ValueError((key,term['en'],en))
   term['uses'][key]=dict(kind=kind,display=en)
 return terms
if __name__=='__main__':
 g=glossary(*entries())
 print(len(g),list(g.values())[-1])
 if '--write' in sys.argv:save('work/glossary/collection.json',g)
