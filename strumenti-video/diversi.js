const fs=require('fs');(async()=>{const {b,p}=await require('./base.js')();
const oo=await p.evaluate(async()=>{const T=__T,RIS={};await document.fonts.load('100px "Lilita One"');const hs=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};const mk=(w,h)=>{const a=document.createElement('canvas');a.width=w;a.height=h;return a};let cv,c,W=1080,H;
const nuovo=h=>{H=h;cv=mk(W,H);c=cv.getContext('2d');c.imageSmoothingEnabled=false};
const tin=(im,col)=>{const a=mk(im.width,im.height),q=a.getContext('2d');q.drawImage(im,0,0);q.globalCompositeOperation='source-in';q.fillStyle=col;q.fillRect(0,0,a.width,a.height);return a};
const uom=(tp,X,Y,k,{sp=1,rot=0,rim='#fff',omb=[10,14]}={})=>{const im=T.IMG[tp],w=im.width*k,h=im.height*k,bi=tin(T.BI[tp],rim);c.save();if(omb){c.save();c.translate(X+omb[0],Y+omb[1]);c.rotate(rot);c.scale(sp,1);c.globalAlpha=.3;c.drawImage(tin(T.BI[tp],'#200808'),-w/2,-h/2,w,h);c.restore()}c.translate(X,Y);c.rotate(rot);c.scale(sp,1);const o=k*.45;for(const [a,b] of [[-o,0],[o,0],[0,-o],[0,o]])c.drawImage(bi,-w/2+a,-h/2+b,w,h);c.drawImage(im,-w/2,-h/2,w,h);c.restore()};
const t=(s,x,y,k,col='#fff',max=960)=>{c.save();c.translate(x,y);c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.font=k+'px "Lilita One"';while(c.measureText(s).width>max){k-=3;c.font=k+'px "Lilita One"'}c.strokeStyle='#141a36';c.lineWidth=k*.24;c.strokeText(s,0,k*.08);c.strokeText(s,0,0);c.fillStyle=col;c.fillText(s,0,0);c.restore()};
const z=(X,Y,k)=>{for(const m of [1,0])['zzzzz','...z.','..z..','.z...','zzzzz'].forEach((r,j)=>[...r].forEach((q,i)=>{if(q==='.')return;const g=m?k*.45:0;c.fillStyle=m?'#141a36':'#fff';c.fillRect(X+i*k-g,Y+j*k-g,k+2*g+.5,k+2*g+.5)}))};
// A: la tavola vista dall'alto
nuovo(1920);{const Q=120;for(let y=0;y<H/Q;y++)for(let x=0;x<W/Q;x++){const s=(x%2)+(y%2);c.fillStyle=['#fbf3e6','#e4675c','#c23a34'][s];c.fillRect(x*Q,y*Q,Q,Q)}for(let i=0;i<5200;i++){c.fillStyle=i%2?'rgba(255,255,255,.07)':'rgba(70,0,0,.06)';c.fillRect(Math.floor(hs(i)*180)*6,Math.floor(hs(i*3+1)*320)*6,6,6)}
const k=15,NX=52,NY=48,x0=540-NX*k/2,y0=930-NY*k/2;c.fillStyle='rgba(60,0,0,.32)';c.fillRect(x0+22,y0+34,NX*k,NY*k);
const R=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x0+x*k,y0+y*k,w*k,h*k)};
for(const s of [-5,NX]){R(s,17,5,14,'#20253c');R(s+(s<0?1:0),18,4,12,'#aab2c6');R(s+(s<0?2:0),20.5,3,7,'#7a4038')}
R(0,0,NX,NY,'#20253c');R(1,1,NX-2,NY-2,'#c3cadb');R(1,NY-3,NX-2,2,'#8b93ab');R(3,3,NX-6,NY-6,'#5a2018');
for(let y=4;y<NY-4;y++)for(let x=4;x<NX-4;x++){const n=Math.sin(x*.42+Math.sin(y*.3)*1.6)+Math.sin(y*.5+x*.13)+hs(x*3+y*71)*1.1;let col=n>1.75?'#fff0c0':n>1.05?'#ffd76e':n>.2?'#f2a63c':n>-.7?'#dd6f2c':'#b8381f';const b=x<6||y<6||x>NX-7||y>NY-7;if(b&&hs(x*7+y*3)<.55)col='#7e2f18';R(x,y,1.04,1.04,col)}
for(const x of [19,33])for(let y=4;y<NY-4;y++)R(x,y,1,1.04,'#8a2c17');for(const y of [17,31])for(let x=4;x<NX-4;x++)R(x,y,1.04,1,'#8a2c17');
R(34,32,14,12,'#4a1a14');for(let i=0;i<34;i++)R(34+Math.floor(hs(i)*14),32+Math.floor(hs(i*5)*12),1,1,['#b8381f','#f2a63c','#7e2f18'][i%3]);
for(const [bx,by] of [[26,24],[11,38],[41,10]])['..gg..','.gGgg.','gggGgg','.ggGg.','...g..'].forEach((r,j)=>[...r].forEach((q,i)=>q!=='.'&&R(bx+i-3,by+j-2,1.04,1.04,q==='G'?'#8fd06a':'#3b8f3f')));
uom('nero',x0+11.5*k,y0+10.5*k,15,{rot:-1.35});uom('fante',x0+41*k,y0+24.5*k,14,{rot:1.5});uom('lanciere',x0+11.5*k,y0+25*k,14,{rot:1.35});uom('guastatore',x0+41*k,y0+38.5*k,14,{rot:.35});
uom('arciere',215,1455,17,{rot:-1.2,sp:-1});
z(x0+17*k,y0-1*k,11);z(x0+22.5*k,y0-6*k,14);z(345,1345,10);z(410,1300,8);z(x0+47*k,y0+14*k,9);
const F=['w.w.w.w','w.w.w.w','w.w.w.w','w.w.w.w','wwwwwww','.wwwww.','...w...','...w...','...w...','...w...','...w...','...w...','..www..','..www..','..www..','..www..','..www..','..www..'];c.save();c.translate(800,1455);c.rotate(1.3);for(const m of [2,1,0])F.forEach((r,j)=>[...r].forEach((q,i)=>{if(q==='.')return;const u=17,g=m===1?7:0,o=m===2?14:0;c.fillStyle=m===2?'rgba(60,0,0,.3)':m?'#20253c':i<3?'#eef2fb':'#b9c2d8';c.fillRect((i-3.5)*u-g+o,(j-8.5)*u-g-o*.2,u+2*g+.5,u+2*g+.5)}));c.restore()}
t('ATTACCO RIMANDATO',540,350,150);t('TROPPI VINCISGRASSI',540,1640,128,'#ffc93a');RIS.a=cv.toDataURL('image/jpeg',.93);
// B: di qua o di la
nuovo(1350);{const P=30;const bordo=y=>Math.round((640-y*.16)/P)*P;for(let y=0;y<H;y+=P){const b=bordo(y);c.fillStyle='#2f6fe0';c.fillRect(0,y,b,P);c.fillStyle='#d9342b';c.fillRect(b,y,W-b,P);for(let x=0;x<W;x+=P){const s=x<b,q=(Math.floor((x+(s?1:-1)*y*.8)/150)%2+2)%2;if(q){c.fillStyle=s?'rgba(255,255,255,.07)':'rgba(40,0,0,.11)';c.fillRect(x,y,P,P)}}}
for(let y=0;y<H;y+=P){const b=bordo(y);c.fillStyle='#fff';c.fillRect(b-12,y,24,P);if(y&&bordo(y-P)!==b)c.fillRect(Math.min(b,bordo(y-P))-12,y-12,P+24,24)}
uom('lanciere',262,828,46,{omb:[22,26]});uom('nero',800,812,38,{omb:[22,26]});
for(const [bas,col,f] of [[1070,'#c4d6f6',.011],[1110,'#fff',.008]])for(let x=0;x<W;x+=15){const y=Math.round((bas+Math.sin(x*f)*22+Math.sin(x*f*2.7+1)*12)/15)*15;c.fillStyle=col;c.fillRect(x,y,15.5,H-y)}
const pl=(X,Y,r)=>{const k=r/6;for(let j=-6;j<=6;j++)for(let i=-6;i<=6;i++){const d=Math.hypot(i,j);if(d>6.4)continue;c.fillStyle=d>5.5?'#20305c':i+j>4?'#a9c0ec':i+j>1?'#dbe6fb':'#fff';c.fillRect(X+i*k-k/2,Y+j*k-k/2,k+.6,k+.6)}};
for(let i=0;i<60;i++){const s=[6,9,12][i%3];c.fillStyle='rgba(255,255,255,.85)';c.fillRect(hs(i)*W,hs(i*3+1)*420,s,s)}
pl(588,262,128);pl(930,150,58);pl(120,250,46);for(const [x,y,s] of [[700,200,26],[752,170,18],[440,330,24],[395,380,16],[690,330,20],[430,150,20],[560,90,18],[570,410,22]]){c.fillStyle='#fff';c.fillRect(x-s/2,y-s/2,s,s)}}
t('DIFENDI',262,1215,112,'#fff');t('O ATTACCHI?',770,1215,112,'#ffc93a',560);RIS.b=cv.toDataURL('image/jpeg',.93);return RIS});
for(const k in oo)fs.writeFileSync('div_'+k+'.jpg',Buffer.from(oo[k].split(',')[1],'base64'));await b.close()})()
