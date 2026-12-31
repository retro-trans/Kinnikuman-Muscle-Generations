from pathlib import Path
import tempfile,hashlib,sys
def digest(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
src,=Path('work/output').glob('*v1.02*.iso')
out=Path(sys.argv[1])
patch=out.with_suffix('.xdelta')
print(src,patch,out)
if '--verify' in sys.argv:
 sys.path.insert(0,'work/source/verify_lib')
 import pyxdelta
 with tempfile.TemporaryDirectory(dir='work/source') as folder:
  actual=Path(folder)/'reconstructed.iso'
  print(pyxdelta.decode(str(src),str(patch),str(actual)))
  print(actual.stat().st_size,digest(actual))
  assert digest(actual)==digest(out)
