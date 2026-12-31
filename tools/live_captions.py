"""Windowed, muted development PPSSPP live caption test."""
from voice_watch import *
import tkinter as tk
import win32gui,win32process,win32con,textwrap,hashlib
class Captions:
 def __init__(self):
  self.records={}
  for file in ['announcer','events','specials']:
   p=ROOT/'work/translation/en'/(file+'.en.json')
   if p.exists():self.records.update(json.loads(p.read_text()))
  assert len(self.records)==182
  manifest=index()
  for name,record in self.records.items():
   assert record['sha256']==manifest[name]['sha256']
   assert len(record['cues'])==manifest[name]['count']
  self.records.update(bank_records())
  handles=[]
  def find(h,_):
   if win32gui.IsWindowVisible(h) and win32process.GetWindowThreadProcessId(h)[1]==int(PID.read_text()):handles.append(h)
  win32gui.EnumWindows(find,None)
  self.parent,=handles
  self.win=tk.Tk()
  self.win.withdraw()
  self.win.overrideredirect(True)
  self.win.update_idletasks()
  owner=win32gui.GetParent(self.win.winfo_id())
  win32gui.SetWindowLong(owner,win32con.GWL_HWNDPARENT,self.parent)
  self.label=tk.Label(self.win,bg='#090911',fg='white',padx=10,pady=4)
  self.label.pack()
  self.win.update()
  self.active={}
  self.last=''
  self.time=0
  self.prev=None
 def __call__(self,k,channel,status):
  now=status['ticks']
  if self.prev is not None:
   if now<self.prev:self.active.clear()
   self.time+=max(0,(now-self.prev)/222000000)
  self.prev=now
  if channel is not None:
   self.active.pop(channel,None)
   if k and Path(k).stem in self.records:
    if isinstance(channel,tuple):
     previous=[v for v in self.active if isinstance(v,tuple)]
     for v in previous[:-1]:self.active.pop(v)
    self.active[channel]=(self.time,self.records[Path(k).stem]['cues'])
  lines=[]
  for begin,cues in self.active.values():
   for a,z,line in cues:
    if a<=self.time-begin<z:lines.extend(textwrap.wrap(line,40))
  if not win32gui.IsWindow(self.parent):raise SystemExit
  if win32gui.IsIconic(self.parent):lines=[]
  message='\n'.join(lines)
  l,t,w,h=win32gui.GetClientRect(self.parent)
  x,y=win32gui.ClientToScreen(self.parent,(0,0))
  state=(message,x,y,w,h)
  if state!=self.last:
   self.last=state
   if message:
    scale=min(w/480,h/272)
    size=max(9,round(14*scale))
    self.label.config(text=message,font=('Arial',-size,'bold'))
    while size>8 and (self.label.winfo_reqwidth()>w-12 or self.label.winfo_reqheight()>h*.38):
     size-=1
     self.label.config(font=('Arial',-size,'bold'))
    self.win.update_idletasks()
    width,height=self.label.winfo_reqwidth(),self.label.winfo_reqheight()
    tx=x+(w-width)//2
    ty=y+int(h/2+108*scale)-height
    self.win.geometry(f'{width}x{height}+{tx}+{ty}')
    handle=win32gui.GetParent(self.win.winfo_id())
    style=win32gui.GetWindowLong(handle,win32con.GWL_EXSTYLE)
    win32gui.SetWindowLong(handle,win32con.GWL_EXSTYLE,style|0x08000000|0x20|0x80000)
    win32gui.SetLayeredWindowAttributes(handle,0,235,2)
    self.win.deiconify()
    self.win.update_idletasks()
    print('caption',message,win32gui.GetWindowRect(handle),win32gui.IsWindowVisible(handle),flush=True)
   else:self.win.withdraw()
  self.win.update()
if __name__=='__main__':
 c=Captions()
 try:watch(int(sys.argv[1]) if len(sys.argv)>1 else 86400,c)
 finally:c.win.destroy()
