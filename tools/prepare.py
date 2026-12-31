"""Apply the verified KMG delta locally without modifying the supplied source."""
from pathlib import Path
from patch_codec import apply
import hashlib,tempfile,sys
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'work/output'
BUILD='KMG-0.1.36'
CLEAN='b5cfc0e4458739d48f8e05b7d2cceab601e4e3dc91a822666eecfcdf6568cc15'
PATCH='392d0264ffd6a034d70795969394ee2c799bc2172fdc6df1f94cb92e5040eb1e'
TARGET='70a096de6602f9c7d68edc8bcaaa342f11009c47104b7575ac00c5d795e5b980'
def sha(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def prepare(source=None):
 if not __debug__:raise RuntimeError('Run with Python assertions enabled.')
 dest=OUT/(BUILD+'.iso')
 if dest.exists():
  if sha(dest)!=TARGET:raise ValueError('The existing output differs from the English build. No files changed.')
  return dest
 if source is None:
  candidates=[p for p in OUT.glob('*.iso') if p.stat().st_size==352321536 and sha(p)==CLEAN]
  if not candidates:raise ValueError('Place a clean ULJS-00046 v1.02 ISO in work/output or drop it onto Play English.cmd.')
  source=candidates[0]
 raw=Path(source).read_bytes()
 if hashlib.sha256(raw).hexdigest()!=CLEAN:raise ValueError('Expected a clean ULJS-00046 v1.02 ISO.')
 delta=(OUT/(BUILD+'.xdelta')).read_bytes()
 if hashlib.sha256(delta).hexdigest()!=PATCH:raise ValueError('Wrong patch or damaged download.')
 print('Building',dest,flush=True)
 result=apply(raw,delta)
 if hashlib.sha256(result).hexdigest()!=TARGET:raise RuntimeError('Patched image mismatch.')
 with tempfile.TemporaryDirectory(dir=OUT) as directory:
  tmp=Path(directory)/'new.iso'
  tmp.write_bytes(result)
  if sha(tmp)!=TARGET:raise IOError('Disk write could not be verified.')
  if dest.exists():raise FileExistsError(dest)
  tmp.rename(dest)
 return dest
if __name__=='__main__':
 try:print('Verified',prepare(sys.argv[1] if len(sys.argv)>1 and sys.argv[1] else None))
 except (OSError,ValueError,RuntimeError) as exc:sys.exit(str(exc))

