"""Log SAS voice starts in the private emulator to compare PPVA sample identities."""
from debug import *
from voice_banks import records,sha256
d=Debug()
assert d.call('game.status')['game']['id']=='ULJS00046'
pc,=[f['address'] for f in d.call('hle.func.list')['functions'] if f['name']=='zz___sceSasSetVoice']
lookup={sha256(raw[:256]).digest():(key,len(raw)) for key,raw,r in records()}
assert not d.call('cpu.breakpoint.list')['breakpoints']
d.call('cpu.breakpoint.add',address=pc)
try:
 start=time.monotonic()
 while time.monotonic()-start<int(sys.argv[1]):
  st=d.call('cpu.status')
  if st['stepping']:
   assert st['pc']==pc
   r=d.call('cpu.getAllRegs')['categories'][0]['uintValues']
   data=d.read(r[6],256)
   d.ws.send(json.dumps(dict(event='cpu.resume')))
   found=lookup.get(sha256(data).digest())
   print(round(time.monotonic()-start,2),r[5],hex(r[6]),r[7],found,flush=True)
  time.sleep(.015)
finally:
 d.call('cpu.breakpoint.remove',address=pc)
 if d.call('cpu.status')['stepping']:d.ws.send(json.dumps(dict(event='cpu.resume')))
