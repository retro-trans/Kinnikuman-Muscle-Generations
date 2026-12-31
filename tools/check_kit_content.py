"""Audit installed caption records against the patched ISO and the actual launcher archive."""
import json,sys,hashlib,zipfile
from pathlib import Path
from disc import files
from prepare import OUT,ROOT,BUILD,TARGET,sha
from voice_watch import prefixes,index
from hints import all_rows
from portable import labels
from commands import verify
patch=OUT/(BUILD+'.iso')
manifest=index()
lookup=prefixes()
def rows(group):
 return json.loads((ROOT/f'work/translation/en/{group}.en.json').read_text(encoding='utf8'))
assert sha(patch)==TARGET
cues={}
for g in ('announcer','events','specials'):cues.update(rows(g))
with patch.open('rb') as f:
 for key,r in manifest.items():
  rec=files[r['path']]
  f.seek(rec.extent_location()*2048)
  blob=f.read(rec.data_length)
  assert hashlib.sha256(blob).hexdigest()==r['sha256']
  if blob:
   assert len(blob)>=2048
   tag=lookup[hashlib.sha256(blob[:2048]).digest()]
   if key in cues:assert cues[key]==cues[Path(tag).stem]
  else:assert key=='AN168'
 verify(f,rows('commands'))
print('Verified',len(manifest),'patched audio records with',len(lookup),'unique nonempty header digests.')
g=rows('commands')
assert len(g['slots'])==51
n=sum(bool(g['terms'][j]['name']) for row in g['slots'] for j in row)
print('Command slots',n,'nonempty',2448-n,'blank')
assert len(all_rows())==len(labels())==1140
with zipfile.ZipFile(OUT/'English-PPSSPP.zip') as z:
 for name in z.namelist():
  if name.startswith('work/') or name.startswith('tools/'):
   assert (ROOT/name).read_bytes()==z.read(name),name
from bank_captions import compile_banks
from voice_watch import bank_lookup,bank_records
bank=compile_banks()
assert bank==rows('banks')
ids=bank_lookup()
audible=bank_records()
for k,r in audible.items():
 name=ids[r['length'],bytes.fromhex(r['prefix'])]
 assert bank[name]['sha256']==r['sha256'] and bank[name]['cues']==r['cues']
assert len(audible)==194
print('Matched packaged files and',len(audible),'PPVA calls with',len(ids),'distinct triggers.')
