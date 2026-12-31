"""Typeset the effects using the game's existing indexed colors and alpha levels."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageFont, ImageDraw, ImageFilter
labels=json.loads(Path('work/translation/en/effects.en.json').read_text())
arrows={24:107,25:93,26:93,27:104,28:104,31:82,32:107,33:107,34:107}
def type_mask(text,w,h,font):
 face=ImageFont.truetype(font,120)
 canvas=Image.new('L',(1500,190))
 ImageDraw.Draw(canvas).text((5,0),text,font=face,fill=255)
 canvas=canvas.crop(canvas.getbbox())
 return canvas.resize((w,h),Image.Resampling.LANCZOS)
def nearest(pal,colors):
 # Squared distance in premultiplied RGBA, with additional weight on opacity.
 def scale(x):
  x=x.astype(float)
  x[...,:3]*=x[...,3:]/255
  x[...,3]*=1.5
  return x
 return ((scale(colors)[:,None,:]-scale(pal))**2).sum(2).argmin(1)
def paint(name,j,r,pal):
 text=labels[name].get(str(j))
 if not text:return False
 h,w=r.shape
 if name=='c_00.gim':
  stop=arrows[j]
  assert not pal[r[:,stop-1],3].any()
  old=r[:,stop:].copy()
  width=stop-np.where(pal[r,3].max(0)>0)[0][0]-6
  mask=type_mask(text,width,19,'impact.ttf')
  canvas=Image.new('L',(stop,h))
  canvas.paste(mask,(stop-width-4,6))
  ink=np.asarray(canvas)/255
  edge=np.asarray(canvas.filter(ImageFilter.MaxFilter(5)))/255
  low=j in [28,31,32,34]
  colors=([175,253,255],[8,186,231]) if low else ([255,242,163],[242,114,32])
  rgb=32+ink[:,:,None]*(np.linspace(*colors,19)[np.clip(np.arange(h)-6,0,18),None,:]-32)
  rgba=np.dstack([rgb,edge*255])
  r[:,:stop]=nearest(pal,rgba.reshape(-1,4)).reshape(h,stop)
  assert np.array_equal(old,r[:,stop:])
 else:
  numbered=name=='p_31.gim'
  height=88 if numbered else max(14,min(44,100//len(text)))
  width=(118 if len(text)>5 else 88) if numbered else (17 if text=='I' else 58)
  font='georgiab.ttf' if text=='I' else 'arialbd.ttf' if name=='p_11.gim' else 'impact.ttf'
  mask=type_mask(text,width,height,font)
  canvas=Image.new('L',(w,h))
  canvas.paste(mask,((w-width)//2,(h-height)//2))
  glow=canvas.filter(ImageFilter.GaussianBlur(3 if numbered else 1.1))
  color=[182,0,186] if name=='p_01.gim' else [198,56,0]
  ramp=np.vstack((np.linspace([*color,0],[*color,220],128),np.linspace([*color,220],[250,250,250,255],128)))
  idx=np.minimum(127,np.asarray(glow,dtype=float)*1.12)+np.asarray(canvas)*.5
  idx[[0,-1],:]=0
  idx[:,[0,-1]]=0
  r[:]=nearest(pal,ramp)[idx.astype(int)]
 return True
