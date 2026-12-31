"""Make a proof sheet of the closest-fitting actual text spans."""
from figure_sweep import *
from PIL import ImageDraw
report=json.loads((base/'fit.json').read_text())
sheet=Image.new('RGB',(960,850),'#121625')
draw=ImageDraw.Draw(sheet)
seen=set()
for row,kind in enumerate(('body','name','origin','power')):
 def used(k):
  span=report[k][kind]
  return max(span) if kind=='body' else span[1]-span[0]+1
 draw.text((10,210*row+6),kind.upper(),fill='#f5df70')
 names=[]
 for k in sorted(report,key=used,reverse=True):
  text=data[k][kind]
  if text in names:continue
  j=len(names)
  names.append(text)
  if j==18:break
  x=6+j%3*320
  y=210*row+27+j//3*30
  with Image.open(base/(k+'.png')) as im:
   line=report[k]['body'].index(max(report[k]['body']))
   top=98+16*line
   crop={'body':(218,top,404,top+17),'name':(31,211,211,232),'origin':(281,66,405,85),'power':(281,50,405,67)}[kind]
   sheet.paste(im.crop(crop),(x+52,y))
   draw.text((x,y+2),k)
   draw.text((x+245,y+2),str(used(k))+' px',fill='#94c5df')
sheet.save(base/'tightest.png')
