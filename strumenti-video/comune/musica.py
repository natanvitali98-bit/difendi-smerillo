import numpy as np,librosa,soundfile as sf,functools
from scipy.signal import butter,sosfilt
R=48000;D=20.3;N=int(D*R);BT=.462;T0=3.82-8*BT
NM=['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B'];rng=np.random.default_rng(3)
def mid(s):
    a={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]];s=s[1:]
    while s[0] in '#b': a+=1 if s[0]=='#' else -1;s=s[1:]
    return a+12*(int(s)+1)
@functools.lru_cache(None)
def camp(i,m):
    y=librosa.load(f'str/{i}/{NM[m%12]}{m//12-1}.mp3',sr=R,mono=True)[0];k=np.argmax(np.abs(y)>.02*np.abs(y).max());y=y[max(0,k-60):];return y/np.sqrt(np.mean(np.sort(y[:R]**2)[-R//4:]))*.12
out=np.zeros((N+4*R,2));dry=out;riv=np.zeros((N+4*R,2))
PAN=dict(pizzicato_strings=-.25,tuba=.1,marimba=.35,clarinet=-.15,trumpet=.25,trombone=-.3,timpani=0,string_ensemble_1=0,glockenspiel=.45)
RIV=dict(pizzicato_strings=.22,tuba=.12,marimba=.2,clarinet=.25,trumpet=.3,trombone=.3,timpani=.3,string_ensemble_1=.35,glockenspiel=.35)
def n(i,b,s,d=.5,v=.7,sec=None):
    m=mid(s);t=(T0+b*BT if sec is None else sec)+rng.normal(0,.004);y=camp(i,m)[:int((d*BT+.25)*R)].copy();f=int(.18*R);k=int(d*BT*R)
    if i in('tuba','clarinet','trumpet','trombone','string_ensemble_1'):
        e=np.ones(len(y));e[k:]=np.maximum(0,1-np.arange(len(y)-k)/(.09*R));y*=e
    else: y[-min(f,len(y)):]*=np.linspace(1,0,min(f,len(y)))
    y*=v*(1+rng.normal(0,.05));p=PAN[i];j=max(0,int(t*R));L=np.sqrt((1-p)/2)*1.41;Q=np.sqrt((1+p)/2)*1.41
    for buf,g in((out,1),(riv,RIV[i])): buf[j:j+len(y),0]+=y[:len(buf)-j]*L*g;buf[j:j+len(y),1]+=y[:len(buf)-j]*Q*g
def perc(b,tipo,v=1):
    t=T0+b*BT;L=int((.18 if tipo!='kick' else .3)*R);x=np.arange(L)/R;r=rng.normal(size=L);bp=lambda a,c:sosfilt(butter(2,[a,c],'band',fs=R,output='sos'),r)
    y={'rull':bp(900,6500)*np.exp(-x/.045)*.09+np.sin(2*np.pi*190*x)*np.exp(-x/.035)*.09,'shk':bp(5000,11000)*np.exp(-x/.022)*.045,'kick':np.sin(2*np.pi*(52*x+2.2*(1-np.exp(-x/.02))))*np.exp(-x/.09)*.32}[tipo]*v;j=int(t*R)
    for k in(0,1): out[j:j+L,k]+=y;riv[j:j+L,k]+=y*.15
P,U,M_,K,TR,TB,TI,S,G='pizzicato_strings','tuba','marimba','clarinet','trumpet','trombone','timpani','string_ensemble_1','glockenspiel'
def zumpa(b,basso,acc,v=.8,q=None):  # due tempi: basso, accordo, quinta, accordo
    n(U,b,basso[0],.45,v);n(U,b+1,basso[1],.45,v*.9)
    for h in(b+.5,b+1.5):
        for a in acc: n(P,h,a,.4,v*.5)
Am=(('A1','E2'),('A3','C4','E4'));E_=(('E2','B1'),('G#3','B3','E4'));F_=(('F1','C2'),('A3','C4','F4'));C_=(('C2','G1'),('G3','C4','E4'));G_=(('G1','D2'),('G3','B3','D4'));Dm=(('D2','A1'),('A3','D4','F4'))
# 1. in punta di piedi
for b,c in((0,Am),(2,E_),(4,Am),(6,E_)): zumpa(b,*c)
for b,s in((0,'A4'),(.5,'B4'),(1,'C5'),(1.5,'A4'),(2,'E5'),(3,'D5'),(3.5,'B4'),(4,'C5'),(4.5,'D5'),(5,'E5'),(5.5,'C5'),(6,'B4'),(6.5,'G#4'),(7,'E4')): n(P,b,s,.5,.95);n(K,b,s,.38,.42)
for b in np.arange(0,7.6,.5): perc(b,'shk',.9 if b%1 else .5)
# 2. la crepa
for s in('A1','E2'): n(TI,8,s,2.5,1.5)
for s in('A2','E3','A3','C4','D#4'): n(TB if mid(s)<58 else TR,8,s,.6,.75);n(S,8,s,2.6,.5)
perc(8,'kick',2)
for k in range(12): n(TI,9+k*.25,'A1' if k%2 else 'E2',.3,.35+.02*k)
n(U,11,'E1',.7,.6)
# 3. ecco il comune: allegra
for b,c in((12,C_),(14,F_),(16,C_),(18,G_)): zumpa(b,*c)
for b,s in((12,'E5'),(12.5,'G5'),(13,'E5'),(13.5,'C5'),(14,'A4'),(14.5,'C5'),(15,'F5'),(16,'E5'),(16.5,'D5'),(17,'C5'),(17.5,'E5'),(18,'D5'),(18.5,'B4'),(19,'G4')): n(M_,b,s,.6,.9);n(K,b,s,.4,.35)
for b in np.arange(12,20,.5): perc(b,'shk',.9 if b%1 else .5)
for b in(12.87,15.62,17.79,19.26): n(G,b,'C6',1,.4)
# 4. si stufano: sale
for b,c in((20,Am),(22,Dm),(24,F_)): zumpa(b,*c,v=.8+.05*(b-20)/2)
for k,s in enumerate(('A4','B4','C5','A4','D5','E5','F5','D5','F5','G5','A5','F5')): n(P,20+k*.5,s,.45,.85+.02*k);n(K,20+k*.5,s,.35,.38+.02*k)
for k in range(12): perc(24+k*.25,'rull',.25+.06*k)
for s in('E2','B2','G#3','D4'): n(S,26,s,1.8,.6)
for s in('E1','E2'): n(U,26,s,1.7,.6)
for k,s in enumerate(('E4','G#4','B4','D5','E5','G#5','B5')): n(P,26+k*.27,s,.4,.95)
# 5. autonomia: marcetta trionfale
def marcia(b,c,v=.95):
    n(U,b,c[0][0],.45,v);n(U,b+1,c[0][1],.45,v);perc(b,'kick',.9);perc(b+1,'kick',.6)
    for h in(.5,1.5):
        perc(b+h,'rull',1)
        for a in c[1]: n(P,b+h,a,.4,.5);n(TB,b+h,a,.25,.28)
    for h in(.75,1.75): perc(b+h,'rull',.45)
n(TI,28,'C2',1.5,1.5);n(G,28,'C6',2,.5);n(G,28,'G6',2,.35)
for b,c in((28,C_),(30,F_),(32,C_)): marcia(b,c)
for b,s,d in((28,'G4',.45),(28.5,'C5',.45),(29,'E5',.45),(29.5,'G5',.9),(30.5,'F5',.4),(31,'A5',.45),(31.5,'F5',.4),(32,'E5',.45),(32.5,'G5',.45),(33,'C5',.8)): n(TR,b,s,d,.6);n(M_,b,s,.5,.5)
# per ora... : due notine e silenzio
n(P,34.3,'E4',.5,.9);n(P,34.8,'D#4',.6,.9);n(U,34.3,'C2',.4,.5);n(U,34.8,'B1',.5,.5)
# 6. guerra
for k in range(14): n(TB,35.3+k*.25,'A2' if k%4 else 'E3',.18,.5);n(P,35.3+k*.25,'A3' if k%4 else 'C4',.2,.7);perc(35.3+k*.25,'rull',.3+.04*k)
for b in(35.7,36.42,37.13): n(TI,b,'A1',.7,1.2);perc(b,'kick',1.3)
for k,s in enumerate(('E4','F4','G4','G#4','A4','B4')): n(TR,37.3+k*.25-.0,s,.2,.45)
# 7. e tu con chi stai
for b,c in((39,F_),(41,G_)): zumpa(b,*c,v=.75)
for b,s in((39,'A4'),(39.5,'C5'),(40,'F5'),(40.5,'C5'),(41,'B4'),(41.5,'D5'),(42,'G5')): n(P,b,s,.5,.85);n(K,b,s,.38,.38)
Z=T0+41.0*BT
for s,i,v in(('C2',U,.9),('C2',TI,1.2),('E4',TR,.4),('G4',TR,.4),('C5',TR,.45),('C6',G,.5),('E6',G,.35)): n(i,42.9,s,.7,v)
for s in('C3','G3','E4'): n(P,42.9,s,1,.8)
# stanza: riverbero corto e naturale
L=int(1.1*R);h=rng.normal(size=(L,2))*np.exp(-np.arange(L)/R/.22)[:,None];h=sosfilt(butter(1,[250,5200],'band',fs=R,output='sos'),h,axis=0);h[:int(.012*R)]=0;h/=np.sqrt((h**2).sum(0))
from scipy.signal import fftconvolve
w=np.stack([fftconvolve(riv[:,k],h[:,k])[:N] for k in(0,1)],1);m=out[:N]+w*.9
pk=np.abs(m).max();m=np.tanh(m/pk*1.5)/np.tanh(1.5);sf.write('mus_nuova.wav',m,R)
rr=librosa.feature.rms(y=m.mean(1),hop_length=R//2,frame_length=R)[0];print(np.round(rr,3))
