"""Compare PPSSPP Type 1 vs Type 2 for the same paused fighter, tabs and positions."""
from move_pages import counts,pages,ROOT
from commands import parse,key,files
import numpy as np,json
from PIL import Image
base=ROOT/'work/ui/KMG-0.1.32'
r=files[key]
with (ROOT/'work/output/KMG-0.1.36.iso').open('rb') as f:
 f.seek(r.extent_location()*2048)
 groups=parse(f.read(r.data_length))
rows=[]
for tab,count in enumerate(counts):
 for top in pages(count):
  name=f'list{tab}-{top}.png'
  a,b=[np.asarray(Image.open(base/v/name)).astype(int) for v in ('type1','type2')]
  assert a.shape==b.shape==(272,480,3)
  diff=abs(a-b).max(2)>32
  assert diff[:17,170:200].any(),name
  diff[:20]=False
  for j in range(min(count,4)):
   idx=sum(counts[:tab])+top+j
   btns=groups[1][idx][0][::2]
   swap=1 in btns or 3 in btns
   y=82+j*44
   left=243 if 5 in btns else 192
   if swap:
    zone=diff[y-8:y+8,left:left+9]
    assert zone.any(0).all(),(name,j)
    zone[:]=False
   rows.append(dict(page=name,row=j,id=idx,action=groups[0][idx][1].strip()[1:],swap=swap))
  assert not diff.any(),(name,int(diff.sum()))
assert set(r['id'] for r in rows)==set(range(48))
print(len(rows),'display rows per layout, 48 actions,',len({r['id'] for r in rows if r['swap']}),'actions with Circle/Triangle swaps')
(base/'layout_check.json').write_text(json.dumps(rows,indent=2))
