from debug import *
from PIL import Image
d=Debug()
for i in range(int(sys.argv[1])):
 d.press('right')
 time.sleep(.47)
 d.shot('profile')
 f=max((ROOT/'work/ui').glob('*profile.png'))
 im=Image.open(f).resize((480,272))
 im.save(ROOT/f'work/ui/check{i:02d}.png')
