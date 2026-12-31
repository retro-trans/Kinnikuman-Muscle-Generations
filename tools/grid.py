from PIL import Image
from pathlib import Path
import sys
root=Path('work/ui')/sys.argv[1]
start=int(sys.argv[2])
out=Image.new('RGB',(4*194,4*144))
for i in range(16):
 p=root/f'K{start+i:03d}.png'
 if p.is_file():out.paste(Image.open(p).crop((216,91,410,235)),(i%4*194,i//4*144))
out.save('work/source/qa.png')
