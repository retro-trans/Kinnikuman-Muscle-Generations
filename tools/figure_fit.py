"""Read all available Kinkeshi screenshots and compare their rendered spans to the measured font."""
from figure_sweep import *
import hashlib
def extent(a,thresh=140):
 x=np.where((a.min(axis=2)>thresh).any(axis=0))[0]
 if not len(x):return [0,0]
 return [int(x.min()),int(x.max())]
def audit():
 report={}
 flags=[]
 seen={}
 portraits=set()
 for p in sorted(base.glob('K???.png')):
  k=p.stem
  r=data[k]
  im=Image.open(p).convert('RGB')
  a=np.asarray(im).astype(int)
  body=spans(im)
  name=extent(a[214:227,34:206],180)
  origin=extent(a[69:81,288:409])
  power=extent(a[52:65,288:409])
  err=[round(x-pixels(s),2) for x,s in zip(body,r['lines']+['']*(8-len(r['lines'])),strict=True)]
  details=dict(name=name,origin=origin,power=power,body=body,bodyError=err)
  fail=[]
  for tag,s,(l,u) in [('name',r['name'],name),('origin',r['origin'],origin),('power',r['power'],power)]:
   delta=round(u-l+1-pixels(s),2)
   details[tag+'Error']=delta
   if abs(delta)>8:fail.append((tag,s,delta))
  if max(map(abs,err))>7 or max(body)>=178:fail.append(('body',err,max(body)))
  hashval=hashlib.sha256((a[98:227,220:400].min(2)>140).tobytes()).hexdigest()
  if hashval in seen and data[seen[hashval]]['body']!=r['body']:fail.append(('unexpected repeated text',seen[hashval]))
  seen[hashval]=k
  identity=hashlib.sha256(a[76:231,47:193].astype('uint8').tobytes()).hexdigest()
  if identity in portraits:fail.append(('repeated portrait and name',k))
  portraits.add(identity)
  if fail:flags.append((k,fail))
  report[k]=dict(details,source=r['source_sha256'],flags=fail)
 print('Captured',len(report),'distinct bodies',len(seen),'portraits',len(portraits),'flagged',len(flags),'longest',max(max(r['body']) for r in report.values()))
 for row in flags[:12]:print(row)
 (base/'fit.json').write_text(json.dumps(report,indent=1)+'\n')
 if '--verify' in sys.argv:assert len(report)==475 and not flags
if __name__=='__main__':audit()
