from pathlib import Path
from PIL import Image,ImageDraw
files=sorted(Path('work/emulator/ppsspp/memstick/PSP/TEXTURES/ULJS00046/new').glob('*.png'))
if __name__=='__main__':
 s=Image.new('RGB',(840,120*((len(files)+9)//10)),'gray')
 for i,p in enumerate(files):
  im=Image.open(p)
  if im.height<im.width:continue
  im.thumbnail((82,96))
  x,y=i%10*84,i//10*120
  s.paste(im,(x,y+15))
  ImageDraw.Draw(s).text((x,y),str(i))
 s.resize((560,s.height*2//3)).save('work/source/live.png')
