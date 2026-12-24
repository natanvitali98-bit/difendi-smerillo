import sherpa_onnx as so,soundfile as sf,numpy as np,librosa,glob,subprocess,re
from difflib import SequenceMatcher as SM
d=glob.glob('sherpa-onnx-supertonic*/')[0]
c=so.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin')
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=c,num_threads=2)))
w='sherpa-onnx-whisper-small/small-'
R=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='it',num_threads=2)
n=lambda x:re.sub(r'[^a-zàèéìòù]','',x.lower())
def presa(f,v,su):
    best=None
    for sp in (v-.06,v,v+.06):
      for st in (10,14,20):
        k=so.GenerationConfig();k.sid=5;k.num_steps=st;k.speed=sp;k.extra={'lang':'it'};a=t.generate(f,k)
        s=np.array(a.samples,np.float32);r=a.sample_rate;s,_=librosa.effects.trim(s,top_db=38)
        y=librosa.resample(s,orig_sr=r,target_sr=16000);z=R.create_stream();z.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),y,np.zeros(8000,np.float32)]));R.decode_stream(z)
        ok=SM(None,n(f),n(z.result.text)).ratio()
        p,_,_=librosa.pyin(y,fmin=70,fmax=400,sr=16000);p=p[~np.isnan(p)];p=p if len(p)>15 else np.array([100.]*20);h=12*np.log2(p/np.median(p));q=max(3,len(h)//5)
        fin=np.median(h[-q:]) ;pt=ok*12+min(h.std(),5)+(.4*fin if su else -.1*fin)
        if best is None or pt>best[0]: best=(pt,s,r,ok,h.std(),fin,z.result.text)
    print('%.2f var %.1f fine %+.1f %.1fs |'%(best[3],best[4],best[5],len(best[1])/best[2]),best[6],flush=True);return best[1],best[2]
C={'A':[("Ho messo il mio paese in un videogioco.",1.1,0,.32),("E ora lo attaccano!",1.16,0,.5),("Tu, dove metti la torre?",1.02,1,.1)],
'B':[("Stanno attaccando il mio paese!",1.18,0,.45),("Tranquilli! È un videogioco.",1.12,0,.22),("L'ho messo dentro io, strada per strada.",1.12,0,.4),("Adesso tocca a te.",1.0,0,.3),("Dove metti la torre?",1.05,1,.1)]}
for nome,L in C.items():
    o=[];T=[];pos=0
    for f,v,su,pa in L:
        s,r=presa(f,v,su);s=s/np.sqrt((s**2).mean())*.1;T.append((round(pos/r,2),round((pos+len(s))/r,2),f));o+=[s,np.zeros(int(r*pa),np.float32)];pos+=len(o[-1])+len(s)
    sf.write(f'7{nome}.wav',np.clip(np.concatenate(o),-1,1),r);print(nome,T)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'7{nome}.wav','-af','highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,loudnorm=I=-14.5:TP=-1.5:LRA=9','-ar','48000',f'7{nome}_ok.wav'])
    if nome=='B':
        # tamburi: battito che cresce e si ferma prima della domanda
        sr=48000;v,_=sf.read('7B_ok.wav',dtype='float32');v=v if v.ndim==1 else v[:,0];m=np.zeros(len(v)+int(.6*sr),np.float32);g=np.random.default_rng(3)
        def col(q,vol,f0=95):
            x=np.arange(int(.45*sr))/sr;b=np.sin(2*np.pi*(48*x+(f0-48)*.05*(1-np.exp(-x/.05))))*np.exp(-x/.13)+.12*g.normal(size=len(x))*np.exp(-x/.012);i=int(q*sr);b=b[:max(0,len(m)-i)];m[i:i+len(b)]+=b*vol
        stop=T[4][0]-.18;q=T[0][1]+.06;col(q,.55);q+=.42;k=0
        while q<stop-.1: col(q,.16+.012*k,80 if k%4 else 110);q+=.32;k+=1
        col(T[4][1]+.05,.6)
        e=np.concatenate([v,np.zeros(len(m)-len(v),np.float32)])+m;sf.write('7B_tamburi.wav',e*min(1,.89/abs(e).max()),sr)
