from listen import *
import math
names=sys.argv[1:]
buf=[]
for name in names:
 raw=audio(name)
 speed=1.4
 print(name,round(len(raw)/32000,1),round(sum(map(len,buf))/32000,1),file=sys.stderr)
 buf.append(subprocess.check_output(['ffmpeg','-v','error','-f','s16le','-ar','16000','-ac','1','-i','pipe:0','-af','atempo=1.4','-f','s16le','pipe:1'],input=raw)+bytes(16000))
enc=subprocess.check_output(['ffmpeg','-v','error','-f','s16le','-ar','16000','-ac','1','-i','pipe:0','-b:a','32k','-f','mp3','pipe:1'],input=b''.join(buf))
print('BASE'+base64.b64encode(enc).decode())
