from disc import *
import subprocess
from PIL import Image,ImageDraw
b=read('/PSP_GAME/USRDIR/assets/niku_op.pmf')
proc=subprocess.run(['ffmpeg','-v','error','-f','mpeg','-i','pipe:0','-an','-vf','fps=2,scale=208:118','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],input=b[2048:],stdout=subprocess.PIPE,check=True)
size=208*118*3
for first in range(0,210,42):
 sheet=Image.new('RGB',(208*6,134*7))
 draw=ImageDraw.Draw(sheet)
 for j in range(42):
  i=first+j
  x,y=j%6*208,j//6*134
  im=Image.frombytes('RGB',(208,118),proc.stdout[i*size:(i+1)*size])
  sheet.paste(im,(x,y+16))
  draw.text((x,y),str(i/2+.25))
 sheet.save('work/source/op'+str(first)+'.jpg',quality=92)
