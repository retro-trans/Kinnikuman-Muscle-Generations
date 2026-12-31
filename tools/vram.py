from debug import *
from PIL import Image
d=Debug()
for key in sys.argv[1:]:
 d.press(key);time.sleep(1)
b=d.read(0x4000000,0x110000)
print(len(b),len(set(b)),b[:8])
for j in range(2):
 Image.frombytes('RGBA',(512,272),b[557056*j:]).crop((0,0,480,272)).convert('RGB').save(f'work/ui/v{j}.png')
