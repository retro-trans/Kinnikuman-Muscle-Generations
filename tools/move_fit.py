"""QA only. Open Survival as Kinnikuman, Type 1, pause on Grab at Front Throw 1."""
import sys,struct,json,time
from commands import generate,widths
from debug import Debug,ROOT
from PIL import Image
import numpy as np
folder=ROOT/'work/ui/KMG-0.1.30/moves'
p=0x9b68b00
def u(b,i):return struct.unpack_from('<I',b,i)[0]
def pixels(name):return sum(widths[ord(c)] for c in name)
def measure(im):
 a=np.array(im.convert('RGB'))
 spans=[]
 for y in (104,148,192,236):
  x=np.where((a[y-6:y+7,22:,:].min(axis=2)>172).any(axis=0))[0]
  spans.append(int(x[-1]+1) if len(x) else 0)
 return spans
def targets():
 (_,b),rec=generate()
 lookup={}
 for j,row in enumerate(rec['slots']):
  for k,t in enumerate(row):
   name=rec['terms'][t]['name']
   start=u(b,u(b,4*(j+2))+4*k)
   assert b[start:b.index(0,start)].decode().strip()==name
   if name:lookup[t]=(name,p+start)
 assert len(lookup)==503
 return b,lookup
def run(preview):
 b,lookup=targets()
 ids=sorted(lookup,key=lambda t:-pixels(lookup[t][0]))
 ids.append(ids[0])
 folder.mkdir(exist_ok=True)
 results=[]
 if preview:
  d=Debug()
  assert d.call('game.status')['game']['id']=='ULJS00046'
  a=u(b,48)+72
  orig=struct.pack('<4I',*(u(b,a+j)+p for j in range(0,16,4)))
  assert d.read(p+a,16)==orig
  m=d.read(p,len(b))
  for s,q in lookup.values():assert m[q-p:m.index(0,q-p)].decode().strip()==s
 try:
  for n in range(0,len(ids),4):
   ts=ids[n:n+4]
   names=[lookup[t][0] for t in ts]
   path=folder/f'grab{n//4:03}.png'
   if preview and not path.exists():
    d.press('cross')
    time.sleep(.43)
    d.write(p+a,struct.pack('<4I',*(lookup[t][1] for t in ts)))
    d.press('circle')
    time.sleep(.62)
    for attempt in range(5):
     d.shot('moveQA')
     src=max((ROOT/'work/ui').glob('*_moveQA.png'))
     with Image.open(src) as im:frame=im.resize((480,272))
     src.unlink()
     if all(abs(x-pixels(s))<12 for x,s in zip(measure(frame),names)):break
     time.sleep(.4)
    else:raise AssertionError((names,measure(frame),list(map(pixels,names))))
    frame.save(path)
   with Image.open(path) as im:spans=measure(im)
   for j,(s,w,t) in enumerate(zip(names,spans,ts)):
    assert abs(w-pixels(s))<12 and 0<w<440,(s,w,pixels(s))
    results.append(dict(file=path.name,row=j,id=t,text=s,width=w,estimate=round(pixels(s),2)))
 finally:
  if preview:
   d.write(p+a,orig)
   assert d.read(p+a,16)==orig
   d.press('cross')
 assert len(set(r['id'] for r in results))==503
 print(max(results,key=lambda r:r['width']))
 (folder/'measurements.json').write_text(json.dumps(results,indent=1))
if __name__=='__main__':
 assert sys.argv[1] in ('--preview','--verify')
 run(sys.argv[1]=='--preview')
