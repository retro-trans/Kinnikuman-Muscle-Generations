"""Generate conditional CWCheat text replacements for PPSSPP ULJS00046 v1.02."""
from pathlib import Path
import json,sys
root=Path('work/translation/en')
destination=Path('work/output/PPSSPP/PSP/Cheats/ULJS00046.ini')
def labels():
 result={}
 for group in ('hints','menus','viewer','system','rosters','tag','battle','network','extra'):
  rows=json.loads((root/(group+'.en.json')).read_text(encoding='utf8'))
  for key,r in rows.items():
   a=int(key,16)
   assert a not in result and 0x089a0000<=a<0x089d4000 and a%4==0
   size=r['length']+int(not r.get('fixed',False))
   raw=r['en'].encode(r.get('encoding','cp932'))
   assert len(raw)==size if r.get('fixed') else len(raw)<size
   result[a]=raw.ljust(size,b'\0')
 return result
def generate():
 # Limit every group to 240 commands so E0 skip counts fit one byte.
 # Test the game's static tag-call pointer and skip already-applied groups.
 rows=labels()
 instructions=['_S ULJS-00046','_G Kinnikuman Muscle Generations v1.02','_C1 English text (ULJS00046 v1.02 only)']
 count=0
 def emit(a,b):
  instructions.append(f'_L 0x{a:08X} 0x{b:08X}')
 def flush(batch):
  nonlocal count
  if not batch:return
  count+=1
  n=len(batch)
  assert n<=240
  emit(0xe00025f8|((n+2)<<16),0x001cc5d8)
  emit(0xe000089a|((n+1)<<16),0x001cc5da)
  emit(0xe0000000|(n<<16)|(batch[0][1]&65535),0x10000000|(batch[0][0]&0x0fffffff))
  for entry in batch:emit(*entry)
  batch.clear()
 batch=[]
 last=0
 for a,b in sorted(rows.items()):
  assert a>=last
  last=a+len(b)
  if len(batch)+len(b)//4+3>240:flush(batch)
  off=0
  for size,op in [(4,0x20000000),(2,0x10000000),(1,0)]:
   while len(b)-off>=size:
    batch.append((op|(a+off-0x08800000),int.from_bytes(b[off:off+size],'little')))
    off+=size
 flush(batch)
 print(len(rows),'slots',count,'batches',len(instructions)-3,'lines')
 return '\n'.join(instructions)+'\n'
def check(data):
 ops=[tuple(int(x,16) for x in l.split()[1:]) for l in data.splitlines() if l.startswith('_L ')]
 # Exercise matching and nonmatching layouts and the second invocation.
 def run(ptr,mem):
  pc=writes=0
  while pc<len(ops):
   a,v=ops[pc]
   pc+=1
   if a>>24==0xe0:
    q=(v&0xfffffff)+0x08800000
    value={0x89cc5d8:ptr&65535,0x89cc5da:ptr>>16}.get(q,mem.get(q,255)+256*mem.get(q+1,255))
    if (value==(a&65535))==bool(v>>28):pc+=(a>>16)&255
   else:
    q=(a&0xfffffff)+0x08800000
    for byte in v.to_bytes(1<<(a>>28),'little'):
     mem[q]=byte
     q+=1
     writes+=1
  assert pc==len(ops)
  return writes
 ptr=0x89a25f8
 assert not run(ptr+4,{}) and not run(ptr+65536,{})
 mem={}
 expected={a+i:b for a,s in labels().items() for i,b in enumerate(s)}
 assert run(ptr,mem)==len(expected) and mem==expected and not run(ptr,mem)
if __name__=='__main__':
 data=generate()
 check(data)
 if '--write' in sys.argv:
  destination.parent.mkdir(parents=True,exist_ok=True)
  destination.write_bytes(data.encode('ascii'))
