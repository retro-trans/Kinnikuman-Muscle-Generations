from pathlib import Path
from PIL import Image
folder=Path('work/ui/KMG-0.1.22')
sheet=Image.new('RGB',(480,9*48))
for j,i in enumerate([16,21,22,25,29,32,35,36,39]):
 im=Image.open(folder/f'op{i:03}.png')
 sheet.paste(im.crop((0,0,480,48)),(0,j*48))
sheet.save(folder/'announcers.png')
