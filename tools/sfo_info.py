from disc import *
from pathlib import Path
def inspect(b):
 _,_,keys,values,count=struct.unpack_from('<5I',b)
 for i in range(count):
  k,fmt,n,size,v=struct.unpack_from('<HH3I',b,20+i*16)
  key=b[keys+k:].split(b'\0')[0]
  if fmt==516:print(key,n,size,v,b[values+v:values+v+n].decode('utf8','replace').rstrip(chr(0))[:100])
inspect(read('/PSP_GAME/PARAM.SFO'))
inspect(next(Path('work/emulator/ppsspp/memstick/PSP/SAVEDATA').glob('*/PARAM.SFO')).read_bytes())
