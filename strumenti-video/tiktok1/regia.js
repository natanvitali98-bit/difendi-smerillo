// gira dentro la pagina del gioco
window.REGIA=async(fotoURL)=>{const T=window.__T;const $=k=>k;
await Promise.all([document.fonts.load('80px "Lilita One"'),document.fonts.load('700 40px "Atkinson Hyperlegible"')]);
// tutte le strade del paese, dalle tre mappe
const TUTTE=[];for(const m of [0,2,4]){T.gioca(m);for(const [a,c] of T.ARCHI)TUTTE.push(T.VIA[a+'|'+c].map(p=>p.slice()))}
T.gioca(3);window.__film=1;T.pulisci();T.misura(540,960);window.__W={};
const foto=new Image();foto.src=fotoURL;await foto.decode();
let now=0;performance.now=()=>now*1000+5000;
const N=T.NODI,S=T.S;S.turno=3;S.usati={};
const U=(id,tipo,nodo,hp,max)=>({id,tipo,nodo,hp,max:max||hp,mosso:true,agito:true,da:null});
S.bar=[];S.dif=[U('d1','lanciere','piazza',3),U('d2','arciere','comune',2),U('d3','lanciere','dante2',3)];
// i nemici: una fila che scende dalla chiesa verso la piazza
const PERC=['nobiliN','cortell','chiesa','spietro','roma1','roma2'];
const lung=(a,b)=>{const w=T.VIA[a+'|'+b]||T.VIA[b+'|'+a];let s=0;for(let i=1;i<w.length;i++){const p=T.P(...w[i-1]),q=T.P(...w[i]);s+=Math.hypot(p[0]-q[0],p[1]-q[1])}return s};
const seg=PERC.slice(1).map((b,i)=>lung(PERC[i],b)),tot=seg.reduce((a,b)=>a+b,0);
const FILA=[['n1','fante',0],['n2','guastatore',27],['n3','cavaliere',52],['n4','fante',78],['n5','fante',101]];
S.nem=FILA.map(([id,t])=>U(id,t,'nobiliN',t==='cavaliere'?3:2));
const ALTRI=[['a1','fante','caduti','spietro',9.0],['a2','cavaliere','caduti','spietro',8.4],['a3','fante','sud','roma3',8.8],['a4','guastatore','sud','roma3',8.3],['a5','fante','nobiliN','nobiliO',8.1]];
const posa=(id,d)=>{const u=S.nem.find(x=>x.id===id);if(!u)return;let i=0;d=Math.max(0,Math.min(tot-.01,d));while(d>seg[i]){d-=seg[i];i++}u.nodo=d/seg[i]<.5?PERC[i]:PERC[i+1];window.__W[id]={da:PERC[i],a:PERC[i+1],q:d/seg[i],f:0}};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),io=x=>{x=cl(x);return x*x*x*(x*(6*x-15)+10)},out=x=>1-Math.pow(1-cl(x),3),mix=(a,b,t)=>a+(b-a)*t;
// camera: chiavi [t,x,y,zoom]
const CAM=[[0,272,138,5.2],[1.5,304,160,4.2],[3.4,262,222,3.35],[4.6,236,246,3.5],[6.3,238,252,3.1],[8.1,244,322,1.46],[11.3,248,312,1.68],[12.75,254,296,2.05],[14.5,254,296,2.05]];
const cam=t=>{let i=0;while(i<CAM.length-2&&t>CAM[i+1][0])i++;const P=[CAM[Math.max(0,i-1)],CAM[i],CAM[i+1],CAM[Math.min(CAM.length-1,i+2)]],h=P[2][0]-P[1][0],u=cl((t-P[1][0])/h);
 return [1,2,3].map(k=>{const f=k===3?Math.log:x=>x,m0=(f(P[2][k])-f(P[0][k]))/Math.max(.01,P[2][0]-P[0][0]),m1=(f(P[3][k])-f(P[1][k]))/Math.max(.01,P[3][0]-P[1][0]);
  const mo=(a,b,m)=>{const d=b-a;return d*m<=0?0:Math.sign(d)*Math.min(Math.abs(m),2.2*Math.abs(d)/h)};const a=f(P[1][k]),b=f(P[2][k]),A=mo(a,b,m0),B=mo(a,b,m1),u2=u*u,u3=u2*u;const v=(2*u3-3*u2+1)*a+(u3-2*u2+u)*h*A+(-2*u3+3*u2)*b+(u3-u2)*h*B;return k===3?Math.exp(v):v})};
const W=1080,H=1920,cv=document.createElement('canvas');cv.width=W;cv.height=H;const c=cv.getContext('2d');const sm=document.createElement('canvas'),sc=sm.getContext('2d');const fc=document.createElement('canvas');fc.width=W;fc.height=H;const fx=fc.getContext('2d');
const AZ=[];const quando=(t,f)=>AZ.push([t,f,0]);
const nd=id=>N[id],anello=(id,col,big)=>{const q=nd(id);T.pushfx({k:'ring',e:q.e,n:q.n,z:q.z,t:0,col,big:big||1.6})};
const polvere=id=>{const q=nd(id);for(let i=0;i<12;i++){const a=i/12*6.28,v=26+(i*37%20);T.pushfx({k:'f',e:q.e,n:q.n,z:q.z,dx:Math.cos(a)*v,dy:Math.sin(a)*v*.4-8,t:0,x:0,y:0,r:3+(i%3)})}};
const colpo=(chi,vit,nodo)=>{const q=nd(nodo),b=nd(S.dif.find(d=>d.id===chi).nodo);T.pushfx({k:'taglio',e:q.e,n:q.n,z:q.z,e0:b.e,n0:b.n,z0:b.z,t:0,col:'#ffd83d'});anello(nodo,'#ffffff',1.9);cade(vit,nodo)};
const cade=(vit,nodo)=>{const u=S.nem.find(x=>x.id===vit);if(!u)return;const q=nd(nodo);S.nem=S.nem.filter(x=>x!==u);T.pushfx({k:'g',e:q.e,n:q.n,z:q.z,tipo:u.tipo,nem:true,t:0});T.scintille(nodo,['#ffffff','#ffd83d','#ff7a5c'])};
let scossa=0,colpoZ=0;S.bar.push(U('b0','barricata','spietro',2));quando(2.52,()=>{const q=nd('spietro');S.bar=S.bar.filter(b=>b.id!=='b0');T.pushfx({k:'g',e:q.e,n:q.n,z:q.z,tipo:'barricata',nem:false,t:0});polvere('spietro');polvere('spietro');anello('spietro','#ff9a4a',3);T.scintille('spietro',['#ff9a4a','#f8d048','#8c643c','#ffffff']);T.scintille('spietro',['#ff9a4a','#8c643c']);scossa=14;colpoZ=.09});
quando(3.72,()=>{const d=S.dif[0];T.POS.set('d1',{k:'mossa',da:'piazza',t0:now+5,d:.42});d.nodo='roma2'});
quando(4.14,()=>polvere('roma2'));
quando(4.42,()=>{S.bar.push(U('b1','barricata','roma1',4));T.POS.set('b1',{k:'cade',t0:now+5,d:.46})});
quando(4.72,()=>{polvere('roma1');anello('roma1','#ffe9a8',2);scossa=11;colpoZ=.07});
quando(5.34,()=>{T.POS.set('d1',{k:'affondo',a:'roma1',t0:now+5,d:.52})});
quando(5.60,()=>{colpo('d1','n1','roma1');scossa=10;colpoZ=.08});
quando(5.62,()=>{const a=nd('comune'),b=nd('roma1');T.pushfx({k:'proj',e:a.e,n:a.n,z:a.z,e1:b.e,n1:b.n,z1:b.z,t:0,d:.36})});
quando(5.98,()=>{anello('roma1','#ffffff',1.7);cade('n2','roma1');scossa=7;colpoZ=.05;T.reagisci('d1','evviva',.8,.1);T.reagisci('d2','evviva',.8,.15)});
for(const [id,tp,da,a,t0] of ALTRI)quando(t0-1.4,()=>S.nem.push(U(id,tp,da,2)));
quando(11.75,()=>{for(const id of ['d1','d2','d3'])T.reagisci(id,'evviva',1,.1)});
const PIX=[1,4,8,15,30,45];
// scritte: [inizio, fine, testo, sotto, y, grandezza]
const SCR=[[1.5,3.3,'DIFENDILO!',null,150],[3.56,4.3,'SPOSTA I SOLDATI',null,112],[4.5,6.2,'CHIUDI LE STRADE',null,112],[8.2,11.3,'SMERILLO','nelle Marche',176],[11.62,13.45,'VIENI A DIFENDERLO',null,108],[13.66,15.2,'E A VEDERLO DAL VIVO',null,98]];
function scritta(t,[a,b,tx,sub,px]){if(t<a||t>b+.15)return;const e=a===0?1:out((t-a)/.3),u=cl((t-b)/.15),al=Math.min(e*1.5,1)*(1-u*u),dy=(1-e)*70-u*u*60;c.save();c.globalAlpha=al;const y=345+dy;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';
 c.font=px+'px "Lilita One"';let k=px;while(c.measureText(tx).width>900){k-=2;c.font=k+'px "Lilita One"'}
 c.strokeStyle='#0d1636';c.lineWidth=k*.26;c.strokeText(tx,W/2,y+k*.07);c.strokeText(tx,W/2,y);const g=c.createLinearGradient(0,y-k*.45,0,y+k*.45);g.addColorStop(0,'#ffffff');g.addColorStop(.55,'#ffffff');g.addColorStop(1,'#dfe8ff');c.fillStyle=tx==='SMERILLO'?(()=>{const q=c.createLinearGradient(0,y-k*.45,0,y+k*.45);q.addColorStop(0,'#ffe98a');q.addColorStop(1,'#ffb81f');return q})():g;c.fillText(tx,W/2,y);
 if(sub){const q=(s,t0,t1)=>{const e2=out((t-t0)/.3),u2=cl((t-t1)/.2);if(t<t0||u2>=1)return;c.globalAlpha=al*Math.min(1,e2*1.4)*(1-u2);c.font='74px "Lilita One"';const yy=y+k*.5+66+(1-e2)*34-u2*26;c.lineWidth=20;c.strokeText(s,W/2,yy+4);c.strokeText(s,W/2,yy);c.fillStyle='#fff';c.fillText(s,W/2,yy)};q('nelle Marche',9.22,10.02);q('strade vere',10.2,99)}
 c.restore()}
const LOGO=await (async()=>{try{const h=logoSVG('DIFENDI');const d=document.createElement('div');d.innerHTML=h;return d.innerHTML}catch(e){return ''}})();
window.__logo=LOGO;let ultimo=0;
const NEM=[['nero',520,1212,-.42,21],['guastatore',215,1500,-.02,17],['cavaliere',840,1560,.2,17]];
function mostro(tp,X,Y,px,sq,al){const im=T.IMG[tp],bi=T.BI[tp],w=im.width*px,h=im.height*px;c.save();c.globalAlpha=al;c.imageSmoothingEnabled=false;c.translate(Math.round(X),Math.round(Y));c.scale(-(2-sq),sq);for(const [dx,dy] of [[-px*.6,0],[px*.6,0],[0,-px*.6],[0,px*.4]])c.drawImage(bi,-w/2+dx,-h+dy,w,h);c.drawImage(im,-w/2,-h,w,h);c.restore()}
// i primi secondi: i nemici piombano sul paese vero, poi il capo salta addosso e si entra nel gioco
function gancio(v){if(v>1.86)return;if(v<1.42){let sk=0;for(const n of NEM){const r=v-(n[3]+.42);if(r>=0&&r<.3)sk=Math.max(sk,(1-r/.3)*(n[0]==='nero'?26:20))}
  const zf=1.06+.05*cl(v/1.4)+.16*Math.pow(cl((v-1)/.4),2),fw=W*zf,fh=fw*foto.height/foto.width;c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';c.fillStyle='#000';c.fillRect(0,0,W,H);c.drawImage(foto,(W-fw)/2+Math.sin(v*95)*sk,(H-fh)*.62+Math.cos(v*83)*sk,fw,fh);c.fillStyle='rgba(70,8,10,.12)';c.fillRect(0,0,W,H);
  for(const [tp,x,y,t0,px] of [NEM[1],NEM[2],NEM[0]]){const q=(v-t0)/.42;if(q<0)continue;const f=cl(q),r=v-t0-.42;const alto=q<1?(1-f*f)*1500:0;let sq=r>=0&&r<.2?1-.34*Math.sin(r/.2*Math.PI):1;
   if(r>=0&&r<.45){const a=1-r/.45;c.save();c.globalAlpha=a;c.strokeStyle='#fff';c.lineWidth=16*a+2;c.beginPath();c.ellipse(x,y,60+r*620,20+r*200,0,0,7);c.stroke();c.fillStyle='#efe6d6';for(let i=0;i<14;i++){const an=i/14*6.28,g=22-r*26;c.fillRect(Math.round((x+Math.cos(an)*(50+r*520))/8)*8,Math.round((y+Math.sin(an)*(16+r*150)-r*90)/8)*8,Math.max(8,g),Math.max(8,g))}c.restore()}
   if(tp==='nero'){const z=cl((v-1.0)/.42),e=z*z*z;if(v>.86&&v<1)sq=1-.2*Math.sin((v-.86)/.14*Math.PI);const P=mix(px,300,e);mostro(tp,mix(x,560,e),mix(y,H*1.62,e)-Math.sin(cl(z*1.6)*Math.PI)*120*(1-e),P,sq,1)}
   else{const hop=v>.75?Math.abs(Math.sin((v-.75)*11+x))*34:0;mostro(tp,x,y-alto-hop,px,sq,1)}}}
 else{const r=v-1.42,p=r<.08?60:r<.15?45:r<.21?30:r<.27?20:r<.33?12:r<.38?6:r<.42?3:1;if(p>1){sm.width=Math.ceil(W/p);sm.height=Math.ceil(H/p);sc.imageSmoothingEnabled=true;sc.imageSmoothingQuality='high';sc.drawImage(cv,0,0,W/p,H/p);c.imageSmoothingEnabled=false;c.drawImage(sm,0,0,sm.width*p,sm.height*p)}const n=cl(1-r/.16);if(n>0){c.fillStyle='rgba(16,18,34,'+n+')';c.fillRect(0,0,W,H)}}}
window.FOTOGRAMMA=(v,q)=>{const t=Math.max(0,v-.15);const dt=Math.max(0,t-ultimo);ultimo=t;now=t;for(const a of AZ)if(!a[2]&&t>=a[0]){a[2]=1;a[1]()}
 // la fila avanza e si ferma alla barricata
 const testa=mix(64,seg[0]+seg[1]+seg[2]+seg[3]-15,(x=>x<.72?x*1.08:.7776+(x-.72)*.7943)(cl(t/5.25)));const stop=t>5.25;FILA.forEach(([id,tp,ind],i)=>{let d=testa-ind;if(stop){const r=t-5.25;if(id==='n1'&&r<.25)d-=Math.sin(r/.25*Math.PI)*7;if(i>1)d-=out((r-.7)/2.5)*(16+i*5)}posa(id,d);if(window.__W[id])window.__W[id].f=t<5.25?t*3.2+i*.37:(i>1&&t>5.95&&t<8?t*3.6+i*.37:0)});
 for(const [id,tp,da,a,t0] of ALTRI){const u=S.nem.find(x=>x.id===id);if(!u)continue;const q=cl((t-t0+1.4)/6)*.9;window.__W[id]={da,a,q,f:t*3+t0};if(!T.VIA[da+'|'+a])delete window.__W[id]}
 const k=cam(t);if(scossa>0&&dt){scossa=Math.max(0,scossa-dt*34)}const sx=Math.sin(t*91)*scossa*.35/k[2],sy=Math.cos(t*77)*scossa*.35/k[2];
 colpoZ*=Math.exp(-dt*7);T.passo(t,dt,[k[0]+sx,k[1]+sy,k[2]*(1+colpoZ)]);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.imageSmoothingEnabled=false;c.drawImage(T.cvt,0,0);
 // le strade vere si accendono
 if(t>10.0&&t<13.6){const px=p=>{const [x,y]=T.P(...p);return [(270+(x-k[0])*k[2])*2,(480+(y-k[1])*k[2])*2]};const sp=1-cl((t-11.3)/.7);c.save();c.lineCap=c.lineJoin='round';
  for(const w of TUTTE){const pts=w.map(px);const y0=(pts[0][1]+pts[pts.length-1][1])/2/H;const av=out((t-10.05-y0*.75)/.45);if(av<=0)continue;let L=0;for(let i=1;i<pts.length;i++)L+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);for(const [lw,col,al] of [[30,'#ffb81f',.28],[17,'#ffc83a',.95],[7,'#fffbe0',1]]){c.globalAlpha=al*sp;c.lineWidth=lw;c.strokeStyle=col;c.setLineDash([L*av,L*2]);c.beginPath();pts.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.stroke()}}c.restore()}
 // il gioco diventa vero
 const t1=12.62;if(t>t1){const r=t-t1;const zf=1.02+.075*io((t-12.6)/5);const fw=W*zf,fh=fw*foto.height/foto.width;fx.imageSmoothingEnabled=true;fx.imageSmoothingQuality='high';fx.drawImage(foto,(W-fw)/2,(H-fh)*.62,fw,fh);
  const mosaico=(src,p)=>{if(p<=1)return src;sm.width=Math.ceil(W/p);sm.height=Math.ceil(H/p);sc.imageSmoothingEnabled=true;sc.imageSmoothingQuality='high';sc.drawImage(src,0,0,W/p,H/p);return sm};
  const LIV=[[0,1],[.1,6],[.2,15],[.3,30],[.4,60]],GIU=[[0,60],[.95,60],[1.06,40],[1.16,24],[1.25,15],[1.33,10],[1.4,6],[1.46,3],[1.52,1]];const val=(A,x)=>{let v=A[0][1];for(const [a,b] of A)if(x>=a)v=b;return v};
  if(r<1.52){if(r<1.0){const p=val(LIV,r);if(p>1){const im=mosaico(cv,p);c.imageSmoothingEnabled=false;c.drawImage(im,0,0,im.width*p,im.height*p)}
    if(r>.4){const p2=60,im=mosaico(fc,p2);c.imageSmoothingEnabled=false;for(let y=0;y<H/p2;y++)for(let x=0;x<W/p2;x++){const d=Math.hypot(x-W/p2/2+.5,(y-H/p2*.55)*.8)/17,s=cl((r-.4-d*.36)/.12);if(s<=0)continue;const g=p2*s,o=(p2-g)/2;c.drawImage(im,x,y,1,1,x*p2+o,y*p2+o,g,g)}}}
   else{const p=val(GIU,r),im=mosaico(fc,p);c.imageSmoothingEnabled=false;p>1?c.drawImage(im,0,0,im.width*p,im.height*p):c.drawImage(fc,0,0)}}
  else c.drawImage(fc,0,0)}
 // i soldati del gioco sul tetto vero
 if(t>14.15){const SP=[['arciere',408,1212,14.2,1],['lanciere',520,1207,14.35,1],['carpentiere',628,1212,14.5,-1]];for(const [tp,x,y,t0,v] of SP){const q=(t-t0)/.42;if(q<0)continue;const im=T.IMG[tp],bi=T.BI[tp],px=9,w=im.width*px,h=im.height*px;const f=cl(q/.62),cad=q<1?(1-f*f)*620:0,sq=q>=.62&&q<1?1-.26*Math.sin((q-.62)/.38*Math.PI):1,salto=t>15.4?Math.abs(Math.sin((t-15.4-(t0-14.2))*5.2))*26*cl(1.6-(t-15.4)):0;const zf=1.02+.075*io((t-12.6)/5),X=540+(x-540)*zf/1.05,Y=y;c.save();c.imageSmoothingEnabled=false;c.fillStyle='rgba(0,0,0,.35)';c.beginPath();c.ellipse(X,Y+4,46,12,0,0,7);c.fill();c.translate(Math.round(X),Math.round(Y-cad-salto));c.scale(v*(2-sq),sq);for(const [dx,dy] of [[-px*.7,0],[px*.7,0],[0,-px*.7],[0,px*.5]])c.drawImage(bi,-w/2+dx,-h+dy,w,h);c.drawImage(im,-w/2,-h,w,h);c.restore()}}
 gancio(v);
 // velo scuro in alto dietro le scritte
 const vg=c.createLinearGradient(0,0,0,760);vg.addColorStop(0,'rgba(10,18,46,.62)');vg.addColorStop(.55,'rgba(10,18,46,.34)');vg.addColorStop(1,'rgba(10,18,46,0)');c.fillStyle=vg;c.fillRect(0,0,W,760);
 for(const s of SCR)scritta(t,s);
 if(v<1.34){scritta(v,[0,1.2,'ATTACCANO',null,168]);c.save();c.translate(0,158);scritta(v,[0,1.2,'IL MIO PAESE!',null,150]);c.restore()}
 if(window.__logoI&&t>15.4){const e=out((t-15.4)/.4);c.save();c.globalAlpha=Math.min(1,e*1.6);const s=.86+.14*e,w=860*s,h=w*window.__logoI.height/window.__logoI.width;c.imageSmoothingEnabled=true;c.drawImage(window.__logoI,(W-w)/2,360-h/2+(1-e)*50,w,h);c.restore()}
 return q?cv.toDataURL('image/jpeg',q):0}};
