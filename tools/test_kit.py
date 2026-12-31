"""Extract the local kit and check the bundled client independently of the source tree."""
import zipfile,subprocess,sys,tempfile,hashlib
from pathlib import Path
from prepare import OUT,ROOT,BUILD,TARGET,sha
source,=OUT.glob('*v1.02*.iso')
dest=Path(tempfile.mkdtemp(prefix='kit36-',dir=ROOT/'work/source'))
print('Testing',dest,flush=True)
with zipfile.ZipFile(OUT/'English-PPSSPP.zip') as z:z.extractall(dest)
out=dest/'work/output'
target=out/(BUILD+'.iso')
def run(*args,ok=True):
 proc=subprocess.run([sys.executable,'-I','-c',"import sys,runpy;sys.path.insert(0,'tools');runpy.run_path('tools/prepare.py',run_name='__main__')",*args],cwd=dest,capture_output=True,text=True)
 print(proc.returncode,proc.stdout.strip(),proc.stderr.strip(),flush=True)
 assert (proc.returncode==0)==ok
run(ok=False)
test=out/'bad input.iso'
test.write_bytes(b'Test invalid input')
run(str(test),ok=False)
assert not target.exists() and test.read_bytes()==b'Test invalid input'
test.unlink()
target.write_bytes(b'Keep this file')
run(str(source),ok=False)
assert target.read_bytes()==b'Keep this file'
target.unlink()
patch=out/(BUILD+'.xdelta')
data=patch.read_bytes()
patch.write_bytes(data[:4096])
run(str(source),ok=False)
assert not target.exists()
patch.write_bytes(data)
run(str(source))
assert sha(target)==TARGET
mt=target.stat().st_mtime_ns
run()
assert target.stat().st_mtime_ns==mt
assert not list(out.glob('*v1.02*.iso'))
subprocess.run([sys.executable,'-I','-c',"import sys;sys.path.insert(0,'tools');from live_captions import prefixes,bank_records,bank_lookup;assert len(bank_records())==194 and len(bank_lookup())>150;from hints import all_rows;assert len(prefixes())==203 and len(all_rows())==1140 and 'disc' not in sys.modules"],cwd=dest,check=True)
(ROOT/'work/source/kit_test_path.txt').write_text(str(dest))
print('Local kit checks passed')
