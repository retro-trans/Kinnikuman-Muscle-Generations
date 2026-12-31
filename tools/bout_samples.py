from debug import *
import numpy as np
d=Debug()
for i in range(12):
 buf=base64.b64decode(d.call('memory.read',address=0x89d0000,size=0x600000)['base64'])
 Path(f'work/source/bout{i}.dat').write_bytes(buf)
 time.sleep(3)
