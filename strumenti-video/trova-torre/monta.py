import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,D=1080,1920,60,7.8;NF=int(D*FPS)
m6=cv2.imread('mappa_g.png');m3=cv2.resize(m6,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);F=cv2.imread('aerea_g2.jpg')
cl=lambda x,a=0.,b=1.:max(a,min(b,x));io=lambda x:(lambda x:x**3*(x*(6*x-15)+10))(cl(x));mix=lambda a,b,t:a+(b-a)*t
def back(x,q=1.7):x=cl(x)-1;return 1+(q+1)*x**3+q*x*x
_T={}
def testo(tx,s,c,mx=960):
    k=(tx,s,c)
    if k in _T:return _T[k]
    f=ImageFont.truetype('l.ttf',s);d=ImageDraw.Draw(Image.new('RGB',(9,9)))
    while d.textlength(tx,font=f)>mx:s-=2;f=ImageFont.truetype('l.ttf',s)
    w=int(d.textlength(tx,font=f)+s*.5);h=int(s*1.7);im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im)
    for dy in(int(s*.07),0):d.text((w/2,h/2+dy),tx,font=f,fill='#141433',anchor='mm',stroke_width=int(s*.13),stroke_fill='#141433')
    d.text((w/2,h/2),tx,font=f,fill=c,anchor='mm');_T[k]=np.asarray(im)[...,[2,1,0,3]].copy();return _T[k]
def metti(fr,q,cx,cy,s=1,a=1,r=0):
    if a<=0 or s<=0:return
    h,w=q.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),r,s);M[0,2]+=cx-w/2;M[1,2]+=cy-h/2;p=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_LINEAR);al=p[...,3:].astype(np.float32)/255*a;fr[:]=(fr*(1-al)+p[...,:3]*al).astype(np.uint8)
TX,TY=297.2,426.3;PX,PY=797,610   # la torre: nel gioco e nella foto
def mappa(cx,cy,z,sy):
    s,k=(m3,3) if z<4.6 else (m6,6);return cv2.warpAffine(s,np.float32([[z/k,0,540-cx*z],[0,z/k,sy-cy*z]]),(W,H),flags=cv2.INTER_LINEAR if z<8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def foto(cx,cy,z,w,h):return cv2.warpAffine(F,np.float32([[z/2.5,0,w/2-cx*z],[0,z/2.5,h/2-cy*z]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def angoli(fr,x0,y0,x1,y1,e):
    p=int(14+(1-e)*120);L=int(min(70,(x1-x0)*.35));x0,y0,x1,y1=[int(v) for v in(x0-p,y0-p,x1+p,y1+p)]
    for lw,c in((28,(54,26,20)),(14,(63,210,255))):
        for x,y,sx,sy in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):cv2.line(fr,(x,y),(x+sx*L,y),c,lw,cv2.LINE_AA);cv2.line(fr,(x,y),(x,y+sy*L),c,lw,cv2.LINE_AA)
FINE=4.6;GIU=5.35;SU=7.1
sombra=np.linspace(.5,0,430)[:,None,None]
def quadro(v):
    q=io((v-FINE)/(GIU-FINE))*(1-io((v-SU)/.62));dr=v/D
    z=float(np.exp(mix(np.log(4.15+.2*np.sin(np.pi*cl(v/FINE))),np.log(17.),q)));u=0
    # la torre va da dove si nasconde al centro della meta di sotto
    sx=mix(650,540,q);sy=mix(1262,1430,q);fr=mappa(TX-(sx-540)/z,TY,z,sy)
    if q<1:fr[:430]=(fr[:430]*(1-sombra*(1-q))).astype(np.uint8)
    # la foto vera: da cartolina a meta schermo
    w=int(mix(400,1080,q))//2*2;h=int(mix(470,960,q))//2*2;cy=mix(590,480,q);b=int(mix(16,0,q));ph=foto(PX,PY,mix(2.75,4.3,q),w,h);c=np.zeros((h+2*b+20,w+2*b+20,4),np.uint8);c[10:-10,10:-10]=(255,255,255,255);c[10+b:10+b+h,10+b:10+b+w,:3]=ph
    if q<.98:om=np.zeros_like(c);om[10:-10,10:-10,3]=120;metti(fr,cv2.blur(om,(9,9)),552,cy+18,1,1-q,mix(-3.5,0,q))
    metti(fr,c,540,cy,1,1,mix(-3.5+.6*np.sin(v*2*np.pi/D*3),0,q))
    if q>.6:
        a=cl((q-.6)/.3);o=fr.copy();cv2.rectangle(o,(0,945),(W,975),(54,26,20),-1);cv2.rectangle(o,(0,953),(W,967),(63,210,255),-1);fr=cv2.addWeighted(fr,1-a,o,a,0)
    # conto alla rovescia
    if v<FINE:
        n=5-int(v/FINE*5);t=(v/FINE*5)%1;X,Y=905,590;cv2.circle(fr,(X,Y+6),98,(54,26,20),-1,cv2.LINE_AA);cv2.circle(fr,(X,Y),92,(86,44,36),-1,cv2.LINE_AA);cv2.ellipse(fr,(X,Y),(78,78),-90,0,360*(1-v/FINE),(63,210,255) if n>2 else (70,90,255),16,cv2.LINE_AA);metti(fr,testo(str(n),118,'#ffffff'),X,Y,1+.35*(1-cl(t/.18))*(v>.05),1)
    a=1-cl((v-FINE)/.14) if v<SU else cl((v-SU-.45)/.15)
    metti(fr,testo('TROVA QUESTA TORRE',140,'#ffffff'),540,245,1,a)
    if GIU-.12<v<SU+.1:
        o=1-cl((v-SU+.05)/.12);e=(v-GIU+.12)/.24;metti(fr,testo('ECCOLA!',170,'#ffd03a'),540,960,mix(1.5,1,back(e)),cl(e*2.4)*(1 if v<6.12 else 1-cl((v-6.12)/.1)))
        if v>6.18:e=(v-6.18)/.24;metti(fr,testo('PURE I MATTONI ROSSI',118,'#ffffff'),540,960,mix(1.4,1,back(e)),cl(e*2.4)*o)
        if v>GIU and v<6.12:
            e=back((v-GIU)/.28);z1=4.3;angoli(fr,540+(753-PX)*z1,480+(545-PY)*z1,540+(842-PX)*z1,480+(682-PY)*z1,e);angoli(fr,540+(289.5-TX)*17,1430+(412-TY)*17,540+(305-TX)*17,1430+(440.5-TY)*17,e)
        if v>6.25 and o>0:
            for k,(x,y,r) in enumerate(((540+(783-PX)*4.3,480+(631-PY)*4.3,62),(540+(296.6-TX)*17,1430+(433.5-TY)*17,72))):
                e=cl((v-6.25-k*.1)/.3)
                for lw,c in((26,(54,26,20)),(13,(63,210,255))):cv2.ellipse(fr,(int(x),int(y)),(int(r),int(r)),-90,0,360*e,c,lw,cv2.LINE_AA)
    return fr
if __name__=='__main__':
    if len(sys.argv)>1:
        im=[cv2.resize(quadro(t),(270,480),interpolation=cv2.INTER_AREA) for t in(0,.5,2,4.4,4.85,5.1,5.4,5.8,6.3,6.8,7.3,7.75)];cv2.imwrite('q.jpg',np.vstack([np.hstack(im[:6]),np.hstack(im[6:])]))
    else:
        ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p v.mp4',shell=True,stdin=subprocess.PIPE)
        for f in range(NF):ff.stdin.write(quadro(f/FPS).tobytes())
        ff.stdin.close();ff.wait()
