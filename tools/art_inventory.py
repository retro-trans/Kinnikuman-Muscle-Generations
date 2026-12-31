from info_gim import *
import re
seen=set()
entries=[]
for k in sorted(files):
 if not k.endswith('.gim') or '/fe/texture/' not in k:continue
 name=k.split('/')[-1][:-4]
 group=re.sub('[0-9]+','#',name)
 if group.startswith(('Ws','PR_', 'DKKA','trophy','KK')) or '/KK/' in k or 'bg' in group.lower() or group.startswith(('K_vb','Pr#')):
  if group in seen:continue
 seen.add(group)
 try:
  for i,(_,_,r,pal) in enumerate(pictures(read(k))):
   im=Image.fromarray(pal[r])
   im.thumbnail((134,79))
   entries.append((name+' '+str(i),im))
 except Exception as err:print(name,type(err).__name__)
for page in range(0,len(entries),80):
 sheet=Image.new('RGB',(1120,1000),'#525463')
 d=ImageDraw.Draw(sheet)
 for j,(name,im) in enumerate(entries[page:page+80]):
  x,y=j%8*140,j//8*100
  d.text((x,y),name)
  sheet.paste(im,(x,y+16),im)
 sheet.save('work/source/inventory%d.png'%(page//80))
print(len(entries))
