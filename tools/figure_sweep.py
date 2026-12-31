"""Opt-in collection detail preview. Start on a detail screen with the default number sort."""
from debug import *
from qa_state import state as quick_state
from PIL import Image
import numpy as np
base=ROOT/'work/ui/KMG-0.1.30/collection'
base.mkdir(exist_ok=True)
data=json.loads((ROOT/'work/translation/en/collection.en.json').read_text())
metrics=json.loads((ROOT/'tools/metrics.json').read_text())
def pixels(s):
 return sum(metrics[ord(c)] for c in s)
def risk(k):
 r=data[k]
 return max(pixels(r['name'])/152,pixels(r['origin'])/109,max(map(pixels,r['lines']))/174)
def open_detail(d,i):
 pc=0x8864068
 assert d.call('game.status')['game']['id']=='ULJS00046' and 1<=i<=475
 assert d.call('memory.disasm',address=pc,count=1)['lines'][0]['encoding']==0x52800010
 assert not d.call('cpu.breakpoint.list')['breakpoints']
 d.call('cpu.breakpoint.add',address=pc)
 try:
  d.ws.send(json.dumps(dict(event='input.buttons.press',button='circle',duration=8)))
  for _ in range(25):
   time.sleep(.06)
   state=d.call('cpu.status')
   if state['stepping']:break
  if not state["stepping"]:raise TimeoutError("List not ready")
  assert state["pc"]==pc,state
  regs=d.call('cpu.getAllRegs')['categories'][0]['uintValues']
  assert 0<=regs[17]<475 and d.read(regs[16],4)==bytes.fromhex('38cb9a08')
  obj=int.from_bytes(d.read(regs[16]+0x28,4),'little')
  assert d.read(obj+0x38,12)==bytes.fromhex('000001000200030004000500')
  d.call('cpu.setReg',name='s1',value=i-1)
  d.call('cpu.setReg',name='s4',value=1)
 finally:
  d.call('cpu.breakpoint.remove',address=pc)
  if d.call('cpu.status')['stepping']:d.ws.send(json.dumps({'event':'cpu.resume'}))
def spans(im):
 a=np.asarray(im).astype(int)
 spans=[]
 for j in range(8):
  y=99+16*j
  x=np.where((a[y:y+14,220:400,:].min(axis=2)>140).any(axis=0))[0]
  spans.append(int(x[-1]) if len(x) else 0)
 return spans
if __name__=='__main__':
 assert sys.argv[1]=='--preview'
 d=Debug()
 todo=[k for k in sorted(data,key=risk,reverse=True) if not (base/(k+'.png')).exists()]
 quick_state('slot 4')
 assert (EMU/'memstick/PSP/PPSSPP_STATE/ULJS00046_1.02_3.ppst').exists()
 first=True
 for k in todo[:int(sys.argv[2]) if len(sys.argv)>2 else None]:
  for attempt in range(3):
   if first or attempt:
    quick_state('load state')
    time.sleep(1.4+attempt)
    first=False
   else:
    d.call('input.buttons.press',button='cross',duration=3)
    time.sleep(.85)
   try:
    open_detail(d,int(k[1:]))
    break
   except TimeoutError:pass
  else:raise RuntimeError('Check collection state')
  time.sleep(.8)
  for _ in range(4):
   d.shot('figure')
   path=max((ROOT/'work/ui').glob('*_figure.png'))
   im=Image.open(path).resize((480,272))
   w=spans(im)
   if abs(w[0]-pixels(data[k]['lines'][0]))<12 and w[len(data[k]['lines'])-1]>0:break
   time.sleep(.45)
  else:raise RuntimeError((k,w,data[k]['lines']))
  im.save(base/(k+'.png'))
  print(k,w,flush=True)
