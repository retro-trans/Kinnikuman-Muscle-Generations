"""QA only. Advance from a win to a live match before calling the opt-in health test."""
from bout import *
from test_round import finish,hp
import numpy as np,subprocess
def wait(check):
 for _ in range(40):
  im=shot()
  if check(np.asarray(im).astype(int)):return im
  time.sleep(1)
 raise TimeoutError('inspect the private game window')
def results(x):
 r=x[251:,425:,:]
 return (r[:,:,1]-r[:,:,0]>60).sum()>150 and (x[165:187,60:136,0]>190).sum()>250
def live(x):
 return (x[14:26,8:154,:].min(axis=2)>170).sum()>160 and hp()[1][0]==2400
if __name__=='__main__':
 assert '--test-round' in sys.argv
 for n in range(int(sys.argv[1]),7):
  wait(results).save(folder/f'result{n}.png')
  game=Debug()
  game.press('circle')
  time.sleep(5)
  game.press('start')
  game.ws.close()
  wait(live).save(folder/f'match{n+1}.png')
  print(n+1,flush=True)
  subprocess.run([sys.executable,'tools/arena_ram.py'],check=True)
  finish()
 wait(results).save(folder/'result7.png')

