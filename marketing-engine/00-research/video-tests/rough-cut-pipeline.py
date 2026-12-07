import json,os,subprocess,sys,re
src,out=sys.argv[1],sys.argv[2]
M=os.path.expanduser("~/.cache/high-frequency/weights/ggerganov/whisper.cpp/5359861c739e955e79d9a303bcbc70fb988958b1/ggml-large-v3-turbo.bin")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",src,"-ar","16000","-ac","1","t.wav"],check=True)
subprocess.run(["whisper-cli","-m",M,"-f","t.wav","-ojf","-of","t","-ml","1","-sow","-nt","-t","8"],capture_output=True,check=True)
w=[(x['offsets']['from']/1000,x['offsets']['to']/1000,x['text'].strip()) for x in json.load(open('t.json'))['transcription'] if x['text'].strip()]
fill=re.compile(r'^(um+|uh+|er+m?|hmm+)[,.]?$',re.I)
drop=[(a,b) for a,b,t in w if fill.match(t)]
print("fillers",drop)
keep=[];p=0
for a,b in drop: keep.append((p,a)); p=b
dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
keep.append((p,dur))
expr="+".join(f"between(t,{a:.3f},{b:.3f})" for a,b in keep)
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",src,"-vf",f"select='{expr}',setpts=N/FRAME_RATE/TB","-af",f"aselect='{expr}',asetpts=N/SR/TB","nofill.mp4"],check=True)
print("nofill dur",subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","nofill.mp4"]).decode().strip())
# re-transcribe for caption timing
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","nofill.mp4","-ar","16000","-ac","1","t2.wav"],check=True)
subprocess.run(["whisper-cli","-m",M,"-f","t2.wav","-ojf","-of","t2","-ml","1","-sow","-nt","-t","8"],capture_output=True,check=True)
w=[(x['offsets']['from']/1000,x['offsets']['to']/1000,x['text'].strip()) for x in json.load(open('t2.json'))['transcription'] if x['text'].strip()]
def ts(s): h=int(s//3600);m=int(s%3600//60);return f"{h}:{m:02d}:{s%60:05.2f}"
ev=[];i=0
while i<len(w):
    g=w[i:i+3];ev.append(f"Dialogue: 0,{ts(g[0][0])},{ts(g[-1][1])},C,,0,0,0,,{' '.join(x[2] for x in g).upper()}");i+=3
open("cap.ass","w").write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BorderStyle,Outline,Shadow,Alignment,MarginV
Style: C,Helvetica Neue,84,&H00FFFFFF,&H00000000,1,6,0,2,520
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""+"\n".join(ev)+"\n")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","nofill.mp4","-vf","ass=cap.ass","-c:v","h264_videotoolbox","-b:v","8M","-c:a","copy",out],check=True)
print("done",out)
