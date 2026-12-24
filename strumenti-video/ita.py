import sherpa_onnx as so,soundfile as sf,numpy as np,librosa,glob
F=["Ho messo il mio paese in un videogioco!","E ora lo attaccano!","Tu, dove metti la torre?"]
def salva(n,g):
    o=[]
    for f in F:
        a=g(f);s=np.array(a.samples,np.float32);r=a.sample_rate;s,_=librosa.effects.trim(s,top_db=35);o+=[s,np.zeros(int(r*.18),np.float32)]
    s=np.concatenate(o);sf.write(n+'.wav',s,r);y=librosa.resample(s,orig_sr=r,target_sr=16000)
    p,_,_=librosa.pyin(y,fmin=65,fmax=420,sr=16000);p=p[~np.isnan(p)];print(n,'%.1fs'%(len(s)/r),'%d Hz'%np.median(p),'var %.1f'%(12*np.log2(p/np.median(p))).std(),flush=True)
d=glob.glob('sherpa-onnx-supertonic*')[0]+'/'
c=so.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin')
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=c,num_threads=2)));print('voci',t.num_speakers)
for i in range(t.num_speakers):
    def g(f):
        k=so.GenerationConfig();k.sid=i;k.num_steps=12;k.speed=1.1;k.extra={'lang':'it'};return t.generate(f,k)
    salva(f'super_{i}',g)
