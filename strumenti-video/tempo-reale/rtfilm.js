window.RTFILM=async()=>{const r=window.__rt;window.__ferma=1;let NOW=1e5;performance.now=()=>NOW;let sd=11;Math.random=()=>(sd=(sd*16807)%2147483647)/2147483647;await document.fonts.load('100px "Lilita One"');
r("document.querySelector('#title').hidden=true");r("sbloccoRT=()=>true");r("postoDaDifendere=()=>{};ingressiNemici=()=>{};ui=()=>{};aggiornaHud=()=>{};autoSpia=()=>{};ondataFinita=()=>{}");
r(`window.__s={
 cam(X,Y,s){dpr=2;SW=540;SH=960;if(cv.width!==1080||cv.height!==1920){cv.width=1080;cv.height=1920}scale=s;camX=X;camY=Y;ox=SW/2-X*s;oy=SH/2-Y*s;b.imageSmoothingEnabled=false},
 P(e,n,z){return P(e,n,z===undefined?alt(e,n):z)},
 V(){return VIEZ[1]},get S(){return S},metti(t,e,n){S.castagne=9999;const st=window.setTimeout;window.setTimeout=()=>0;const ok=piazzaDifesa(t,e,n);window.setTimeout=st;const L=S.luoghi[S.luoghi.length-1];if(ok){L.lvl=2;S.sel=null}return ok},
 nasce(id,p){genera(id,{via:1,e:p[0],n:p[1],z:p[2],seg:p[3],prog:p[4]});return S.nemici[S.nemici.length-1]},
 scoppio,colpisci,update,falco(x){lanciaFalco(x)},draw(t){S.sel=null;S.banner=null;S.nebbia=0;S.fossili=[];S.shake=0;S.fx=S.fx.filter(f=>f.k!=='txt'||/^[-+]?\\d+$/.test(f.s));T=t;draw(t);return cv}}`);
const G=window.__s,S=G.S;r("S.luoghi=[];S.inCorso=true;S.vieAttive=[1];S.multVita=1.9;S.multVel=1;S.prossima=null;S.ondata=5;S.coda=['mazzamurello'];S.timer=1e9;S.castagne=9999;S.vite=999");
const V=G.V(),CUM=[0];for(let i=1;i<V.length;i++)CUM.push(CUM[i-1]+Math.hypot(V[i][0]-V[i-1][0],V[i][1]-V[i-1][1]));const TOT=CUM[CUM.length-1];
const via=d=>{d=Math.max(0,Math.min(TOT-.01,d));let i=0;while(d>=CUM[i+1])i++;const q=(d-CUM[i])/(CUM[i+1]-CUM[i]),a=V[i],b=V[i+1];return [a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q,a[2]+(b[2]-a[2])*q,i+1,q]};
const W=1080,H=1920,mk=(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;return a},out=mk(W,H),c=out.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),oute=x=>1-Math.pow(1-cl(x),3),io=x=>{x=cl(x);return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t,back=x=>{x=cl(x)-1;return 1+2.7*x*x*x+1.7*x*x},hs=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};
const kf=(K,v)=>{let i=0;while(i<K.length-2&&v>K[i+1][0])i++;const a=K[i],b=K[i+1],q=(b[3]||io)((v-a[0])/(b[0]-a[0]));return a.slice(1,typeof a[a.length-1]==='function'?-1:undefined).map((x,k)=>mix(x,b[k+1],q))};
const spl=(C,t)=>{let i=0;while(i<C.length-2&&t>C[i+1][0])i++;const P=[C[Math.max(0,i-1)],C[i],C[i+1],C[Math.min(C.length-1,i+2)]],h=P[2][0]-P[1][0],u=cl((t-P[1][0])/h);return [1,2,3].map(k=>{const f=k===3?Math.log:x=>x,a=f(P[1][k]),b=f(P[2][k]),d=b-a,m0=(b-f(P[0][k]))/Math.max(.01,P[2][0]-P[0][0]),m1=(f(P[3][k])-a)/Math.max(.01,P[3][0]-P[1][0]),mo=m=>d*m<=0?0:Math.sign(d)*Math.min(Math.abs(m),2.4*Math.abs(d)/h),u2=u*u,u3=u2*u,v=(2*u3-3*u2+1)*a+(u3-2*u2+u)*h*mo(m0)+(-2*u3+3*u2)*b+(u3-u2)*h*mo(m1);return k===3?Math.exp(v):v})};
// camera in metri: [t, e, n, zoom]
const CAM=[[0,17,126,6.0],[1.1,20,105,7.6],[1.56,31,45,4.6],[2.4,31,43,5.1],[2.85,26,82,3.8],[4.7,26,78,4.0],[5.6,27,72,4.35],[7.2,29,59,4.7],[7.95,29,58,5.1],[8.7,27,74,4.2],[9.7,25,92,4.4],[10.15,22,113,5.4],[11.1,24,96,5.3],[12.1,29,68,5.9],[12.75,31,50,7.2],[13.2,31,49,9]];
const FRONTE=[[0,122],[1.2,154,x=>x],[3,158],[4.6,166],[5.4,176],[6.6,196],[7.95,211]];
const TIPI=['cavaliere','fante_fantasma','mazzamurello','portabandiera','mazzamurello','fante_fantasma','cinghiale_ombra','mazzamurello','gatto_mammone','fante_fantasma'];
const M=[];const nasce=(n,ini)=>{for(let i=0;i<n;i++){const o={ind:ini+i*2.9+(i%2)*.8,lat:((i%3)-1)*3.3,f:hs(i+ini)*6};const p=via(FRONTE[0][1]-o.ind);o.x=G.nasce(TIPI[i%10],p);M.push(o)}};nasce(46,0);
const TORRI=[[2.62,'vedetta',10,56,70],[2.94,'piazza',44,60,60],[3.26,'mangano',5,80,120],[3.58,'campanile',42,107,90],[3.9,'nido',54,41,40]];let prossima=0,boss=null,frana=0,falchi=0;
const SCOSSE=[...TORRI.map(t=>[t[0]+.17,13]),[7.95,46],[8.3,22],[10.12,26],[10.62,28],[11.12,30],[11.62,32],[12.12,38]];
const PASSI=[10.12,10.62,11.12,11.62,12.12];const bd=v=>{let d=126;PASSI.forEach((t,i)=>{d+=(i<4?16:13)*io((v-t+.3)/.3)});return d};const bz=v=>{let z=0;PASSI.forEach(t=>{const q=(v-t+.3)/.3;if(q>0&&q<1)z=Math.sin(q*Math.PI)*7});return z};
let K0=null;const wpx=(e,n,z,su=0)=>{const [X,Y]=G.P(e,n,z);return [(K0.ox+X*K0.s)*2,(K0.oy+Y*K0.s)*2-su]};
const quad=(x,y,z,al,col)=>{if(al<=0||z<=0)return;c.globalAlpha=Math.min(1,al);c.fillStyle=col;c.fillRect(Math.round(x-z/2),Math.round(y-z/2),z,z);c.globalAlpha=1};
const CAST=['....bb....','...bccb...','..bcCCcb..','.bcCCCCcb.','bcCCHCCCcb','bcCHCCCCcb','bcCCCCCCcb','.byyyyyyb.','..bbbbbb..'],CC={b:'#2a130a',c:'#7a3c1c',C:'#a5552a',H:'#e8a868',y:'#e6c48c'};
const casta=(x,y,k,rot=0,al=1)=>{c.save();c.globalAlpha=al;c.translate(x,y);c.rotate(rot);CAST.forEach((q,j)=>[...q].forEach((p,i)=>{if(p==='.')return;c.fillStyle=CC[p];c.fillRect((i-5)*k,(j-4.5)*k,k+.6,k+.6)}));c.restore()};
const POL=['#efe2c6','#d8c49c','#b89a70','#8f7450'];
const polvere=(x,y,t,n,d,sc,sd2,PO=POL)=>{if(t<0||t>d)return;const q=t/d;for(let i=0;i<n;i++){const a=hs(i+sd2)*6.28,e=oute(q)*sc*(.35+hs(i*3+sd2)*.65);quad(x+Math.cos(a)*e,y-Math.abs(Math.sin(a))*e*.5-q*sc*.14*hs(i*5+sd2),sc*.2*(1-q*.8)*(.5+hs(i*7+sd2)*.7),(1-q)*.95,PO[i%4])}};
const anello=(x,y,t,d,R,col)=>{if(t<0||t>d)return;const q=t/d;c.save();c.globalAlpha=(1-q);c.strokeStyle=col;c.lineWidth=22*(1-q)+2;c.beginPath();c.ellipse(x,y,R*oute(q),R*.45*oute(q),0,0,7);c.stroke();c.restore()};
// il masso
const masso=(()=>{const n=23,a=mk(n,n),q=a.getContext('2d');for(let y=0;y<n;y++)for(let x=0;x<n;x++){const dx=x-11,dy=y-11,an=Math.atan2(dy,dx),d=Math.hypot(dx,dy)/(10.6+Math.sin(an*3+1)*.9+Math.sin(an*5)*.6);if(d>1)continue;const l=-dx*.5-dy*.8+hs(Math.floor(x/2)*9+Math.floor(y/2)*31)*7;q.fillStyle=d>.89?'#241a18':l>7?'#e9d3a2':l>2?'#cdae78':l>-3?'#a88458':'#7c5c40';q.fillRect(x,y,1,1)}q.fillStyle='#4a3428';[[6,8],[7,9],[8,9],[9,10],[14,6],[15,7],[15,8],[12,15],[13,15],[14,16]].forEach(p=>q.fillRect(p[0],p[1],1,1));return a})();
const tFr=7.95,dm=v=>v<tFr?190:190+(v-tFr)*(v-tFr)*60+(v-tFr)*46;
const scr=(v,a,b,righe,y=350)=>{if(v<a||v>b+.16)return;const e=a<=0?1:cl((v-a)/.2),u=cl((v-b)/.16),s=a<=0?1:mix(1.45,1,back(e)),al=(a<=0?1:cl(e*2.4))*(1-u*u);c.save();c.globalAlpha=al;c.translate(W/2,y-u*u*46);c.scale(s,s);c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';const F=righe.map(([tx,px])=>{let k=px;c.font=k+'px "Lilita One"';while(c.measureText(tx).width>920){k-=3;c.font=k+'px "Lilita One"'}return k});righe.forEach(([tx,,dy],i)=>{const k=F[i];c.font=k+'px "Lilita One"';c.strokeStyle='#141a36';c.lineWidth=k*.25;c.strokeText(tx,0,dy+k*.08);c.strokeText(tx,0,dy)});righe.forEach(([tx,,dy,col],i)=>{const k=F[i];c.font=k+'px "Lilita One"';if(col){const g=c.createLinearGradient(0,dy-k*.45,0,dy+k*.45);g.addColorStop(0,col[0]);g.addColorStop(1,col[1]);c.fillStyle=g}else c.fillStyle='#fff';c.fillText(tx,0,dy)});c.restore()};
const neb=mk(270,480),nq=neb.getContext('2d');const nebbia=(v,f,col)=>{if(f<=0)return;nq.clearRect(0,0,270,480);for(let i=0;i<26;i++){const x=((hs(i)*400+v*(14+hs(i*3)*26)*(i%2?1:-1))%400+400)%400-65,y=hs(i*5)*480,R=60+hs(i*7)*80,g=nq.createRadialGradient(x,y,0,x,y,R);g.addColorStop(0,`rgba(${col},${.34*f})`);g.addColorStop(1,`rgba(${col},0)`);nq.fillStyle=g;nq.fillRect(x-R,y-R,2*R,2*R)}c.imageSmoothingEnabled=true;c.drawImage(neb,0,0,W,H)};
const ZC=r('alt(24,88)');console.log('z',ZC,r('alt(31,45)'),r('alt(20,130)'));let ult=-1/60,TT=5;
window.FOTOGRAMMA=(v,q)=>{const dt=Math.max(0,v-ult);ult=v;NOW=1e5+v*1000;
 while(prossima<TORRI.length&&v>=TORRI[prossima][0]){const t=TORRI[prossima++];if(!G.metti(t[1],t[2],t[3]))console.log('torre no',t[1])}
 const n=Math.max(1,Math.ceil(dt/(1/60)-.01));const vel=v>4.7&&v<7.95?1.6:1;for(let i=0;i<n;i++)G.update(dt/n*vel);TT+=dt;
 // posizioni dei nemici: guidate, i colpi sono quelli veri del gioco
 const fr=kf(FRONTE,Math.min(v,7.95))[0];for(const o of M){const x=o.x;if(x.morto||!S.nemici.includes(x))continue;const p=via(fr-o.ind),p2=via(fr-o.ind+1),dx=p2[0]-p[0],dy=p2[1]-p[1],L=Math.hypot(dx,dy)||1;x.e=p[0]-dy/L*o.lat;x.n=p[1]+dx/L*o.lat;x.z=p[2];x.seg=p[3];x.prog=p[4];x.stun=0;x.ph=o.f+v*1.9;if(Math.abs(dx)>.2)x.dir=dx>0?1:-1;if(v<4.7)x.hp=x.max;x.flash=(Math.round(o.ind*10)%3)?0:Math.min(x.flash,.02)}
 if(v>5.75&&!falchi){falchi=1;const t=M.find(o=>!o.x.morto);if(t)G.falco(t.x)}
 if(v>=tFr){const D=dm(v);for(const x of [...S.nemici]){if(x===boss||x.morto)continue;const [bx,by]=via(D);if(v>8.5||Math.hypot(x.e-bx,x.n-by)<13||x.n<by){x.hp=1;G.colpisci(x,9999)}}}
 if(v>=9.8&&!boss){const p=via(126);boss=G.nasce('ombra_del_lago',p);boss.hp=boss.max=60000}
 if(boss){const p=via(bd(v));Object.assign(boss,{e:p[0],n:p[1],z:p[2]+bz(v),seg:p[3],prog:p[4],stun:0,morto:false});boss.flash=(Math.floor(v*30)%7===0)?Math.min(boss.flash,.02):0;boss.hp=Math.max(boss.hp,boss.max*mix(1,.55,cl((v-10)/3)));for(const x of S.nemici)if(x!==boss)x.morto||(x.hp=0,x.morto=true)}
 if(!q)return 0;
 let sk=0;for(const [t,f] of SCOSSE){const k=v-t;if(k>=0&&k<.42)sk=Math.max(sk,f*Math.pow(1-k/.42,2))}
 const C=spl(CAM,v);let z=C[2]*(1+(()=>{let p=0;for(const [t,f] of [[7.95,.1],[10.12,.03],[10.62,.03],[11.12,.035],[11.62,.04],[12.12,.05]]){const k=v-t;if(k>=0)p+=f*Math.exp(-k*7)}return p})());
 const [CX,CY]=G.P(C[0]+4,C[1],ZC);const sx=Math.sin(v*91)*sk/2/z,sy=Math.cos(v*83)*sk/2/z;const X=CX+sx,Y=CY+sy;G.cam(X,Y,z);const g=G.draw(TT);K0={s:z,ox:270-X*z,oy:480-Y*z};
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.imageSmoothingEnabled=true;c.drawImage(g,0,0);
 // mosso quando la camera schizza
 {const C2=spl(CAM,v-.016),P2=G.P(C2[0]+4,C2[1],ZC),vy=(CY-P2[1])*z*2;if(Math.abs(vy)>34){for(let i=1;i<6;i++){c.globalAlpha=1/(i+1);c.drawImage(g,0,vy*i*.16)}c.globalAlpha=1}}
 // buio e nebbia del capo
 const bu=io((v-9.55)/.6);if(bu>0){c.save();c.globalCompositeOperation='multiply';c.globalAlpha=bu*.95;const gg=c.createRadialGradient(540,1000,220,540,1000,1250);gg.addColorStop(0,'#8d7bd0');gg.addColorStop(1,'#1a1446');c.fillStyle=gg;c.fillRect(0,0,W,H);c.restore();
  if(boss){const [bx,by]=wpx(boss.e,boss.n,boss.z);c.save();c.globalCompositeOperation='lighter';const R=130*z,g2=c.createRadialGradient(bx,by-22*z,0,bx,by-22*z,R);g2.addColorStop(0,'rgba(150,80,255,.34)');g2.addColorStop(1,'rgba(120,60,220,0)');c.fillStyle=g2;c.fillRect(bx-R,by-R-22*z,2*R,2*R);c.restore()}
  nebbia(v,bu*.36,'150,128,214');
  if(boss){const [bx,by]=wpx(boss.e,boss.n,boss.z),im=r("SPR.ombra_del_lago"),bi=r("BIANCO.ombra_del_lago"),k=r("K")*1.8*z*2,w=im.width*k,h=im.height*k,y0=by-h+2*z;c.save();c.globalAlpha=bu;c.imageSmoothingEnabled=false;c.shadowColor='rgba(190,130,255,.95)';c.shadowBlur=60;c.drawImage(bi,bx-w/2,y0,w,h);c.shadowBlur=0;const o=z*2.4;for(const [a,d] of [[-o,0],[o,0],[0,-o],[0,o]])c.drawImage(bi,bx-w/2+a,y0+d,w,h);c.drawImage(im,bx-w/2,y0,w,h);c.restore()}}
 // castagne che partono dalle torri quando toccano terra
 for(const [j,t] of TORRI.entries()){const k=v-t[0]-.16;if(k<0||k>1.1)continue;const [x,y]=wpx(t[2],t[3]);polvere(x,y,k,26,.6,46*z,j*20);anello(x,y,k,.4,60*z,'#fff3cf');for(let i=0;i<7;i++){const a=-2.6+i/6*2.1,vv=(150+hs(i+j*9)*110)*z/2;casta(x+Math.cos(a)*vv*k*1.5,y-40+Math.sin(a)*vv*k*2.4+260*z*k*k,(1.5+hs(i*3+j)*.9)*z,k*(6+i)*(i%2?1:-1),cl((1.05-k)/.25))}
  {const u=oute(k/.35),al=cl((.95-k)/.25);c.save();c.globalAlpha=al;c.translate(x,y-(52+u*26)*z);const s=back(k/.2);c.scale(s,s);c.font=13*z+'px "Lilita One"';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.strokeStyle='#141a36';c.lineWidth=4*z;c.strokeText('−'+t[4],-6*z,0);c.fillStyle='#ffd23f';c.fillText('−'+t[4],-6*z,0);casta(17*z,0,1.25*z);c.restore()}}
 // il masso cade, colpisce e rotola via lungo la strada
 if(v>tFr-.55&&v<9.2){const D=dm(v),p=v<tFr?via(190):via(Math.min(D,TOT-.1)),olt=Math.max(0,D-TOT),[x0,y0]=wpx(p[0],p[1]),x=x0+olt*z*1.1,y=y0+olt*z*3.4,cad=v<tFr?cl((tFr-v)/.55):0,su=Math.pow(cad,1.4)*2100,salto=v>tFr?Math.abs(Math.sin((v-tFr)*8))*40*Math.exp(-(v-tFr)*1.6):0,k=3.1*z*(1+cad*.5),rot=(v-tFr)*7,sz=23*k;c.fillStyle=`rgba(16,14,34,${.55*(1-cad*.7)})`;c.beginPath();c.ellipse(x,y,sz*.5*(1-cad*.55),sz*.2*(1-cad*.55),0,0,7);c.fill();c.save();c.imageSmoothingEnabled=false;c.translate(x,y-sz*.42-su-salto);c.rotate(Math.round(rot/.26)*.26);c.drawImage(masso,-sz/2,-sz/2,sz,sz);c.restore();if(v>tFr)for(let i=0;i<5;i++)polvere(x-i*9*z*.3,y-i*13*z,(v-tFr-i*.07),7,.5,40*z,i*13+Math.floor(v*20)%3)}
 {const k=v-tFr;if(k>=0&&k<1.6){const p=via(190),[x,y]=wpx(p[0],p[1]);polvere(x,y,k,70,1.1,125*z,60);anello(x,y,k,.5,150*z,'#fff3cf');for(let i=0;i<26;i++){const a=-3+hs(i+4)*2.9,vv=(420+hs(i*3)*520),r0=30*z*Math.min(1,k*9);casta(x+Math.cos(a)*(r0+vv*k)*1.15,y-10*z+Math.sin(a)*(r0+vv*1.5*k)+980*k*k,(1+hs(i*7)*.9)*z,k*8*(i%2?1:-1),cl((1.5-k)/.3))}if(k<.1){c.fillStyle=`rgba(255,244,214,${.34*(1-k/.1)})`;c.fillRect(0,0,W,H)}}}
 for(const t of PASSI){const p=via(bd(t)),[x,y]=wpx(p[0],p[1]);polvere(x,y,v-t,34,.7,74*z,t*7,['#cbb8f0','#9d86d6','#7560b4','#4d3c86']);anello(x,y,v-t,.45,95*z,'#d9b8ff')}
 // nebbia che si chiude: chiude il cerchio con l'inizio
 const fine=io((v-12.8)/.36);if(fine>0){nebbia(v,fine*2,'206,190,246');c.fillStyle=`rgba(200,184,240,${fine*fine})`;c.fillRect(0,0,W,H)}
 const vg=c.createLinearGradient(0,0,0,720);vg.addColorStop(0,`rgba(12,12,44,${.55*(1-fine)})`);vg.addColorStop(1,'rgba(12,12,44,0)');c.fillStyle=vg;c.fillRect(0,0,W,720);
 const ORO=['#ffe98a','#ffb01f'],VIO=['#f0dcff','#bd86ff'];
 scr(v,0,1.12,[['ARRIVANO',208,0]]);scr(v,1.42,2.5,[['NESSUNA DIFESA',150,0]]);scr(v,2.68,3.86,[['COSTRUISCI!',176,0]]);scr(v,4.28,5.5,[['PAGHI IN',118,-30],['CASTAGNE',196,122,ORO]]);
 scr(v,7.97,9.0,[['FRANA!',240,30]]);scr(v,9.12,9.68,[['FINITO?',190,20]]);scr(v,10.24,12.0,[['RE DELLA',126,-30],['NEBBIA',210,128,VIO]]);scr(v,12.17,12.95,[['TU LO FERMI?',186,20]]);
 return out.toDataURL('image/jpeg',q)}};
