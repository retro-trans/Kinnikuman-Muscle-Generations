from disc import *
from pathlib import Path
import hashlib,json
key='/PSP_GAME/USRDIR/assets/fe/data/story.bin'
def decode(b):
 offsets=list(struct.unpack_from('<90I',b))
 assert offsets[0]==360 and offsets==sorted(set(offsets))
 return [b[o:b.index(0,o)].decode('cp932') for o in offsets]
def encode(lines):
 buf=bytearray(360)
 assert len(lines)==90
 for i,line in enumerate(lines):
  struct.pack_into('<I',buf,4*i,len(buf))
  buf+=line.encode('cp932')+b'\0'
 return bytes(buf)
def generate():
 b=read(key)
 src=decode(b)
 assert encode(src)==b
 rows=json.loads(Path('work/translation/en/story.en.json').read_text(encoding='ascii'))
 widths=json.loads(Path('tools/metrics.json').read_text())
 lines=[]
 for i,s in enumerate(src):
  row=rows[f'S{i:03}']
  assert row['sha1']==hashlib.sha1(s.encode('cp932')).hexdigest()
  line=row['en']
  assert line.strip()==line and line.isascii() and line.isprintable() and line
  assert sum(widths[ord(c)] for c in line)*1.46<=410,(i,line)
  lines.append(line)
 blob=encode(lines)
 assert len(blob)<=len(b) and decode(blob)==lines
 print('Story',len(lines),len(blob),len(b))
 return files[key].extent_location()*2048,blob.ljust(len(b),b'\0')
if __name__=='__main__':generate()
