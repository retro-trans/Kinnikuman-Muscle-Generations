from pmf_info import *
from pathlib import Path
from hashlib import sha256
f=Path('work/output/KMG-0.1.36.iso')
with f.open('rb') as stream:
 stream.seek(files['/PSP_GAME/USRDIR/assets/niku_op.pmf'].extent_location()*2048)
 patched=stream.read(len(b))
data=bytearray(patched)
for i,j in spans:data[i:j]=b[i:j]
assert data==b
stream=b''.join(patched[i:j] for i,j in spans)
indices=[m.start() for m in re.finditer(b'\0\0\0\1\x09',stream)]
assert len(indices)==3714
assert all(bisect.bisect_left(indices,x)==round((ticks(s)-90000)/3003) for x,p,s in pts)
print(len(pts),'timestamps match',sha256(patched).hexdigest())
