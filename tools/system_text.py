"""Collect verified system dialog and shared control slots before applying the overlay."""
from hints import *
import re
required='Kinnikuman Muscle Generations needs\nat least 320 KB of free space to save.'
missing='No Memory Stick inserted.'
failure='Save failed.'
cancel='Cancel saving?'
start='Start the game anyway?'
def collect():
 d=Debug()
 game=d.call('game.status')['game']
 assert (game['id'],game['version'])==('ULJS00046','1.02')
 previous=path.with_name('system.en.json')
 rows=json.loads(previous.read_text()) if previous.exists() else {}
 def group(base,end,encoding,text):
  data=d.read(base,end-base)
  old={int(k,16):v for k,v in rows.items() if base<=int(k,16)<end}
  if old and all(data[k-base:k-base+v['length']+1]==v['en'].encode(encoding).ljust(v['length']+1,b'\0') for k,v in old.items()):
   assert list(old)==sorted(old) and len(text)==len(old)
   for v,s in zip(old.values(),text):
    assert len(s.encode(encoding))<=v['length']
    v['en']=s
   return
  for m,s in zip(re.finditer(rb'[^\0]+',data),text,strict=True):
   assert m.start()%4==0 and m.end()<len(data)
   size=(len(m[0])+4)//4*4
   src=data[m.start():m.start()+size]
   assert m[0].decode(encoding) and not m[0].isascii()
   assert src==m[0].ljust(size,b'\0') and len(s.encode('ascii'))<len(src)
   rows[hex(base+m.start())]=dict(length=size-1,sha1=hashlib.sha1(src[:-1]).hexdigest(),encoding=encoding,en=s)
 group(0x89a9bbc,0x89aa3d4,'utf8',[
  '\n'.join([missing,required,start]),
  '\n'.join(['No save data found.',required,start]),
  'Kinnikuman Muscle Generations\nsave data is corrupt.\nData will be reset and saved again.',
  'Autosave is on.\nThe Memory Stick Duo access light\nflashes during autosave. Do not remove\nthe Memory Stick or turn off the system\nwhile the light is flashing.',
  '\n'.join([missing,failure,required,cancel]),
  '\n'.join(['Not enough space on the Memory Stick.',failure,required,cancel]),
  '\n'.join(['The Memory Stick is write-protected.',failure,cancel]),
  '\n'.join([failure,'Data may be corrupt.',cancel]),
  'Loading interrupted.\nPlease try loading again.',
  'Saving interrupted.\nPlease try saving again.',
  'Deletion interrupted.\nPlease try deleting again.'])
 group(0x89aff98,0x89b0004,'cp932',['Select','OK','Next','Back','Cancel','Switch','Random','Sort','2P Tint','Exit','Close','???'])
 group(0x89a4db0,0x89a4f00,'cp932',['Resume','Skip Match','Rematch','Move List','Controls','Character Select','Mode Select','Confirm','Are you sure?','Restart the match?','Quit to Character Select?','Quit to Mode Select?','Skip this match?','Yes','No'])
 group(0x89a6428,0x89a6478,'cp932',['Strike','Grab','Guard','Jump','Skill','Special','Step','Tag','Move'])
 group(0x89c5fd0,0x89c6008,'cp932',['Basic','Hits','Grab','Skills','Super','Evade'])
 title=d.read(0x89d3d64,24)
 if '0x89d3d64' not in rows:
  assert title.decode('cp932').startswith('コマンドリスト')
  rows['0x89d3d64']=dict(length=24,fixed=True,sha1=hashlib.sha1(title).hexdigest(),en=' Move List'.ljust(19)+'Type ')
 print(len(rows),list(rows.items())[:2])
 if '--write' in sys.argv:
  path.with_name('system.en.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':collect()
