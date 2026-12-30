src=open('/home/claude/difendi-smerillo/strumenti-video/tempo-reale/suono_rt.py').read().split('\n')
i=next(k for k,l in enumerate(src) if l.startswith('t=.03'))
exec('\n'.join(src[:i]).replace('D=23.8','D=7.2'))
for a,b in ((.65,1.75),(2.75,3.2),(6.35,7.0)):
    metti(a,soffio(b-a+.15,400,2600,.6),.9);t=a+.05
    while t<b: metti(t,legno(),.35,rng.uniform(-.7,.7));t+=.045+.03*rng.random()
    metti(b-.02,tonfo(75,.35),1)
metti(1.44,botto(48,.8),1.1)
for t in (3.18,4.23,5.23): metti(t,nota(1046.5,.25,.07),.25,-.3);metti(t+.08,nota(1568,.3,.09),.25,.3);metti(t-.25,soffio(.3,700,2600,.6),.5)
m,_=librosa.load('/tmp/claude-0/mus/fma-holizna-pixel-party.mp3',sr=R,mono=False);y=librosa.resample(librosa.to_mono(m),orig_sr=R,target_sr=22050);tp,bt=librosa.beat.beat_track(y=y,sr=22050,units='time');r=librosa.feature.rms(y=y,hop_length=22050)[0];print(tp)
ini=max((q-1.44 for q in bt if 6<q<len(y)/22050-10),key=lambda s:r[int(s):int(s)+7].mean());M=m[:,int(ini*R):int(ini*R)+N].T.copy();M=M/np.sqrt((M**2).mean())*.16;n=int(.03*R);M[:n]*=np.linspace(0,1,n)[:,None];M[-n:]*=np.linspace(1,0,n)[:,None]
sf.write('a_.wav',np.tanh(M+fx[:N]*.24),R);subprocess.run('ffmpeg -v error -y -i a_.wav -af loudnorm=I=-14:TP=-1.2 -ar 48000 a.wav',shell=True)
