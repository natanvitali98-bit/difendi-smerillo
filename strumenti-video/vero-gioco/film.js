window.FILM=async(FU,MU,LU)=>{const W=1080,H=1920,mk=(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;return a},car=async u=>{const i=new Image();i.src=u;await i.decode();const a=mk(i.width,i.height);a.getContext('2d').drawImage(i,0,0);return a};
const foto=await car(FU),map=await car(MU),logo=await car(LU);await document.fonts.load('100px "Lilita One"');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out=x=>1-Math.pow(1-cl(x),3),io=x=>{x=cl(x);return x*x*x*(x*(6*x-15)+10)},mix=(a,b,t)=>a+(b-a)*t,back=x=>{x=cl(x)-1;return 1+2.7*x*x*x+1.7*x*x},hs=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};
// chiavi: ferma fino a t0, poi arriva a t1 (con una leggera deriva mentre sta ferma)
const segui=(K,v)=>{let c=K[0].slice(2);for(const k of K.slice(1)){const q=io((v-k[0])/(k[1]-k[0]));if(q<=0)break;c=c.map((a,i)=>i===2?Math.exp(mix(Math.log(a),Math.log(k[i+2]),q)):mix(a,k[i+2],q))}return c};
// foto: centro x,y in pixel della foto, zoom
const CF=[[0,0,770,430,2.5],[.05,1.0,690,400,1.23],[1.0,2.5,700,405,1.34],[2.55,3.2,745,400,2.42],[3.3,4.95,740,400,2.56],[7.1,7.6,655,141,3.5],[8.25,8.62,712,405,2.55],[9.3,9.68,850,700,2.9],[11.6,12,690,400,1.23]];
const CM=[[0,0,268,300,3.0],[1.0,2.5,268,300,3.3],[2.55,3.2,275,330,4.7],[7.1,7.6,280,190,9],[8.25,8.62,291,302,8.6],[9.3,9.68,282,484,15],[10.62,11.5,262,300,3.5],[11.7,12.32,262,216,7]];
// la linea che divide vero e gioco
const SEAM=[[0,0,1560],[.05,.95,960],[2.55,3.15,2150],[5.0,6.35,-120],[7.1,7.62,960],[10.62,11.3,-120],[15.55,16.2,960]];
const seam=v=>{let c=SEAM[0][2];for(const k of SEAM.slice(1))c=mix(c,k[2],(k[0]===5.0?(q=>q*q*(3-2*q)):io)(cl((v-k[0])/(k[1]-k[0]))));return c};
const cv=mk(W,H),c=cv.getContext('2d');c.imageSmoothingQuality='high';
const dF=(q,k,cy,v,vis)=>{const z=k[2]*(1+.012*Math.sin(v*.9)),S=2.5,hw=W/2/z,x=cl(k[0]+Math.sin(v*.7)*4,hw,1608-hw),y0=cl(k[1]-cy/z,0,Math.max(0,800-vis/z));q.imageSmoothingEnabled=true;q.drawImage(foto,(x-hw)*S,y0*S,W/z*S,H/z*S,0,0,W,H);return (X,Y)=>[(X-x+hw)*z,(Y-y0)*z,z]};
const dM=(q,k,cy)=>{const z=k[2],x0=k[0]-W/2/z,y0=k[1]-cy/z;q.imageSmoothingEnabled=true;q.fillStyle='#24401f';q.fillRect(0,0,W,H);q.drawImage(map,x0*6,y0*6,W/z*6,H/z*6,0,0,W,H);return (X,Y)=>[(X-x0)*z,(Y-y0)*z,z]};
const A=mk(W,H),a=A.getContext('2d'),B=mk(W,H),b=B.getContext('2d'),m1=mk(W/36,Math.ceil(H/36)),mq=m1.getContext('2d');
a.imageSmoothingQuality=b.imageSmoothingQuality='high';
const testo=(v,t0,t1,righe,y,o={})=>{if(v<t0||v>t1+.16)return;const e=t0<=0?1:cl((v-t0)/.24),u=cl((v-t1)/.16),s=t0<=0?1:mix(1.45,1,back(e));c.save();c.globalAlpha=(t0<=0?1:cl(e*2.4))*(1-u*u);c.translate(W/2,y-u*u*40);c.rotate(o.rot||0);c.scale(s,s);c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';const F=righe.map(([tx,px,dy,g])=>{let k=px;c.font=k+'px "Lilita One"';while(c.measureText(tx).width>(o.max||930)){k-=2;c.font=k+'px "Lilita One"'}return [tx,k,dy,g]});for(const [tx,k,dy] of F){c.font=k+'px "Lilita One"';c.strokeStyle='#141a36';c.lineWidth=k*.26;c.strokeText(tx,0,dy+k*.08);c.strokeText(tx,0,dy)}for(const [tx,k,dy,g] of F){c.font=k+'px "Lilita One"';if(g){const q=c.createLinearGradient(0,dy-k*.45,0,dy+k*.45);q.addColorStop(0,'#ffe98a');q.addColorStop(1,'#ffb01f');c.fillStyle=q}else c.fillStyle='#fff';c.fillText(tx,0,dy)}c.restore()};
// angoli gialli che stringono lo stesso edificio nel vero e nel gioco
const mirino=(v,t0,t1,R,bx,lim)=>{if(v<t0||v>t1+.14)return;const e=back((v-t0)/.3),u=cl((v-t1)/.14),[x0,y0]=R(bx[0],bx[1]),[x1,y1]=R(bx[2],bx[3]),p=18+(1-e)*110+5*Math.sin((v-t0)*7),L=Math.min(78,(x1-x0)*.32);c.save();c.beginPath();c.rect(0,lim[0],W,lim[1]-lim[0]);c.clip();c.globalAlpha=cl((v-t0)/.1)*(1-u);for(const [lw,col] of [[30,'#141a36'],[15,'#ffd23f']]){c.lineWidth=lw;c.strokeStyle=col;c.lineCap=c.lineJoin='round';for(const [x,y,sx,sy] of [[x0-p,y0-p,1,1],[x1+p,y0-p,-1,1],[x0-p,y1+p,1,-1],[x1+p,y1+p,-1,-1]]){c.beginPath();c.moveTo(x+sx*L,y);c.lineTo(x,y);c.lineTo(x,y+sy*L);c.stroke()}}c.restore()};
const targa=(tx,x,y,col,fg,al,s)=>{if(al<=0)return;c.save();c.globalAlpha=al;c.translate(x,y);c.scale(s,s);c.font='66px "Lilita One"';c.textAlign='center';c.textBaseline='middle';const w=c.measureText(tx).width+56;c.fillStyle='#141a36';c.beginPath();c.roundRect(-w/2-8,-54,w+16,114,26);c.fill();c.fillStyle=col;c.beginPath();c.roundRect(-w/2,-46,w,92,20);c.fill();c.fillStyle=fg;c.fillText(tx,0,4);c.restore()};
const Z=54,BT=12.3,B0=3.3;let ult=-1;
window.FOTOGRAMMA=(v,q)=>{const tb=v-BT+B0;let bat=null;if(tb>0&&v>10)bat=window.MAPPA(tb,0);if(!q)return 0;
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';
 const s=seam(v),vel=Math.abs(seam(v+.02)-seam(v-.02))/.04,kf=segui(CF,v),km=segui(CM,v);if(bat&&v>12.3&&v<=15.5){km[0]=window.__k[0];km[1]=window.__k[1];km[2]=window.__k[2]*2;window.__kf=km.slice()}else if(v>15.5&&window.__kf){const q=io((v-15.5)/.75),F=[268,300,3.0];km[0]=mix(window.__kf[0],F[0],q);km[1]=mix(window.__kf[1],F[1],q);km[2]=Math.exp(mix(Math.log(window.__kf[2]),Math.log(3),q))}
 // il centro dell'inquadratura segue la meta di schermo che si vede
 const divisa=1-cl(Math.abs(s-960)/760),cf=mix(960,480,divisa),cm=mix(960,1440,divisa);
 const RF=dF(a,kf,cf,v,cl(s+10,400,H)),RM=dM(b,km,cm);
 if(s>0)c.drawImage(A,0,0);
 if(s<H){c.save();c.beginPath();c.rect(0,s,W,H-s+2);c.clip();c.drawImage(B,0,0);c.restore()}
 // sul bordo la foto si rompe in quadretti che diventano gioco
 const forza=cl((vel-60)/500);if(forza>0&&s>-700&&s<H+300){const su=seam(v+.05)<s,alt=430*forza;mq.imageSmoothingEnabled=true;mq.imageSmoothingQuality='high';mq.drawImage(A,0,0,m1.width,m1.height);const g0=Math.floor((s-alt)/36),g1=Math.ceil((s+alt*.35)/36);for(let j=Math.max(0,g0);j<=Math.min(m1.height-1,g1);j++)for(let i=0;i<30;i++){const r=hs(i*7.3+j*3.1),y=j*36,d=(s-y)/alt;if(d>0){if(r>1-d*1.0)continue;c.imageSmoothingEnabled=false;if(r<(1-d)*.62)c.drawImage(B,i*36,y,36,36,i*36,y-hs(i+j*5)*0,36,36);else c.drawImage(m1,i,j,1,1,i*36,y,36,36)}else if(r<.5*(1+d/.35)){c.imageSmoothingEnabled=false;c.drawImage(m1,i,j,1,1,i*36,y,36,36)}}
  for(let i=0;i<34;i++){const x=hs(i*3+1)*W,ph=(v*2.1+hs(i))%1,y=s-alt*.3-ph*alt*1.1,z=(1-ph)*(14+hs(i*5)*22);c.globalAlpha=forza*(1-ph);c.fillStyle=['#ffd23f','#fff3c0','#d98a55','#7fb24f'][i%4];c.fillRect(x-z/2,y-z/2,z,z)}c.globalAlpha=1}
 // la linea ferma
 const li=(1-forza)*cl(1-Math.abs(s-960)/260);if(li>0){c.globalAlpha=li;c.fillStyle='#141a36';c.fillRect(0,s-15,W,30);c.fillStyle='#ffd23f';c.fillRect(0,s-7,W,14);c.globalAlpha=1}
 // battaglia vera del gioco
 if(bat&&v>11.95&&v<15.55){c.save();c.globalAlpha=io((v-12.3)/.32)*(1-io((v-15.27)/.26));c.imageSmoothingEnabled=false;c.drawImage(bat,0,0);c.restore()}
 // stesse case, sopra e sotto
 for(const [t0,t1,f,m] of [[7.58,8.22,[594,62,708,178],[257,158,303,215]],[8.6,9.27,[578,328,846,462],[258,281,325,318]],[9.66,10.6,[824,598,960,770],[279,474,295,488]]]){mirino(v,t0,t1,RF,f,[0,s-15]);mirino(v,t0+.07,t1,RM,m,[s+15,H])}
 // ombra in alto per leggere le scritte
 const g=c.createLinearGradient(0,0,0,760);g.addColorStop(0,'rgba(12,14,44,.42)');g.addColorStop(.6,'rgba(12,14,44,.2)');g.addColorStop(1,'rgba(12,14,44,0)');const om=v<7.2?1:v<10.7?1-cl((v-7.2)/.2):cl((v-10.7)/.2);c.globalAlpha=om;c.fillStyle=g;c.fillRect(0,0,W,760);c.globalAlpha=1;
 testo(v,0,2.5,[['HO MESSO IL MIO PAESE',118,-62],['IN UN VIDEOGIOCO',146,72,1]],340);
 {const e=cl((v-.75)/.25),u=1-cl((v-2.4)/.15);targa('VERO',150,868,'#fff','#141a36',e*u,mix(.6,1,back(e)));targa('GIOCO',165,1052,'#ffd23f','#141a36',e*u,mix(.6,1,back(e)))}
 testo(v,3.42,4.98,[['SMERILLO',210,0,1]],360);testo(v,4.05,4.98,[['nelle Marche',96,0]],510);
 testo(v,5.85,7.08,[['SMERILLO',210,0,1]],360);testo(v,6.1,7.08,[['nel gioco',96,0]],510);
 testo(v,7.56,8.24,[['LA CHIESA',134,0]],960);testo(v,8.52,9.3,[['LE CASE',134,0]],960);testo(v,9.54,10.6,[['LA TORRE ROSSA',134,0]],960);
 testo(v,11.0,12.28,[['TUTTO AL',128,-62],['SUO POSTO',160,76]],350);
 testo(v,12.46,13.24,[['SOLO CHE QUI',150,0]],350);testo(v,13.28,15.1,[['LO DEVI',130,-62],['DIFENDERE!',172,78,1]],350);
 testo(v,15.62,99,[['E TU,',130,-66],['DI CHE PAESE SEI?',150,66]],350);
 testo(v,16.85,99,[['SCRIVILO NEI COMMENTI',96,0,1]],960);
 if(v>17.0){const e=back((v-17.0)/.34),w=700*mix(1.35,1,e),h=w*logo.height/logo.width;c.save();c.globalAlpha=cl((v-17.0)/.12);c.imageSmoothingEnabled=true;c.shadowColor='rgba(12,14,44,.7)';c.shadowBlur=40;c.drawImage(logo,(W-w)/2,1330-h/2,w,h);c.restore()}
 return cv.toDataURL('image/jpeg',q)}};
