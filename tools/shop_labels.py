"""Letter signs painted into the main menu's background layers."""
from pathlib import Path
from PIL import ImageColor
from arena_labels import label
import numpy as np,json
entries=json.loads(Path('work/translation/en/shops.en.json').read_text())
names={row[0] for row in entries}
def paint(name,r,pal):
 for n,x,y,w,h,s,bg,fg in entries:
  if n!=name:continue
  tile=r[y:y+h,x:x+w]
  assert tile.shape==(h,w)
  ramp=np.linspace(ImageColor.getrgb(bg),ImageColor.getrgb(fg),256)
  dist=((ramp[:,None,:]-pal[:,None,:3].transpose(1,0,2))**2).sum(2)
  dist[:,pal[:,3]<240]=1e9
  mask=label(w,h,0,[s])
  keep=pal[tile,3]>=240
  tile[keep]=dist.argmin(1)[mask[keep]]
