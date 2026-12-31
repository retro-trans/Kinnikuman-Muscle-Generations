"""Re-encode legacy single-window patches after independently checking the result."""
from build import *
import tempfile
sys.path.insert(0,'work/source/verify_lib')
import pyxdelta
def convert(path,original,write):
 old=path.read_bytes()
 intended=apply(original,old)
 digest=sha256(intended).hexdigest()
 if path.with_suffix('.iso').exists():assert path.with_suffix('.iso').read_bytes()==intended
 lo=files[fed].extent_location()*2048
 end=lo+files[fed].data_length
 assert original[:lo]==intended[:lo] and original[end:]==intended[end:]
 edits=[]
 for n,o,b in members(read(fed)):
  start=lo+o
  t=intended[start:start+len(b)]
  if t==b:continue
  if n=='kinkesitext.bin':
   orig=list(table(b));new=list(table(t))
   changed=max(i for i,r in enumerate(orig) if r!=new[i])+1
   if changed<len(orig):t=t[:struct.unpack_from('<I',b,changed*4)[0]]
  edits.append((start,t))
 new=delta(len(original),edits)
 assert apply(original,new)==intended
 print(path.name,len(old),len(new),digest,flush=True)
 if write:
  with tempfile.TemporaryDirectory(dir='work/source') as folder:
   tmp=Path(folder)/path.name
   check=Path(folder)/'check.iso'
   tmp.write_bytes(new)
   if not pyxdelta.decode(iso,str(tmp),str(check)) or check.read_bytes()!=intended:raise ValueError(path)
   tmp.replace(path)
   print('xdelta3 verified',flush=True)
if __name__=='__main__':
 original=Path(iso).read_bytes()
 for path in sorted(Path('work/output').glob('KMG-*.xdelta')):
  convert(path,original,'--write' in sys.argv)
