const fs=require('fs');const {chromium}=require('playwright');
module.exports=async()=>{
let src=fs.readFileSync('/home/claude/difendi-smerillo/beta/index.html','utf8');
const R=(a,b)=>{if(src.split(a).length!==2)throw 'hook '+a.slice(0,50)+' '+src.split(a).length;src=src.replace(a,()=>b)};
R("  else { const N = NODI[u.nodo]; e = N.e; n = N.n; z = N.z; }","  else { const W_ = window.__W && window.__W[u.id]; if (W_ && VIA[W_.da+'|'+W_.a]){ const q = lungoVia(W_.da, W_.a, W_.q); e = q.e; n = q.n; z = q.z; saltello = Math.abs(Math.sin(W_.f*Math.PI))*4.5; } else { const N = NODI[u.nodo]; e = N.e; n = N.n; z = N.z; } }");
R("function etichetta(x, y, s, col","function etichetta(x, y, s, col_, ...r_){ if (window.__film) return; return etichetta0(x, y, s, col_, ...r_); }\nfunction etichetta0(x, y, s, col");
R("function limitaCam(){ ","function limitaCam(){ if (window.__film) return; ");
R("function fitCam(){","function fitCam(){ if (window.__film) return;");
R("function frame(T, dt){","function frame(T, dt){ if (window.__film && !window.__passo) return;");
R("function render(T = performance.now()/1000){","function render(T = performance.now()/1000){ if (window.__film && !window.__passo) return;");
const k='function carte(){ const tb';
R(k,`window.__T={IMG,BI:BIANCHI,get S(){return S},set S(x){S=x},get NODI(){return NODI},get VIA(){return VIA},get ARCHI(){return ARCHI},get META(){return META},P,M:MISSIONI,gioca:i=>{provenienza='missioni';gioca_(i)},cvt,POS,COLP,REAZ,get fx(){return fx},pushfx:f=>fx.push(f),scintille,reagisci,g,scr,get SW(){return SW},
 pulisci(){attivo=true;V=null;prev=[];coda=[];ev=null;fx=[];sel=null;FANT=[];piazza=null;tempoMax=0;guida=-1;PROVA=null;PUNTA_N=null;modoC=false},
 sel(id){sel=id?{k:'dif',id}:null},
 misura(w,h){SW=w;SH=h;dpr=2;cvt.width=w*2;cvt.height=h*2},
 cam(x,y,s){sc=s;camX=x;camY=y;ox=SW/2-x*s;oy=SH/2-y*s},
 passo(T,dt,cam){window.__passo=1;this.cam(...cam);for(const f of fx){f.t+=dt;if(f.t<0)continue;if(f.k==='p'){f.x+=f.dx*dt;f.y+=f.dy*dt;f.dy+=160*dt}else if(f.k==='f'){f.x+=f.dx*dt;f.y+=f.dy*dt;f.dx*=.92;f.dy*=.92}}fx=fx.filter(f=>f.t<(f.k==='t'?1.1:f.k==='g'?.9:f.k==='proj'?f.d:f.k==='ring'?.35:.7));render(T);window.__passo=0}};\n`+k);
R("const sbloccoRT =","let sbloccoRT =");
R("let last = performance.now(), T = 0;","window.__rt=q=>eval(q);\nlet last = performance.now(), T = 0;");
R("function loop(now){ requestAnimationFrame(loop);","function loop(now){ requestAnimationFrame(loop); if (window.__ferma) return;");
const b=await chromium.launch({args:['--force-color-profile=srgb']});const ctx=await b.newContext({viewport:{width:540,height:960},deviceScaleFactor:2,hasTouch:true,isMobile:true});
await ctx.route('**/rpc/**',r=>r.fulfill({status:200,body:'null'}));await ctx.route('**/beta/index.html',r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:src}));
const LS=JSON.parse(fs.readFileSync('/tmp/claude-0/aud/ls_tel.json'));const m={};for(let i=1;i<=20;i++)m['m'+i]={stelle:2,turni:5};LS['difendi-smerillo-missioni']=JSON.stringify(m);LS['difendi-smerillo-server']='no';
await ctx.addInitScript(ls=>{for(const k in ls)if(localStorage.getItem(k)===null)localStorage.setItem(k,ls[k])},LS);
const p=await ctx.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',c=>c.type()==='log'&&console.log(c.text()));
await p.goto('http://localhost:8770/beta/index.html');await p.waitForTimeout(6000);
return {b,p}};
