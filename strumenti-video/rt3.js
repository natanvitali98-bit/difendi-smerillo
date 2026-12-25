const fs=require('fs');(async()=>{const {b,p}=await require('./base_rt.js')();
await p.evaluate(()=>{const r=__rt;r("document.querySelector('#title').hidden=true");r("CMIS=1");r("nuovaPartita('normale')")});await p.waitForTimeout(1500);
const o=await p.evaluate(async()=>{const r=__rt,RIS={};window.__ferma=1;await document.fonts.load('100px "Lilita One"');window.__OLDL=1;
r("sbloccoRT=()=>true");
r(`window.__s={
 cam(x,y,s){const [X,Y]=P(x,y,alt(x,y));dpr=2;SW=540;SH=960;cv.width=1080;cv.height=1920;scale=s;camX=X;camY=Y;ox=SW/2-X*s;oy=SH/2-Y*s},
 metti(t,e,n,l,sp){S.castagne=9999;const k=S.luoghi.length;const ok=piazzaDifesa(t,e,n);const L=S.luoghi[S.luoghi.length-1];if(ok&&L&&l)for(let i=1;i<l;i++){L.lvl++;}if(L){L.popT=0}return [ok,S.luoghi.length]},
 via(v,ids,dist){const V=VIEZ[v];let D=0,seg=[];for(let i=1;i<V.length;i++){const L=Math.hypot(V[i][0]-V[i-1][0],V[i][1]-V[i-1][1]);seg.push([D,L]);D+=L}ids.forEach(([id,d,lat])=>{let i=seg.findIndex(q=>d<q[0]+q[1]);if(i<0)i=seg.length-1;const q=(d-seg[i][0])/seg[i][1],a=V[i],b2=V[i+1];genera(id,{via:v,e:a[0]+(b2[0]-a[0])*q,n:a[1]+(b2[1]-a[1])*q,z:a[2]+(b2[2]-a[2])*q,seg:i+1,prog:q})})},
 gira(t){for(let i=0;i<t*60;i++){T+=1/60;update(1/60)}},
 foto(){S.sel=null;S.banner=null;draw(T);return cv.toDataURL('image/jpeg',.92)}}`);
r("postoDaDifendere=()=>{};ingressiNemici=()=>{}");const out=[];const m=(...a)=>out.push(__s.metti(...a));
const L=r("(()=>{const V=VIEZ[1];let D=0;const o=[];for(let i=0;i<V.length;i++){if(i)D+=Math.hypot(V[i][0]-V[i-1][0],V[i][1]-V[i-1][1]);o.push([V[i][0],V[i][1],+D.toFixed(0)])}return JSON.stringify(o)})()");
const tot=JSON.parse(L).pop()[2];
const testo=(righe,y,k,vel=.55)=>{r("window.__cv=cv");const c=window.__cv.getContext('2d');c.save();c.setTransform(1,0,0,1,0,0);const g=c.createLinearGradient(0,0,0,760);g.addColorStop(0,`rgba(12,12,44,${vel})`);g.addColorStop(1,'rgba(12,12,44,0)');c.fillStyle=g;c.fillRect(0,0,1080,760);c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';righe.forEach(([s,z,col],i)=>{c.font=z+'px "Lilita One"';while(c.measureText(s).width>920){z-=3;c.font=z+'px "Lilita One"'}const Y=y+i*k;c.strokeStyle='#141a36';c.lineWidth=z*.25;c.strokeText(s,540,Y+z*.08);c.strokeText(s,540,Y);c.fillStyle=col||'#fff';c.fillText(s,540,Y)});c.restore();return window.__cv.toDataURL('image/jpeg',.92)};
const att=()=>r("S.inCorso=true;S.vieAttive=[1];S.multVita=2.6;S.multVel=1;S.prossima=null;S.ondata=5;S.coda=[];S.timer=1e9;S.banner=null");
const tp=['mazzamurello','fante_fantasma','cavaliere','mazzamurello','portabandiera','fante_fantasma','cinghiale_ombra','mazzamurello','gatto_mammone'];
const folla=(n,d0,pas)=>{const ids=[];for(let i=0;i<n;i++)ids.push([tp[i%9],d0+i*pas]);__s.via(1,ids)};
att();folla(30,tot-108,3.4);r("S.nemici.forEach((x,i)=>{x.e+=(i%3-1)*3.6})");__s.cam(25,62,5.2);__s.foto();RIS.a=testo([['ARRIVANO',210]],360,0);
r("S.nemici=[]");folla(18,tot-140,4);m('vedetta',10,56,3);m('piazza',44,60,3);m('mangano',5,80,4);m('campanile',42,107,2);r("S.fx=[];S.monete=[]");__s.cam(24,80,4);__s.foto();RIS.b=testo([['PAGHI IN',130],['CASTAGNE',190,'#ffc93a']],320,165);
r("S.nemici=[]");folla(30,tot-118,3.5);r("S.fx=[]");__s.gira(.3);r("frana(26,66)");__s.gira(.12);__s.cam(24,76,4.2);__s.foto();RIS.c=testo([['FRANA!',240]],360,0);
r("S.nemici=[];S.fx=[];S.part=[];S.multVita=9");__s.via(1,[['ombra_del_lago',tot-40],['fante_fantasma',tot-18],['fante_fantasma',tot-24],['corvo_nebbia',tot-60],['fante_fantasma',tot-84],['fante_fantasma',tot-92]]);__s.gira(.05);__s.cam(25,70,4.8);__s.foto();RIS.d=testo([['RE DELLA',130],['NEBBIA',210,'#d9b8ff']],320,175);
RIS.log=JSON.stringify([out,L,r("S.nemici.length")]);return RIS});
console.log(o.log);for(const k of 'abcd')fs.writeFileSync('rt_'+k+'.jpg',Buffer.from(o[k].split(',')[1],'base64'));await b.close()})()
