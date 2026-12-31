from debug import *
d=Debug()
pc=0x8864068
assert d.call('game.status')['game']['id']=='ULJS00046'
assert d.call('memory.disasm',address=pc,count=1)['lines'][0]['encoding']==0x52800010
d.call('cpu.breakpoint.add',address=pc)
try:
 d.ws.send(json.dumps(dict(event='input.buttons.press',button='circle',duration=8)))
 for _ in range(30):
  time.sleep(.1)
  state=d.call('cpu.status')
  if state['stepping']:break
 print(state)
 if state['stepping'] and state['pc']==pc:
  regs=d.call('cpu.getAllRegs')['categories'][0]['uintValues']
  print(hex(regs[16]),regs[17],regs[20])
  assert d.read(regs[16],4)==bytes.fromhex('38cb9a08')
  ids=[int(x) for x in sys.argv[1:] if x.isdigit()]
  if ids:
   idx,=ids
   assert 1<=idx<=475 and 0<=regs[17]<475
   obj=int.from_bytes(d.read(regs[16]+0x28,4),'little')
   first=d.read(obj+0x38,12)
   print('index table',first.hex(),'requested',idx)
   if first!=bytes.fromhex('000001000200030004000500'):raise ValueError('Use default numerical order')
   if '--write' in sys.argv:d.call('cpu.setReg',name='s1',value=idx-1)
  if '--write' in sys.argv:d.call('cpu.setReg',name='s4',value=1)
 else:raise RuntimeError('Open the numbered collection list')
finally:
 d.call('cpu.breakpoint.remove',address=pc)
 if d.call('cpu.status')['stepping']:
  d.ws.send(json.dumps({'event':'cpu.resume'}))
  time.sleep(.4)




