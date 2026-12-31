"""Retain PMF packet sizes and original presentation timestamps."""
from pmf_info import *
from movie_sample import render,cues,commentary
import subprocess,hashlib
from pathlib import Path
def run(args,data):
 return subprocess.check_output(['ffmpeg','-v','error',*args,'pipe:1'],input=data)
def encode(raw,qp):
 data=run(['-f','rawvideo','-pix_fmt','yuv420p','-s','480x272','-r','30000/1001','-i','pipe:0','-c:v','libx264','-threads','2','-preset','medium','-profile:v','main','-level','2.1','-refs','2','-bf','0','-g','90','-qp',str(qp),'-x264-params','aud=1:scenecut=0:weightp=0','-f','h264'],raw)
 units=list(re.finditer(b'\0\0\0?\1(.)',data,re.S))
 chunks=[]
 for j,m in enumerate(units):
  t=m[1][0]&31
  if t==9:chunks.append(bytearray())
  if t!=6:chunks[-1].extend(data[m.start():units[j+1].start() if j+1<len(units) else None])
 return chunks
def build():
 render()
 filt="subtitles=work/source/niku_op.srt:force_style='FontName=Arial,FontSize=19,Bold=1,Outline=1,MarginV=9',subtitles=work/source/commentary.srt:force_style='FontName=Arial,FontSize=18,Bold=1,Outline=1,Alignment=6,MarginV=9'"
 raw=run(['-f','mpeg','-i','pipe:0','-an','-vf',filt,'-pix_fmt','yuv420p','-f','rawvideo'],b[2048:])
 stride=480*272*3//2
 assert len(raw)==3714*stride
 out=bytearray(buf)
 for first,last in zip(gops,gops[1:]):
  if not any(first<z*30000/1001 and last>a*30000/1001 for a,z,_ in cues+commentary):continue
  pairs=[(i-first,x) for i,x in intervals if first<=i<=last]
  for qp in range(29 if 1229<=first<3548 else 23,52,3):
   chunks=encode(raw[first*stride:last*stride],qp)
   assert len(chunks)==last-first
   for (u,x),(v,y) in zip(pairs,pairs[1:]):
    payload=b''.join(chunks[u:v])
    gap=y-x-len(payload)
    if gap<0:break
    if gap>=6:payload+=b'\0\0\0\1\x0c'+bytes([255])*(gap-6)+b'\x80'
    else:payload+=bytes(gap)
    assert len(payload)==y-x
    out[x:y]=payload
   else:break
  else:raise ValueError((first,last,u,v,gap))
  print(first,last,qp,flush=True)
 pmf=bytearray(b)
 pos=0
 for start,end in spans:
  pmf[start:end]=out[pos:pos+end-start]
  pos+=end-start
 assert pos==len(buf)==len(out) and len(pmf)==len(b)
 return bytes(pmf)
if __name__=='__main__':
 movie=build()
 Path('work/source/subbed.pmf').write_bytes(movie)
 print(hashlib.sha256(movie).hexdigest())

key='/PSP_GAME/USRDIR/assets/niku_op.pmf'
offset=files[key].extent_location()*2048
def signature():
 return hashlib.sha256(b+Path('work/translation/en/commentary.en.json').read_bytes()+Path('work/translation/en/niku_op.en.json').read_bytes()+Path(__file__).read_bytes()+Path('tools/movie_sample.py').read_bytes()).hexdigest()
def generate():
 path=Path('work/source/subbed.pmf')
 marker=path.with_suffix('.sha256')
 if path.exists() and marker.exists() and marker.read_text()==signature()+hashlib.sha256(path.read_bytes()).hexdigest():
  movie=path.read_bytes()
 else:
  movie=build()
  path.write_bytes(movie)
  marker.write_text(signature()+hashlib.sha256(movie).hexdigest())
 assert len(movie)==len(b)
 expected=bytearray(b)
 edits=[]
 for start,end in spans:
  if movie[start:end]!=b[start:end]:
   expected[start:end]=movie[start:end]
   edits.append((offset+start,movie[start:end]))
 assert movie==expected
 assert len([p for p in range(2048,len(b),2048) if b[p+14:p+18]==b'\0\0\1\xbd'])==997
 probe=subprocess.run(['ffprobe','-v','error','-f','mpeg','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0','pipe:0'],input=movie[2048:],capture_output=True,check=True)
 assert probe.stdout.strip()==b'3714' and not probe.stderr,probe
 print('video bytes',sum(len(data) for _,data in edits))
 return edits,hashlib.sha256(movie).digest()
def verify(f,digest):
 f.seek(offset)
 assert hashlib.sha256(f.read(len(b))).digest()==digest
