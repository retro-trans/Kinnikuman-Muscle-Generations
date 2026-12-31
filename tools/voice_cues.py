import json
from pathlib import Path
def compile_rows(source,group):
 results={}
 for line in Path('work/source/'+source+'.txt').read_text(encoding='utf-8-sig').splitlines():
  key,parts=line.split(' ',1)
  name=group+key
  meta=json.loads(Path('work/source/voices/'+name+'.json').read_text(encoding='utf8'))
  if parts=='-':
   results[name]=dict(sha256=meta['sha256'],cues=[],review='No intelligible speech')
   continue
  cues=[]
  for s in (parts[1:] if parts.startswith('@') else '0 '+parts).split('|'):
   t,text=s.split(' ',1)
   cues.append([float(t),text])
  ends=[x[0] for x in cues[1:]]+[meta['duration']]
  if name=='SI001':ends[-1]=11.6
  timed=[]
  for (t,text),z in zip(cues,ends):
   assert z>t
   if len(text)/(z-t)>18:print(name,round(len(text)/(z-t),1),text)
   timed.append([t,round(min(z,t+max(3,len(text)/12)),3) if source=='specials' else round(z,3),text])
  assert name not in results
  results[name]=dict(sha256=meta['sha256'],cues=timed)
 print(len(results),sum(len(x['cues']) for x in results.values()))
 Path('work/translation/en/'+source+'.en.json').write_text(json.dumps(results,indent=2)+'\n',encoding='ascii')
if __name__=='__main__':
 compile_rows('announcer','AN')
 compile_rows('events','')


 compile_rows('specials','')
