"""Index command terms by profile and action, with no dialogue."""
from commands import *
def glossary():
 g=extract()
 terms=names(g)
 profiles=json.loads((root/'profiles.en.json').read_text())[1:]
 records=json.loads((root/'commands.en.json').read_text())
 assert len(profiles)==len(g)-2
 catalog={}
 for row in records['terms']:
  i=row['id']
  key=terms[i]
  assert digest(key.encode('cp932'))==row['source_sha256']
  if row['name'] in ('','None'):continue
  catalog[key]=dict(en=row['name'],id=i,uses=[])
 for fighter,row in enumerate(g[2:]):
  for slot,(_,jp) in enumerate(row):
   if jp in catalog:
    catalog[jp]['uses'].append(dict(profile=fighter+1,fighter=profiles[fighter][0],slot=slot,action=records['actions'][slot].split('|')[0]))
 for i,(title,(_,jp)) in enumerate(zip(records['actions'],g[0],strict=True)):
  catalog[jp]=dict(en=title.split('|')[0],slot=i,context='Shared move list action')
 return catalog
if __name__=='__main__':
 out=glossary()
 print(len(out),sum(len(r.get('uses',[])) for r in out.values()))
 if '--write' in sys.argv:
  Path('work/glossary/moves.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
