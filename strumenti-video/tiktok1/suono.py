import numpy as np,librosa,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt
R=48000;D=16.7;N=int(D*R);rng=np.random.default_rng(7)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=R,output='sos'),x)
fx=np.zeros((N+R,2))
def metti(t,s,v=1,pan=0):
    i=int(t*R);s=s*v;fx[i:i+len(s),0]+=s[:len(fx)-i]*np.sqrt((1-pan)/2)*1.41;fx[i:i+len(s),1]+=s[:len(fx)-i]*np.sqrt((1+pan)/2)*1.41
T=lambda d:np.arange(int(d*R))/R
rum=lambda d:rng.normal(size=int(d*R))
def passo(): x=T(.09);return bp(rum(.09),180,1100)*np.exp(-x/.018)*.9
def tonfo(f=70,d=.4): x=T(d);return np.sin(2*np.pi*(f*x+f*1.6*.03*(1-np.exp(-x/.03))))*np.exp(-x/.11)
def legno(): x=T(.2);return (np.sin(2*np.pi*310*x)*.5+np.sin(2*np.pi*487*x)*.35+np.sin(2*np.pi*820*x)*.2)*np.exp(-x/.035)+bp(rum(.2),600,3000)*np.exp(-x/.012)*.7
def soffio(d,a,b,pk=.5): x=T(d)/d;e=np.where(x<pk,(x/pk)**2,((1-x)/(1-pk))**1.6);n=rum(d);out=np.zeros(len(n));K=24;L=len(n)//K+1
def soffio(d,a,b,pk=.5):
    x=T(d)/d;e=np.where(x<pk,(x/pk)**2,((1-x)/(1-pk))**1.6);n=rum(d);lo=bp(n,a,a*2.2);hi=bp(n,b,min(b*2.2,20000));m=x if b>a else 1-x;return (lo*(1-x)+hi*x)*e*1.6
def lama(): return soffio(.2,1500,5200,.35)
def metallo(): x=T(.35);return sum(np.sin(2*np.pi*f*x)*a for f,a in((2210,.4),(3170,.3),(4630,.2)))*np.exp(-x/.07)
def nota(f,d=.5,dec=.16): x=T(d);return (np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*2*f*x)*np.exp(-x/.05))*np.exp(-x/dec)*np.minimum(1,x/.004)
t=.1
while t<5.2: metti(t,passo(),.16+.05*rng.random(),rng.uniform(-.5,.5));t+=.115
metti(3.76,soffio(.34,500,1500),.35);metti(4.14,tonfo(95,.2),.35)
metti(4.5,soffio(.24,1800,500,.8),.4);metti(4.72,tonfo(62,.5),.95);metti(4.72,legno(),.8);metti(4.78,legno(),.35)
metti(5.32,legno(),.4);metti(5.52,lama(),.6);metti(5.60,metallo(),.28);metti(5.61,tonfo(85,.3),.75)
metti(5.62,soffio(.34,900,2600,.3),.35,.3);metti(5.98,tonfo(105,.25),.65);metti(5.98,legno(),.3)
metti(6.3,soffio(2.0,220,1300,.45),.5)
metti(8.2,tonfo(55,.6),.8);metti(8.2,nota(392,.7,.25),.16);metti(8.2,nota(587.3,.7,.25),.13)
for i,f in enumerate([523.3,587.3,659.3,784,880,1046.5]): metti(10.08+i*.13,nota(f,.6,.2),.13,-.5+i*.2)
metti(11.62,tonfo(70,.35),.6)
for i,q in enumerate([12.62,12.72,12.82,12.92,13.02]): metti(q,nota(880-110*i,.12,.03),.17)
metti(12.98,soffio(1.1,300,2400,.7),.55)
for i,q in enumerate([13.68,13.78,13.87,13.95,14.02,14.08]): metti(q,nota(587*2**(i*2/12),.12,.03),.15)
for q,p in ((14.2,-.3),(14.35,0),(14.5,.25)): metti(q+.26,tonfo(150,.16),.45,p);metti(q+.26,legno(),.22,p)
metti(15.4,tonfo(52,.8),.9);[metti(15.4,nota(f,1.2,.4),.12) for f in (392,493.9,587.3,784)]
G=int(.15*R);fx=np.concatenate([np.zeros((G,2)),fx])   # tutto il gioco parte 0,15 s dopo
fx[:int(1.4*R)]=0
for q,p,f in ((0.0,0,46),(.40,-.45,60),(.62,.45,56)): metti(q,tonfo(f,.7),1.5,p);metti(q,legno(),.9,p);metti(q,bp(rum(.35),90,900)*np.exp(-T(.35)/.09),.8,p)
metti(.98,soffio(.46,240,2600,.85),1.0);metti(1.42,tonfo(44,.8),1.5)
metti(2.67,tonfo(50,.7),1.1);metti(2.67,bp(rum(.5),80,1400)*np.exp(-T(.5)/.1),.7);metti(2.7,legno(),.5,-.3);metti(2.76,legno(),.45,.3)
fx=fx[:N]
v,_=librosa.load('/tmp/claude-0/out/enzo-video1.mp3',sr=R,mono=True);v=v[int(.56*R):];v[:240]*=np.linspace(0,1,240);V=np.zeros(N);o=int(.71*R);V[o:o+len(v)]=v[:N-o]
# voce piu presente
V=V+.35*bp(V,2200,5200);V=V/np.abs(V).max()
m,_=librosa.load('/tmp/claude-0/mus/fma-komiku-battle-theme.mp3',sr=R,mono=False)
y=librosa.to_mono(m);y2=librosa.resample(y,orig_sr=R,target_sr=22050);tempo,b=librosa.beat.beat_track(y=y2,sr=22050,units='time');rms=librosa.feature.rms(y=y2,hop_length=22050)[0]
print('bpm',tempo,'rms',np.round(rms[::4],2)); be=[q for q in b if 20<q<110]
def forza(s): i=int(s);return rms[i:i+17].mean()
# un battito cade sulla barricata (4.72)
ini=max((q-4.87 for q in be if q>25),key=lambda s:forza(s));print('musica da',ini);M=m[:,int(ini*R):int(ini*R)+N].T.copy()
parla=np.interp(np.arange(N)/R,[0,.6,.72,15.0,15.2,16.7],[0,0,1,1,0,0])
M=M/np.abs(M).max();medie=np.stack([bp(M[:,k],320,4200) for k in (0,1)],1);M=M-medie*(.72*parla)[:,None]
g=np.interp(np.arange(N)/R,[0,.02,.6,.74,15.0,15.3,16.2,16.7],[0,.42,.42,.085,.085,.42,.34,0]);M=M*g[:,None]
fx=fx*(1-.45*parla)[:,None]
mix=np.stack([V,V],1)*.62+M*1.0+fx*.36;mix=np.tanh(mix*1.05);sf.write('audio_.wav',mix,R)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio_.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','audio.wav'])
for n,a in (('voce',V*.62),('musica',M.mean(1)),('suoni',fx.mean(1)*.36)): print(n,'rms durante voce %.4f'%np.sqrt((a[int(1.7*R):int(3.3*R)]**2).mean()))
