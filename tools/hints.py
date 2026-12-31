from debug import Debug,ROOT
import hashlib,json,sys
path=ROOT/'work/translation/en/hints.en.json'
def draft():
 rows={}
 for line in (ROOT/'work/source/scan.txt').read_text(encoding='utf8').splitlines():
  addr,s=line.split(' ',1)
  if 0x89b02d8<=int(addr,16)<=0x89b0a3c:
   src=s.encode('cp932')
   rows[addr]=dict(length=len(src),sha1=hashlib.sha1(src).hexdigest())
 lines=path.with_name('hints.txt').read_text(encoding='utf8').splitlines()
 for (a,r),s in zip(rows.items(),lines,strict=True):
  r['en']=s
  if len(s.encode('cp932'))>r['length']:print(a,r['length'],s)
 print(len(rows),next(iter(rows.values())))
 return rows
def all_rows():
 rows=json.loads(path.read_text(encoding='utf8'))
 rows.update(json.loads(path.with_name('menus.en.json').read_text()))
 rows.update(json.loads(path.with_name('viewer.en.json').read_text()))
 rows.update(json.loads(path.with_name('system.en.json').read_text()))
 rows.update(json.loads(path.with_name('rosters.en.json').read_text()))
 rows.update(json.loads(path.with_name('tag.en.json').read_text()))
 rows.update(json.loads(path.with_name('battle.en.json').read_text()))
 rows.update(json.loads(path.with_name('network.en.json').read_text()))
 rows.update(json.loads(path.with_name('extra.en.json').read_text()))
 return rows
def load(write):
 d=Debug()
 game=d.call('game.status')['game']
 if (game['id'],game['version'])!=('ULJS00046','1.02'):raise ValueError(game)
 rows=all_rows()
 base=min(int(a,16) for a in rows)
 end=max(int(a,16)+r['length']+1 for a,r in rows.items())
 data=d.read(base,end-base)
 changes=[]
 for a,r in sorted(rows.items()):
  pos=int(a,16)
  fixed=r.get('fixed',False)
  src=data[pos-base:pos-base+r['length']+int(not fixed)]
  target=r['en'].encode(r.get('encoding','cp932'))+bytes(int(not fixed))
  if fixed and len(src)!=len(target):raise ValueError(a)
  if src==target.ljust(len(src),bytes(1)):continue
  if len(target)>len(src) or (not fixed and src[-1]) or hashlib.sha1(src if fixed else src[:-1]).hexdigest()!=r['sha1']:raise ValueError(a)
  if changes:
   prev=changes[-1][0]+len(changes[-1][1])
   if 0<pos-prev<=3 and not any(data[prev-base:pos-base]):
    changes[-1][1].extend(bytes(pos-prev))
  if changes and changes[-1][0]+len(changes[-1][1])==pos:
   changes[-1][1].extend(target.ljust(len(src),bytes(1)))
  else:changes.append((pos,bytearray(target.ljust(len(src),bytes(1)))))
 print(len(rows),'records checked,',len(changes),'write ranges',[(hex(a),bytes(b[:30])) for a,b in changes[:2]])
 if write:
  for pos,b in changes:
   d.write(pos,bytes(b))
   if d.read(pos,len(b))!=b:raise ValueError(hex(pos))
if __name__=='__main__':
 if 'draft' in sys.argv:
  rows=draft()
  if '--write' in sys.argv:path.write_text(json.dumps(rows,indent=2)+'\n')
 else:load('--write' in sys.argv)



