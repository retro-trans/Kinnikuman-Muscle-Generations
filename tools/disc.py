import glob,pycdlib,gzip
iso=glob.glob('work/output/*v1.02*.iso')[0]
i=pycdlib.PyCdlib()
i.open(iso)
files={p.rstrip('/')+'/'+n:i.get_record(iso_path=p.rstrip('/')+'/'+n) for p,d,f in i.walk(iso_path='/') for n in f}
def read(k):
 r=files[k]
 with open(iso,'rb') as f:
  f.seek(r.extent_location()*2048)
  return f.read(r.data_length)
import struct
def members(b):
 for j in range(struct.unpack_from('<I',b,16)[0]):
  n,o,s=struct.unpack_from('<III',b,24+12*j)
  assert o+s<=len(b)
  yield b[n:b.index(0,n)].decode('cp932'),o,b[o:o+s]
fed='/PSP_GAME/USRDIR/all/FEDAT.bin'
