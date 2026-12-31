"""Private ULJS00046 UI checks, no public server or network configuration changes."""
import debug as d
from debug import ROOT
import sys,shutil,subprocess,time
from PIL import Image
from prepare import BUILD
def select(n):
 assert n in (1,2,3)
 d.EMU=ROOT/f'work/emulator/peer{n}'
 d.EXE=d.EMU/'PPSSPPWindows64.exe'
 d.PID=d.EMU/'pid'
 d.PORT=54350+n
def boot(n):
 select(n)
 assert not d.PID.exists()
 src=ROOT/'work/emulator/ppsspp'
 if not d.EXE.exists():
  shutil.copytree(src/'assets',d.EMU/'assets')
  shutil.copy2(src/d.EXE.name,d.EXE)
 mem=d.EMU/'memstick/PSP'
 if not (mem/'SAVEDATA').exists():shutil.copytree(src/'memstick/PSP/SAVEDATA',mem/'SAVEDATA')
 shutil.copytree(ROOT/'work/output/PPSSPP/PSP/Cheats',mem/'Cheats',dirs_exist_ok=True)
 (mem/'SYSTEM').mkdir(exist_ok=True)
 (mem/'SYSTEM/ppsspp.ini').write_text(f"""[General]
EnableCheats = True
RemoteDebuggerOnStartup = True
RemoteDebuggerLocal = True
RemoteISOPort = {d.PORT}
PauseOnLostFocus = False
DiscordRichPresence = False
CheckForNewVersion = False
[Sound]
Enable = False
GameVolume = 0
UIVolume = 0
GlobalVolume = 0
[Graphics]
GraphicsBackend = 1
InternalResolution = 1
[SystemParam]
NickName = Player{n}
MacAddress = 02:00:00:00:00:0{n}
[Network]
EnableWlan = True
EnableAdhocServer = False
proAdhocServer = 127.0.0.1
AdhocServerRelayMode = 0
PortOffset = 10000
EnableUPnP = False
PrimaryDNSServer = 127.0.0.1
InfrastructureAutoDNS = False
AdhocServerListUrl =
EnableNetworkChat = False
""")
 proc=subprocess.Popen([d.EXE,ROOT/f'work/output/{BUILD}.iso'],cwd=d.EMU,creationflags=subprocess.CREATE_NO_WINDOW)
 d.PID.write_text(str(proc.pid))
 print(proc.pid)
def run(keys,label):
 players={}
 for n in (3,2):
  select(n)
  players[n]=d.Debug()
 for k in keys:
  if k.isnumeric():time.sleep(int(k)/10)
  else:
   for n,p in players.items():
    if k[0].isalpha() or k[0]==str(n):p.press(k.lstrip('123'))
   time.sleep(.4)
 time.sleep(.8)
 for n,p in players.items():
  select(n)
  p.shot(f'net{n}')
  im=Image.open(max((ROOT/'work/ui').glob(f'*_net{n}.png'))).resize((480,272))
  im.save(ROOT/f'work/ui/{BUILD}/{label}{n}.png')
if __name__=='__main__':
 if sys.argv[1]=='boot':
  boot(2);time.sleep(3);boot(3)
 elif sys.argv[1]=='stop':
  for i in (3,2,1):select(i);d.stop()
 elif sys.argv[1]=='check':
  import hints
  for i in (3,2):select(i);hints.load(False)
 else:run(sys.argv[2:],sys.argv[1])
