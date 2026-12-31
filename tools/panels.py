"""Start in an open detail panel. Return to list before each direct preview."""
from debug import *
from PIL import Image
import runpy
ids=[int(a) for a in sys.argv[1:] if a.isdigit()]
assert ids and min(ids)>0 and max(ids)<=475
folder=ROOT/'work/ui'/sorted((ROOT/'work/output').glob('KMG-*.iso'),key=lambda f:f.stat().st_mtime)[-1].stem
print(folder,ids[:3],ids[-1])
if '--write' not in sys.argv:sys.exit()
folder.mkdir(exist_ok=True)
d=Debug()
for idx in ids:
 d.press('cross')
 time.sleep(2.0)
 sys.argv=['detail.py',str(idx),'--write']
 ns=runpy.run_path(str(ROOT/'tools/detail.py'),run_name='__main__')
 ns['d'].ws.close()
 time.sleep(2.0)
 d.shot(f'K{idx:03d}')
 p=max((ROOT/'work/ui').glob(f'[0-9]*_K{idx:03d}.png'))
 with Image.open(p) as im:
  im.resize((480,272)).save(folder/f'K{idx:03d}.png')

