"""Find multi-character Japanese candidates in unpacked non-media assets."""
from disc import *
import re,json
from pathlib import Path
out={}
for k in files:
 if not k.endswith(('.dat','.bin','.txt','.pak','.gz','.mtm')):continue
 b=read(k)
 if k.endswith('.gz'):b=gzip.decompress(b)
 found=[]
 for m in re.finditer(rb'(?:[\x81-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc]){5,}',b):
  try:s=m[0].decode('cp932')
  except UnicodeError:continue
  if not re.search('[\u3041-\u3093\u30a1-\u30fa]{3}',s):continue
  found.append((m.start(),s[:60]))
 if found:out[k]=found
Path('work/source/disc_candidates.json').write_text(json.dumps(out,ensure_ascii=False),encoding='utf8')
print(len(out),sorted([(len(x),k) for k,x in out.items()],reverse=True)[:20])

