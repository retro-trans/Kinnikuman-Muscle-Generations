"""Boot a local ISO and load verified strings as soon as the game is ready."""
from debug import *
from hints import load
import socket
def boot():
 start(ROOT/'work/output/KMG-0.1.36.iso')
 deadline=time.monotonic()+20
 while time.monotonic()<deadline:
  with socket.socket() as s:
   s.settimeout(.1)
   if not s.connect_ex(('127.0.0.1',PORT)):break
  time.sleep(.04)
 else:raise TimeoutError('PPSSPP debugger did not start')
 d=Debug()
 while time.monotonic()<deadline:
  game=d.call('game.status').get('game') or {}
  if game.get('id')=='ULJS00046' and game.get('version')=='1.02':
   try:
    if d.read(0x89a9cb0,3)=='セ'.encode('utf8'):break
   except RuntimeError:pass
  time.sleep(.04)
 else:raise TimeoutError('Expected game strings not found')
 if '--write' in sys.argv:
  # Keep emulated time stationary while verifying and installing menu text.
  d.ws.send(json.dumps(dict(event='cpu.stepping',enabled=True)))
  try:
   while not d.call('cpu.status')['stepping']:
    if time.monotonic()>=deadline:raise TimeoutError('PPSSPP did not pause for localization')
    time.sleep(.01)
   load(True)
  finally:
   d.ws.send(json.dumps({'event':'cpu.resume'}))
  while d.call('cpu.status')['stepping']:
   if time.monotonic()>=deadline:raise TimeoutError('PPSSPP did not resume after localization')
   time.sleep(.01)
 else:load(False)
 d.ws.close()
if __name__=='__main__':
 if '--captions' in sys.argv:
  from live_captions import Captions,watch
  from websockets.exceptions import ConnectionClosed
  import psutil
  os.environ.pop('KMG_PORTABLE',None)
  if '--write' not in sys.argv:sys.argv.append('--write')
  boot()
  proc=psutil.Process(int(PID.read_text()))
  c=Captions()
  try:
   watch(86400,c)
  except (ConnectionClosed,ConnectionError):
   try:proc.wait(timeout=3)
   except psutil.TimeoutExpired:raise RuntimeError('Lost the PPSSPP connection during play')
  finally:
   c.win.destroy()
   if not proc.is_running():PID.unlink(missing_ok=True)
 else:boot()
