from results import masks
import numpy as np
tiles={'OpBg':range(10,15),'tt':range(1,16),'K_vb':range(1,11),'Bskbg':range(8,16),'TuBG':range(10,15),'Vstbg':range(11,16)}
names={f'{group}_{i:02}.gim' for group,ids in tiles.items() for i in ids if group!='Bskbg' or i not in [11,12]}
def paint(name,r,pal):
 group,idx=name[:-4].rsplit('_',1)
 left=32*(int(idx)-1)
 masks_by_label=masks()
 texts=list(masks_by_label)[-12:]
 def panel(x,y,w,h,ids,dy,bg=240,ink=10):
  a=max(left,x)
  b=min(left+32,x+w)
  if b<=a:return
  plane=np.zeros((h,w),np.uint8)
  for i,n in enumerate(ids):
   mask=masks_by_label[texts[n]]
   mh,mw=mask.shape
   yy=(h-(len(ids)-1)*dy-mh)//2+i*dy
   xx=(w-mw)//2
   plane[yy:yy+mh,xx:xx+mw]=mask
  gray=bg+(ink-bg)*plane.astype(float)/255
  distance=np.sum((pal[:,:3].astype(float)-np.arange(256)[:,None,None])**2,axis=2)
  distance[:,pal[:,3]<200]=1e6
  r[y:y+h,a-left:b-left]=distance.argmin(1)[gray[:,a-x:b-x].astype(int)]
 if group=='K_vb':panel(15,40,289,48,[0,1,2],15)
 if group=='Bskbg':
  panel(248,110,71,27,[3,4,5],8,8,255)
  panel(407,110,67,21,[6,7],9,8,255)
 if group=='TuBG':
  panel(311,93,49,7,[8],7,242,0)
  panel(404,96,29,19,[9,10],9,155,0)
 if group=='Vstbg':panel(345,230,134,26,[11],21,115,0)


 if group=='tt':
  import title_screen
  title_screen.paint(name,r,pal)
 if group=='OpBg':
  texts=['ALL BOWLS','LIMITED TIME','300 YEN','AUTO']
  panel(331,68,85,19,[0],14,15,255)
  panel(331,95,85,16,[1],12,245,10)
  panel(331,113,85,36,[2],25,10,255)
  panel(300,165,22,7,[3],6,238,12)
