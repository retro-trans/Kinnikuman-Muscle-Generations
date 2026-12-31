"""Observe the emulator's AT3 playback call without changing game data."""
from debug import *
import hashlib
def index():
 rows=json.loads((ROOT/'work/translation/en/voice_index.en.json').read_text(encoding='utf8'))
 assert len(rows)==206
 return rows

def prefixes():
 sources={}
 for row in index().values():
  if row['prefix']:
   sources[bytes.fromhex(row['prefix'])]=row['path']
 assert len(sources)==203
 return sources

def bank_records():
 records=json.loads((ROOT/'work/translation/en/banks.en.json').read_text())
 assert len(records)==645
 return {k:r for k,r in records.items() if r['cues']}

def bank_lookup():
 result={}
 for name,r in bank_records().items():
  key=(r['length'],bytes.fromhex(r['prefix']))
  result.setdefault(key,name)
 return result

def watch(seconds,callback=None):
 d=Debug()
 game=d.call('game.status')['game']
 assert (game['id'],game['version'])==('ULJS00046','1.02')
 funcs={f['name']:f['address'] for f in d.call('hle.func.list')['functions']}
 atrac=funcs['zz_sceAtracSetData']
 sas=funcs['zz___sceSasSetVoice']
 assert not d.call('cpu.status')['stepping']
 assert all(x['address'] not in (atrac,sas) for x in d.call('cpu.breakpoint.list')['breakpoints'])
 sources=prefixes()
 banks=bank_lookup()
 lengths={k[0] for k in banks}
 assert len(sources)==203 and banks
 start=time.monotonic()
 owned=[]
 try:
  for addr in (atrac,sas):
   d.call('cpu.breakpoint.add',address=addr,enabled=True)
   owned.append(addr)
  while time.monotonic()-start<seconds:
   status=d.call('cpu.status')
   if status['stepping']:
    pc=status['pc']
    if pc not in owned:break
    r=d.call('cpu.getAllRegs')['categories'][0]['uintValues']
    if pc==atrac:
     recording=sources.get(hashlib.sha256(d.read(r[5],2048)).digest())
     channel=r[4]
    else:
     recording=None
     if r[7] in lengths and 0x08000000<=r[6]<=0x09ffff80:
      recording=banks.get((r[7],hashlib.sha256(d.read(r[6],128)).digest()))
     channel=('bank',r[5])
    d.ws.send(json.dumps(dict(event='cpu.resume')))
    if recording or pc==atrac:
     print(round(time.monotonic()-start,2),channel,recording or 'unindexed audio',flush=True)
     if callback:callback(recording,channel,status)
   if callback:callback(None,None,status)
   time.sleep(.002 if status['stepping'] else .012)
 finally:
  for addr in owned:d.call('cpu.breakpoint.remove',address=addr)
  st=d.call('cpu.status')
  if st['stepping'] and st['pc'] in owned:d.ws.send(json.dumps(dict(event='cpu.resume')))
if __name__=='__main__':watch(int(sys.argv[1]))
