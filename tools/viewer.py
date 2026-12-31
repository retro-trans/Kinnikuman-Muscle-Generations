"""Read only the collection UI string slots in an unmodified menu session."""
from hints import *
def prepare():
 d=Debug()
 game=d.call('game.status')['game']
 assert (game['id'],game['version'])==('ULJS00046','1.02')
 rows={}
 def group(start,end,translations):
  import re
  data=d.read(start,end-start)
  for match,en in zip(re.finditer(rb'[^\0]+',data),translations,strict=True):
   start_index=match.start()
   n=(len(match[0])+4)//4*4
   slot=data[start_index:start_index+n]
   assert start_index%4==0 and slot==match[0].ljust(n,b'\0')
   assert not match[0].isascii() and len(en.encode('cp932'))<n,en
   assert re.findall(rb'%0?\d*d',match[0])==re.findall(rb'%0?\d*d',en.encode())
   rows[hex(start+start_index)]=dict(length=n-1,sha1=hashlib.sha1(slot[:-1]).hexdigest(),en=en)
 group(0x89b4d04,0x89b4de0,['Your Kinkeshi collection.','The sealed Chojin sleep here.','Press ○ for details.','You don\'t own this Kinkeshi.','Kinkeshi details.','Free a Chojin?','Go forth to battle!'])
 group(0x89b6ae8,0x89b6b1c,['Rarity','Owned','Kinkeshi','Kinkeshi  %03d/%03d'])
 group(0x89b6c20,0x89b6c54,['Rarity','Power','Origin','Details',' '])
 group(0x89b6b80,0x89b6b88,['%02d'])
 print(len(rows),ascii(rows))
 if '--write' in sys.argv:
  path.with_name('viewer.en.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':prepare()
