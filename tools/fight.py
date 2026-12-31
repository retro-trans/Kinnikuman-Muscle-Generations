from bout import *
import numpy as np
def fight():
 deadline=time.time()+420
 missing=0
 last=0
 while time.time()<deadline:
  img=np.asarray(shot()).astype(int)
  gray=img[14:26,8:154].min(axis=2)
  if (gray>170).sum()<160:
   missing+=1
   if missing>=5:return
   time.sleep(.8)
   continue
  missing=0
  full=np.any((img[:13,141:154,0]>190)&(img[:13,141:154,1]>160)&(img[:13,141:154,2]<70))
  print('Meter',full,flush=True)
  for i in range(14):
   if full and i%3==0:
    press('rtrigger',4)
    press('ltrigger',4)
   elif i in (9,10,11,12):press('circle',4)
   else:press('cross',4)
   time.sleep(.14)
if __name__=='__main__':fight()
