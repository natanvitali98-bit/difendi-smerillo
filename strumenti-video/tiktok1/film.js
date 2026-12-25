window.FILM=async(FU,LU)=>{const T=window.__T,W=1080,H=1920,mk=(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;return a};
const car=async u=>{const i=new Image();i.src=u;await i.decode();return i};const foto=await car(FU),logo=await car(LU);await document.fonts.load('100px "Lilita One"');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),out=x=>1-Math.pow(1-cl(x),3),io=x=>{x=cl(x);return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t,back=x=>{x=cl(x)-1;return 1+2.7*x*x*x+1.7*x*x},hs=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};
// ---- la foto in quattro luci, preparata una volta
const Q=2,FW=1500*Q,FH=1125*Q;const base=mk(FW,FH);{const q=base.getContext('2d');q.imageSmoothingQuality='high';q.drawImage(foto,0,0,FW,FH)}
const luceFoto=(stops,cielo,oriz)=>{const a=mk(FW,FH),q=a.getContext('2d');q.drawImage(base,0,0);q.globalCompositeOperation='multiply';let g=q.createLinearGradient(0,0,0,FH);for(const [p,c] of stops)g.addColorStop(p,c);q.fillStyle=g;q.fillRect(0,0,FW,FH);
 q.globalCompositeOperation='source-over';g=q.createLinearGradient(0,0,0,190*Q);cielo.forEach(([p,c])=>g.addColorStop(p,c));q.fillStyle=g;q.fillRect(0,0,FW,190*Q);
 q.globalCompositeOperation='lighter';g=q.createLinearGradient(0,40*Q,0,430*Q);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.3,oriz);g.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=g;q.fillRect(0,40*Q,FW,390*Q);return a};
const tram=luceFoto([[0,'#d58f86'],[.35,'#a87a92'],[.6,'#7a6796'],[1,'#3f4478']],[[0,'rgba(70,46,104,.9)'],[.45,'rgba(214,96,86,.72)'],[.66,'rgba(255,164,84,.5)'],[1,'rgba(255,160,90,0)']],'rgba(150,62,20,.55)');
const nott=luceFoto([[0,'#9a84c0'],[.35,'#8a86cc'],[.6,'#5d69b4'],[1,'#2a336a']],[[0,'rgba(18,20,58,.95)'],[.5,'rgba(44,40,98,.82)'],[.7,'rgba(110,66,120,.45)'],[1,'rgba(110,66,120,0)']],'rgba(60,30,66,.5)');
const alba=luceFoto([[0,'#f3f0f6'],[.4,'#fbf3ec'],[1,'#c9c9da']],[[0,'rgba(120,170,226,.85)'],[.5,'rgba(255,206,150,.62)'],[.7,'rgba(255,214,150,.45)'],[1,'rgba(255,214,150,0)']],'rgba(84,46,20,.34)');
const cald=mk(FW,FH);{const q=cald.getContext('2d');q.drawImage(base,0,0);q.globalCompositeOperation='multiply';q.fillStyle='#ffb86c';q.fillRect(0,0,FW,FH)}
// ---- camera sulla foto: [t, x, y, zoom]
const spl=(CAM,t)=>{let i=0;while(i<CAM.length-2&&t>CAM[i+1][0])i++;const P=[CAM[Math.max(0,i-1)],CAM[i],CAM[i+1],CAM[Math.min(CAM.length-1,i+2)]],h=P[2][0]-P[1][0],u=cl((t-P[1][0])/h);return [1,2,3].map(k=>{const f=k===3?Math.log:x=>x,a=f(P[1][k]),b=f(P[2][k]),d=b-a,m0=(b-f(P[0][k]))/Math.max(.01,P[2][0]-P[0][0]),m1=(f(P[3][k])-a)/Math.max(.01,P[3][0]-P[1][0]),mo=m=>d*m<=0?0:Math.sign(d)*Math.min(Math.abs(m),2.2*Math.abs(d)/h),u2=u*u,u3=u2*u,v=(2*u3-3*u2+1)*a+(u3-2*u2+u)*h*mo(m0)+(-2*u3+3*u2)*b+(u3-u2)*h*mo(m1);return k===3?Math.exp(v):v})};
const C1=[[0,520,632,2.5],[1.5,640,590,2.38],[3.3,738,562,2.42],[4.87,752,556,2.72],[5.75,738,553,2.8],[6.4,728,552,2.5],[8.2,704,538,1.88],[9.35,706,540,1.94],[10.5,790,556,3.1]];
const C2=[[12.9,716,548,2.2],[14.2,706,540,1.98],[16.7,694,535,1.8]];
let X0=0,Y0=0,S=1;const R=(x,y)=>[(x-X0)*S,(y-Y0)*S];
// ---- la strada vera
const ST=[[0,930],[180,868],[330,815],[480,752],[540,728],[620,700],[700,665],[762,639],[820,612],[850,595],[885,560],[905,525],[925,490]],LU2=ST.map((p,i)=>i?Math.hypot(p[0]-ST[i-1][0],p[1]-ST[i-1][1]):0);let CUM=[0];for(let i=1;i<ST.length;i++)CUM.push(CUM[i-1]+LU2[i]);
const via=d=>{d=cl(d,0,CUM[CUM.length-1]);let i=1;while(i<ST.length-1&&d>CUM[i])i++;const q=(d-CUM[i-1])/LU2[i];return [mix(ST[i-1][0],ST[i][0],q),mix(ST[i-1][1],ST[i][1],q)]};const BAR=CUM[7];
// ---- personaggi
const tint={};const tinta=(im,key,col)=>{const k=key+col;if(!tint[k]){const a=mk(im.width,im.height),q=a.getContext('2d');q.drawImage(im,0,0);q.globalCompositeOperation='source-in';q.fillStyle=col;q.fillRect(0,0,a.width,a.height);tint[k]=a}return tint[k]};
const cv=mk(W,H),c=cv.getContext('2d');c.imageSmoothingQuality='high';
const uom=(tp,X,Y,px,{sp=1,rot=0,sq=1,alto=0,omb=1,rim='#ffb65a',al=1,bianco=0}={})=>{const im=T.IMG[tp],w=im.width*px,h=im.height*px;c.save();c.globalAlpha=al;c.imageSmoothingEnabled=false;
 if(omb){c.save();c.translate(X,Y);c.transform(1,0,-.85,.3,0,0);c.globalAlpha=.5*al*(1-cl(alto/500)*.8);c.scale(sp,1);c.drawImage(tinta(im,tp,'#0a0c1c'),-w/2,-h,w,h);c.restore()}
 c.translate(X,Y-alto);if(rot){c.translate(0,-h/2);c.rotate(rot);c.translate(0,h/2)}c.scale(sp*(2-sq),sq);const o=px*.42,b=tinta(T.BI[tp],'b'+tp,rim);for(const [a,d] of [[-o,0],[o,0],[0,-o]])c.drawImage(b,-w/2+a,-h+d,w,h);c.drawImage(im,-w/2,-h,w,h);if(bianco>0){c.globalAlpha=bianco*al;c.drawImage(tinta(im,tp,'#fff'),-w/2,-h,w,h)}c.restore()};
const alone=(()=>{const m={};return col=>{if(!m[col]){const a=mk(256,256),q=a.getContext('2d'),g=q.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,`rgba(${col},1)`);g.addColorStop(.35,`rgba(${col},.42)`);g.addColorStop(1,`rgba(${col},0)`);q.fillStyle=g;q.fillRect(0,0,256,256);m[col]=a}return m[col]}})();
const luce=(x,y,r,a,col='255,150,50')=>{if(a<=.01||x+r<0||x-r>W||y+r<0||y-r>H)return;c.save();c.globalCompositeOperation='lighter';c.globalAlpha=Math.min(1,a);c.imageSmoothingEnabled=true;c.drawImage(alone(col),x-r,y-r,2*r,2*r);c.restore()};
const FI=[['..r..','.ror.','.oyo.','oywyo','.yyy.'],['.r...','.or..','.oyr.','oywyo','.yyy.'],['...r.','..ro.','royo.','oywyo','.yyy.']],CO={r:'#e0391f',o:'#ff8a1f',y:'#ffd23f',w:'#fff7d0'};
const fiamma=(x,y,k,v,sd)=>{const F=FI[Math.floor(v*11+sd*3)%3];F.forEach((r,j)=>[...r].forEach((q,i)=>{if(CO[q]){c.fillStyle=CO[q];c.fillRect(x+(i-2.5)*k,y+(j-5)*k,k+.6,k+.6)}}))};
const quad=(x,y,z,al,col)=>{if(al<=0||z<=0)return;c.globalAlpha=Math.min(1,al);c.fillStyle=col;c.fillRect(Math.round(x-z/2),Math.round(y-z/2),z,z);c.globalAlpha=1};
const palla=(X,Y,z,v)=>{const k=z/11;for(let j=-5;j<=5;j++)for(let i=-5;i<=5;i++){const d=Math.hypot(i,j)+(hs(i*13+j*7+Math.floor(v*24))-.5)*1.1;if(d>5.3)continue;c.fillStyle=d<1.9?'#fff7d0':d<3.2?'#ffd23f':d<4.4?'#ff8a1f':'#d8341c';c.fillRect(X+(i-.5)*k,Y+(j-.5)*k,k+.6,k+.6)}};
const POL=['#e8c79a','#c79a6a','#a87c5e','#8d6a56'];
const polvere=(x,y,r,n,d,sc,sd)=>{if(r<0||r>d)return;const q=r/d;for(let i=0;i<n;i++){const a=hs(i+sd)*6.28,vv=.35+hs(i*3+sd)*.65,e=out(q)*sc*vv;quad(x+Math.cos(a)*e,y-Math.abs(Math.sin(a))*e*.45-q*sc*.12*hs(i*5+sd),sc*.2*(1-q*.8)*(.5+hs(i*7+sd)*.7),(1-q)*.95,POL[i%4])}};
const st=mk(99,175),sq=st.getContext('2d',{willReadFrequently:true});
const scoppio=(x,y,r,k,sd=0)=>{if(r<0||r>.42)return;const P=11,e=r<.07?.55+r/.07*.45:1,u=cl((r-.1)/.3);sq.clearRect(0,0,99,175);const f=(r1,r2,n,col)=>{sq.fillStyle=col;sq.beginPath();for(let i=0;i<n*2;i++){const a=i/n*Math.PI+.2+sd,q=(i%2?r2:r1*(.8+.35*((i*7)%5)/5))*k*e*(1-u*u);sq[i?'lineTo':'moveTo']((x+Math.cos(a)*q)/P,(y+Math.sin(a)*q*.85)/P)}sq.fill()};f(215,95,11,'#ff8a1f');f(150,72,11,'#ffd23f');f(84,46,9,'#fff7d0');const d=sq.getImageData(0,0,99,175);for(let i=3;i<d.data.length;i+=4)d.data[i]=d.data[i]>120?255:0;sq.putImageData(d,0,0);c.imageSmoothingEnabled=false;c.drawImage(st,0,0,99*P,175*P);luce(x,y,520*k,.75*(1-r/.42))};
const assi=(x,y,r,n,sc,sd)=>{if(r<0||r>1.1)return;for(let i=0;i<n;i++){const a=-2.95+hs(i+sd)*2.7,v0=sc*(.6+hs(i*3+sd)*.8),r0=.16+r,px=x+Math.cos(a)*v0*r0,py=y+Math.sin(a)*v0*1.25*r0+sc*1.5*r*r,l=sc*(.05+hs(i*9+sd)*.06);c.save();c.globalAlpha=cl((1.1-r)/.25);c.translate(px,py);c.rotate(hs(i*4+sd)*6+r*(hs(i+9)*16-8));c.fillStyle='#1d2130';c.fillRect(-l/2-4,-sc*.022-4,l+8,sc*.044+8);c.fillStyle=i%2?'#9a6236':'#6e4122';c.fillRect(-l/2,-sc*.022,l,sc*.044);c.restore()}};
// ---- finestre
const FIN=[[664,569,4,6],[674,567,4,6],[701,565,5,7],[674,583,6,6],[696,583,5,7],[793,583,4,7],[809,586,4,7],[793,597,4,9],[808,603,5,9],[827,564,3,8],[834,560,3,8],[827,581,3,7],[834,576,3,7],[840,570,3,7],[768,551,3,5],[781,555,3,6],[555,544,3,5],[582,550,4,6],[603,544,4,6],[587,596,4,5],[606,604,4,5],[600,589,4,5],[619,602,3,5],[719,514,3,5],[728,518,3,5],[733,507,3,5],[675,508,4,5],[684,511,4,5],[887,465,3,5],[881,481,3,5],[874,484,3,5],[889,479,3,5],[694,421,4,4],[728,417,4,6],[818,423,4,5],[834,431,4,6],[753,425,4,5],[611,458,3,5],[634,456,3,5],[645,466,3,6],[869,413,4,6],[912,440,4,4],[925,433,4,4],[578,470,3,6],[588,462,3,6],[543,554,3,5],[557,557,3,5],[668,584,4,4],[720,577,4,6],[588,612,3,6]].map((f,i)=>[...f,i%5<2?-1:6.35+((f[0]-540)/400)*1.25+hs(i)*.25]);
// ---- eventi
const DF=[['lanciere',CUM[8]+44,CUM[8]+2,1.62,3.72,17],['arciere',CUM[9]+66,CUM[9]+16,1.84,3.94,15]];
const FILA=[['guastatore',0,18],['fante',52,17],['cavaliere',112,18],['fante',176,18],['corazzato',228,19],['fante',280,18],['fante',330,18],['nero',388,17]];
const PALLE=[[-.2,.46,330,960,622,655,330],[2.2,2.86,560,900,868,646,260]];
const testa=v=>{const t0=4.95,a=BAR-28,b=a-190;return v<t0?mix(b,a,cl((v+.1)/(t0+.1))):a};
const IMP=[[.46,26],[2.86,15],[4.87,26],[5.72,24],[6.13,11]];
const COLPI=[[.46,.05],[2.86,.03],[4.87,.075],[5.72,.09],[6.13,.03]];
const scr=(v,a,b,righe,o={})=>{if(v<a||v>b+.16)return;const e=a<=0?1:cl((v-a)/.22),u=cl((v-b)/.16),s=a<=0?1:mix(1.5,1,back(e)),al=(a<=0?1:cl(e*2.2))*(1-u*u);c.save();c.globalAlpha=al;c.translate(W/2,(o.y||350)-u*u*50);c.rotate(o.rot===undefined?-.035:o.rot);c.scale(s,s);c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';righe.forEach(([tx,px,dy,col])=>{let k=px;c.font=k+'px "Lilita One"';while(c.measureText(tx).width>920){k-=3;c.font=k+'px "Lilita One"'}c.strokeStyle='#141a36';c.lineWidth=k*.25;c.strokeText(tx,0,dy+k*.08);c.strokeText(tx,0,dy)});righe.forEach(([tx,px,dy,col])=>{let k=px;c.font=k+'px "Lilita One"';while(c.measureText(tx).width>920){k-=3;c.font=k+'px "Lilita One"'}if(col){const g=c.createLinearGradient(0,dy-k*.45,0,dy+k*.45);g.addColorStop(0,'#ffe98a');g.addColorStop(1,'#ffb01f');c.fillStyle=g}else c.fillStyle='#fff';c.fillText(tx,0,dy)});c.restore()};
const mask=mk(W/4,H/4),mc=mask.getContext('2d'),lit=mk(W/2,H/2),lc=lit.getContext('2d');
const vista=(cam,v)=>{let sk=0,zp=0;for(const [t,f] of IMP){const r=v-t;if(r>=0&&r<.4)sk=Math.max(sk,f*Math.pow(1-r/.4,2))}for(const [t,f] of COLPI){const r=v-t;if(r>=0)zp+=f*Math.exp(-r*6)}
 S=cam[2]*(1+zp);const hw=W/2/S,hh=H/2/S,dx=(Math.sin(v*1.3)*1.4+Math.sin(v*97)*sk/S),dy=(Math.cos(v*1.1)*1.2+Math.cos(v*83)*sk/S);X0=cl(cam[0]-hw+dx,0,1500-2*hw);Y0=cl(cam[1]-hh+dy,0,Math.max(0,1125-2*hh))};
const fondo=(im,al,ctx=c,k=1)=>{ctx.globalAlpha=al;ctx.imageSmoothingEnabled=true;ctx.drawImage(im,X0*Q,Y0*Q,W/S*Q,H/S*Q,0,0,W*k,H*k);ctx.globalAlpha=1};
function assedio(v){vista(spl(C1,v),v);const n=io((v-.6)/5.2);if(n<1)fondo(tram,1);if(n>0)fondo(nott,n);
 // soldati nemici: dove sono adesso
 const gente=[],L=[];const te=testa(v);FILA.forEach(([tp,ind,px],i)=>{if(i===0&&v>=5.72)return;if(i===1&&v>=6.9)return;let d=te-ind,sp=1,f=v*2.7+i*.31,cam=v<4.95;
  if(i===0&&v>5.1){const q=cl((v-5.12)/.3);d+=Math.sin(q*Math.PI)*17}
  if(i===1&&v>5.0&&v<6.13)d+=out((v-5.0)/.8)*14;
  if(i>1&&v>6.3+i*.06){const r=v-6.3-i*.06;d-=40*r+34*r*r;sp=-1;cam=true;f=v*4+i*.31}
  const [x,y]=via(d);const fase=Math.abs(Math.sin(f*Math.PI));gente.push({tp,x,y,px,sp,alto:cam?fase*11:0,sq:cam?.95+.07*fase:1+.015*Math.sin(v*7+i),i,torc:tp==='fante'||tp==='nero',v0:d})});
 for(const g of gente)if(g.torc)L.push([g.x,g.y-14,115,.62]);
 if(v>4.87)L.push([762,628,150,.5*Math.max(.35,Math.exp(-(v-4.87)*2))+.1]);for(const [,t1,,,x,y] of PALLE)if(v>t1)L.push([x,y,170,cl(1.4*Math.exp(-(v-t1)*2.2)+.55*cl((9-v)/2))]);
 for(const [i,[,d0,d1,t0]] of DF.entries())if(v>t0){const [x,y]=via(d1);L.push([x,y-20,95,.42])}
 // la luce del fuoco scopre i colori veri
 mc.globalCompositeOperation='source-over';mc.clearRect(0,0,W,H);for(const [x,y,r,a] of L){const [X,Y]=R(x,y),rr=r*S*(1+.05*Math.sin(v*23+x));mc.globalAlpha=cl(a);mc.drawImage(alone('0,0,0'),(X-rr)/4,(Y-rr)/4,rr/2,rr/2)}
 lc.globalCompositeOperation='copy';fondo(cald,1,lc,.5);lc.globalCompositeOperation='destination-in';lc.imageSmoothingEnabled=true;lc.drawImage(mask,0,0,W/2,H/2);c.globalAlpha=1;c.drawImage(lit,0,0,W,H);
 // finestre
 for(const [i,[x,y,w,h,t0]] of FIN.entries()){const a=t0<0?mix(.55,1,n):cl((v-t0)/.16);if(a<=0)continue;const [X,Y]=R(x,y);if(X<-60||X>W+60)continue;const p=t0>0?Math.exp(-Math.max(0,v-t0)*5):0;c.globalAlpha=a;c.fillStyle=p>.4?'#fff3c8':'#ffcf6b';c.fillRect(X,Y,w*S*.85,h*S*.85);c.globalAlpha=1;luce(X+w*S*.4,Y+h*S*.4,(19+26*p)*S,a*(.5+.5*p),'255,176,84')}
 const K=S/2.62;
 // fuochi a terra
 for(const [j,[,t1,,,x,y]] of PALLE.entries()){if(v<t1)continue;const a=cl((9.2-v)/1.2);const [X,Y]=R(x,y);c.globalAlpha=a;for(let i=0;i<5;i++)fiamma(X+(i-2)*34*K+hs(i+j)*14,Y+(i%2)*12*K,(6+hs(i*3+j)*4)*K*cl((v-t1)/.15),v+i,i+j);c.globalAlpha=1;luce(X,Y-20,240*K,a*(.45+.06*Math.sin(v*21)));for(let i=0;i<9;i++){const q=(v*.45+hs(i+j*9))%1;quad(X+Math.sin(q*5+i)*26*K+(hs(i*7)-.5)*90*K,Y-q*330*K,(26*q+9)*K,a*.34*(1-q),'#2b2436')}}
 // difensori
 for(const [tp,d0,d1,t0,tm,px] of DF){if(v<t0)continue;const r=v-t0,f=cl(r/.4),cad=(1-f*f)*1300,m=cl((v-tm)/.44),d=mix(d0,d1,io(m)),[x,y]=via(d),[X,Y]=R(x,y);let alto=cad+Math.sin(m*Math.PI)*70*K,sq=r>.4&&r<.62?1-.3*Math.sin((r-.4)/.22*Math.PI):m>=1&&v-tm<.64?1-.22*Math.sin((v-tm-.44)/.2*Math.PI):1+.015*Math.sin(v*6+px),dx=0,rot=0;
  if(tp==='lanciere'){const a=(v-5.48)/.24;if(a>0&&a<1)dx=16*a;else if(v>=5.72&&v<6.1)dx=-62*Math.sin((v-5.72)/.38*Math.PI),rot=-.16*Math.sin((v-5.72)/.38*Math.PI)}
  if(v>6.45&&v<8)alto+=Math.abs(Math.sin((v-6.45)*7+px))*34*K*cl(8-v);
  polvere(X,Y,v-t0-.4,16,.5,120*K,px);polvere(X,Y,v-tm-.44,12,.4,90*K,px+4);uom(tp,X+dx*K,Y,px*K,{sp:-1,alto,sq,rot})}
 // nemici, dal piu lontano
 for(const g of gente){const [X,Y]=R(g.x,g.y);if(X<-260||X>W+260)continue;let al=1,rot=0,b=0,alto=g.alto*K,px=g.px*K,XX=X;if(g.i===1&&v>=6.13){const r=v-6.13;b=cl(1-r/.12);alto+=Math.sin(cl(r/.6)*Math.PI)*120*K;XX-=r*210*K;rot=-r*3;al=cl((.77-r)/.25)}
  if(g.alto<2.2&&v<4.95)polvere(X-30*K,Y,.06,5,.4,60*K,g.i);uom(g.tp,XX,Y,px,{sp:g.sp,alto,sq:g.sq,rot,al,bianco:b});
  if(g.torc&&al>.9){const tx=XX+g.sp*54*K,ty=Y-alto-150*K,k=8*K;c.fillStyle='#4a2a16';c.fillRect(tx-k*.7,ty-k,k*1.4,k*6);fiamma(tx,ty,k,v,g.i);luce(tx,ty-k*2,k*15,.62+.08*Math.sin(v*27+g.i))}
  if(g.tp==='nero'){luce(XX-px,Y-alto-px*8,px*4,.5,'255,190,40')}}
 // la barricata
 {const r=v-4.45;if(r>0){const [X,Y]=R(762,642),f=cl(r/.42),alto=(1-f*f)*1500,sq=r>.42&&r<.66?1-.28*Math.sin((r-.42)/.24*Math.PI):1,ur=v>5.2&&v<5.5?Math.sin((v-5.2)*60)*7*cl((5.5-v)/.3):0;polvere(X,Y,v-4.87,40,.75,300*K,21);
  scoppio(X-14*K,Y-74*K,v-5.72,K);uom('barricata',X+ur*K,Y+4,21*K,{alto,sq,rot:f<1?(1-f)*.7:-.05});scoppio(X-60*K,Y-54*K,v-5.3,K*.34,1);assi(X,Y-60*K,v-5.72,13,560*K,3);assi(X,Y-40*K,v-4.87,5,330*K,8)}}
 // freccia
 {const q=(v-5.86)/.27;if(q>0&&q<1){const [x,y]=via(DF[1][2]),a=R(x-8,y-26),f=gente.find(g=>g.i===1),b=f?R(f.x,f.y-26):a,X=mix(a[0],b[0],q),Y=mix(a[1],b[1],q)-Math.sin(q*Math.PI)*60*K,an=Math.atan2(b[1]-a[1]-Math.cos(q*Math.PI)*180*K,b[0]-a[0]);c.save();c.translate(X,Y);c.rotate(an+Math.PI);const g=c.createLinearGradient(0,0,230,0);g.addColorStop(0,'#ffe2a0');g.addColorStop(1,'rgba(255,200,120,0)');c.fillStyle=g;c.fillRect(0,-5,230,10);c.fillStyle='#4a2a14';c.fillRect(-8,-4,62,8);c.fillStyle='#e8ecf4';c.fillRect(-28,-9,20,18);c.restore();luce(X,Y,90,.7)}const f=gente.find(g=>g.i===1);if(f){const [X,Y]=R(f.x,f.y-24);scoppio(X,Y,v-6.13,K*.42,2)}}
 // palle di fuoco delle catapulte
 for(const [j,[t0,t1,x0,y0,x1,y1,alt]] of PALLE.entries()){const q=(v-t0)/(t1-t0);if(q>=0&&q<1){for(let i=16;i>=0;i--){const p=q-i*.016;if(p<0)continue;const [X,Y]=R(mix(x0,x1,p),mix(y0,y1,p)-Math.sin(p*Math.PI)*alt*.55),z=mix(270,70,p)*(1-i/19)*K;if(i===0){luce(X,Y,z*3.4,.95);palla(X,Y,z*1.15,v)}else quad(X+(hs(i+Math.floor(v*30))-.5)*z*.5,Y+(hs(i*3+Math.floor(v*30))-.5)*z*.5,z*.8,.85*(1-i/17),['#ff8a1f','#e0391f','#ffb53a','#7a3a30'][i%4])}}
  const r=v-t1;if(r>=0){const [X,Y]=R(x1,y1);polvere(X,Y,r,38,.8,(j?230:330)*K,j*50+5);scoppio(X,Y-30*K,r,K*(j?1:1.45),j);if(r<.9)for(let i=0;i<22;i++){const a=-3+hs(i+j*31)*2.9,vv=(260+hs(i*3)*560)*K;quad(X+Math.cos(a)*vv*r,Y+Math.sin(a)*vv*r*1.3+900*K*r*r,(20-14*r)*K,1-r/.9,['#ffd23f','#ff8a1f','#e0391f'][i%3])}}}
 // il guastatore vola verso la camera
 {const r=v-5.72;if(r>=0&&r<1.15){const [bx,by]=R(748,640),q=r<.12?r*1.6:r<.5?.192+(r-.12)*.62:.4276+(r-.5)*1.9,z=mix(18,30,cl(q*2))*K*(q>.42?1+Math.pow((q-.42)*2.6,2):1),X=mix(bx,150,Math.min(q*1.35,1.5)),Y=by-60*K-Math.sin(cl(q*1.1)*Math.PI*.8)*430+Math.pow(Math.max(0,q-.42),2)*4600;for(let i=1;i<20;i++){const p=q-i*.02;if(p<0)break;const x=mix(bx,150,Math.min(p*1.35,1.5)),y=by-60*K-Math.sin(cl(p*1.1)*Math.PI*.8)*430-z*4;quad(x+(hs(i)-.5)*60,y+(hs(i*3)-.5)*60,(30-i)*K,.8*(1-i/20),['#fff0c0','#ffc24a','#ff8a2a','#a98a78'][i%4])}uom('guastatore',X,Y,z,{rot:-.3-q*3.1,omb:0,bianco:cl(1-r/.1)})}}
 // lampo del colpo
 for(const [t,a] of [[.46,.2],[5.72,.26]]){const r=v-t;if(r>=0&&r<.12){c.fillStyle=`rgba(255,236,190,${a*(1-r/.12)})`;c.fillRect(0,0,W,H)}}
 for(let i=0;i<44;i++){const q=(v*(.05+hs(i)*.09)+hs(i*3))%1,x=(hs(i*7)+Math.sin(v*.8+i)*.03)*W,y=H*(1.02-q*.85);quad(x,y,5+hs(i*5)*9,(.35+hs(i*9)*.6)*Math.sin(q*Math.PI),i%2?'#ff9a2a':'#ffd98a')}
 const g=c.createLinearGradient(0,1400,0,H);g.addColorStop(0,'rgba(18,20,56,0)');g.addColorStop(1,'rgba(16,18,50,.72)');c.fillStyle=g;c.fillRect(0,1400,W,520)}
function mattina(v){vista(spl(C2,v),99+v);fondo(alba,1);const [sx,sy]=R(930,150);luce(sx,sy,1100,.26,'255,190,120');luce(sx,sy,380,.4,'255,226,170');
 const K=S/2.62;for(const [i,[tp,d,t0]] of [['arciere',CUM[9]+16,13.75],['lanciere',CUM[8]-6,13.9],['carpentiere',CUM[7]-14,14.05]].entries()){const r=v-t0;if(r<0)continue;const [x,y]=via(d),[X,Y]=R(x,y),f=cl(r/.36),sq=r>.36&&r<.58?1-.28*Math.sin((r-.36)/.22*Math.PI):1,salto=r>.7?Math.abs(Math.sin((v-i*.09)*5.6))*46*K:0;polvere(X,Y,r-.36,14,.45,110*K,i*9);uom(tp,X,Y,19*K,{sp:-1,alto:(1-f*f)*900+salto,sq,rim:'#fff'})}
 {const [X,Y]=R(762,642);uom('barricata',X-150*K,Y+72*K,20*K,{rim:'#fff',rot:-.05})}
 // il falco attraversa la valle
 {const q=(v-13.5)/3.4,X=mix(-160,1240,q),Y=mix(900,760,q)+Math.sin(v*2.2)*26,a=Math.sin(v*9);uom('falco',X,Y,11,{rim:'#fff',omb:0,sq:1+a*.16,rot:-.12})}
 for(let i=0;i<30;i++){const q=(v*(.04+hs(i)*.05)+hs(i*3))%1;quad(hs(i*7)*W+Math.sin(v+i)*30,H*(1.02-q),5+hs(i*5)*8,.55*Math.sin(q*Math.PI),'#fff3da')}}
// ---- passaggio a quadretti che si allargano dal centro
const quadretti=(p,cx,cy,dis)=>{const Z=54,m=1500;c.save();c.beginPath();const bordo=[];for(let y=0;y<H;y+=Z)for(let x=0;x<W;x+=Z){const d=Math.hypot(x+Z/2-cx,(y+Z/2-cy)*.85)/m,s=cl((p*1.35-d)/.28);if(s<=0)continue;const g=Z*Math.min(1,s*1.02),o=(Z-g)/2;if(s<1)bordo.push([x+o,y+o,g,s]);c.rect(x+o,y+o,g+.5,g+.5)}const b=bordo;c.clip();dis();c.restore();for(const [x,y,g,s] of b){c.globalAlpha=(1-s)*.9;c.fillStyle='#ffd98a';c.fillRect(x,y,g,g)}c.globalAlpha=1};
// ---- la luce che corre nelle strade: ogni via si accende quando la luce arriva al suo incrocio
const VIE=(()=>{const P=window.__vie.map(w=>w.map(p=>T.P(...p))),key=p=>Math.round(p[0]/3)+','+Math.round(p[1]/3),G={},E=[];const visti=new Set();for(const p of P){const a=key(p[0]),b=key(p[p.length-1]),id=[a,b].sort().join('|');if(visti.has(id))continue;visti.add(id);let l=[0];for(let i=1;i<p.length;i++)l.push(l[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));const e={p,l,L:l[l.length-1],a,b};E.push(e);(G[a]=G[a]||{p:p[0],e:[]}).e.push(e);(G[b]=G[b]||{p:p[p.length-1],e:[]}).e.push(e)}
 for(const k in G)G[k].d=1e9;const s=Object.keys(G).sort((x,y)=>G[y].p[1]-G[x].p[1])[0];G[s].d=0;const Q2=new Set(Object.keys(G));while(Q2.size){let k=null;for(const x of Q2)if(k===null||G[x].d<G[k].d)k=x;Q2.delete(k);if(G[k].d>1e8)continue;for(const e of G[k].e){const o=e.a===k?e.b:e.a;if(G[k].d+e.L<G[o].d)G[o].d=G[k].d+e.L}}
 // le vie staccate partono dal punto acceso piu vicino
 for(const k in G)if(G[k].d>1e8){let m=1e9;for(const o in G)if(G[o].d<1e8)m=Math.min(m,G[o].d+Math.hypot(G[o].p[0]-G[k].p[0],G[o].p[1]-G[k].p[1]));G[k].d2=m}for(const k in G)if(G[k].d2)G[k].d=G[k].d2;window.__graf=[s,G[s].p,Math.max(...Object.values(G).map(g=>g.d)),Object.values(G).filter(g=>g.d2).length];return {E,G}})();
const pezzo=(e,a,b)=>{const o=[];const at=d=>{let i=1;while(i<e.l.length-1&&d>e.l[i])i++;const q=cl((d-e.l[i-1])/Math.max(.01,e.l[i]-e.l[i-1]));return [mix(e.p[i-1][0],e.p[i][0],q),mix(e.p[i-1][1],e.p[i][1],q)]};o.push(at(a));e.l.forEach((d,i)=>{if(d>a&&d<b)o.push(e.p[i])});o.push(at(b));return o};
const g4=mk(W/4,H/4),gq=g4.getContext('2d'),mW=mk(W/2,H/2),wq=mW.getContext('2d');
const fronte=v=>{const x=v-9.98;return x<=0?0:185+230*x+150*x*x};
const segn=mk(540,960),sg=segn.getContext('2d',{willReadFrequently:true}),lin=mk(W,H),ln=lin.getContext('2d');
const mappa=v=>{const m=window.MAPPA(v,2);sg.globalCompositeOperation='copy';sg.imageSmoothingEnabled=false;sg.drawImage(m,0,0,540,960);sg.globalCompositeOperation='difference';sg.drawImage(window.__vuota,0,0,540,960);{const d=sg.getImageData(0,0,540,960),a=d.data;for(let i=0;i<a.length;i+=4)a[i+3]=a[i]+a[i+1]+a[i+2]>24?255:0;sg.putImageData(d,0,0)}
 const k=window.__k,D=fronte(v),Z=k[2]*2,px=p=>[540+(p[0]-k[0])*Z,960+(p[1]-k[1])*Z];
 const buio=mix(1,.1,io((v-11.5)/.45)),vivo=mix(1,.3,io((v-11.5)/.4));c.save();c.imageSmoothingEnabled=false;c.drawImage(m,0,0);c.restore();c.save();c.globalCompositeOperation='multiply';c.globalAlpha=buio;const nn=c.createLinearGradient(0,0,0,H);nn.addColorStop(0,'#5854a6');nn.addColorStop(1,'#4a5cae');c.fillStyle=nn;c.fillRect(0,0,W,H);c.restore();
 const acc=[],teste=[];for(const e of VIE.E){const da=D-VIE.G[e.a].d,db=D-VIE.G[e.b].d;if(da<=0&&db<=0)continue;const a=cl(da,0,e.L),b=cl(db,0,e.L);if(a+b>=e.L)acc.push(e.p.map(px));else{if(a>0){const w=pezzo(e,0,a).map(px);acc.push(w);teste.push(w[w.length-1])}if(b>0){const w=pezzo(e,e.L-b,e.L).map(px);acc.push(w);teste.push(w[0])}}}
 const tr=(q,w,kk)=>{q.beginPath();w.forEach((p,i)=>i?q.lineTo(p[0]*kk,p[1]*kk):q.moveTo(p[0]*kk,p[1]*kk));q.stroke()};
 // le case vicine alla luce tornano ai loro colori
 gq.setTransform(1,0,0,1,0,0);gq.clearRect(0,0,270,480);gq.filter='blur('+(2.6*k[2]).toFixed(1)+'px)';gq.lineCap=gq.lineJoin='round';gq.strokeStyle='#000';gq.lineWidth=8.5*k[2];for(const w of acc)tr(gq,w,.25);gq.filter='none';
 wq.globalCompositeOperation='copy';wq.drawImage(m,0,0,540,960);wq.globalCompositeOperation='multiply';wq.fillStyle='#ffdca0';wq.fillRect(0,0,540,960);wq.globalCompositeOperation='destination-in';wq.drawImage(g4,0,0,540,960);c.save();c.imageSmoothingEnabled=true;c.globalAlpha=mix(.45,1,cl((vivo-.3)/.7));c.drawImage(mW,0,0,W,H);c.globalCompositeOperation='lighter';c.globalAlpha=.3*cl((vivo-.3)/.7);c.drawImage(mW,0,0,W,H);c.restore();
 // la strada accesa
 ln.clearRect(0,0,W,H);ln.lineCap=ln.lineJoin='round';for(const [lw,col,al] of [[7.5,'#ff9a1f',.35],[3.9,'#ffc23a',.95],[1.7,'#fffbe2',1]]){ln.strokeStyle=col;ln.globalAlpha=al*vivo;ln.lineWidth=lw*k[2];for(const w of acc)tr(ln,w,1)}ln.globalAlpha=1;ln.globalCompositeOperation='destination-out';ln.imageSmoothingEnabled=false;ln.drawImage(segn,0,0,W,H);ln.globalCompositeOperation='source-over';c.drawImage(lin,0,0);
 for(const g in VIE.G){const n=VIE.G[g],r=(D-n.d)/480;if(r<0||r>.4)continue;const [x,y]=px(n.p),q=r/.4;c.save();c.globalAlpha=(1-q)*.9;c.strokeStyle='#fff2b8';c.lineWidth=(1-q)*5*k[2]+1;c.beginPath();c.ellipse(x,y,(3+out(q)*17)*k[2],(3+out(q)*17)*k[2]*.6,0,0,7);c.stroke();c.restore()}
 for(const [i,[x,y]] of teste.entries()){luce(x,y,34*k[2],.95,'255,196,90');luce(x,y,12*k[2],1,'255,250,220');for(let j=0;j<8;j++){const f=Math.floor(v*30),a=hs(j*3+i*11+f)*6.28,d=(3+hs(j+f*7+i)*15)*k[2];quad(x+Math.cos(a)*d,y+Math.sin(a)*d*.8,(1.2+hs(j*9+f)*1.9)*k[2],.9,j%2?'#ffe27a':'#ffae34')}}
 };
// ---- la luce che parte sulla strada vera della foto
const strada=v=>{const q=(v-9.3)/.72;if(q<=0)return null;const D1=BAR+130,d0=445,d=mix(d0,D1,Math.pow(cl(q),1.2)),w=[];for(let x=d0;x<d;x+=9)w.push(R(...via(x)));w.push(R(...via(d)));const h=w[w.length-1];c.save();c.lineCap=c.lineJoin='round';for(const [lw,col,al] of [[34,'#ff9a1f',.3],[18,'#ffc23a',.92],[8,'#fffbe2',1]]){c.globalAlpha=al;c.strokeStyle=col;c.lineWidth=lw*S/2;c.beginPath();w.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.stroke()}c.restore();for(let i=0;i<w.length;i+=5)luce(w[i][0],w[i][1],150,.16,'255,170,70');luce(h[0],h[1],270,.95,'255,196,90');luce(h[0],h[1],90,1,'255,250,220');for(let j=0;j<12;j++){const f=Math.floor(v*30),a=hs(j*3+f)*6.28,e=20+hs(j+f*7)*110;quad(h[0]+Math.cos(a)*e,h[1]+Math.sin(a)*e*.8,8+hs(j*9+f)*12,.9,j%2?'#ffe27a':'#ffae34')}return h};
window.FOTOGRAMMA=(v,q)=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';const A=9.94,B=10.42,E=12.86,F=13.55;
 if(!q){if(v<F)window.MAPPA(v,0);return 0}
 let hh=null;if(v<B){assedio(v);hh=strada(v)}if(v>=A&&v<F){if(v<B)quadretti((v-A)/(B-A),hh[0],hh[1],()=>mappa(v));else mappa(v)}else if(v<F)window.MAPPA(v,0);
 if(v>=E){if(v<F)quadretti((v-E)/(F-E),540,1010,()=>mattina(v));else mattina(v)}
 const vg=c.createLinearGradient(0,0,0,720);vg.addColorStop(0,`rgba(12,12,40,${v>F?.3:.5})`);vg.addColorStop(1,'rgba(12,12,40,0)');c.fillStyle=vg;c.fillRect(0,0,W,720);
 scr(v,0,1.36,[['ATTACCANO',172,-20],['IL MIO PAESE!',150,138]]);scr(v,1.6,3.35,[['DIFENDILO!',186,0]]);scr(v,3.7,4.42,[['SPOSTA I SOLDATI',128,0]]);scr(v,4.66,5.52,[['CHIUDI LE STRADE',128,0]]);scr(v,5.66,6.9,[['NON PASSANO!',168,0]]);
 scr(v,8.35,9.98,[['SMERILLO',204,0,1]],{rot:0,y:340});scr(v,9.2,9.98,[['nelle Marche',92,0]],{rot:0,y:498});scr(v,10.36,11.5,[['STRADE VERE',172,0]]);
 scr(v,11.75,13.3,[['VIENI A',120,-30],['DIFENDERLO',160,108]]);scr(v,13.8,15.22,[['E A VEDERLO',118,-30],['DAL VIVO',160,108]]);
 if(v>15.4){const e=back((v-15.4)/.34),s=mix(1.35,1,e),w=880*s,h=w*logo.height/logo.width;c.save();c.globalAlpha=cl((v-15.4)/.12);c.imageSmoothingEnabled=true;c.drawImage(logo,(W-w)/2,390-h/2,w,h);c.restore()}
 return cv.toDataURL('image/jpeg',q)}};
