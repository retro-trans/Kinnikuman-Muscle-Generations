from disc import *
from collections import Counter
import hashlib
from pathlib import Path
import json
def sha(b):return hashlib.sha256(b).hexdigest()
loose={k.split('/')[-1]:sha(read(k)) for k in files if k.lower().endswith('.gim')}
unique={}
all_names=Counter()
for k in sorted(files):
 if '/all/' not in k or not k.endswith(('.gz','.bin')):continue
 raw=read(k)
 if k.endswith('.gz'):raw=gzip.decompress(raw)
 try:rows=list(members(raw))
 except Exception as ex:print(k,ex);continue
 for n,o,b in rows:
  all_names[n.split('.')[-1]]+=1
  if b.startswith(b'MIG.00.1PSP') and loose.get(n)!=sha(b):
   unique.setdefault(sha(b),[]).append([k,n,o,len(b)])
print(all_names.most_common(20))
print(len(unique),[r[0][1] for r in unique.values()][:120])
Path('work/source/packed-gims.json').write_text(json.dumps(unique,indent=2))
