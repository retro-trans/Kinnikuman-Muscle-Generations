"""Compare the bilingual credit order, format markers and both copies in the shipped image."""
from tables import credits,packcredits,read,files,fed,members
from prepare import ROOT,OUT,BUILD,sha,TARGET
import hashlib,json,sys
file='/PSP_GAME/USRDIR/assets/fe/data/credit.bin'
original=read(file)
src=credits(original)
assert packcredits(src)==original
en=json.loads((ROOT/'work/translation/en/credits.en.json').read_text())
assert len(src)==len(en)==200
metrics=json.loads((ROOT/'tools/metrics.json').read_text())
source_offset,= [o for n,o,b in members(read(fed)) if n=='credit.bin' and b==original]
iso=OUT/(BUILD+'.iso')
assert sha(iso)==TARGET
encoded=packcredits(en)
expected=encoded.ljust(len(original),bytes(1))
assert len(expected)==len(original)
with iso.open('rb') as stream:
 for name,offset in [(file,0),(fed,source_offset)]:
  stream.seek(files[name].extent_location()*2048+offset)
  actual=stream.read(len(original))
  assert actual==expected and credits(actual)==en
actors={8,12,14,16,18,20,23,27,29,31,34,37,41,46,49,55,57,61,64,67,71,75,78,80,82,84,87}
names=actors|{2,92,93,94,95,99,100,101,102,107,109,110,112,114,115,117,119,121,122,123,125,127,128,130,131,133,135,138,139,143,145,146,148,151,158,160,162,164,166,168,*range(172,185),186,187,189,191,192,193}
notes={84:'Disc cast entry retained. See 81 Produce for the actor reading.',99:'Romanized the name printed on this disc.',110:'Retained the game-specific Kenzi spelling.',123:'Long vowel normalized to Yohei.',160:'Family name Imai. Given name inferred from the printed kanji.'}
audit=[]
for i,(jp,target) in enumerate(zip(src,en,strict=True),1):
 assert jp[:3]==target[:3] and target[3:].isascii() and target[3:].strip()==target[3:] and target[3:]
 state='role or label'
 if i in names:state='person'
 if i in actors:state='voice'
 audit.append(dict(id=f'C{i:03}',source_sha256=hashlib.sha256(jp.encode('cp932')).hexdigest(),format=jp[:3],text=target[3:],kind=state,estimated_px=round(sum(metrics[ord(c)] for c in target[3:])),reading_pending=i==160,note=notes.get(i,'')))
report=ROOT/'work/translation/en/credit_review.en.json'
if '--record' in sys.argv and not report.exists():
 report.write_text(json.dumps(audit,indent=1)+'\n',encoding='ascii')
previous=json.loads(report.read_text())
assert previous==audit, [a['id'] for a,b in zip(audit,previous,strict=True) if a!=b]
print('Verified two copies of',len(audit),'credits. Voice performers',len(actors),'pending',[a['id'] for a in audit if a['reading_pending']])
print('Longest',max(audit,key=lambda a:a['estimated_px']))
