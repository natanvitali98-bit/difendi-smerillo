import numpy as np,librosa,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt
R=48000;D=23.8;N=int(D*R);rng=np.random.default_rng(7)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=R,output='sos'),x)
fx=np.zeros((N+R,2))
inv=lambda t:t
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
x=T(7.2);metti(9.75,(np.sin(2*np.pi*49*x)+.6*np.sin(2*np.pi*51.5*x)+.4*np.sin(2*np.pi*73*x))*np.minimum(1,x/.8)*np.minimum(1,(7.2-x)/.3),.42)
metti(9.6,soffio(.7,300,1100,.8),.6)
for k,q in enumerate((10.12,10.62,11.12,11.62,12.12,12.62)): metti(q,botto(36,1.0),1.5+.14*k);metti(q,legno(),.3)
for k,t0 in enumerate((13.02,13.16,13.30,13.44,13.58)):
    metti(t0,nota(392*2**(k*2.4/12),.6,.2),.2,-.5+k*.25);metti(t0,nota(784*2**(k*2.4/12),.5,.14),.12,-.5+k*.25);metti(t0,tonfo(80+k*8,.3),.55,-.5+k*.25)
t=14.05;k=0
while t<16.7:
    p=[-.4,.45,-.5,.5,.6][k%5];metti(t,soffio(.16,2600,800,.2),.4,p);metti(t+.2,botto(rng.uniform(58,84),.35),.55+.3*(t-14)/2.7,p*.3)
    if k%3==1: metti(t+.2,fuoco(.3),.5,p*.3)
    t+=.17+(.065-.17)*min(1,(t-14.05)/2.4);k+=1
metti(15.3,soffio(1.6,200,3600,.97),1.1)
metti(17.05,botto(30,1.8),2.6);metti(17.05,botto(50,.9),1.4);metti(17.07,metallo(),.4);x=T(1.4);metti(17.1,bp(rum(1.4),60,900)*np.exp(-x/.4),1.2)
for k,f in enumerate((523.3,659.3,784,1046.5,1318.5)): metti(17.25+k*.07,nota(f,1.0,.4),.2,-.5+k*.25)
for k in range(26): metti(17.6+k*.1,nota([1046.5,1318.5,1568,2093][k%4],.16,.04),.05,rng.uniform(-.7,.7))
for k,f in enumerate((587.3,784,987.8,1174.7)): metti(18.22+k*.05,nota(f,.9,.35),.17,-.4+k*.25)
x=T(1.4);metti(20.05,(np.sin(2*np.pi*55*x)+.6*np.sin(2*np.pi*58*x))*np.minimum(1,x/.15)*np.minimum(1,(1.4-x)/.4),.5);metti(20.8,nota(1480,.3,.05),.1)
metti(21.15,soffio(.24,500,2600,.85),.5);metti(21.36,botto(52,.8),1.1);metti(21.95,tonfo(70,.5),1.0)
for f in (196,392,493.9,587.3,784): metti(21.95,nota(f,1.8,.7),.16)
for f in (261.6,523.3,659.3,784,1046.5): metti(22.55,nota(f,1.25,.6),.15)
fx=fx[:N]
V=np.zeros(N);C=lambda n:librosa.load('/tmp/claude-0/rt/'+n+'.wav',sr=R,mono=True)[0]
forte=lambda x:np.sqrt(np.mean(np.sort(x**2)[-len(x)//2:]))
B=C('b');Nn=C('n');Mm=C('m');Ll=C('l');rif=np.median([forte(B[int(p*R):int(q*R)]) for p,q in ((.05,.7),(1.13,2.4),(3.15,4.45),(4.8,5.75),(7.5,8.4))])
SEG=[(B,0,.86,.12),(B,.93,2.52,1.1),(B,2.99,4.56,2.66),(B,4.76,5.90,4.34),(B,6.42,7.34,5.62),(B,7.36,8.66,6.54),(B,9.24,9.80,9.16),(B,10.46,10.80,9.82),(B,11.18,12.18,10.3),
 (Nn,3.5,3.97,12.92),(Nn,4.06,4.90,13.38),(Nn,4.95,5.62,14.62),(Nn,5.75,6.68,15.45),(Mm,6.58,8.90,17.22),(Mm,9.68,10.40,20.05),(Ll,9.80,10.62,21.15),(Ll,10.80,11.28,21.98)]
PAR=[]
for w,s0,s1,d in SEG:
    q=w[int(s0*R):int(s1*R)].copy();q=q*np.clip(rif/forte(q),.6,3.2);n=int(.02*R);q[:n]*=np.linspace(0,1,n);q[-n:]*=np.linspace(1,0,n);o=int(d*R);V[o:o+len(q)]+=q[:N-o];PAR.append((d,d+len(q)/R))
# voce piu presente
V=sosfilt(butter(2,85,'high',fs=R,output='sos'),V);V=V+.5*bp(V,2000,5400)
env=np.sqrt(np.maximum(1e-9,sosfilt(butter(1,9,'low',fs=R,output='sos'),V**2)));tg=np.percentile(env[env>.02],70);gg=np.clip((env/tg)**-.45,.5,2.6);gg[env<.012]=1;gg=sosfilt(butter(1,14,'low',fs=R,output='sos'),gg);V=V*gg;V=np.tanh(V/np.percentile(np.abs(V[np.abs(V)>.01]),93)*.8);V=V/np.abs(V).max()
m,_=librosa.load('/tmp/claude-0/mus/fma-komiku-action-chasing.mp3',sr=R,mono=False)
y=librosa.to_mono(m);y2=librosa.resample(y,orig_sr=R,target_sr=22050);tempo,b=librosa.beat.beat_track(y=y2,sr=22050,units='time');rms=librosa.feature.rms(y=y2,hop_length=22050)[0];print('bpm',tempo,'dur',len(y)/R,np.round(rms[::5],2))
ini=max((q-2.78 for q in b if 6<q<len(y)/R-26),key=lambda s:rms[int(s):int(s)+22].mean());print('musica da',ini);M=m[:,int(ini*R):int(ini*R)+N].T.copy()
tt=np.arange(N)/R;parla=np.zeros(N)
for p0,p1 in PAR: parla=np.maximum(parla,np.interp(tt,[p0-.14,p0-.03,p1,p1+.16],[0,1,1,0],left=0,right=0))
M=M/np.abs(M).max();medie=np.stack([bp(M[:,k],320,4200) for k in (0,1)],1);M=M-medie*(.7*parla)[:,None]
g=np.interp(tt,[0,1.1,1.25,2.5,2.65,7.85,7.97,8.6,9.6,9.8,10.1,12.7,12.95,14.0,16.6,16.95,17.04,17.12,17.6,19.9,20.05,21.1,21.3,22.3,23.2,23.8],[.42,.42,.2,.26,.44,.5,.1,.36,.36,.02,.2,.26,.42,.5,.6,.1,.0,.5,.5,.46,.06,.08,.46,.42,.18,0])*(1-.8*parla);M=M*g[:,None]
fx=fx*(1-.74*parla)[:,None]
mix=np.stack([V,V],1)*.8+M*1.0+fx*.36;mix=np.tanh(mix*1.05);sf.write('audio_.wav',mix,R)
subprocess.run(['ffmpeg','-v','error','-y','-i','audio_.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','audio.wav'])
for n,a in (('voce',V*.8),('musica',M.mean(1)),('suoni',fx.mean(1)*.36)): print(n,'rms durante voce %.4f'%np.sqrt((a[parla>.95]**2).mean()))
