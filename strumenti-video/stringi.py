import sys,soundfile as sf,numpy as np,librosa
s,r=sf.read(sys.argv[1],dtype='float32');s=s if s.ndim==1 else s[:,0];mx=float(sys.argv[3])
I=librosa.effects.split(s,top_db=33,frame_length=1024,hop_length=256);print('grezzo %.1fs'%(len(s)/r),[(round(a/r,2),round(b/r,2)) for a,b in I])
o=[];pr=None;pad=int(.05*r);t=0
for a,b in I:
    a2=max(0,a-pad);b2=min(len(s),b+pad)
    if pr is not None:
        gap=max(0,a2-pr);k=min(gap,int(mx*r));q=s[pr:pr+k].copy()
        o.append(q)
    a2=max(a2,pr or 0);c=s[a2:b2].copy();f=min(200,len(c)//4)
    if pr is None or a2>pr: c[:f]*=np.linspace(0,1,f)
    c[-f:]*=np.linspace(1,0,f);o.append(c);pr=b2
x=np.concatenate(o);sf.write(sys.argv[2],x,r);print('stretto %.1fs'%(len(x)/r))
y=librosa.resample(s,orig_sr=r,target_sr=16000);p,_,_=librosa.pyin(y,fmin=65,fmax=420,sr=16000);p=p[~np.isnan(p)];print('tono %d var %.1f'%(np.median(p),(12*np.log2(p/np.median(p))).std()))
