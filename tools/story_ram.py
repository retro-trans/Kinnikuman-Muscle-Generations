from debug import *
from story import generate,struct
d=Debug()
b=generate()[1]
data=d.read(0x9800000,0x800000)
i=data.index(b[360:420])-360
a=i+0x9800000
assert i>=0
expected=struct.pack('<90I',*(a+x for x in struct.unpack_from('<90I',b)))+b[360:]
assert data[i:i+len(b)]==expected
print('Verified 90 live dialogue pointers and payload at',hex(a))
