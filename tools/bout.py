from debug import *
from PIL import Image
d=Debug()
folder=ROOT/'work/ui/KMG-0.1.36'
def shot():
 d.shot('bout')
 p=max((ROOT/'work/ui').glob('*_bout.png'))
 im=Image.open(p).resize((480,272))
 im.save(folder/p.name)
 return im
def press(key,duration=3):d.call('input.buttons.press',button=key,duration=duration)
if __name__=='__main__':
 assert d.call('game.status')['game']['id']=='ULJS00046'
 t=time.monotonic()
 count=0
 while time.monotonic()-t<int(sys.argv[1]):
  if count%30==0:
   im=shot()
   if im.getpixel((55,20))[0]<35 and im.getpixel((375,20))[0]<35:break
  if count%30 in (13,15):
   press('ltrigger',6)
   press('rtrigger',6)
  elif count%30 in (18,20,22,24):
   press('ltrigger',5)
   press('circle')
  else:press('cross')
  count+=1
  time.sleep(.115)
 shot()
