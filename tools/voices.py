"""Local voice-only inventory and initial ASR drafts. Excludes music."""
from disc import *
from pathlib import Path
import sys,subprocess,json,hashlib
sys.path.insert(0,'work/source/asr_lib')
from faster_whisper import WhisperModel
import numpy as np
folder=Path('work/source/voices')
folder.mkdir(exist_ok=True)
model=WhisperModel('base',device='cpu',compute_type='int8',download_root='work/source/models',local_files_only=True)
inventory={}
for k in sorted(files):
 if not k.endswith('.at3') or '/bgm/' in k:continue
 group,name=k.split('/')[-2:]
 assert group in ('comment','lv3','event','wisesaying')
 path=folder/(name[:-4]+'.json')
 b=read(k)
 h=hashlib.sha256(b).hexdigest()
 if not b:
  assert name=='AN168.at3'
  rec=dict(path=k,sha256=h,length=0,duration=0,draft=[])
  path.write_text(json.dumps(rec))
 elif path.exists():
  rec=json.loads(path.read_text(encoding='utf8'))
  assert rec['path']==k and rec['sha256']==h
 else:
  raw=subprocess.check_output(['ffmpeg','-v','error','-i','pipe:0','-af','asetpts=N/SR/TB','-ac','1','-ar','16000','-f','f32le','pipe:1'],input=b)
  wave=np.frombuffer(raw,dtype=np.float32)
  segments,info=model.transcribe(wave,language='ja',beam_size=3,condition_on_previous_text=False)
  rec=dict(path=k,sha256=h,length=len(b),duration=len(wave)/16000,draft=[(r.start,r.end,r.text,r.avg_logprob) for r in segments])
  path.write_text(json.dumps(rec,ensure_ascii=False,indent=2),encoding='utf8')
 inventory[name]={a:v for a,v in rec.items() if a!='draft'}
 if len(inventory)%20==0:print(len(inventory),name,flush=True)
assert len(inventory)==206
Path('work/source/voice-index.json').write_text(json.dumps(inventory,indent=2))

