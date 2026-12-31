from pathlib import Path
import shutil,os,debug
def select():
 dest=debug.ROOT/'work/emulator/roster'
 debug.EMU=dest
 debug.EXE=dest/'PPSSPPWindows64.exe'
 debug.PID=dest/'pid'
if __name__=='__main__':
 import sys
 select()
 if sys.argv[1]=='start':
  assert not debug.PID.exists()
  home=debug.EMU/'memstick/PSP'
  (home/'Cheats').mkdir(parents=True,exist_ok=True)
  shutil.copy2(debug.ROOT/'work/output/PPSSPP/PSP/Cheats/ULJS00046.ini',home/'Cheats')
  if not (home/'SAVEDATA').exists():
   shutil.copytree(debug.ROOT/'work/emulator/ppsspp/memstick/PSP/SAVEDATA',home/'SAVEDATA')
  os.environ['KMG_PORTABLE']='1'
  from prepare import BUILD,OUT
  debug.start(OUT/(BUILD+'.iso'))
 elif sys.argv[1]=='stop':debug.stop()
 elif sys.argv[1]=='shot':
  from capture import capture
  capture(sys.argv[2:])
 elif sys.argv[1]=='--preview-shogun':
  import struct
  d=debug.Debug()
  game=d.call('game.status')['game']
  assert (game['id'],game['version'])==('ULJS00046','1.02')
  assert debug.EXE.resolve()==Path(__import__('psutil').Process(int(debug.PID.read_text())).exe()).resolve()
  # Singles confirmation after choosing Robin Mask vs Terryman, both at 100%.
  pair=struct.pack('<14I',15,0,0,0,100,100,4,1,12,0,0,0,100,100)
  fields=(0x980c4a0,0x97c63c4)
  assert all(d.read(a,len(pair))==pair for a in fields)
  for a in fields:d.write(a,struct.pack('<I',31))
  assert all(d.read(a,4)==struct.pack('<I',31) for a in fields)
