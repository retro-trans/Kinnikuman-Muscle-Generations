"""Compile English captions for ULJS00046's PPVA samples. No voice data is embedded."""
from voice_banks import *
from prepare import OUT,BUILD
folder=Path('work/translation/en')
output=folder/'banks.en.json'
def compile_banks():
 names=json.loads((folder/'profiles.en.json').read_text())
 moves=(root/'moves.txt').read_text().splitlines()
 assert len(moves)==51
 en={'se_84':'Hellfire Inner Strength!'}
 for i,line in enumerate(moves,1):
  key,labels=line.split(' ',1)
  assert key==f'{i:02}'
  calls=labels.split('|')
  intro=names[{38:11,40:14,46:1}.get(i,i)][0]
  if i==51:calls.insert(0,intro+'!')
  else:calls.append(intro+'!')
  for n,caption in enumerate(calls,8):en[f'{key}_{n:02}']=caption
 en.update({'16_07':'What?!','20_06':'That hurts!','21_03':'Take that!','23_03':"You'll pay!",'25_03':"You're done!",'27_07':'Tomahawk Chop!','42_04':'Ow!','42_05':'Ow, ow, ow!','43_04':'Ouch!','43_05':"That's rough!",'43_06':"I can't take it!"})
 for i,text in enumerate(['Fight!','K.O.!','Red corner!','Blue corner!','And...','Round one!','Round two!','Round three!','Time up!']):
  en[f'common2_{i:02}']=text
 out={}
 hashes={}
 with (OUT/(BUILD+'.iso')).open('rb') as f:
  for key,raw,r in records():
   f.seek(files[r['file']].extent_location()*2048+r['offset'])
   assert f.read(len(raw))==raw
   line=en.pop(key,None)
   if key[:2].isdigit() and int(key[-2:])>=8:assert line,key
   digest=sha256(raw[:128]).hexdigest()
   assert hashes.setdefault(digest,(r['sha256'],line))==(r['sha256'],line),key
   kind='call' if line else ('effect' if key.startswith(('common','se_')) else 'exertion')
   cues=[]
   if line:
    assert line.isascii() and len(line)<=40
    cues=[[0,round(max(1.05,r['seconds'],len(line)/15),3),line]]
   out['bank_'+key]=dict(**r,prefix=digest,kind=kind,cues=cues)
 assert not en and len(out)==645
 print(Counter(v['kind'] for v in out.values()),len(hashes),'distinct sample hashes')
 return out
if __name__=='__main__':
 data=compile_banks()
 if '--write' in sys.argv:output.write_text(json.dumps(data,indent=1)+'\n')
 assert json.loads(output.read_text())==data
