from debug import *
from PIL import Image
folder=ROOT/'work/ui'/sys.argv[1]
d=Debug()
start=time.monotonic()
for i in range(int(sys.argv[2])):
 time.sleep(max(0,start+i-time.monotonic()))
 d.shot('movie')
 p=sorted((ROOT/'work/ui').glob('*_movie.png'))[-1]
 Image.open(p).resize((480,272)).save(folder/f'op{i:03}.png')

