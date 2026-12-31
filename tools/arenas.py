from info_gim import *
import re
def arenas():
 seen=set()
 for k in sorted(files):
  if '/model/' not in k or not k.endswith('.gmo'):continue
  data=read(k)
  for m in re.finditer(rb'MIG\.00\.1PSP',data):
   a=m.start()
   b=data[a:a+16+struct.unpack_from('<I',data,a+20)[0]]
   if b in seen:continue
   seen.add(b)
   yield k,a,b
if __name__=='__main__':
 sheet=Image.new('RGB',(960,2000),'gray')
 for j,(k,a,b) in enumerate(arenas()):
  try:
   o,p,r,pal=next(pictures(b))
   im=Image.fromarray(pal[r])
   im.thumbnail((119,104))
   x,y=j%8*120,j//8*125
   sheet.paste(im,(x,y+16))
   ImageDraw.Draw(sheet).text((x,y),str(j)+' '+k.split('/')[-1][:-4])
  except Exception as e:print(j,type(e),b[68:78].hex())
 print(j)
 sheet.crop((0,0,960,y+125)).save('work/source/arenas.png')
