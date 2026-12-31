"""Search the entire active 24 MiB of PSP user RAM for unaligned Japanese text runs."""
from debug import Debug,ROOT
import re,sys,json,hashlib
kanas=r'[ぁ-ゖァ-ヶ]'
native=r'[ぁ-ゖァ-ヶ一-龠]'
classify=re.compile(native)
def scan(data):
 out=[]
 for encoding in ('cp932','utf8'):
  # Decode around C string boundaries to avoid losing alignment after machine code.
  raw=rb'(?:[\x82][\x9f-\xf1]|\x83[\x40-\x96])' if encoding=='cp932' else rb'(?:\xe3[\x81-\x83][\x80-\xbf])'
  for m in re.finditer(rb'(?<![^\x00])([^\x00]{0,320}?'+raw+rb'[^\x00]{0,320})\x00',data):
   try:s=m[1].decode(encoding)
   except UnicodeError:continue
   if not re.fullmatch(r'[ -~\t\r\nぁ-ゖァ-ヶ一-龠０-９Ａ-Ｚａ-ｚ　、。ー！？・「」『』（）〜～…×○△□％：／＋－＆]+',s):continue
   if not re.search(kanas,s):continue
   out.append((hex(0x8800000+m.start()),encoding,s))
  # Find kana inside nonterminated or prefixed fields.
  for m in re.finditer(raw+rb'{4,}',data):
   try:s=m[0].decode(encoding)
   except UnicodeError:continue
   if not re.search(kanas+r'{4,}',s):continue
   out.append((hex(0x8800000+m.start()),encoding,s))
  if encoding=='cp932':
   for m in re.finditer(rb'(?<=\0)(?:[\x88-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc]){3,}(?=\0)',data):
    try:s=m[0].decode(encoding)
    except UnicodeError:continue
    if re.fullmatch('[一-龠]+',s):out.append((hex(0x8800000+m.start()),encoding,s))
 return out
if __name__=='__main__':
 d=Debug()
 assert d.call('game.status')['game']['id']=='ULJS00046'
 buf=d.read(0x08800000,0x1800000)
 rows=scan(buf)
 name=sys.argv[1]
 assert name.isalnum()
 (ROOT/f'work/source/ram-{name}.json').write_text(json.dumps(rows),encoding='ascii')
 print(len(rows),'candidates',sum(len(x[2])>=4 for x in rows),'4+')
