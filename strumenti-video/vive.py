import soundfile as sf,numpy as np,librosa
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/claude-0/dl/kokoro-v1.0.onnx','/tmp/claude-0/dl/voices-v1.0.bin')
F=["Ho messo il mio paese in un videogioco!","E ora... lo attaccano!","Tu, dove metti la torre?"]
g=k.get_voice_style
def fai(n,st,sp):
    o=[]
    for f in F:
        s,r=k.create(f,voice=st,speed=sp,lang='it');s,_=librosa.effects.trim(s,top_db=35);o+=[s,np.zeros(int(r*.16),np.float32)]
    s=np.concatenate(o);sf.write(n+'.wav',s,r)
    p,v,_=librosa.pyin(s,fmin=70,fmax=420,sr=r);p=p[~np.isnan(p)];st_=12*np.log2(p/np.median(p))
    print(n,'dur %.1f'%(len(s)/r),'tono %d Hz'%np.median(p),'variazione %.1f semitoni'%st_.std())
fai('nicola',g('im_nicola'),1.05)
for m in ['am_puck','am_fenrir','am_michael','em_alex','hm_omega','bm_fable','pm_alex']:
    for w in (.5,.7): fai(f'{m}_{int(w*100)}',g('im_nicola')*(1-w)+g(m)*w,1.15)
fai('sara',g('if_sara'),1.12)
