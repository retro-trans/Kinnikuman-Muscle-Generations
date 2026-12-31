import roster_qa,struct,time,psutil,contextlib,io
roster_qa.select()
from debug import *
from PIL import Image
d=Debug()
assert Path(psutil.Process(int(PID.read_text())).exe())==EXE
assert d.call('game.status')['game']['id']=='ULJS00046'
base=ROOT/'work/ui/KMG-0.1.36'/sys.argv[1]
base.mkdir(exist_ok=False)
for j in range(145):
 a=struct.unpack('<4I',d.read(0x8a57f1c,16))
 if j%10==0:print(j,a,flush=True)
 if j%2==0 and a[2]>=2300:
  for k in ['ltrigger','rtrigger']:d.call('input.buttons.press',button=k,duration=5)
 with contextlib.redirect_stdout(io.StringIO()) as output:d.shot('finisher')
 path=Path(output.getvalue().strip())
 im=Image.open(path).resize((480,272))
 im.save(base/f'{j:03}.png')
 path.unlink()
 time.sleep(.09)
 if a[0]==0:break
d.press('start')
