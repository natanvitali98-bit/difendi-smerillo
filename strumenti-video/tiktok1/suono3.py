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
def fuoco(d): x=T(d);n=rum(d);return bp(n,120,900)*(.6+.4*np.sin(2*np.pi*17*x)*np.sin(2*np.pi*5.3*x))*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.1)
def botto(f=48,d=.9): x=T(d);return tonfo(f,d)*1.2+bp(rum(d),60,700)*np.exp(-x/.16)+bp(rum(d),900,5000)*np.exp(-x/.03)*.5
t=.05
while t<4.95: metti(t,passo(),.2+.06*rng.random(),rng.uniform(-.5,.4));t+=.125
# palla di fuoco subito, poi colpo
metti(0,fuoco(.46)*np.linspace(.6,1.3,int(.46*R)),1.5,-.3);metti(.46,botto(46,1.0),1.7,.1)
metti(2.2,fuoco(.66)*np.linspace(.4,1.2,int(.66*R)),.9,-.2);metti(2.86,botto(54,.8),.95,.4)
for q in (2.02,2.24): metti(q,tonfo(120,.22),.5,.4);metti(q,legno(),.25,.4)
metti(3.74,soffio(.34,500,1500),.35,.2);metti(4.16,tonfo(105,.2),.45,.2);metti(4.38,tonfo(125,.2),.35,.3)
metti(4.6,soffio(.27,1800,500,.85),.5);metti(4.87,tonfo(58,.6),1.1);metti(4.87,legno(),.9);metti(4.93,legno(),.4);metti(4.87,bp(rum(.4),90,900)*np.exp(-T(.4)/.09),.6)
metti(5.3,legno(),.6,-.1);metti(5.56,lama(),.6);metti(5.72,botto(50,.8),1.15);metti(5.72,metallo(),.32);metti(5.75,legno(),.6,-.4);metti(5.82,legno(),.45,.4)
metti(5.84,soffio(.3,900,2600,.3),.35,.3);metti(6.13,tonfo(105,.25),.6,-.2);metti(6.1,soffio(.62,260,2200,.72),.9,-.5)
for i in range(9): metti(6.45+i*.14,nota([523.3,587.3,659.3,784,880][i%5]*(1+(i>4)),.5,.16),.07,-.6+i*.15)
metti(8.35,tonfo(55,.6),.8);metti(8.35,nota(392,.7,.25),.16);metti(8.35,nota(587.3,.7,.25),.13)
def quadri(t0,sale):
    for i in range(7): metti(t0+i*.075,nota((440 if sale else 330)*2**(i*2/12),.12,.03),.12,-.4+i*.13)
    metti(t0,soffio(.7,300,2400,.6),.45)
quadri(9.96,1);quadri(12.88,1)
# la luce corre: soffio che sale e note leggere, sempre piu fitte, poi l'accordo quando e tutto acceso
metti(9.32,soffio(1.95,260,3200,.82),.75)
S5=[392,440,523.3,587.3,659.3,784,880,1046.5,1174.7,1318.5,1568]
for i in range(16): metti(9.42+1.72*(i/16)**.85,nota(S5[min(10,int(i*.7))]*(1 if i%2 else .5),.4,.12),.1,-.6+(i*7%12)/10)
metti(11.2,tonfo(60,.6),.6);[metti(11.2+k*.03,nota(f,.9,.35),.1,-.3+k*.2) for k,f in enumerate((523.3,659.3,784,1046.5))]
metti(11.5,soffio(.36,400,1900,.6),.45)
metti(11.72,lama(),.6);metti(11.91,metallo(),.34);metti(11.91,tonfo(82,.35),1.0);metti(12.1,soffio(.34,900,2600,.3),.4,.3);metti(12.44,tonfo(100,.28),.8);metti(12.44,legno(),.35)
for k,f in enumerate((659.3,784,1046.5)): metti(12.6+k*.08,nota(f,.4,.14),.1,-.2+k*.2)
for q,p in ((14.11,.35),(14.26,.2),(14.41,0)): metti(q,tonfo(150,.16),.45,p);metti(q,legno(),.22,p)
metti(15.4,tonfo(52,.8),.9);[metti(15.4,nota(f,1.2,.4),.12) for f in (392,493.9,587.3,784)]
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
g=np.interp(np.arange(N)/R,[0,.02,.6,.74,15.0,15.3,16.2,16.7],[0,.36,.36,.08,.08,.42,.34,0]);M=M*g[:,None]
fx=fx*(1-.45*parla)[:,None]
mix=np.stack([V,V],1)*.62+M*1.0+fx*.36;mix=np.tanh(mix*1.05);sf.write('audio_.wav',mix,R)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio_.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','audio.wav'])
for n,a in (('voce',V*.62),('musica',M.mean(1)),('suoni',fx.mean(1)*.36)): print(n,'rms durante voce %.4f'%np.sqrt((a[int(1.7*R):int(3.3*R)]**2).mean()))
