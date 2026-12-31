from disc import *
from pathlib import Path
import subprocess,json,hashlib
records={}
for k in files:
 if not k.endswith('.pmf'):continue
 b=read(k)
 name=Path(k).stem
 assert b.startswith(b'PSMF0014')
 start=int.from_bytes(b[8:12],'big')
 size=int.from_bytes(b[12:16],'big')
 assert start+size==len(b)
 args=['-v','error','-f','mpeg','-i','pipe:0']
 data=b[start:]
 obj=json.loads(subprocess.check_output(['ffprobe',*args,'-show_streams','-count_frames','-of','json'],input=data))
 streams=[{k:v for k,v in s.items() if k in ['codec_name','codec_type','start_time','r_frame_rate','nb_read_frames','width','height']} for s in obj['streams']]
 print(name,streams)
 records[name]=dict(path=k,length=len(b),sha256=hashlib.sha256(b).hexdigest(),streams=streams)
 subprocess.run(['ffmpeg','-y',*args,'-an','-vf','fps=1/3,scale=160:90,tile=6x8','-frames:v','1','work/source/'+name+'.png'],input=data,check=True)
Path('work/source/movies.json').write_text(json.dumps(records,indent=2))
