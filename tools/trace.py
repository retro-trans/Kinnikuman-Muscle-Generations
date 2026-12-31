from debug import *
from capstone import *
d=Debug()
def show(a,n):
 cs=Cs(CS_ARCH_MIPS,CS_MODE_MIPS32+CS_MODE_LITTLE_ENDIAN)
 cs.skipdata=True
 for x in cs.disasm(d.read(a,n*4),a):
  print(hex(x.address),x.mnemonic,x.op_str)
if __name__=='__main__':
 cmd=sys.argv[1]
 if cmd=='watch':
  a=int(sys.argv[2],0)
  d.call('memory.breakpoint.add',address=a,size=4,read=True,write=False,enabled=True)
  time.sleep(.25)
  if len(sys.argv)>3 and not d.call('cpu.status')['stepping']:d.press(sys.argv[3]);time.sleep(.6)
  print(d.call('cpu.status'))
  d.call('memory.breakpoint.remove',address=a,size=4)
 elif cmd=='resume':
  d.ws.send(json.dumps({'event':'cpu.resume'}))
  time.sleep(.2)
  print(d.call('cpu.status'))
 elif cmd=='asm':show(int(sys.argv[2],0),int(sys.argv[3]))
 elif cmd=='regs':print(str(d.call('cpu.getAllRegs'))[:850])
 else:show(d.call('cpu.status')['pc']-40,25)

