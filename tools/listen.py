from disc import *
import subprocess,sys,base64
def audio(name):
 k,=[k for k in files if k.endswith('/'+name+'.at3') and '/bgm/' not in k]
 assert '/sound/' in k
 return subprocess.check_output(['ffmpeg','-v','error','-i','pipe:0','-af','asetpts=N/SR/TB','-ac','1','-ar','16000','-f','s16le','pipe:1'],input=read(k))
if __name__=='__main__':
 pcm=bytes(8000).join(audio(name) for name in sys.argv[1:])
 enc=subprocess.check_output(['ffmpeg','-v','error','-f','s16le','-ar','16000','-ac','1','-i','pipe:0','-b:a','40k','-f','mp3','pipe:1'],input=pcm)
 print(base64.b64encode(enc).decode())
