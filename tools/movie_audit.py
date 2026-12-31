"""Audit installed ULJS00046 movie byte ranges and decoded images. No soundtrack exported."""
from disc import files,read,struct
from prepare import OUT,ROOT,BUILD,TARGET,sha
from hashlib import sha256
from PIL import Image,ImageDraw
import numpy as np
import subprocess,json,sys,uuid
iso=OUT/(BUILD+'.iso')
report=ROOT/'work/ui'/BUILD/'movie-audit'
report.mkdir(exist_ok=True,parents=True)
assert sha(iso)==TARGET
def installed(k):
 with iso.open('rb') as f:
  f.seek(files[k].extent_location()*2048)
  return f.read(files[k].data_length)
def run(args,data):
 return subprocess.check_output(['ffmpeg','-v','error','-xerror',*args,'pipe:1'],input=data)
def audio(b):
 packets=[]
 for i in range(2048,len(b),2048):
  p=i+14
  if b[p+3]!=189:continue
  end=p+6+int.from_bytes(b[p+4:p+6],'big')
  assert end<=i+2048
  packets.append(b[p+13+b[p+8]:end])
 data=b''.join(packets)
 stride=data.find(data[:4],1)
 assert stride>8 and len(data)%stride==0
 assert all(data[i:i+4]==data[:4] for i in range(0,len(data),stride))
 payload=b''.join(data[i+8:i+stride] for i in range(0,len(data),stride))
 fmt=struct.pack('<HHIIHHHHI',65534,2,44100,round((stride-8)*44100/2048),stride-8,0,22,0,3)+uuid.UUID('e923aabf-cb58-4471-a119-fffa01e4ce62').bytes_le
 wav=b'RIFF'+struct.pack('<I',60+len(payload))+b'WAVEfmt '+struct.pack('<I',40)+fmt+b'data'+struct.pack('<I',len(payload))+payload
 pcm=np.frombuffer(run(['-i','pipe:0','-af','asetpts=N/SR/TB','-ar','16000','-ac','2','-f','f32le'],wav),np.float32).reshape(-1,2)
 return pcm,sha256(data).hexdigest()
def detect(pcm):
 sys.path.insert(0,str(ROOT/'work/source/asr_lib'))
 from faster_whisper import WhisperModel
 model=WhisperModel('base',device='cpu',compute_type='int8',download_root=str(ROOT/'work/source/models'),local_files_only=True)
 results={}
 for name,x in [('center',pcm.mean(1)),('left',pcm[:,0]),('right',pcm[:,1])]:
  segments,info=model.transcribe(np.ascontiguousarray(x),language='ja',vad_filter=True,vad_parameters=dict(threshold=.3,min_silence_duration_ms=400),condition_on_previous_text=False)
  results[name]=dict(vad_seconds=round(info.duration_after_vad,3),windows=[[round(s.start,2),round(s.end,2),round(s.avg_logprob,2)] for s in segments])
 return results
def sheet(frames,seq,cols,w,h,name):
 im=Image.new('RGB',(cols*w,((len(seq)+cols-1)//cols)*(h+14)))
 draw=ImageDraw.Draw(im)
 for j,i in enumerate(seq):
  x,y=j%cols*w,j//cols*(h+14)
  im.paste(Image.fromarray(frames[i]).resize((w,h)),(x,y))
  draw.text((x+4,y+h),f'{i}   {i*1001/30000:.2f}s')
 im.save(report/(name+'.jpg'),quality=94)
def verify(k):
 src=read(k)
 b=installed(k)
 ending=k.endswith('_ed.pmf')
 if ending:assert src==b
 pcm,digest=audio(b)
 assert digest==audio(src)[1]
 frames=run(['-f','mpeg','-i','pipe:0','-an','-pix_fmt','rgb24','-f','rawvideo'],b[2048:])
 frames=np.frombuffer(frames,np.uint8).reshape(-1,272,480,3)
 n=len(frames)
 assert n==(2458 if ending else 3714)
 info=dict(path=k,frames=n,sha256=sha256(b).hexdigest(),unchanged=src==b,audio_hash=digest,seconds=len(pcm)/16000)
 if ending:
  small=frames[:,::6,::6,1].astype(np.int16)
  change=np.abs(np.diff(small,axis=0)).mean((1,2))
  seq=set(range(0,n,30))|{n-1}
  for i in np.flatnonzero(change>14):
   if not any(abs(i-j)<8 for j in seq):seq.add(int(i)+1)
  seq=sorted(seq)
  for j in range(0,len(seq),24):sheet(frames,seq[j:j+24],4,300,170,f'ending{j//24}')
  info.update(review_frames=seq,cuts=[int(i)+1 for i in np.flatnonzero(change>14)])
  if '--speech' in sys.argv:info['speech']=detect(pcm)
 else:
  for name in ['niku_op','commentary']:
   cues=json.loads((ROOT/f'work/translation/en/{name}.en.json').read_text())
   seq=[round((a+z)*15000/1001) for a,z,_ in cues]
   info[name]=seq
   sheet(frames,seq,3,400,227,name)
 print(k,n,info['seconds'],info.get('speech'),flush=True)
 return info
if __name__=='__main__':
 paths=sorted(k for k in files if k.lower().endswith('.pmf'))
 assert len(paths)==2
 result=[verify(k) for k in paths]
 (report/'audit.json').write_text(json.dumps(result,indent=1))
