import numpy as np,librosa,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt
R=48000;D=14.8;N=int(D*R);rng=np.random.default_rng(7)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=R,output='sos'),x)
fx=np.zeros((N+R,2))
WR=np.array([[0,0],[1.2,1.2],[3.1,2.55],[4.5,3.95],[6,5.45],[8.55,7.95],[9.75,9.1],[10.4,9.75],[11,10.12],[13.1,12.2],[14.8,13.2]]);inv=lambda t:float(np.interp(t,WR[:,1],WR[:,0]))
def metti(t,s,v=1,pan=0):
    i=int(inv(t)*R);s=s*v;fx[i:i+len(s),0]+=s[:len(fx)-i]*np.sqrt((1-pan)/2)*1.41;fx[i:i+len(s),1]+=s[:len(fx)-i]*np.sqrt((1+pan)/2)*1.41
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
t=.03
while t<1.2: metti(t,passo(),.55+.2*rng.random(),rng.uniform(-.6,.5));t+=.062
metti(0,botto(44,.9),1.0);metti(1.1,soffio(.5,2600,300,.45),1.1)
for t0,p in ((2.62,-.4),(2.94,.45),(3.26,-.5),(3.58,.5),(3.9,.6)):
    metti(t0-.02,soffio(.2,1500,500,.85),.35,p);metti(t0+.16,botto(62,.5),1.0,p);metti(t0+.16,legno(),.6,p)
    for k in range(4): metti(t0+.2+k*.045,nota([1046.5,1318.5,1568,2093][k],.18,.05),.1,p)
t=4.7
while t<7.8:
    metti(t,soffio(.12,2600,900,.2),.3,rng.uniform(-.7,.7));metti(t+.1,tonfo(rng.uniform(95,140),.16),.32,rng.uniform(-.5,.5))
    if rng.random()<.45: metti(t+.06,metallo(),.12,rng.uniform(-.6,.6))
    t+=.145
for q in (4.9,5.9,7.0): metti(q,fuoco(.5),.5,.4)
metti(5.8,soffio(.5,700,3400,.5),.5)
metti(7.38,soffio(.57,2400,160,.92),1.2);metti(7.95,botto(34,1.5),2.3);metti(7.95,botto(52,.8),1.2)
x=T(1.0);metti(8.0,bp(rum(1.0),50,420)*np.exp(-x/.45)*(.6+.4*np.sin(2*np.pi*11*x)),1.7,.2)
for k in range(14): metti(8.02+k*.07,legno(),.35*(1-k/18),rng.uniform(-.7,.7))
for k in range(10): metti(8.3+k*.08,nota([1046.5,1318.5,1568][k%3],.16,.04),.07,rng.uniform(-.7,.7))
x=T(4.2);metti(9.75,(np.sin(2*np.pi*49*x)+.6*np.sin(2*np.pi*51.5*x)+.4*np.sin(2*np.pi*73*x))*np.minimum(1,x/.8)*np.minimum(1,(4.2-x)/.4),.42)
metti(9.6,soffio(.7,300,1100,.8),.6)
for k,q in enumerate((10.12,10.62,11.12,11.62,12.12)): metti(q,botto(36,1.0),1.5+.14*k);metti(q,legno(),.3)
metti(12.75,soffio(.5,300,2600,.9),.9)
fx=fx[:N]
Wf,_=librosa.load('/tmp/claude-0/rt/f2.wav',sr=R,mono=True);Wc,_=librosa.load('/tmp/claude-0/rt/c2.wav',sr=R,mono=True);V=np.zeros(N);k1=.93;k2=1.07
forte=lambda x:np.sqrt(np.mean(np.sort(x**2)[-len(x)//2:]))
SEG=[(Wf,s0/k1,s1/k1,d) for s0,s1,d in ((0,.86,.1),(1.03,1.42,1.2),(1.63,3.21,1.66),(3.44,4.74,3.36),(4.81,6.05,4.82),(6.48,7.10,6.4),(7.36,8.36,7.08),(8.80,9.33,9.84),(9.98,10.45,10.44))]
ff=forte(Wf[int(8.8/k1*R):int(10.4/k1*R)]);cc=forte(Wc[int(12.9/k2*R):int(15.6/k2*R)]);print('pareggio finale',ff/cc);Wc=Wc*min(2.,max(.6,ff/cc))
SEG+=[(Wc,12.84/k2,14.20/k2,11.0),(Wc,14.47/k2,15.68/k2,12.27)]
PAR=[]
for w,s0,s1,d in SEG:
    q=w[int(s0*R):int(s1*R)].copy();n=int(.02*R);q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);o=int(d*R);V[o:o+len(q)]+=q[:N-o];PAR.append((d,d+len(q)/R))
# voce piu presente
V=V+.35*bp(V,2200,5200);V=V/np.abs(V).max()
m,_=librosa.load('/tmp/claude-0/mus/fma-komiku-action-chasing.mp3',sr=R,mono=False)
y=librosa.to_mono(m);y2=librosa.resample(y,orig_sr=R,target_sr=22050);tempo,b=librosa.beat.beat_track(y=y2,sr=22050,units='time');rms=librosa.feature.rms(y=y2,hop_length=22050)[0];print('bpm',tempo,'dur',len(y)/R,np.round(rms[::5],2))
ini=max((q-inv(2.78) for q in b if 12<q<len(y)/R-18),key=lambda s:rms[int(s):int(s)+13].mean());print('musica da',ini);M=m[:,int(ini*R):int(ini*R)+N].T.copy()
tt=np.arange(N)/R;parla=np.zeros(N)
for p0,p1 in PAR: parla=np.maximum(parla,np.interp(tt,[p0-.14,p0-.03,p1,p1+.16],[0,1,1,0],left=0,right=0))
M=M/np.abs(M).max();medie=np.stack([bp(M[:,k],320,4200) for k in (0,1)],1);M=M-medie*(.7*parla)[:,None]
g=np.interp(tt,[inv(q) for q in (0,1.1,1.25,2.6,2.75,7.85,7.97,8.6,9.6,9.8,10.1,12.8,13.2)],[.36,.36,.16,.2,.36,.4,.1,.3,.3,.02,.16,.2,.3])*(1-.88*parla);M=M*g[:,None]
fx=fx*(1-.84*parla)[:,None]
mix=np.stack([V,V],1)*.8+M*1.0+fx*.36;mix=np.tanh(mix*1.05);sf.write('audio_.wav',mix,R)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio_.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','audio.wav'])
for n,a in (('voce',V*.62),('musica',M.mean(1)),('suoni',fx.mean(1)*.36)): print(n,'rms durante voce %.4f'%np.sqrt((a[int(3.2*R):int(5.8*R)]**2).mean()))
