from tables import *
from hashlib import sha1,sha256
import sys,shutil
def save(path,data):
 Path(path).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def number(n):
 b=bytes([n%128])
 while n>=128:
  n>>=7
  b=bytes([128+n%128])+b
 return b
def window(size,edits,base):
 inst,addr,data=bytearray(),bytearray(),bytearray()
 pos=0
 for off,blob in sorted(edits)+[(size,b'')]:
  assert pos<=off
  if off>pos:
   inst.extend(bytes([19])+number(off-pos))
   addr.extend(number(pos))
  if blob:
   inst.extend(bytes([1])+number(len(blob)))
   data.extend(blob)
  pos=off+len(blob)
 body=number(size)+bytes(1)+number(len(data))+number(len(inst))+number(len(addr))+data+inst+addr
 return bytes([1])+number(size)+number(base)+number(len(body))+body

def delta(size,edits):
 step=4*1024*1024
 out=bytearray.fromhex('d6c3c40000')
 for base in range(0,size,step):
  end=min(base+step,size)
  parts=[]
  for start,blob in edits:
   lo=max(start,base)
   hi=min(start+len(blob),end)
   if lo<hi:parts.append((lo-base,blob[lo-start:hi-start]))
  out.extend(window(end-base,parts,base))
 return bytes(out)

from patch_codec import apply
def main(write):
 with open(iso,'rb') as f:
  import hashlib
  if hashlib.file_digest(f,'sha1').hexdigest()!='94006d5bcd537d26aa0015b9e1f9041f61a92dcd':raise ValueError('Source mismatch')
 import library_title
 library=library_title.generate()
 records={}
 import story
 dialogue=story.generate()
 import arena_labels
 arena_edits=arena_labels.generate()
 import save_art
 edits=[library,dialogue]+arena_edits+save_art.generate()
 for n,o,b in members(read(fed)):
  if n=='credit.bin':
   records[n]=credits(b)
   assert packcredits(records[n])==b
   names=Path('work/translation/en/credits.txt').read_text().splitlines()
   cen=[x[:3]+y for x,y in zip(records[n],names,strict=True)]
   cblob=packcredits(cen)
   print(n,len(cblob),len(b),cen[0],cen[-1])
   assert len(cblob)<=len(b) and credits(cblob)==cen
   edits.append((files[fed].extent_location()*2048+o,cblob.ljust(len(b),bytes(1))))
  if n in ['Wresprofile.bin','kinkesitext.bin']:
   rows=list(table(b))
   records[n]=rows
   print(n,len(rows),len(pack(rows)),len(b),pack(rows)==b)
   if n=='kinkesitext.bin':
    from collection import entries
    drafts,localized=entries()
    assert pack(rows)==b
    for key,r in drafts.items():
     assert len(r['lines'])<=8 and max(map(len,r['lines']))<=26,key
     assert ' '.join(localized[int(key[1:])-1][4:]).strip()==r['body'],key
    payload=pack(localized)
    assert len(payload)<=len(b) and list(table(payload))==localized
    cut=len(drafts)*4
    if cut<len(rows)*4:
     old=struct.unpack_from('<I',b,cut)[0]
     new=struct.unpack_from('<I',payload,cut)[0]
     assert new<=old
     payload=payload[:cut]+b[cut:len(rows)*4]+payload[len(rows)*4:new]
     payload=payload.ljust(old,bytes(1))
     assert list(table(payload+b[old:]))==localized
    else:payload=payload.ljust(len(b),bytes(1))
    print('collection patch bytes',len(payload))
    edits.append((files[fed].extent_location()*2048+o,payload))
   if n.startswith('W'):
    assert pack(rows)==b
    en=profiles(rows)
    pos=files[fed].extent_location()*2048+o
    blob=pack(en)
    assert len(blob)<=len(b)
    blob=blob.ljust(len(b),bytes(1))
    assert list(table(blob))==en
    edits.append((pos,blob))
    gloss={x:y for r,t in zip(rows,en) for x,y in zip(r,t) if x}
    print(hex(pos),en[1],en[-1])
 # Keep the independently addressed copies consistent with FEDAT.
 mirrors={}
 for n,offset,src in members(read(fed)):
  if n not in ('credit.bin','Wresprofile.bin','kinkesitext.bin'):continue
  path='/PSP_GAME/USRDIR/assets/fe/data/'+n
  assert read(path)==src
  payload,=[buf for pos,buf in edits if pos==files[fed].extent_location()*2048+offset]
  assert len(payload)==len(src)
  mirrors[n]=files[path].extent_location()*2048
  edits.append((mirrors[n],payload))
 assert len(mirrors)==3
 import subtitle
 movie_edits,movie_digest=subtitle.generate()
 edits.extend(movie_edits)
 import hud
 hud_edits,hud_rows=hud.generate()
 edits.extend(hud_edits)
 import commands
 command_edit,command_rows=commands.generate()
 edits.append(command_edit)
 import banners
 b_edits,b_rows=banners.generate()
 edits.extend(b_edits)
 import quotes
 q_edits,q_rows=quotes.generate()
 edits.extend(q_edits)
 if not write:return
 save('work/translation/en/hud.en.json',hud_rows)
 save('work/translation/en/commands.en.json',command_rows)
 save('work/translation/en/banners.en.json',b_rows)
 save('work/translation/en/quotes.en.json',q_rows)
 save('work/translation/en/collection.en.json',drafts)
 save('work/translation/en/credits.en.json',cen)
 save('work/source/fedat.json',records)
 save('work/glossary/profiles.json',gloss)
 save('work/translation/en/profiles.en.json',en)
 save('work/source/disc.json',{p:[r.extent_location(),r.data_length] for p,r in files.items()})
 out=Path('work/output/KMG-0.1.36.iso')
 patch=out.with_suffix('.xdelta')
 patch.write_bytes(delta(Path(iso).stat().st_size,edits))
 shutil.copyfile(iso,out)
 with out.open('r+b') as f:
  for off,payload in edits:
   f.seek(off);f.write(payload)
  f.seek(files[fed].extent_location()*2048)
  rebuilt={n:b for n,o,b in members(f.read(files[fed].data_length))}
  assert list(table(rebuilt['Wresprofile.bin']))==en and credits(rebuilt['credit.bin'])==cen
  assert list(table(rebuilt['kinkesitext.bin']))==localized
  for name,at in mirrors.items():
   f.seek(at)
   assert f.read(len(rebuilt[name]))==rebuilt[name]
  for offset,blob in arena_edits:
   f.seek(offset)
   assert f.read(len(blob))==blob
  f.seek(dialogue[0])
  data=f.read(len(dialogue[1]))
  assert data==dialogue[1] and story.decode(data)==story.decode(dialogue[1])
  f.seek(library[0])
  library_title.verify(f.read(len(library[1])))
  subtitle.verify(f,movie_digest)
  hud.verify(f,hud_rows)
  commands.verify(f,command_rows)
  banners.verify(f,b_rows)
  quotes.verify(f,q_rows)
 original=Path(iso).read_bytes()
 expected=apply(original,patch.read_bytes())
 assert expected==out.read_bytes()
 print(sha256(expected).hexdigest())
if __name__=='__main__':main('--write' in sys.argv)





