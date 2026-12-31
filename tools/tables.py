from disc import *
def table(b):
 def u(p):return struct.unpack_from('<I',b,p)[0]
 for j in range(u(0)//4):
  start=u(j*4)
  end=u((j+1)*4) if (j+1)*4<u(0) else len(b)
  assert start<end<=len(b)
  row=[]
  for p in range(start,u(start),4):
   a=u(p)
   assert start<a<end
   row.append(b[a:b.index(0,a,end)].decode('cp932'))
  yield row
if __name__=='__main__':
 for n,o,b in members(read(fed)):
  if n.endswith('bin') and n!='credit.bin':
   rows=list(table(b));print(n,len(rows),rows[0][:4])
   if n.startswith('W'): 
    for j,r in enumerate(rows):print(j,'|'.join(r))
import unicodedata,json
from pathlib import Path
def pack(rows):
 out=bytearray(len(rows)*4)
 for j,row in enumerate(rows):
  if j:out.extend(bytes(-len(out)%4))
  start=len(out)
  struct.pack_into('<I',out,j*4,start)
  out.extend(bytes(4*len(row)))
  for i,s in enumerate(row):
   struct.pack_into('<I',out,start+i*4,len(out))
   out.extend(s.encode('cp932')+bytes(1))
 return bytes(out)
def profiles(src):
 lines=Path('work/translation/en/profiles.txt').read_text().splitlines()
 rows=[]
 for j,(line,r) in enumerate(zip(lines,src,strict=True)):
  a=line.split('|')
  if j:
   stats=[unicodedata.normalize('NFKC',s).replace('万パワー','0000').replace('~','-') for s in r[3:6]]
   stats[0]=f'{int(stats[0]):,}'
   a[3:3]=stats
  a+=['']*(9-len(a))
  assert [bool(x) for x in r]==[bool(x) for x in a]
  rows.append(a)
 return rows
def credits(b):
 count=struct.unpack_from('<I',b)[0]
 offsets=struct.unpack_from(f'<{count}I',b,4)
 return [b[p:b.index(0,p)].decode('cp932') for p in offsets]

def packcredits(rows):
 out=bytearray(4+len(rows)*4)
 struct.pack_into('<I',out,0,len(rows))
 for j,s in enumerate(rows):
  assert s[:3].isdigit() and len(s)>3 and chr(0) not in s
  struct.pack_into('<I',out,4+4*j,len(out))
  out.extend(s.encode('cp932')+bytes(1))
 return bytes(out)
