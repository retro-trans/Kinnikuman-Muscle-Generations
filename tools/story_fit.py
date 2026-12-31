"""Check the rendered dialogue strips for missing, duplicated or clipped lines."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json,sys,hashlib
root=Path('work/ui/KMG-0.1.29/story')
metrics=json.load(open('tools/metrics.json'))
entries=json.load(open('work/translation/en/story.en.json'))
seen=set()
report={}
sheet=Image.new('RGB',(1024,45*34),'#152034')
for j,(k,r) in enumerate(entries.items()):
 p=root/(k+'.png')
 if not p.exists():continue
 im=Image.open(p).convert('RGB')
 band=im.crop((12,226,468,250))
 arr=np.asarray(band.convert('L'))
 y,x=np.where(arr<110)
 left=int(x.min())+12
 right=int(x.max())+12
 expected=1.41*sum(metrics[ord(c)] for c in r['en'])
 diff=round(right-left+1-expected,2)
 digest=hashlib.sha256((arr<110).tobytes()).hexdigest()
 checks={'unique':digest not in seen,'margin':left>=20 and right<460,'center':abs(left+right-480)<=10,'width':abs(diff)<14,'vertical':y.min()>0 and y.max()<23}
 seen.add(digest)
 failed=[name for name,value in checks.items() if not value]
 if failed:print(k,failed,left,right,diff,r['en'])
 report[k]=dict(en=r['en'],sourceSha1=r['sha1'],left=left,right=right,widthError=diff,failed=failed)
 xx,yy=j//45*512,j%45*34
 ImageDraw.Draw(sheet).text((xx+6,yy+9),k,fill='white' if not failed else '#ff7249')
 sheet.paste(band,(xx+48,yy+4))
print(len(report),'captured',len(seen),'distinct',min(r['left'] for r in report.values()),max(r['right'] for r in report.values()))
sheet.save(root/'index.png')
(root/'fit.json').write_text(json.dumps(report,indent=2)+'\n')
if '--verify' in sys.argv:assert len(report)==90 and not any(r['failed'] for r in report.values())
