from debug import *
import win32gui,win32process,win32con
from ctypes import windll,create_unicode_buffer
def window():
 targets=[]
 def find(h,_):
  if win32process.GetWindowThreadProcessId(h)[1]==int(PID.read_text()) and win32gui.IsWindowVisible(h) and win32gui.GetMenu(h):targets.append(h)
 win32gui.EnumWindows(find,None)
 h,=targets
 return h

def menus(menu):
 for i in range(win32gui.GetMenuItemCount(menu)):
  t=create_unicode_buffer(180)
  windll.user32.GetMenuStringW(menu,i,t,180,win32con.MF_BYPOSITION)
  sub=win32gui.GetSubMenu(menu,i)
  if sub:yield from menus(sub)
  else:yield t.value,win32gui.GetMenuItemID(menu,i)
if __name__=='__main__':
 for t,k in menus(win32gui.GetMenu(window())):
  if any(x in t.lower() for x in ('state','slot','save','load')):print(t,k)

def state(action):
 h=window()
 ids={t.replace('&','').split('\t')[0].lower():k for t,k in menus(win32gui.GetMenu(h))}
 assert action in ('load state','save state','slot 4','slot 5')
 win32gui.PostMessage(h,win32con.WM_COMMAND,ids[action],0)

