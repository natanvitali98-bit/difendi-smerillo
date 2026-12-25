window.FILM=async(MU,D,LU)=>{const W=1080,H=1920,T=window.__T,mk=(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;return a},car=async u=>{const i=new Image();i.src=u;await i.decode();return i};const im=await car(MU),logo=await car(LU);await document.fonts.load('100px "Lilita One"');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out=x=>1-Math.pow(1-cl(x),3),io=x=>{x=cl(x);return x*x*x*(x*(6*x-15)+10)},mix=(a,b,t)=>a+(b-a)*t,back=(x,k=1.7)=>{x=cl(x)-1;return 1+(k+1)*x*x*x+k*x*x},hs=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};
const B=D.b,L=D.l,F=['smerillo','sanmartino','castorano','ceresola'];
const COL={smerillo:'#ee4d32',sanmartino:'#43a852',ceresola:'#3f82ea',castorano:'#dcbd80'},SCU={smerillo:'#8a2015',sanmartino:'#1d5a28',ceresola:'#1b438a',castorano:'#8a6a3a'};
const x0=Math.floor(Math.min(...B.map(p=>p[0])))-6,y0=Math.floor(Math.min(...B.map(p=>p[1])))-6,PW=Math.ceil(Math.max(...B.map(p=>p[0])))+6-x0,PH=Math.ceil(Math.max(...B.map(p=>p[1])))+6-y0;
// tutto a meta grandezza della mappa originale x R
const R=.52,w=Math.round(PW*R),h=Math.round(PH*R);const loc=(x,y)=>[(x-x0)*R,(y-y0)*R];const LL=Object.fromEntries(F.map(f=>[f,loc(...L[f])]));
const strada=(q,P)=>{q.beginPath();P.forEach((p,i)=>q[i?'lineTo':'moveTo'](...loc(...p)));q.closePath()};
const intero=mk(w,h);strada(intero.getContext('2d'),B);intero.getContext('2d').fill();
const M={};{const d=intero.getContext('2d').getImageData(0,0,w,h).data;F.forEach(f=>M[f]=new ImageData(w,h));const P={smerillo:0,sanmartino:20,castorano:-20,ceresola:20},on=(x,y,s)=>Math.sin(x*.021+s)*16+Math.sin(y*.027+s*2)*16+Math.sin((x+y)*.053+s*3)*7,sc=.5/R;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4;if(d[i+3]<128)continue;const gx=x*sc+x0*.5,gy=y*sc+y0*.5,X=gx+on(gx,gy,1),Y=gy+on(gy,gx,2);let b=1e9,c;for(const f of F){const r=Math.hypot(X-L[f][0]*.5,Y-L[f][1]*.5)-P[f];if(r<b){b=r;c=f}}M[c].data[i+3]=d[i+3]}}
const tin=(m,col)=>{const a=mk(w,h),q=a.getContext('2d');q.drawImage(m,0,0);q.globalCompositeOperation='source-in';q.fillStyle=col;q.fillRect(0,0,w,h);return a};
const cima=(m,gr,col)=>{const a=mk(w,h),q=a.getContext('2d');q.imageSmoothingQuality='high';if(gr)q.filter='grayscale(1) brightness(1.2)';q.drawImage(im,x0,y0,PW,PH,0,0,w,h);q.filter='none';if(col){q.globalCompositeOperation='multiply';q.fillStyle=col;q.globalAlpha=gr?.82:.25;q.fillRect(0,0,w,h);q.globalAlpha=1}q.globalCompositeOperation='destination-in';q.drawImage(m,0,0);return a};
const PZ={};for(const f of F){const m=mk(w,h);m.getContext('2d').putImageData(M[f],0,0);const om=mk(w/8,h/8+40);const oq=om.getContext('2d');oq.filter='blur(6px)';oq.drawImage(tin(m,'rgba(4,6,24,1)'),0,8,w/8,h/8);PZ[f]={m,vero:cima(m,0,'#fff2dc'),col:cima(m,1,COL[f]),lato:tin(m,SCU[f]),terra:tin(m,'#5a4630'),bordo:tin(m,'#fff'),rosso:tin(m,'#ff5a2a'),om}}
for(const g of ['smerillo','sanmartino','ceresola'])PZ.castorano['c_'+g]=cima(PZ.castorano.m,1,COL[g]);
const SP=36/(905/w);for(const f of F){const p=PZ[f],bl=(l)=>{const a=mk(w+12,h+SP+16),q=a.getContext('2d');for(let i=SP;i>0;i-=2)q.drawImage(l,6,6+i);for(const [x,y] of [[-4,0],[4,0],[0,-4],[0,4],[3,3],[-3,-3],[3,-3],[-3,3]])q.drawImage(p.bordo,6+x,6+y);return a};p.bT=bl(p.terra);p.bT.getContext('2d').drawImage(p.vero,6,6);p.bC=bl(p.lato);p.bC.getContext('2d').drawImage(p.vero,6,6)}
const IT=mk(w+12,h+SP+16);{const q=IT.getContext('2d'),l=tin(intero,'#5a4630'),o=tin(intero,'#fff');for(let i=SP;i>0;i-=2)q.drawImage(l,6,6+i);for(const [x,y] of [[-4,0],[4,0],[0,-4],[0,4],[3,3],[-3,-3],[3,-3],[-3,3]])q.drawImage(o,6+x,6+y);q.drawImage(cima(intero,0,'#fff2dc'),6,6)}
const brace=(()=>{const a=mk(w/6,h/6),q=a.getContext('2d');q.filter='blur(5px)';q.drawImage(tin(intero,'#ff4a20'),0,0,w/6,h/6);return a})();
// sfondo scuro: la mappa intorno
const SF=mk(1250,1475);{const q=SF.getContext('2d');q.imageSmoothingQuality='high';q.filter='grayscale(.7) brightness(.62)';q.drawImage(im,0,0,1250,1475);q.filter='none';q.globalCompositeOperation='multiply';q.fillStyle='#5264c4';q.fillRect(0,0,1250,1475);q.globalCompositeOperation='destination-in';for(const g of [q.createLinearGradient(0,0,1250,0),q.createLinearGradient(0,0,0,1475)]){g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.08,'#000');g.addColorStop(.92,'#000');g.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=g;q.fillRect(0,0,1250,1475)}}
const st={smerillo:{s:'torre',f:'bordura',c1:0,c2:3,sim:'torre'},sanmartino:{s:'francese',f:'bordura',c1:2,c2:3,sim:'albero'},ceresola:{s:'gotico',f:'bordura',c1:1,c2:3,sim:'chiesa'}};for(const f in st)window.__stemma(st[f],2);await new Promise(r=>setTimeout(r,900));const STM=Object.fromEntries(Object.keys(st).map(f=>[f,window.__stemma(st[f],1)]));
const GEN=[];{let k=1;while(GEN.length<46&&k<4000){k++;const x=hs(k*1.7)*w,y=hs(k*2.9)*h;const i=(Math.floor(y)*w+Math.floor(x))*4;const dentro=(a,b)=>F.find(f=>M[f].data[((Math.floor(b)*w+Math.floor(a))*4)+3]>200);const f=dentro(x,y);if(!f||![[-50,0],[50,0],[0,-70],[0,30]].every(([a,b])=>x+a>0&&x+a<w&&y+b>0&&y+b<h&&dentro(x+a,y+b)===f))continue;if(GEN.some(g=>Math.hypot(g.x-x,(g.y-y)*1.2)<92))continue;GEN.push({x,y,f,tp:['carpentiere','fabbro','lanciere','arciere'][k%4],sp:k%2?1:-1})}GEN.sort((a,b)=>a.y-b.y)}
const cv=mk(W,H),c=cv.getContext('2d');c.imageSmoothingQuality='high';
const testo=(tx,x,y,px,g,o={})=>{c.save();c.translate(x,y);c.rotate(o.r||0);c.scale(o.s||1,o.s||1);c.globalAlpha=o.a===undefined?1:o.a;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';let k=px;c.font=k+'px "Lilita One"';while(c.measureText(tx).width>(o.max||950)){k-=2;c.font=k+'px "Lilita One"'}c.strokeStyle='#141a36';c.lineWidth=k*.26;c.strokeText(tx,0,k*.08);c.strokeText(tx,0,0);if(g===1){const q=c.createLinearGradient(0,-k*.45,0,k*.45);q.addColorStop(0,'#ffe98a');q.addColorStop(1,'#ffb01f');c.fillStyle=q}else c.fillStyle=g||'#fff';c.fillText(tx,0,0);c.restore()};
const T1=(v,a,b,tx,y,px,g,o={})=>{if(v<a||v>b+.15)return;const e=a<=0?1:cl((v-a)/.24),u=cl((v-b)/.15);testo(tx,540,y-u*u*40,px,g,{...o,a:(a<=0?1:cl(e*2.4))*(1-u*u),s:a<=0?1:mix(1.45,1,back(e))})};
const spillo=(x,y,col,k,rot)=>{c.save();c.translate(x,y);c.rotate(rot||0);c.scale(k,k);c.beginPath();c.moveTo(0,0);c.bezierCurveTo(-14,-34,-42,-46,-42,-82);c.arc(0,-82,42,Math.PI,0);c.bezierCurveTo(42,-46,14,-34,0,0);c.closePath();c.lineWidth=14;c.strokeStyle='#141a36';c.lineJoin='round';c.stroke();c.fillStyle=col;c.fill();c.fillStyle='#fff';c.beginPath();c.arc(0,-84,16,0,7);c.fill();c.restore()};
const scudo=(f,x,y,k)=>{const s=STM[f];c.save();c.imageSmoothingEnabled=false;c.globalAlpha*=1;c.fillStyle='rgba(8,10,30,.45)';c.drawImage(s,x-9*k,y-10.5*k,18*k,21*k);c.restore()};
const tn={};const tinta=(i,k,col)=>{k+=col;if(!tn[k]){const a=mk(i.width,i.height),q=a.getContext('2d');q.drawImage(i,0,0);q.globalCompositeOperation='source-in';q.fillStyle=col;q.fillRect(0,0,a.width,a.height);tn[k]=a}return tn[k]};
const uom=(tp,x,y,px,sp,alto,col,al=1)=>{if(px<.05)return;const i=T.IMG[tp],b=tinta(T.BI[tp],'b'+tp,col),iw=i.width*px,ih=i.height*px;c.save();c.globalAlpha=al;c.imageSmoothingEnabled=false;c.fillStyle='rgba(8,10,30,.4)';c.beginPath();c.ellipse(x,y,iw*.4,iw*.14,0,0,7);c.fill();c.translate(x,y-alto);c.scale(sp,1);const o=px*.6;for(const [a,d] of [[-o,0],[o,0],[0,-o],[0,o]])c.drawImage(b,-iw/2+a,-ih+d,iw,ih);c.drawImage(i,-iw/2,-ih,iw,ih);c.restore()};
const quad=(x,y,z,a,col)=>{if(a<=0||z<=0)return;c.globalAlpha=cl(a);c.fillStyle=col;c.fillRect(Math.round(x-z/2),Math.round(y-z/2),z,z);c.globalAlpha=1};
const polvere=(x,y,r,n,sc,sd,C=['#e8d39a','#c7a96a','#fff3c8'])=>{if(r<0||r>.6)return;const q=r/.6;for(let i=0;i<n;i++){const a=hs(i+sd)*6.28,e=out(q)*sc*(.4+hs(i*3+sd)*.6);quad(x+Math.cos(a)*e,y+Math.sin(a)*e*.5-q*sc*.2,sc*.17*(1-q)*(.5+hs(i*7+sd)),1-q,C[i%C.length])}};
const botto=(x,y,r,k,sd)=>{if(r<0||r>.36)return;const e=r<.06?.55+r/.06*.45:1,u=cl((r-.08)/.28);for(const [r1,r2,n,col] of [[215,95,11,'#ff8a1f'],[150,72,11,'#ffd23f'],[84,46,9,'#fff7d0']]){c.fillStyle=col;c.beginPath();for(let i=0;i<n*2;i++){const a=i/n*Math.PI+.2+sd,q=(i%2?r2:r1*(.8+.35*((i*7)%5)/5))*k*e*(1-u*u);const P=8;c[i?'lineTo':'moveTo'](Math.round((x+Math.cos(a)*q)/P)*P,Math.round((y+Math.sin(a)*q*.85)/P)*P)}c.fill()}};
// ---- tempi
const GU=3.82,PIN={smerillo:6.07,sanmartino:7.34,castorano:8.34,ceresola:9.02},AU=13.06,WAR=16.3,FI=17.55;
const G1={smerillo:[14,-14],sanmartino:[-17,0],castorano:[-7,16],ceresola:[13,21]},G2={smerillo:[34,-46],sanmartino:[-44,6],castorano:[-12,56],ceresola:[38,72]};
// camera: punto del comune (locale) al centro, zoom, y sullo schermo
const Zf=905/w,CAM=[[0,1.55,.62/ .565,985],[1.6,2.6,.86,1040],[4.95,5.6,1,1010],[5.62,6.1,1.12,1000,'smerillo'],[6.85,7.3,1,1010],[12.6,13.1,.93,1000],[15.75,16.4,1.12,1010,'castorano']];
const cam=v=>{let k=.74,y=985,fx=w/2,fy=h/2;for(const a of CAM.slice(1)){const q=io((v-a[0])/(a[1]-a[0]));if(q<=0)break;const t=a[4]?LL[a[4]]:[w/2,h/2],m=a[4]?.32:0;k=mix(k,a[2],q);y=mix(y,a[3],q);fx=mix(fx,mix(w/2,t[0],m),q);fy=mix(fy,mix(h/2,t[1],m),q)}return [fx,fy,k*Zf*(1+.008*Math.sin(v*1.1)),y]};
const regione=(v,al,C)=>{// le Marche, poi giu fino al comune
 const cx0=1200,cy0=-10500,q=io((v-.42)/1.12),zz=Math.exp(mix(Math.log(.0132),Math.log(C[2]*R),q)),tx=x0+C[0]/R,ty=y0+C[1]/R,u=1-io((v-.42)/1.12),cx=tx-(tx-cx0)*.0132*u/zz,cy=ty-(ty-cy0)*.0132*u/zz,P=(x,y)=>[540+(x-cx)*zz,C[3]+(y-cy)*zz];
 c.globalAlpha=al;c.fillStyle='#10163c';c.fillRect(0,0,W,H);c.lineJoin='round';const tr=k=>{c.beginPath();for(const g of D.m){if(k&&g.n!==k)continue;g.p.forEach((p,i)=>{const s=P(...p);c[i?'lineTo':'moveTo'](...s)});c.closePath()}};c.save();c.translate(0,14);tr();c.fillStyle='#070a22';c.fill();c.restore();tr();c.fillStyle='#31408f';c.fill();c.strokeStyle='rgba(150,170,255,.38)';c.lineWidth=1.6;c.stroke();
 tr('Smerillo');c.fillStyle='#ffc93a';c.fill();c.strokeStyle='#fff';c.lineWidth=3;c.stroke();const s=P(tx,ty);const p=1-q;for(let i=0;i<2;i++){const r=((v*1.3+i*.5)%1);c.globalAlpha=al*(1-r)*p;c.strokeStyle='#ffd23f';c.lineWidth=8;c.beginPath();c.arc(s[0],s[1],24+r*120,0,7);c.stroke()}{const m=P(-13000,-27000);testo('MARCHE',m[0],m[1],84,'#c9d3ff',{a:al*cl(1-(v-.35)/.3)})}c.globalAlpha=al*p;spillo(s[0],s[1]-4,'#ee4d32',1.35+.06*Math.sin(v*9));c.globalAlpha=1};
window.FOTOGRAMMA=(v,qq)=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.imageSmoothingEnabled=true;const C=cam(v);
 let sk=0;for(const [t,f] of [[GU,20],[PIN.smerillo+.02,12],[PIN.sanmartino,8],[PIN.castorano,8],[PIN.ceresola,8],[AU,26],[16.62,16],[16.95,16],[17.28,18]]){const r=v-t;if(r>=0&&r<.35)sk=Math.max(sk,f*Math.pow(1-r/.35,2))}
 const ox=Math.sin(v*97)*sk,oy=Math.cos(v*83)*sk,z=C[2],X=x=>540+(x-C[0])*z+ox,Y=y=>C[3]+(y-C[1])*z+oy;
 const tess=v<1.28?0:cl((v-1.28)/.24);
 c.fillStyle='#10163c';c.fillRect(0,0,W,H);
 if(tess>0){const k=z*R*4;c.drawImage(SF,X((0-x0)*R),Y((0-y0)*R),1250*k,1475*k);const g=c.createRadialGradient(540,1010,320,540,1010,1250);g.addColorStop(0,'rgba(14,18,54,0)');g.addColorStop(1,'rgba(10,12,40,.72)');c.fillStyle=g;c.fillRect(0,0,W,H)}
 if(tess<1)regione(v,1-tess,C);
 const rab=cl((v-9.85)/2.9)*(v<AU?1:0),rott=v<GU?0:v<5.0?back((v-GU)/.2,3):v<AU?1-io((v-5)/.4):0,apr=v<AU?0:back((v-AU)/.34,2.2),war=cl((v-WAR)/.25)*(1-io((v-FI)/.4)),fin=io((v-FI)/.45);
 const off=f=>{const j=F.indexOf(f),t=rab*rab*7;let x=G1[f][0]*rott+G2[f][0]*apr*(1-.55*war)+Math.sin(v*41+j*2)*t,y=G1[f][1]*rott+G2[f][1]*apr*(1-.55*war)+Math.cos(v*37+j*3)*t;if(rab>0){x+=G1[f][0]*.3*rab;y+=G1[f][1]*.3*rab}return [x,y]};
 const salto=f=>{if(v<13.95||v>15.7)return 0;const i=['smerillo','sanmartino','ceresola'].indexOf(f);if(i<0)return 0;const r=(v-14.0-i*.42)/.42;return r>0&&r<1?Math.sin(r*Math.PI)*42:0};
 const alz=out((v-1.3)/.5)*36;
 if(tess>0){c.globalAlpha=tess;
  for(const f of F){const [a,b]=off(f);c.drawImage(PZ[f].om,X(0)+a,Y(0)+b+alz+34,w*z,PZ[f].om.height*8*z)}
  const br=Math.max(rott>0?cl(rott):0,rab)*(v<AU?1:0);if(br>0){c.globalAlpha=br*tess*(.8+.2*Math.sin(v*30));c.drawImage(brace,X(0)-14,Y(0)+6,w*z+28,h*z+28);c.globalAlpha=br*tess;for(const f of F)c.drawImage(PZ[f].rosso,X(0),Y(0)+8,w*z,h*z);c.globalAlpha=tess}
  const sano=v<AU&&rott<=.02&&rab<.12;if(sano){const [a,b]=[Math.sin(v*41)*rab*4,0];c.drawImage(IT,X(0)+a-6*z,Y(0)-6*z,IT.width*z,IT.height*z)}
  if(!sano)for(const f of F){const [a,b]=off(f),s=salto(f),x=X(0)+a,y=Y(0)+b-s;const bb=v<AU?PZ[f].bT:PZ[f].bC;c.drawImage(bb,x-6*z,y-6*z,bb.width*z,bb.height*z);
   // il colore si allarga dal borgo
   const t=(v-AU)/.55;if(t>0){const [lx,ly]=LL[f];c.save();if(t<1){c.beginPath();c.arc(X(lx)+a,Y(ly)+b-s,out(t)*760*z/1.0,0,7);c.clip()}c.drawImage(PZ[f].col,x,y,w*z,h*z);c.restore()}
   if(f==='castorano'&&v>16.62){const q=[['smerillo',16.62],['sanmartino',16.95],['ceresola',17.28]];for(const [g,t0] of q){const r=(v-t0)/.22;if(r<=0)continue;c.save();if(r<1){const d=LL[g],e=LL.castorano,n=Math.hypot(d[0]-e[0],d[1]-e[1]);c.beginPath();c.arc(X(e[0]+(d[0]-e[0])/n*180)+a,Y(e[1]+(d[1]-e[1])/n*180)+b,out(r)*560*z,0,7);c.clip()}c.drawImage(PZ.castorano['c_'+g],x,y,w*z,h*z);c.restore()}}
  }c.globalAlpha=1;
  // schegge della rottura
  for(const [t0,n,s] of [[GU,40,1],[AU,64,1.5]]){const r=v-t0;if(r<0||r>.9)continue;for(let i=0;i<n;i++){const a=hs(i+t0)*6.28,e=(180+hs(i*3)*620)*s*r,px=X(w*.5)+(hs(i*5)-.5)*420+Math.cos(a)*e,py=Y(h*.5)+(hs(i*9)-.5)*420+Math.sin(a)*e+900*r*r;quad(px,py,(26-24*r)*(.5+hs(i*7)),1-r/.9,['#ffd23f','#ff7a2a','#e8d39a','#5a4630'][i%4])}}
 }
 // gli abitanti
 if(v>1.45&&v<5.35)for(const [i,g] of GEN.entries()){const r=v-1.5-i*.016,u=cl((v-4.95-hs(i)*.15)/.2);if(r<0||u>=1)continue;const [a,b]=off(g.f),q=v-GU-hs(i*3)*.08,al=(r<.22?Math.sin(r/.22*Math.PI)*34:Math.abs(Math.sin(v*(q>0?13:5)+i*1.7))*(q>0?30:7));uom(g.tp,X(g.x)+a,Y(g.y)+b,3.6*back(r/.2)*(1-u),q>0?(i%2?1:-1):g.sp,al,q>0?COL[g.f]:'#fff')}
 // segnaposto
 const pl=f=>{const [a,b]=off(f);return [X(LL[f][0])+a,Y(LL[f][1])+b-salto(f)]};
 if(v<AU+.1)for(const f of ['smerillo','sanmartino','castorano','ceresola']){const r=v-PIN[f]+.2;if(r<0)continue;const [x,y]=pl(f),q=cl(r/.2),al=(1-q*q)*900,sq=r>.2&&r<.42?1-.25*Math.sin((r-.2)/.22*Math.PI):1;polvere(x,y,r-.2,18,150,F.indexOf(f)*9);if(r>.2){const e=cl((r-.2)/.5);c.globalAlpha=1-e;c.strokeStyle='#fff';c.lineWidth=10*(1-e)+1;c.beginPath();c.ellipse(x,y,20+e*130,8+e*50,0,0,7);c.stroke();c.globalAlpha=1}c.save();c.translate(x,y-al);c.scale(2-sq,sq);spillo(0,0,f==='castorano'?'#c79a4a':COL[f],(f==='smerillo'?1.3:1.0)*(1-cl((v-AU)/.1)),rab*Math.sin(v*34+F.indexOf(f))*.28);c.restore()}
 // nomi
 const NM={smerillo:['SMERILLO',-6,-196,96,1],sanmartino:['SAN MARTINO',30,-222,68],castorano:['CASTORANO',-150,62,62],ceresola:['CERESOLA',86,66,62]};
 if(v<11.6)for(const f of F){const r=v-PIN[f]-.05;if(r<0)continue;const [x,y]=pl(f),n=NM[f],a=cl(r/.1)*(1-cl((v-9.75)/.2)),s=mix(1.5,1,back(r/.24));if(a<=0)continue;testo(n[0],cl(x+n[1],n[0].length*n[3]*.29+20,1060-n[0].length*n[3]*.29),y+n[2],n[3],n[4],{a,s});if(f==='sanmartino')testo('al Faggio',x+n[1],y+n[2]+58,50,0,{a,s});if(f==='smerillo')testo('806 m',x-150,y-60,50,0,{a:a*cl((v-6.5)/.15)*(1-cl((v-7.0)/.15))})}
 // rabbia: segni sopra i segnaposto
 if(rab>0)for(const f of ['sanmartino','castorano','ceresola']){const [x,y]=pl(f),k=back((v-10.9-F.indexOf(f)*.14)/.25)*cl((v-10.9-F.indexOf(f)*.14)/.05);if(k>0)testo('!',x+64,y-150,120,'#ff5a3a',{s:k,r:.15*Math.sin(v*20)})}
 // stemmi al posto dei segnaposto
 const RIGA={smerillo:[540,905],sanmartino:[210,905],ceresola:[870,905]};
 const vel=c.createLinearGradient(0,0,0,H);if(fin>0){c.fillStyle=`rgba(10,13,44,${.66*fin})`;c.fillRect(0,0,W,H)}
 if(v>AU){for(const [i,f] of ['sanmartino','ceresola','smerillo'].entries()){const r=v-AU-.12-i*.07;if(r<0)continue;const [x,y]=pl(f),e=back(r/.3,2.4),q=io((v-FI-i*.06)/.42);const k=mix((f==='smerillo'?11.5:9.5)*e,14.5,q),sx=mix(x,RIGA[f][0],q),sy=mix(y,RIGA[f][1],q)-Math.sin(q*Math.PI)*110-(v>18.6?Math.abs(Math.sin((v-18.6)*5-i*.7))*20:0);scudo(f,sx,sy,k);if(q>=1)testo({smerillo:'SMERILLO',sanmartino:'SAN MARTINO',ceresola:'CERESOLA'}[f],RIGA[f][0],1100,f==='smerillo'?64:54,0,{max:300,s:back((v-FI-.5)/.2)})}
  if(fin<1){const [x,y]=pl('castorano'),r=(v-AU-.3)/.25;if(r>0)testo('?',x,y,120,0,{s:back(r),a:(1-cl((v-16.55)/.1))})}}
 // la guerra: soldati verso Castorano
 if(v>WAR-.25&&v<FI+.35){const e=pl('castorano');for(const [g,tp,t0] of [['smerillo','cavaliere',16.62],['sanmartino','lanciere',16.95],['ceresola','fante',17.28]]){const d=pl(g);for(let i=0;i<4;i++){const q=cl((v-(t0-.62)-i*.07)/.6),a=cl(q*8)*(1-cl((v-FI)/.25));if(a<=0)continue;const n=i-1.5,x=mix(d[0],e[0],q*.8)+n*26,y=mix(d[1],e[1],q*.8)+n*22+40;uom(tp,x,y,6.5,e[0]>d[0]?1:-1,Math.abs(Math.sin(v*17+i))*20,COL[g],a)}botto(e[0]+(d[0]-e[0])*.25,e[1]+(d[1]-e[1])*.25,v-t0,1.05,i0(g))}}
 // lampi
 for(const [t,a] of [[GU,.22],[AU,.4]]){const r=v-t;if(r>=0&&r<.14){c.fillStyle=`rgba(255,240,200,${a*(1-r/.14)})`;c.fillRect(0,0,W,H)}}
 {const t=c.createLinearGradient(0,0,0,640);t.addColorStop(0,'rgba(10,12,40,.78)');t.addColorStop(1,'rgba(10,12,40,0)');c.fillStyle=t;c.fillRect(0,0,W,640)}
 // scritte
 T1(v,0,2.45,'330 ABITANTI',330,182);T1(v,2.62,5.0,'NEL MIO GIOCO',300,108);T1(v,GU-.1,5.0,'IN GUERRA CON SE STESSO',430,124,1);
 T1(v,5.3,9.5,'ECCO IL COMUNE',320,136);T1(v,9.78,12.05,'LE FRAZIONI',285,130);T1(v,11.0,12.05,'SI SONO STUFATE',420,130,1);
 T1(v,12.25,12.92,'E SI SONO PRESE...',340,110);T1(v,AU,13.85,"L'AUTONOMIA!",345,190,1,{r:-.03});
 T1(v,13.98,15.8,'OGNUNO COMANDA',290,122);T1(v,14.75,15.8,'A CASA SUA',420,140,1);T1(v,15.95,17.5,'PER ORA...',345,184);
 T1(v,17.7,99,'E TU,',300,120);T1(v,18.0,99,'CON CHI STAI?',440,164,1);T1(v,18.75,99,'SCRIVILO NEI COMMENTI',1225,86);
 if(v>19){const e=back((v-19)/.3),lw=440*mix(1.3,1,e),lh=lw*logo.height/logo.width;c.globalAlpha=cl((v-19)/.1);c.drawImage(logo,540-lw/2,1385-lh/2,lw,lh);c.globalAlpha=1}
 if(v>1.4){c.font='22px "Atkinson Hyperlegible",sans-serif';c.textAlign='left';c.textBaseline='alphabetic';c.fillStyle='rgba(255,255,255,.62)';c.fillText('Mappa © OpenStreetMap · Confini ISTAT',40,1590)}
 return cv.toDataURL('image/jpeg',qq)};function i0(g){return g.length*.7}};
