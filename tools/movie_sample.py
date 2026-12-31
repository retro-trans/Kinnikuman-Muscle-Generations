from disc import *
import subprocess,json
from pathlib import Path
cues=json.loads(Path('work/translation/en/niku_op.en.json').read_text())
commentary=json.loads(Path('work/translation/en/commentary.en.json').read_text())
def stamp(t):
 n=round(t*1000)
 return f'00:{n//60000:02d}:{n//1000%60:02d},{n%1000:03d}'
def render():
 last=0
 rows=[]
 for i,(a,b,line) in enumerate(cues,1):
  assert last<=a<b<=3714*1001/30000 and len(line)/(b-a)<18
  last=b
  rows.append(f'{i}\n{stamp(a)} --> {stamp(b)}\n{line}\n')
 Path('work/source/niku_op.srt').write_text('\n'.join(rows),encoding='ascii')
 rows=[]
 last=0
 for i,(a,b,line) in enumerate(commentary,1):
  assert last<=a<b and len(line)/(b-a)<21 and max(map(len,line.split('|')))<=36
  last=b
  rows.append(f'{i}\n{stamp(a)} --> {stamp(b)}\n'+line.replace('|','\n')+'\n')
 Path('work/source/commentary.srt').write_text('\n'.join(rows),encoding='ascii')
if __name__=='__main__':
 render()
 b=read('/PSP_GAME/USRDIR/assets/niku_op.pmf')
 filt="subtitles=work/source/niku_op.srt:force_style='FontName=Arial,FontSize=19,Bold=1,Outline=1,MarginV=9'"
 data=subprocess.check_output(['ffmpeg','-v','error','-f','mpeg','-i','pipe:0','-an','-vf',filt,'-c:v','libx264','-profile:v','main','-level','2.1','-refs','2','-bf','0','-g','48','-b:v','770k','-maxrate','940k','-bufsize','900k','-f','h264','pipe:1'],input=b[2048:])
 print(len(data),'video bytes vs',len(b),'PMF bytes')
