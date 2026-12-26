import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,60;NF=228
A=[cv2.imread(f'A_{i:03d}.jpg') for i in range(96)]
Bm=cv2.resize(cv2.imread('B_mappa.png'),(W,H),interpolation=cv2.INTER_AREA);Bc=cv2.imread('B_carta.png');k=1080/2025
cx0,cy0,cx1,cy1=8*5,193*5,397*5,524*5;card=cv2.resize(Bc[cy0:cy1,cx0:cx1],None,fx=k,fy=k,interpolation=cv2.INTER_AREA);CX,CY=(cx0+cx1)/2*k,(cy0+cy1)/2*k
def maschera():# angoli tondi e linguetta del titolo
    m=Image.new('L',(card.shape[1],card.shape[0]),0);d=ImageDraw.Draw(m);s=5*k;f=lambda x,y:((x*5-cx0)*k,(y*5-cy0)*k)
    d.rounded_rectangle([f(11,218),f(394,521)],radius=int(22*s),fill=255);d.rounded_rectangle([f(25,195),f(380,248)],radius=int(14*s),fill=255);return np.asarray(m)
MC=maschera()
cl=lambda x,a=0.,b=1.:max(a,min(b,x));io=lambda x:(lambda x:x*x*(3-2*x))(cl(x));out=lambda x:1-(1-cl(x))**3
def back(x,q=1.7):x=cl(x)-1;return 1+(q+1)*x**3+q*x*x
_T={}
def scritta(righe):
    key=str(righe)
    if key in _T:return _T[key]
    im=Image.new('RGBA',(W,460),(0,0,0,0));d=ImageDraw.Draw(im);y=130
    for tx,s,c in righe:
        f=ImageFont.truetype('l.ttf',s)
        while d.textlength(tx,font=f)>950:s-=2;f=ImageFont.truetype('l.ttf',s)
        for dy in(10,0):d.text((540,y+dy),tx,font=f,fill='#141433',anchor='mm',stroke_width=int(s*.13),stroke_fill='#141433')
        d.text((540,y),tx,font=f,fill=c,anchor='mm');y+=int(s*1.13)
    _T[key]=np.asarray(im)[...,[2,1,0,3]].copy();return _T[key]
def metti(fr,rgba,cx,cy,s=1,a=1):
    if a<=0:return
    h,w=rgba.shape[:2];M=np.float32([[s,0,cx-w*s/2],[0,s,cy-h*s/2]]);q=cv2.warpAffine(rgba,M,(W,H),flags=cv2.INTER_LINEAR);al=(q[...,3:].astype(np.float32)/255*a);fr[:]=(fr*(1-al)+q[...,:3]*al).astype(np.uint8)
def zoom(im,s,fx=540,fy=960,dx=0,dy=0):return cv2.warpAffine(im,np.float32([[s,0,540-fx*s+dx],[0,s,960-fy*s+dy]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def dito():
    im=Image.new('RGBA',(260,320),(0,0,0,0));d=ImageDraw.Draw(im)
    for g,c in((12,'#141433'),(0,'#ffffff')):
        d.rounded_rectangle([88-g,20-g,142+g,200+g],27+g,fill=c);d.rounded_rectangle([60-g,140-g,218+g,290+g],46+g,fill=c);d.rounded_rectangle([24-g,150-g,84+g,226+g],28+g,fill=c)
    for x in(146,182):d.line([x,150,x,196],fill='#c9cfe6',width=6)
    return np.asarray(im)[...,[2,1,0,3]].copy()
DT=dito();rng=np.random.default_rng(4);PZ=rng.random((60,6))
HIT=50;STOP=80;RW=88;FR=124;CARD=130;TAP=196
ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p v.mp4',shell=True,stdin=subprocess.PIPE)
def scenaA(i,j):# si stringe sui soldati
    q=cl(i/62);s=1.42+.16*io(q);return zoom(A[i],s,540+(1-q)*150,1010-40*(1-q)*0,*j)
for f in range(NF):
    j=(0,0)
    if f<STOP+8:
        i=min(10+f,10+STOP) if f<STOP else 10+STOP;r=f-HIT
        if 0<=r<20:g=22*(1-r/20)**2;j=(np.sin(f*2.3)*g,np.cos(f*1.9)*g)
        fr=scenaA(min(95,i),j)
        if 0<=r<5:fr=cv2.addWeighted(fr,1-.5*(1-r/5),np.full_like(fr,(200,240,255)),.5*(1-r/5),0)
    elif f<FR:
        q=(f-RW)/(FR-RW);i=int(round(mixv:=(90+(10-90)*io(q))));fr=scenaA(cl(i,10,90).__int__() if hasattr(i,'__int__') else i,j)
        g=cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY);sp=cv2.merge([cv2.convertScaleAbs(g,alpha=.62),cv2.convertScaleAbs(g,alpha=.82),cv2.convertScaleAbs(g,alpha=1.02)]);e=min(1,(f-RW)/5,(FR-f)/6);fr=cv2.addWeighted(fr,1-.85*e,sp,.85*e,0)
        fr=cv2.addWeighted(fr,.45,cv2.blur(fr,(1,61)),.55,0)
    else:
        q=io((f-FR)/16);m=zoom(Bm,1.35-.35*out((f-FR)/26))
        if q<1:m=cv2.addWeighted(scenaA(10,j),1-q,m,q,0)
        d=.5*io((f-CARD)/12);fr=cv2.addWeighted(m,1-d,np.full_like(m,(48,20,20)),d,0)
        if f>=CARD:
            e=(f-CARD)/20;s=.55+.45*back(e,2.2);pr=1-.05*np.sin(cl((f-TAP)/9)*np.pi);bb=np.dstack([card,MC]);metti(fr,bb,CX,CY+60,s*(1-.0*pr),cl(e*3))
        yb=(384+27)*5*k+60;tx,ty=560,yb+130
        if f>=TAP-24:
            q=out((f-TAP+24)/22);pr=np.sin(cl((f-TAP)/10)*np.pi);
            if f>=TAP:
                r=(f-TAP)/26
                if r<1:
                    ov=fr.copy();cv2.rectangle(ov,(int(29*5*k),int(yb-27*5*k)),(int(376*5*k),int(yb+27*5*k)),(255,255,255),-1);fr=cv2.addWeighted(fr,1-.45*(1-r),ov,.45*(1-r),0);cv2.circle(fr,(540,int(yb)),int(40+r*330),(255,255,255),max(1,int(16*(1-r))),cv2.LINE_AA)
            metti(fr,DT,tx+(1-q)*330,ty+(1-q)*520+pr*-14,1-.1*pr,1)
        if f>=TAP:
            t=(f-TAP)/60
            for a in PZ[:15]:
                an=-np.pi/2+(a[0]-.5)*2.2;v=900+a[1]*700;x=540+np.cos(an)*v*t;y=yb+np.sin(an)*v*t+1500*t*t;z=int(20+a[2]*14)
                cv2.circle(fr,(int(x),int(y)),z+6,(51,20,20),-1,cv2.LINE_AA);cv2.circle(fr,(int(x),int(y)),z,(48,198,255),-1,cv2.LINE_AA);cv2.circle(fr,(int(x-z*.25),int(y-z*.25)),int(z*.35),(200,240,255),-1,cv2.LINE_AA)
    if f<RW:metti(fr,scritta((('MAI SPOSARE',150,'#ffffff'),('IL PAESE VICINO',150,'#ffd03a'))),540,390,1,1 if f<RW-8 else (RW-f)/8)
    if RW-2<=f<FR+4:e=(f-RW+2)/10;metti(fr,scritta((('POCO PRIMA...',150,'#ffffff'),)),540,470,.7+.3*back(e),min(cl(e*2),cl((FR+4-f)/6)))
    if f>=CARD+14:e=(f-CARD-14)/14;metti(fr,scritta((('CI SPOSIAMO?',150,'#ffd03a'),)),540,440,1.35-.35*back(e),cl(e*2.4))
    ff.stdin.write(fr.tobytes())
    if f in(0,24,48,54,74,104,150,198,212):cv2.imwrite(f'k_{f:03d}.jpg',cv2.resize(fr,(300,533),interpolation=cv2.INTER_AREA))
ff.stdin.close();ff.wait()
