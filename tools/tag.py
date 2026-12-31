"""Generate checked overlay records for all actor / partner combinations."""
from pathlib import Path
import hashlib,json,sys
folder=Path('work/translation/en')
def draft():
 src=json.loads(Path('work/source/tag.json').read_text(encoding='utf8'))
 lines=(folder/'tag.txt').read_text(encoding='ascii').splitlines()
 slots={}
 actors=set()
 for i,(row,line) in enumerate(zip(src,lines,strict=True)):
  idx,text=line.split('|')
  size=row['length']
  orig=row['jp'].encode('cp932')
  assert str(i)==idx and text.strip()==text and 0<len(text)<=size,(i,size,text)
  assert len(orig)<=size and row['uses']
  actors.update(u['actor'] for u in row['uses'])
  slots[row['address']]=dict(id=f'T{i:03d}',length=size,sha1=hashlib.sha1(orig.ljust(size,b'\0')).hexdigest(),en=text,uses=row['uses'])
 assert len(slots)==356 and actors==set(range(1,52))
 print(len(actors),len(slots),sum(len(x['uses']) for x in slots.values()))
 return slots
if __name__=='__main__':
 out=draft()
 if '--write' in sys.argv:(folder/'tag.en.json').write_text(json.dumps(out,indent=2)+'\n')
