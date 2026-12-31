"""Render the English title into the existing 15 swizzled PSP texture strips."""
from functools import lru_cache
from PIL import Image
import io, subprocess, base64
import numpy as np
@lru_cache(None)
def letters():
 data=subprocess.check_output(['pwsh','-NoProfile','-File','tools/type_title.ps1'])
 ink=np.asarray(Image.open(io.BytesIO(base64.b64decode(data))).convert('RGBA'))
 assert ink.shape==(256,480,4)
 return ink
def paint(name,r,pal):
 x=(int(name[3:5])-1)*32
 assert 0<=x<=448 and r.shape==(256,32)
 overlay=letters()[:,x:x+32]
 use=overlay[:,:,3]>0
 alpha=overlay[:,:,3][use,None].astype(float)/255
 rgb=np.rint(pal[r[use],:3]*(1-alpha)+overlay[:,:,:3][use]*alpha).astype(np.int32)
 colors,ids=np.unique(rgb,axis=0,return_inverse=True)
 diff=colors[:,None,:]-pal[None,:,:3]
 lut=(diff**2).sum(2).argmin(1)
 r[use]=lut[ids.ravel()]
