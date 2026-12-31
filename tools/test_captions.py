"""Replay actual cue starts and midpoints without attaching to a running game.
Only the host window and audio triggers are simulated. Use a hidden real Tk label.
"""
import contextlib,io,types
import live_captions as app
from pathlib import Path
import json,textwrap
def test():
 root=app.tk.Tk()
 root.withdraw()
 label=app.tk.Label(root,bg='black',fg='white',padx=10,pady=4)
 label.pack()
 c=app.Captions.__new__(app.Captions)
 c.active={}
 c.last=''
 c.prev=None
 c.time=0
 c.parent=0
 c.records={}
 c.label=label
 c.win=types.SimpleNamespace(update=root.update,update_idletasks=root.update_idletasks,
   deiconify=lambda:None,withdraw=lambda:None,winfo_id=lambda:0,geometry=lambda pos:None)
 app.win32gui=types.SimpleNamespace(IsWindow=lambda h:True,IsIconic=lambda h:False,
   GetClientRect=lambda h:(0,0,480,272),ClientToScreen=lambda h,xy:xy,
   GetParent=lambda h:0,GetWindowLong=lambda *args:0,SetWindowLong=lambda *args:None,
   SetLayeredWindowAttributes=lambda *args:None,GetWindowRect=lambda h:(),IsWindowVisible=lambda h:False)
 for g in ['events','announcer','specials']:
  c.records.update(json.loads((app.ROOT/f'work/translation/en/{g}.en.json').read_text()))
 def play(t,path=None,channel=None):
  c(path,channel,dict(ticks=round(t*222000000)))
  return c.last[0]
 seen=0
 widest=0
 longest=[]
 manifest=app.index()
 c.records.update(app.bank_records())
 for k,b in app.bank_records().items():
  tag=app.bank_lookup()[(b['length'],bytes.fromhex(b['prefix']))]
  assert c.records[tag]['cues']==b['cues']
  manifest[k]=dict(sha256=b['sha256'],path=tag,seconds=b['cues'][0][1],count=1)
 with contextlib.redirect_stdout(io.StringIO()):
  for key,rec in c.records.items():
   r=manifest[key]
   assert r['sha256']==rec['sha256'] and len(rec['cues'])==r['count']
   play(0,r['path'],0)
   for a,z,line in rec['cues']:
    text=play((a+z)/2)
    assert text=='\n'.join(textwrap.wrap(line,40)),(key,line,text)
    assert label.winfo_reqwidth()<=468 and label.winfo_reqheight()<=104
    widest=max(widest,label.winfo_reqwidth())
    if '\n' in text and a==0:longest.append((text,r['path']))
    seen+=1
   assert play(r['seconds']+.3)==''
  assert len(longest)>2
  upper,lower=sorted(longest,key=lambda x:len(x[0]))[-2:]
  play(0,upper[1],0)
  assert play(0,lower[1],1)==upper[0]+'\n'+lower[0]
  assert label.winfo_reqheight()<=104
  assert play(.1,'bank_common2_02',('bank',0)).endswith('Red corner!')
  assert play(.2,'bank_11_11',('bank',1)).endswith('Kinnikuman!')
  assert label.winfo_reqheight()<=104 and label.winfo_reqwidth()<=468
  assert play(.3,'bank_common2_03',('bank',2)).endswith('Kinnikuman!\nBlue corner!')
  assert play(.4,'music.at3',0).startswith(lower[0])
  assert play(0)==''
 root.destroy()
 print(seen,'cue midpoints, widest label',widest,'of 480 px. Two simultaneous two-line cues and rewind passed.')
if __name__=='__main__':test()
