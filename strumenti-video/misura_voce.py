import numpy as np,subprocess,sys
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/claude-0/rt/{f}.wav','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    h=160;r=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);on=r>.006
    seg=[];s=None;q=0
    for i,o in enumerate(on):
        if o:
            if s is None:s=i
            q=0
        elif s is not None:
            q+=1
            if q>18: seg.append((s/100,(i-q+1)/100));s=None
    if s is not None: seg.append((s/100,len(on)/100))
    p=[];t=[]
    for i in range(0,len(a)-1024,256):
        w=a[i:i+1024]
        if np.sqrt((w*w).mean())<.03: continue
        w=w-w.mean();c=np.correlate(w,w,'full')[1023:];k=np.argmax(c[45:230])+45
        if c[k]>.55*c[0]:p.append(16000/k);t.append(i/16000)
    p=np.array(p);t=np.array(t);st=12*np.log2(p/np.median(p));db=20*np.log10(r[on])
    print(f,'dur %.1f tono %.0f  escursione %.1f semitoni  dinamica %.1f dB'%(len(a)/16000,np.median(p),np.percentile(st,95)-np.percentile(st,5),np.percentile(db,95)-np.percentile(db,30)))
    print('   ',[(x,y,int(np.median(p[(t>=x)&(t<=y)])) if ((t>=x)&(t<=y)).any() else 0) for x,y in seg if y-x>.06])
