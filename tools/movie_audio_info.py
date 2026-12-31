from disc import *
for k in files:
 if not k.endswith('.pmf'):continue
 b=read(k)
 data=bytearray()
 for i in range(2048,len(b),2048):
  p=i+14
  if b[p+3]!=189:continue
  end=p+6+int.from_bytes(b[p+4:p+6],'big')
  data.extend(b[p+13+b[p+8]:end])
 print(k,len(data),data[:16].hex(),data.count(data[:4]),data.find(data[:4],1))
 import subprocess,uuid
 stride=data.find(data[:4],1)
 assert all(data[i:i+4]==data[:4] for i in range(0,len(data),stride))
 payload=b''.join(data[i+8:i+stride] for i in range(0,len(data),stride))
 fmt=struct.pack('<HHIIHHHHI',65534,2,44100,round((stride-8)*44100/2048),stride-8,0,22,0,3)+uuid.UUID('e923aabf-cb58-4471-a119-fffa01e4ce62').bytes_le
 wav=b'RIFF'+struct.pack('<I',60+len(payload))+b'WAVEfmt '+struct.pack('<I',40)+fmt+b'data'+struct.pack('<I',len(payload))+payload
 pcm=subprocess.check_output(['ffmpeg','-v','error','-i','pipe:0','-af','asetpts=N/SR/TB','-ac','1','-ar','16000','-f','f32le','pipe:1'],input=wav)
 print(len(pcm)/64000)

 import sys
 if '--speech' in sys.argv:
  sys.path.insert(0,'work/source/asr_lib')
  import numpy as np
  from faster_whisper import WhisperModel
  from pathlib import Path
  if 'model' not in globals():model=WhisperModel('base',device='cpu',compute_type='int8',download_root='work/source/models')
  segments,info=model.transcribe(np.frombuffer(pcm,dtype=np.float32),language='ja',vad_filter=True,condition_on_previous_text=False)
  result=[(s.start,s.end,s.text) for s in segments]
  print(len(result),info.duration_after_vad)
  Path('work/source/'+Path(k).stem+'_speech.json').write_text(__import__('json').dumps(result,ensure_ascii=False),encoding='utf8')
 if '--commentary' in sys.argv and 'op.pmf' in k:
  subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','16000','-ac','1','-i','pipe:0','-t','30.9','-af','volume=3dB','-b:a','48k','work/source/commentary.mp3'],input=pcm,check=True)
