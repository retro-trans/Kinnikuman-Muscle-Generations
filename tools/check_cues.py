from PIL import Image
from pathlib import Path
folder=Path('work/ui/KMG-0.1.20')
sheet=Image.new('RGB',(960,16*40))
for j,i in enumerate([11,15,20,23,26,30,46,53,59,65,70,73,76,82,95,124]):
 im=Image.open(folder/f'op{i:03}.png')
 sheet.paste(im.crop((0,232,480,272)),(0,40*j))
 im=Image.open(folder/f'op{i+1:03}.png')
 sheet.paste(im.crop((0,232,480,272)),(480,40*j))
sheet.save(folder/'captions.png')
