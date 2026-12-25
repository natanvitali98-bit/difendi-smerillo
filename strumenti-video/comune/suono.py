src=open('/home/claude/difendi-smerillo/strumenti-video/tempo-reale/suono_rt.py').read().split('\n')
i=next(k for k,l in enumerate(src) if l.startswith('t=.03'))
exec('\n'.join(src[:i]).replace('D=23.8','D=20.3'))
subprocess.run('ffmpeg -v error -y -i /tmp/claude-0/rt/q1.wav -af atempo=1.05 voce.wav',shell=True)
W=librosa.load('voce.wav',sr=R,mono=True)[0]
SEG=[(0,2.56,.08),(2.72,5.44,2.6),(5.85,7.28,5.4),(7.54,10.27,6.95),(10.54,13.0,9.75),(13.2,14.75,12.2),(14.94,16.78,13.95),(17.44,17.9,15.95),(18.52,19.41,17.75)]
V=np.zeros(N);PAR=[];forte=lambda x:np.sqrt(np.mean(np.sort(x**2)[-len(x)//2:]));P=[W[int(a/1.05*R):int(b/1.05*R)].copy() for a,b,_ in SEG];rif=np.median([forte(q) for q in P])
for q,(a,b,d) in zip(P,SEG):
    q*=np.clip(rif/forte(q),.6,2.6);n=int(.015*R);q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);o=int(d*R);V[o:o+len(q)]+=q[:N-o];PAR.append((d,d+len(q)/R))
V=sosfilt(butter(2,85,'high',fs=R,output='sos'),V);V=V+.4*bp(V,2000,5400);V=np.tanh(V/np.percentile(np.abs(V[np.abs(V)>.01]),93)*.8);V/=np.abs(V).max()
metti(.35,soffio(1.2,300,2600,.75),1.1);metti(1.45,botto(52,.7),.9)
for k in range(46): metti(1.5+k*.016+.1,nota(900+60*(k%9),.08,.02),.05,rng.uniform(-.7,.7))
def rompi(t,f,g):
    metti(t,botto(f,1.2),g);metti(t,bp(rum(.5),300,5000)*np.exp(-T(.5)/.09),.9)
    for k in range(9): metti(t+.03+k*.045,legno(),.5*(1-k/11),rng.uniform(-.7,.7))
rompi(3.82,40,1.9);t=4.0
while t<4.95: metti(t,passo(),.4,rng.uniform(-.6,.6));t+=.08
metti(4.98,soffio(.4,2200,400,.5),.6)
for k,t in enumerate((6.07,7.34,8.34,9.02)): metti(t-.2,soffio(.22,2400,600,.85),.5);metti(t,botto(66+k*6,.5),1.2);metti(t,legno(),.6);metti(t+.03,nota([784,880,987.8,1174.7][k],.5,.15),.22)
t=10.0;k=0
while t<13.0:
    g=(t-10)/3;metti(t,legno(),.15+.5*g,rng.uniform(-.6,.6));metti(t,tonfo(60,.2),.2+.6*g);t+=.16-.1*g
metti(12.35,soffio(.7,250,3200,.96),1.0);rompi(13.06,32,2.6)
for k in range(3): metti(13.2+k*.07,metallo(),.35,-.5+k*.5);metti(14.42+k*.42,botto(70,.4),.9,-.4+k*.4)
metti(16.0,(np.sin(2*np.pi*50*T(.8))+.6*np.sin(2*np.pi*53*T(.8)))*np.minimum(1,T(.8)/.2)*np.minimum(1,(.8-T(.8))/.2),.5)
t=16.1
while t<17.3: metti(t,passo(),.55,rng.uniform(-.6,.6));t+=.055
for k,t in enumerate((16.62,16.95,17.28)): metti(t,botto(46,.7),1.7,(k-1)*.4);metti(t,metallo(),.5,(k-1)*.5);metti(t-.06,lama(),.7)
metti(17.5,soffio(.5,500,2600,.7),.7);metti(18.02,botto(50,.8),1.1)
for f in (261.6,392,523.3,659.3): metti(18.02,nota(f,1.4,.6),.14)
metti(19.0,botto(56,.7),.9)
for f in (523.3,659.3,784,1046.5): metti(19.02,nota(f,1.1,.5),.13)
fx=fx[:N]
m,_=librosa.load('/tmp/claude-0/mus/fma-komiku-battle-theme.mp3',sr=R,mono=False);y2=librosa.resample(librosa.to_mono(m),orig_sr=R,target_sr=22050);tempo,bt=librosa.beat.beat_track(y=y2,sr=22050,units='time');rms=librosa.feature.rms(y=y2,hop_length=22050)[0];print(tempo)
ini=max((q-13.06 for q in bt if 20<q<len(y2)/22050-12),key=lambda s:rms[int(s)+13:int(s)+20].mean()-.3*rms[int(s):int(s)+10].mean());M=m[:,int(ini*R):int(ini*R)+N].T.copy();M/=np.abs(M).max()
tt=np.arange(N)/R;parla=np.zeros(N)
for p0,p1 in PAR: parla=np.maximum(parla,np.interp(tt,[p0-.14,p0-.03,p1,p1+.16],[0,1,1,0],left=0,right=0))
med=np.stack([bp(M[:,k],320,4200) for k in (0,1)],1);M=M-med*(.65*parla)[:,None]
g=np.interp(tt,[0,3.7,3.82,5,9.7,12.9,12.98,13.06,15.8,15.9,16.3,16.4,17.5,17.7,19,19.8,20.3],[.3,.3,.42,.28,.3,.42,.02,.5,.44,.06,.06,.5,.5,.26,.42,.3,0])*(1-.76*parla)
mix=np.stack([V,V],1)*.8+M*g[:,None]+fx*(1-.72*parla)[:,None]*.36;sf.write('audio_.wav',np.tanh(mix*1.05),R)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio_.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','audio.wav'])
