from debug import *
import runpy
from PIL import Image
d=Debug()
for i in range(int(sys.argv[1]),int(sys.argv[2])+1):
 d.press('cross')
 time.sleep(1.35)
 d.press('down')
 time.sleep(.5)
 runpy.run_path('tools/detail.py',run_name='__main__')
 time.sleep(1.35)
 d.shot(f'K{i:03d}')
 im=Image.open(max((ROOT/'work/ui').glob(f'[0-9]*_K{i:03d}.png'))).resize((480,272))
 im.save(ROOT/f'work/ui/K{i:03d}.png')

