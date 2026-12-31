import numpy as np
from PIL import Image,ImageFont
import json,sys
from pathlib import Path
font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',14,layout_engine=ImageFont.Layout.BASIC)
base=np.array([font.getlength(chr(i)) for i in range(128)])
info=json.loads(Path('work/translation/en/collection.en.json').read_text())
matrix=[]; widths=[]
for key,r in info.items():
 p=Path(f'work/ui/{key}.png')
 if not p.exists():continue
 a=np.asarray(Image.open(p))
 for j,s in enumerate(r['lines']):
  x=np.where((a[99+j*16:113+j*16,220:400,:].min(axis=2)>140).any(axis=0))[0]
  if not len(x) or x[-1]>175:continue
  matrix.append([s.count(chr(i)) for i in range(128)])
  widths.append(x[-1])
X=np.array(matrix)
Y=np.array(widths)
w=base+np.linalg.solve(X.T@X+np.eye(128)*3,X.T@(Y-X@base))
print(len(X),np.std(Y-X@w),[(chr(i),round(float(t),1)) for i,t in enumerate(w) if abs(t-base[i])>0.4])
if '--write' in sys.argv:Path('tools/metrics.json').write_text(json.dumps(w.round(2).tolist()))

