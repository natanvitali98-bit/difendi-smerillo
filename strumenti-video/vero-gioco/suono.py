import re
src=open('/home/claude/difendi-smerillo/strumenti-video/tempo-reale/suono_rt.py').read().split('\n')
i=next(k for k,l in enumerate(src) if l.startswith('t=.03'))
exec('\n'.join(src[:i]).replace('D=23.8','D=18.3'))
subprocess.run('ffmpeg -v error -y -i /tmp/claude-0/rt/p2.wav -af atempo=1.07 /tmp/pv/voce.wav',shell=True)
W=librosa.load('/tmp/pv/voce.wav',sr=R,mono=True)[0]
SEG=[(0,2.77,.08),(3.38,4.62,2.85),(4.84,5.52,4.05),(6.13,7.03,4.95),(7.20,8.79,5.85),(9.43,10.26,7.55),(10.56,11.49,8.5),(11.70,12.88,9.52),(13.26,14.84,10.72),(15.20,16.05,12.42),(16.20,17.2,13.25),(17.80,18.15,15.6),(18.54,19.33,16.05)]
V=np.zeros(N);PAR=[];forte=lambda x:np.sqrt(np.mean(np.sort(x**2)[-len(x)//2:]));P=[W[int(a/1.07*R):int(b/1.07*R)].copy() for a,b,_ in SEG];rif=np.median([forte(q) for q in P])
for q,(a,b,d) in zip(P,SEG):
    q*=np.clip(rif/forte(q),.6,2.6);n=int(.015*R);q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);o=int(d*R);V[o:o+len(q)]+=q[:N-o];PAR.append((d,d+len(q)/R))
print([(round(a,2),round(b,2)) for a,b in PAR])
V=sosfilt(butter(2,85,'high',fs=R,output='sos'),V);V=V+.4*bp(V,2000,5400);V=np.tanh(V/np.percentile(np.abs(V[np.abs(V)>.01]),93)*.8);V/=np.abs(V).max()
for a,b in ((0,1.0),(2.55,3.15),(5.05,6.3),(7.1,7.6),(10.62,11.3),(15.55,16.2)):
    metti(a,soffio(b-a+.15,400,2600,.6),.8);t=a+.05
    while t<b: metti(t,legno(),.28,rng.uniform(-.7,.7));t+=.045+.03*rng.random()
    metti(b-.02,tonfo(75,.35),.9)
for t in (7.58,8.6,9.66):
    metti(t,nota(1046.5,.25,.07),.22,-.3);metti(t+.08,nota(1568,.3,.09),.22,.3);metti(t-.25,soffio(.3,700,2600,.6),.5)
metti(3.42,botto(52,.7),.8);metti(6.32,botto(46,.9),1.1)
for k,f in enumerate((523.3,659.3,784,1046.5)): metti(6.35+k*.06,nota(f,.6,.25),.16,-.4+k*.25)
t=12.5
while t<14.3: metti(t,passo(),.5,rng.uniform(-.4,.6));t+=.09
metti(14.38,botto(50,.6),1.0);metti(14.38,legno(),.8);metti(14.66,lama(),1.0);metti(14.72,metallo(),.5);metti(14.72,botto(58,.6),1.2);metti(14.98,soffio(.16,2400,900,.3),.7);metti(15.13,botto(64,.5),1.1)
metti(17.0,botto(52,.8),1.0)
for f in (261.6,523.3,659.3,784,1046.5): metti(17.02,nota(f,1.25,.6),.15)
fx=fx[:N]
m,_=librosa.load('/tmp/claude-0/mus/fma-holizna-pixel-party.mp3',sr=R,mono=False);y2=librosa.resample(librosa.to_mono(m),orig_sr=R,target_sr=22050);tempo,bt=librosa.beat.beat_track(y=y2,sr=22050,units='time');rms=librosa.feature.rms(y=y2,hop_length=22050)[0];print('bpm',tempo)
ini=max((q-.98 for q in bt if 6<q<len(y2)/22050-22),key=lambda s:rms[int(s):int(s)+18].mean());M=m[:,int(ini*R):int(ini*R)+N].T.copy();M/=np.abs(M).max()
tt=np.arange(N)/R;parla=np.zeros(N)
for p0,p1 in PAR: parla=np.maximum(parla,np.interp(tt,[p0-.14,p0-.03,p1,p1+.16],[0,1,1,0],left=0,right=0))
med=np.stack([bp(M[:,k],320,4200) for k in (0,1)],1);M=M-med*(.65*parla)[:,None]
g=np.interp(tt,[0,2.5,2.65,5,6.3,7,12.2,12.35,12.5,15.1,15.5,17,17.8,18.3],[.34,.34,.26,.26,.4,.36,.36,.05,.44,.46,.3,.42,.3,0])*(1-.76*parla)
mix=np.stack([V,V],1)*.8+M*g[:,None]+fx*(1-.72*parla)[:,None]*.36;sf.write('audio_.wav',np.tanh(mix*1.05),R)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio_.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','audio.wav'])
