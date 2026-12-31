"""Recreate English-only working data from the tracked profile translation."""
from pathlib import Path
import json,sys
root=Path('work/translation/en')
rows=json.loads((root/'profiles.en.json').read_text())
lines=['|'.join(row[:7] if i==0 else row[:3]+row[6:]).rstrip('|') for i,row in enumerate(rows)]
hints=[r['en'] for r in json.loads((root/'hints.en.json').read_text()).values()]
for name,data in [('profiles',lines),('hints',hints)]:
 print(name,len(data),data[:2])
 if '--write' in sys.argv:
  (root/(name+'.txt')).write_text('\n'.join(data)+'\n',encoding='utf8')
credits=json.loads((root/'credits.en.json').read_text())
print('credits',len(credits),credits[:2])
if '--write' in sys.argv:
 (root/'credits.txt').write_text('\n'.join(x[3:] for x in credits)+'\n',encoding='utf8')
items=json.loads((root/'collection.en.json').read_text())
print('collection',len(items))
if '--write' in sys.argv:
 lines=['|'.join([r['name'],r['origin'],r['body']]) for r in items.values()]
 (root/'collection.txt').write_text('\n'.join(lines)+'\n',encoding='utf8')
quotes=json.loads((root/'quotes.en.json').read_text())
lines=['|'.join([r['speaker'],*r['lines']]) for r in quotes.values()]
assert len(lines)==23
print('quotes',len(lines),lines[0])
if '--write' in sys.argv:
 (root/'quotes.txt').write_text('\n'.join(lines)+'\n',encoding='ascii')
labels=json.loads((root/'banners.en.json').read_text())['labels']
print('banners',len(labels),labels[0])
if '--write' in sys.argv:
 (root/'banners.txt').write_text('\n'.join(labels)+'\n',encoding='ascii')
cmd=json.loads((root/'commands.en.json').read_text())
print('move terms',len(cmd['terms']),len(cmd['actions']))
if '--write' in sys.argv:
 (root/'moves.txt').write_text(''.join(str(x['id'])+'|'+x['name']+'\n' for x in cmd['terms']),encoding='ascii')
 (root/'actions.txt').write_text('\n'.join(cmd['actions'])+'\n',encoding='ascii')
tag=json.loads((root/'tag.en.json').read_text())
print('tag lines',len(tag))
if '--write' in sys.argv:
 (root/'tag.txt').write_text(''.join(str(int(t['id'][1:]))+'|'+t['en']+'\n' for t in sorted(tag.values(),key=lambda x:x['id'])),encoding='ascii')
results=json.loads((root/'results.en.json').read_text())
if '--write' in sys.argv:
 (root/'results.txt').write_text('\n'.join(results)+'\n',encoding='ascii')

for section in ['announcer','events','specials']:
 records=json.loads((root/(section+'.en.json')).read_text())
 lines=[]
 for key,item in records.items():
  name=key[2:] if section=='announcer' else key
  parts=[('@' if i==0 and t else '')+(f'{t:g} ' if i or t else '')+text for i,(t,end,text) in enumerate(item['cues'])]
  lines.append(name+' '+('|'.join(parts) if parts else '-'))
 if '--write' in sys.argv:
  (Path('work/source')/(section+'.txt')).write_text('\n'.join(lines)+'\n',encoding='ascii')

if '--write' in sys.argv:
 banks=json.loads((root/'banks.en.json').read_text())
 rows=[]
 for i in range(1,52):
  prefix=f'bank_{i:02}_'
  lines=[r['cues'][0][2] for k,r in sorted(banks.items()) if k.startswith(prefix) and int(k[-2:])>=8]
  lines.pop(0 if i==51 else -1)
  rows.append(f'{i:02} '+'|'.join(lines))
 directory=Path('work/source/banks')
 directory.mkdir(exist_ok=True,parents=True)
 (directory/'moves.txt').write_text('\n'.join(rows)+'\n',encoding='ascii')
