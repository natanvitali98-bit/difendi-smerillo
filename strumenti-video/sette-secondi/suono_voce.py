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

subprocess.run('ffmpeg -v error -y -i /tmp/claude-0/rt/p2.wav -af atempo=1.1 voce.wav',shell=True)
W=librosa.load('voce.wav',sr=R,mono=True)[0];SEG=[(0,2.77,.04),(9.43,10.26,3.2),(10.56,11.49,4.2),(11.70,12.88,5.2)]
V=np.zeros(N);par=np.zeros(N);tt=np.arange(N)/R;P=[W[int(a/1.1*R):int(b/1.1*R)].copy() for a,b,_ in SEG];forte=lambda x:np.sqrt(np.mean(np.sort(x**2)[-len(x)//2:]));rif=np.median([forte(q) for q in P])
for q,(a,b,d) in zip(P,SEG):
    q*=np.clip(rif/forte(q),.6,2.4);n=int(.015*R);q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);o=int(d*R);V[o:o+len(q)]+=q[:N-o];e=d+len(q)/R;print(d,round(e,2));par=np.maximum(par,np.interp(tt,[d-.2,d-.02,e,e+.3],[0,1,1,0],left=0,right=0))
V=sosfilt(butter(2,85,'high',fs=R,output='sos'),V);V=V+.4*bp(V,2000,5400);V=np.tanh(V/np.percentile(np.abs(V[np.abs(V)>.01]),93)*.8);V/=np.abs(V).max()
M=M*(.85*(1-.55*par))[:,None];S=fx[:N]*.24*(1-.6*par)[:,None]
sf.write('a_.wav',np.tanh((np.stack([V,V],1)*.8+M+S)*1.05),R);subprocess.run('ffmpeg -v error -y -i a_.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 a.wav',shell=True)
