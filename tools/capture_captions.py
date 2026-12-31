from debug import *
import win32gui,win32process,win32con,win32ui
from ctypes import windll
from PIL import Image
def find(h,target):
 if win32gui.IsWindowVisible(h) and win32process.GetWindowThreadProcessId(h)[1]==int(PID.read_text()):target.append(h)
wins=[]
win32gui.EnumWindows(find,wins)
def grab(h):
 _,_,w,height=win32gui.GetClientRect(h)
 dc=win32gui.GetDC(h)
 src=win32ui.CreateDCFromHandle(dc)
 dst=src.CreateCompatibleDC()
 bmp=win32ui.CreateBitmap()
 bmp.CreateCompatibleBitmap(src,w,height)
 dst.SelectObject(bmp)
 try:
  assert windll.user32.PrintWindow(h,dst.GetSafeHdc(),3)
  return Image.frombytes('RGB',(w,height),bmp.GetBitmapBits(True),'raw','BGRX',0,1)
 finally:
  dst.DeleteDC()
  win32gui.DeleteObject(bmp.GetHandle())
  win32gui.ReleaseDC(h,dc)
def owned(h,handles):
 if win32gui.IsWindowVisible(h) and win32gui.GetWindow(h,win32con.GW_OWNER)==wins[0] and win32gui.GetClassName(h)=='TkTopLevel':handles.append(h)
start=time.monotonic()
while time.monotonic()-start<45:
 entries=[]
 win32gui.EnumWindows(owned,entries)
 if entries:
  a=entries[0]
  pos=win32gui.ScreenToClient(wins[0],win32gui.ClientToScreen(a,(0,0)))
  shot=grab(wins[0])
  shot.paste(grab(a),pos)
  shot.resize((480,272)).save('work/ui/KMG-0.1.36/CaptionWindows.png')
  print(pos)
  break
 time.sleep(.05)

