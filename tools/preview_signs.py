from hud import *
for group in signs.tiles:
 imgs=[]
 for k in sorted(files):
  name=k.split('/')[-1]
  if name.startswith(group+'_'):
   b=read(k)
   if name in signs.names:b=glyphs(name,b,False)
   o,p,r,pal=next(pictures(b))
   imgs.append(pal[r])
 Image.fromarray(np.hstack(imgs)).save('work/source/test'+group+'.png')
