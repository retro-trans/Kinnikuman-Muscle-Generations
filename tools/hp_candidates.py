import numpy as np
from pathlib import Path
for typ in ['<i2','<i4','<f4']:
 data=np.array([np.fromfile(f'work/source/bout{i}.dat',dtype=typ) for i in range(12)])
 ix=np.where((data.max(0)<=10000)&(data.min(0)>=0)&(data[0]>data[-1])&((data[1:]<=data[:-1]).all(0))&((data[1:]<data[:-1]).sum(0)>=3))[0]
 print(typ,len(ix))
 for i in ix[:6]:print(hex(0x89d0000+i*data.itemsize),data[:,i])
