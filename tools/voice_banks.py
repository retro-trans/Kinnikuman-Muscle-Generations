"""Inventory ULJS00046 PPVA sample banks. Standalone listening copies remain in work/source."""
from disc import files,read,struct
from pathlib import Path
from hashlib import sha256
from array import array
import json,sys,wave
from collections import Counter
root=Path('work/source/banks')
def pcm(data):
 s1=s2=0
 samples=array('h')
 for i in range(0,len(data),16):
  f=data[i]>>4
  shift=data[i]&15
  assert f<=4 and shift<=12
  a,b=((0,0),(60,0),(115,-52),(98,-55),(122,-60))[f]
  if data[i+1]==7:continue
  for v in data[i+2:i+16]:
   for n in (v&15,v>>4):
    x=(((n^8)-8)<<12)>>shift
    x+=((s1*a+s2*b+32)>>6)
    s2,s1=s1,max(-32768,min(32767,x))
    samples.append(s1)
 return samples.tobytes()
def records():
 for k in sorted(files):
  if not k.endswith('.phd'):continue
  header=read(k)
  target=k[:-2]+'bd'
  bank=read(target)
  name=Path(k).stem
  assert header.startswith(b'PPHD')
  va=struct.unpack_from('<I',header,24)[0]
  assert header[va:va+4]==b'PPVA' and len(header)==va+8+struct.unpack_from('<I',header,va+4)[0]
  start,end=struct.unpack_from('<II',header,va+16)
  assert len(header)==va+32+16*(end-start+1)
  at=0
  for i in range(start,end+1):
   p=va+32+16*(i-start)
   pos,rate,length,flag=struct.unpack_from('<4I',header,p)
   if pos==0xffffffff:
    assert name=='se' and rate==length==flag==pos
    continue
   assert pos==at and length%16==0 and length and rate in (11025,13000,16000,18000,22050,24000),(k,i,pos,at,length)
   raw=bank[pos:pos+length]
   at+=length
   if name!='se':assert raw[-15]==7 and raw[1::16].count(7)==1
   key=f'{name}_{i:02}'
   yield key,raw,dict(file=target,offset=pos,rate=rate,length=length,seconds=round((length//16-raw[1::16].count(7))*28/rate,4),sha256=sha256(raw).hexdigest())
  assert at==len(bank)
def export():
 root.mkdir(exist_ok=True)
 out={}
 for key,raw,r in records():
  out[key]=r
  if '--write' in sys.argv:
   with wave.open(str(root/(key+'.wav')),'wb') as w:
    w.setparams((1,2,r['rate'],0,'NONE','none'))
    w.writeframes(pcm(raw))
 assert len([k for k in out if not k.startswith('se_')])==591
 print(len(out),len(set(r['sha256'] for r in out.values())),sum(r['seconds'] for k,r in out.items() if not k.startswith('se_')))
 if '--write' in sys.argv:(root/'samples.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':export()
