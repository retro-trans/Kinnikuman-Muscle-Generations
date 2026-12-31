from PIL import Image,ImageDraw
from pathlib import Path
root=Path('work/ui/KMG-0.1.26/ending')
sheet=Image.new('RGB',(960,1110))
for j,i in enumerate(range(21,129,2)):
 p=root/f'op{i:03}.png'
 if not p.exists():continue
 x,y=j%6*160,j//6*120
 sheet.paste(Image.open(p).resize((159,90)),(x,y))
 ImageDraw.Draw(sheet).text((x,y+91),str(i))
sheet.save(root/'index.jpg',quality=90)
