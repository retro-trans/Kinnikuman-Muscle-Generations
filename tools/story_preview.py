"""Render each installed story line at the second Dream Tag prompt, in the private emulator only."""
from qa_state import *
from story import generate,decode,struct
from PIL import Image
import numpy as np
base=0x9901780
display=0x9ffd6c0
target=ROOT/'work/ui/KMG-0.1.29/story'
target.mkdir(exist_ok=True)
def run(ids):
 b=generate()[1]
 lines=decode(b)
 pointers=struct.pack('<90I',*(base+x for x in struct.unpack_from('<90I',b)))
 d=Debug()
 game=d.call('game.status')['game']
 assert (game['id'],game['version'])==('ULJS00046','1.02')
 assert (EMU/'memstick/PSP/PPSSPP_STATE/ULJS00046_1.02_4.ppst').is_file()
 def shown(i):
  s=lines[i].encode('utf-16-le')+bytes(2)
  return d.read(display,len(s))==s
 state('slot 5')
 time.sleep(.4)
 for i in ids:
  assert 0<=i<90
  if (target/f'S{i:03}.png').exists():continue
  state('load state')
  time.sleep(.45)
  for _ in range(60):
   if shown(1) and d.read(base,360)==pointers:break
   time.sleep(.15)
  else:raise RuntimeError('expected first Dream Tag line')
  assert d.read(base+360,len(b)-360)==b[360:]
  time.sleep(.3)
  d.write(base,pointers[4*i:4*i+4])
  d.press('circle')
  for _ in range(60):
   if shown(i):break
   time.sleep(.1)
  else:raise RuntimeError(f'no text change at {i}')
  d.write(base,pointers[:4])
  time.sleep(1.2)
  d.shot('dialogue')
  p=max((ROOT/'work/ui').glob('*_dialogue.png'))
  im=Image.open(p).resize((480,272))
  r=np.asarray(im.convert('L'))[226:249,12:468]
  assert np.median(r)>235 and np.min(r)<70,(i,np.median(r))
  im.save(target/f'S{i:03}.png')
  print(i,lines[i],flush=True)
if __name__=='__main__':
 assert sys.argv[1]=='--preview'
 run([int(v) for v in sys.argv[2:]] or range(90))
