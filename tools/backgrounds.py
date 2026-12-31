from info_gim import *
import collections,re
groups=collections.defaultdict(list)
for k in sorted(files):
 if '/fe/texture/' in k and re.search(r'_[0-9][0-9]\.gim$',k):
  name=k.split('/')[-1][:-7]
  groups[name].append(k)
sheet=Image.new('RGB',(960,1700))
j=0
for name,paths in groups.items():
 if len(paths)<12 or name.startswith('Ws'):continue
 print(name,len(paths))
 images=[]
 for k in paths:
  o,p,r,pal=next(pictures(read(k)))
  if r.shape[1]<=64:images.append(pal[r])
 if not images:continue
 im=Image.fromarray(np.hstack(images))
 im.thumbnail((240,136))
 x,y=j%4*240,j//4*160
 sheet.paste(im,(x,y+16))
 ImageDraw.Draw(sheet).text((x,y),name)
 j+=1
sheet.crop((0,0,960,160*((j+3)//4))).save('work/source/backs.png')
