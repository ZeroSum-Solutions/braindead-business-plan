import sys,numpy as np,subprocess
p=sys.argv[1]
raw=subprocess.check_output(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','s16le','-'])
a=np.frombuffer(raw,np.int16).astype(float)/32768
out=[]
for i in range(0,len(a),16000):
    s=a[i:i+16000]; out.append(round(20*np.log10(np.sqrt((s**2).mean())+1e-9)))
print(' '.join(f'{i}:{v}' for i,v in enumerate(out)))
