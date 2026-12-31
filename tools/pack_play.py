"""Assemble only local English patch materials. Never include source game data or saves."""
from prepare import *
import zipfile
def generate():
 path=OUT/'English-PPSSPP.zip'
 kit={'README.md':ROOT/'docs/PLAY.md','requirements.txt':ROOT/'tools/play-requirements.txt'}
 for tool in ('play','debug','hints','prepare','patch_codec','voice_watch','live_captions'):
  kit[f'tools/{tool}.py']=ROOT/f'tools/{tool}.py'
 for group in ('hints','menus','viewer','system','rosters','tag','battle','network','extra','events','specials','announcer','voice_index','banks'):
  k=f'work/translation/en/{group}.en.json'
  kit[k]=ROOT/k
 for k in ('Play English.cmd','PPSSPP/PSP/Cheats/ULJS00046.ini',BUILD+'.xdelta'):
  kit['work/output/'+k]=OUT/k
 assert sha(OUT/(BUILD+'.xdelta'))==PATCH and BUILD in (ROOT/'tools/play.py').read_text()
 starter='@echo off\r\ncall "%~dp0work\\output\\Play English.cmd" "%~1"\r\n'
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for k,p in kit.items():z.write(p,k)
  z.writestr('Play English.cmd',starter)
 with zipfile.ZipFile(path) as z:
  assert not z.testzip()
  assert len(z.namelist())==len(kit)+1
  assert all(z.read(k)==p.read_bytes() for k,p in kit.items())
  print(path,len(z.namelist()),path.stat().st_size)
if __name__=='__main__':generate()
