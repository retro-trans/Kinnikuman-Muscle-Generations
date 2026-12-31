"""Two-peer loopback UI test. Packet layout per PPSSPP Core/HLE/proAdhoc.h."""
import asyncio as aio,socket
from pathlib import Path
def print(*values):
 with Path('work/source/peer_test.log').open('a') as log:
  log.write(' '.join(map(str,values))+'\n')
peers={}
def leave(w):
 if w not in peers:return
 ip,mac,name,group=peers[w]
 if group:
  for other,(addr,m,n,g) in peers.items():
   if other!=w and g==group:other.write(bytes([3])+ip)
  peers[w]=(ip,mac,name,None)
async def handle(r,w):
 host=w.get_extra_info('peername')[0]
 try:
  if not host.startswith('127.') or len(peers)>=2:return
  ip=socket.inet_aton(host)
  print('open',host)
  while True:
   op=(await r.readexactly(1))[0]
   if not op:continue
   if op==1:
    data=await r.readexactly(143)
    mac,name,game=data[:6],data[6:134],data[134:]
    print('game',game,name.rstrip(bytes(1)))
    if game!=b'ULJS00046':return
    peers[w]=(ip,mac,name,None)
   elif w not in peers:return
   elif op==2:
    group=await r.readexactly(8)
    print('joined',host,group)
    leave(w)
    bssid=mac
    for other,(addr,m,n,g) in peers.items():
     if g==group and w!=other:
      bssid=m
      other.write(bytes([2])+name+mac+ip)
      w.write(bytes([2])+n+m+addr)
    peers[w]=(ip,mac,name,group)
    w.write(bytes([6])+bssid)
   elif op==3:leave(w)
   elif op==4:
    for addr,m,n,g in peers.values():
     if g:w.write(bytes([4])+g+m)
    w.write(bytes([5]))
   else:
    print('unexpected',op)
    return
   await w.drain()
 except (aio.IncompleteReadError,ConnectionError):pass
 finally:
  leave(w)
  peers.pop(w,None)
  w.close()
  print('closed',host)
async def main():
 srv=await aio.start_server(handle,'127.0.0.1',27312)
 print('ready')
 async with srv:
  for _ in range(900):
   await aio.sleep(1)
   from pathlib import Path
   if _>60 and not any(Path(f'work/emulator/peer{i}/pid').exists() for i in (2,3)):break
if __name__=='__main__':aio.run(main())
