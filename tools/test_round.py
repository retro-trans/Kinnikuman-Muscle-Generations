"""Isolated QA only. Shorten a live singles bout to reach text after the fight."""
from hp import *
def finish():
 game=d.call('game.status')['game']
 assert (game['id'],game['version'])==('ULJS00046','1.02')
 p,c=hp()
 print(p,c)
 assert 0<p[0]<=2400 and 0<c[0]<=2400 and p[0]==p[1] and c[0]==c[1]
 assert c[2]==c[3] and p[2]==p[3] and max(c[2],p[2])<=2400 and c[0]%12==0
 if '--test-round' not in sys.argv:return
 d.write(0x8a58aac,struct.pack('<II',12,12))
 for i in range(250):
  if hp()[1][0]==0:break
  d.call('input.buttons.press',button='cross' if i%20<16 else 'circle',duration=4)
  time.sleep(.135)
 print(hp())
if __name__=='__main__':finish()

