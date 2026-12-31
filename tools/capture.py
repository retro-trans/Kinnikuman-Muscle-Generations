from debug import *
from PIL import Image
def capture(keys):
 d=Debug()
 for k in keys:
  if k.isdecimal():time.sleep(int(k)/10)
  else:d.press(k);time.sleep(.35)
 time.sleep(.8)
 d.shot('test')
 Image.open(sorted((ROOT/'work/ui').glob('*test.png'))[-1]).resize((480,272)).save(ROOT/'work/ui/current.png')
if __name__=='__main__':capture(sys.argv[1:])
