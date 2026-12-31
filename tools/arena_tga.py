from arenas import *
import io
def embedded(data):
 for m in re.finditer(rb'\x00\x01\x01\x00\x00(?:\x00\x01|\x10\x00)[\x18\x20]\x00{4}',data):
  a=m.start()
  w,h=struct.unpack_from('<HH',data,a+12)
  assert data[a+16:a+18]==bytes([8,0])
  end=a+18+int.from_bytes(data[a+5:a+7],"little")*(data[a+7]//8)+w*h
  yield a,data[a:end]
def pics():
 for k in sorted(files):
  if '/model/' in k and k.endswith('.gmo'):
   for a,b in embedded(read(k)):yield k,a,b
if __name__=='__main__':
 seen={}
 for k,a,b in pics():seen.setdefault(b,[]).append((k,a))
 print(len(seen),sum(map(len,seen.values())))
 sheet=Image.new('RGB',(900,125*((len(seen)+5)//6)),'gray')
 for j,b in enumerate(seen):
  im=Image.open(io.BytesIO(b),formats=['TGA'])
  im.thumbnail((148,109))
  x,y=j%6*150,j//6*125
  sheet.paste(im,(x,y+15))
  ImageDraw.Draw(sheet).text((x,y),str(j)+' '+seen[b][0][0].split('/')[-1])
 sheet.save('work/source/tga.png')

