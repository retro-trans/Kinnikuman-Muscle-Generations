from tables import *
import hashlib,sys

folder=Path('work/translation/en')
def power(s):
 s=unicodedata.normalize('NFKC',s).removesuffix('パワー')
 if s=='-':return s
 if s.endswith('万'):return f'{int(s[:-1])*10000:,}'
 if s.endswith('億'):return f'{int(s[:-1])*100000000:,}'
 return f'{int(s):,}'
def entries():
 src=next(b for n,o,b in members(read(fed)) if n=='kinkesitext.bin')
 rows=list(table(src))
 assert pack(rows)==src
 target=rows.copy()
 records={}
 widths=json.loads(Path('tools/metrics.json').read_text())
 for j,line in enumerate((folder/'collection.txt').read_text(encoding='utf8').splitlines()):
  if not line:raise ValueError(f"missing K{j+1:03d}")
  name,place,description=line.split('|')
  r=rows[j]
  assert line.isascii() and len(r)==12
  lines=['']
  for word in description.split():
   s=(lines[-1]+' '+word).strip()
   if len(s)>26 or sum(widths[ord(c)] for c in s)>174:lines.append(word)
   else:lines[-1]=s
  for field,limit in [(name,152),(place,109),*( (s,174) for s in lines )]:
   pixels=sum(widths[ord(c)] for c in field)
   if pixels>limit or not field:raise ValueError((f'K{j+1:03d}',field,pixels,limit))
  digest=hashlib.sha256(pack([r])).hexdigest()
  records[f'K{j+1:03d}']=dict(source_sha256=digest,name=name,origin=place,body=description,lines=lines,rarity=r[1],power=power(r[2]))
  if len(lines)<=8:target[j]=[name,r[1],power(r[2]),place]+lines+['']*(8-len(lines))
  else:print(j+1,len(lines),lines[8:])
 print(len(records),'drafts,',len(pack(target))-len(src),'bytes vs original',list(records.items())[-1])
 return records,target
if __name__=='__main__':
 rec,rows=entries()
 if '--write' in sys.argv:(folder/'collection.en.json').write_text(json.dumps(rec,indent=2)+'\n')





