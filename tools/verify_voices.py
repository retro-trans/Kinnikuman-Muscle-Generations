from disc import *
from pathlib import Path
import hashlib,json,textwrap
folder=Path('work/translation/en')
records={}
quotes=json.loads((folder/'quotes.en.json').read_text())
for group in ('announcer','events','specials'):
 for key,row in json.loads((folder/(group+'.en.json')).read_text()).items():
  assert key not in records
  records[key]=row
assert len(records)==182
stats={}
seen={}
for k in files:
 if not k.endswith('.at3') or '/bgm/' in k:continue
 name=Path(k).stem
 blob=read(k)
 seconds=None
 if not blob:
  assert name=='AN168'
  state='Empty'
 elif '/wisesaying/' in k:
  n=int(name[2:])
  panel=n+1 if name.startswith('SM') and n<14 else n+6 if name.startswith('SM') else n+15
  state='Q%02d'%panel
  assert state in quotes
 else:
  row=records[name]
  assert hashlib.sha256(blob).hexdigest()==row['sha256']
  if blob[:2048] in seen:assert seen[blob[:2048]]==row
  seen[blob[:2048]]=row
  assert blob.startswith(b'RIFF')
  offset=blob.index(b'fact')
  seconds=int.from_bytes(blob[offset+8:offset+12],'little')/44100
  end=0
  for a,z,s in row['cues']:
   assert a>=end and a<z<=seconds+.15 and s.isascii() and len(textwrap.wrap(s,40))<=2,(name,z,seconds)
   assert len(s)/(z-a)<19
   end=z
  state='Runtime' if end else row['review']
 stats[name]=dict(path=k,prefix=hashlib.sha256(blob[:2048]).hexdigest() if blob else None,sha256=hashlib.sha256(blob).hexdigest(),delivery=state,count=len(records.get(name,{}).get('cues',[])),seconds=seconds)
assert len({r["prefix"] for r in stats.values() if r["prefix"]})==203
assert len(stats)==206 and len({r['delivery'] for r in stats.values() if r['delivery'].startswith('Q')})==23
print(len(stats),len(seen),sum(r['count'] for r in stats.values()))
Path('work/translation/en/voice_index.en.json').write_text(json.dumps(stats,indent=2)+'\n')
