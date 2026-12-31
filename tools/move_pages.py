"""Start on Basic, first line of Move List, during an ordinary paused match."""
from debug import *
from PIL import Image
counts=[7,11,13,9,2,6]
def pages(count):
 return sorted(set(range(0,max(1,count-3),4))|{max(0,count-4)})
if __name__=='__main__':
 print([pages(c) for c in counts])
 if '--write' not in sys.argv:sys.exit()
 d=Debug()
 assert d.call('game.status')['game']['id']=='ULJS00046'
 folder=ROOT/'work/ui'/max((ROOT/'work/output').glob('KMG-*.iso'),key=lambda p:p.stat().st_mtime).stem
 if '--layout' in sys.argv:
  layout=int(sys.argv[sys.argv.index('--layout')+1])
  assert layout in (1,2)
  folder=folder/f'type{layout}'
 folder.mkdir(exist_ok=True)
 for tab,count in enumerate(counts):
  if tab:
   d.press('rtrigger')
   time.sleep(.7)
  last=0
  for top in pages(count):
   for _ in range(top-last):
    d.press('down')
    time.sleep(.32)
   time.sleep(.55)
   name=f'list{tab}-{top}'
   d.shot(name)
   p=max((ROOT/'work/ui').glob(f'[0-9]*_{name}.png'))
   with Image.open(p) as im:im.resize((480,272)).save(folder/(name+'.png'))
   last=top
