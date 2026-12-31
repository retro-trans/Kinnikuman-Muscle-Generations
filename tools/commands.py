"""ULJS00046 command list import, preserving slot order and button identities."""
from disc import *
import json,hashlib,re,sys,unicodedata
from pathlib import Path
key='/PSP_GAME/USRDIR/assets/info/cmdlist.bin'
root=Path('work/translation/en')
def parse(b):
 def u(i):return struct.unpack_from('<I',b,i)[0]
 assert u(0)==212
 groups=[]
 for j in range(53):
  a=u(j*4)
  limit=u(j*4+4) if j<52 else len(b)
  assert a%4==0 and u(a)==a+192
  row=[]
  for i in range(48):
   p=u(a+i*4)
   e=u(a+i*4+4) if i<47 else limit
   assert a+192<=p<e<=limit
   prefix=8 if j==1 else 0
   z=b.index(0,p+prefix,e)
   assert not any(b[z:e]) and (e-z==1 or i==47)
   row.append((b[p:p+prefix],b[p+prefix:z].decode('cp932')))
  groups.append(row)
 return groups
def pack(groups):
 b=bytearray(212)
 for j,row in enumerate(groups):
  b.extend(bytes(-len(b)%4))
  a=len(b)
  struct.pack_into('<I',b,j*4,a)
  b.extend(bytes(192))
  for i,(prefix,s) in enumerate(row):
   struct.pack_into('<I',b,a+i*4,len(b))
   b.extend(prefix+s.encode('cp932')+bytes(1))
 return bytes(b)
def extract():
 b=read(key)
 g=parse(b)
 assert pack(g)==b
 return g
def names(g):
 return list(dict.fromkeys(s for row in g[2:] for _,s in row))
def canonical(s):
 return re.sub('[・ ー]','',unicodedata.normalize('NFKC',s))
def show(a,z):
 g=extract()
 glossary={canonical(k):v for k,v in json.loads(Path('work/glossary/profiles.json').read_text(encoding='utf8')).items()}
 for i,s in enumerate(names(g)[a:z],a):
  jp=s.removeprefix('技名： ')
  print(i,jp,glossary.get(canonical(jp),''))
if __name__=='__main__' and len(sys.argv)==3:show(*map(int,sys.argv[1:]))
def digest(data):return hashlib.sha256(data).hexdigest()
def buttons(raw):
 return [(t,x) for t,x in zip(raw[::2],raw[1::2]) if t]
def instructions(raw,line):
 text='（'
 marks=[]
 for part in re.split(r'(\{\d+\})',line):
  if part.startswith('{'):
   marks.append((int(part[1:-1]),len(text.encode('cp932'))))
   text+='　'
  elif part in (' ','+'):text+= '　' if part==' ' else '＋'
  else:text+=part
 text+='）'
 ids=buttons(raw)
 assert [t for t,_ in sorted(ids,key=lambda p:p[1])]==[t for t,_ in marks],(ids,marks)
 updated=[marks[sorted(ids,key=lambda p:p[1]).index(item)] for item in ids]
 prefix=b''.join(bytes(pair) for pair in updated).ljust(8,b'\0')
 assert len(prefix)==8 and prefix[::2]==raw[::2]
 return prefix,padded(text)
widths=json.loads(Path('tools/metrics.json').read_text())
def padded(s):
 if not s:return s
 n=len(s.encode('cp932'))
 estimate=sum(widths[ord(c)] if c.isascii() else 16 for c in s)
 target=max(n+4,int((estimate*1.08+5)/6.5)+1)
 return s.ljust(len(s)+target+target%2-n)
def generate():
 src=extract()
 jp=names(src)
 labels=(root/'actions.txt').read_text(encoding='ascii').splitlines()
 moves=(root/'moves.txt').read_text(encoding='ascii').splitlines()
 assert len(moves)==len(jp)==504 and len(labels)==48
 glossary=json.loads(Path('work/glossary/profiles.json').read_text(encoding='utf8'))
 lookup={canonical(k):v for k,v in glossary.items()}
 d={}
 refs=[]
 for i,(s,line) in enumerate(zip(jp,moves)):
  num,name=line.split('|')
  assert int(num)==i and bool(name)==bool(s)
  expected=lookup.get(canonical(s.removeprefix('技名： ')))
  assert not expected or name==expected,(i,name,expected)
  d[s]=name
  refs.append(dict(id=i,name=name,source_sha256=digest(s.encode('cp932'))))
 target=[[],[]]
 for j,line in enumerate(labels):
  title,note=line.split('|')
  raw,orig=src[1][j]
  for t,x in buttons(raw):assert orig.encode('cp932')[x:x+2]==b'\x81\x40'
  target[0].append((b'',padded('◆'+title)))
  target[1].append(instructions(raw,note))
 index=[]
 for row in src[2:]:
  index.append([jp.index(s) for _,s in row])
  target.append([(b'',padded(d[s])) for _,s in row])
 blob=pack(target)
 size=len(read(key))
 print(len(blob),'of',size,'bytes',len(refs),'terms',len(index),'fighters',max(map(len,d.values())))
 assert len(blob)<=size
 blob=blob.ljust(size,bytes(1))
 assert parse(blob)==target
 return (files[key].extent_location()*2048,blob),dict(terms=refs,actions=labels,slots=index,sha256=digest(blob),source_sha256=digest(read(key)))
def verify(f,record):
 f.seek(files[key].extent_location()*2048)
 b=f.read(files[key].data_length)
 assert digest(b)==record['sha256']
 g=parse(b)
 for j,line in enumerate(record['actions']):
  title,note=line.split('|')
  assert g[0][j][1].rstrip()=='◆'+title
  pre,text=g[1][j]
  for btn,offset in buttons(pre):assert text.encode('cp932')[offset:offset+2]==b'\x81\x40'
 for i,row in enumerate(g[2:]):
  assert [s.rstrip() for _,s in row]==[record['terms'][v]['name'] for v in record['slots'][i]]
if __name__=='__main__' and len(sys.argv)==1:generate()
