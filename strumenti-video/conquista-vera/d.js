(async()=>{const h="function evento(){ const E = S.evento;";const {b,p,errs,vis,clic}=await require('./lib.js')('hd',[[h,"window.__cq=q=>eval(q);"+h]]);let k=0;const sh=async n=>p.screenshot({path:`${String(k++).padStart(2,'0')}_${n}.jpg`,type:'jpeg',quality:88});const Q=q=>p.evaluate(q=>{try{return window.__cq(q)}catch(e){return 'ERR '+e.message}},q);
let v=await vis();const m=v.find(x=>x[1].startsWith('tModi'));if(m)await clic(m[0]);await p.waitForTimeout(1200);v=await vis();const c=v.find(x=>x[1].startsWith('tCq'));await clic(c[0]);await p.waitForTimeout(2500);await sh('scelta');
for(let i=0;i<14;i++){v=await vis();const s=v.find(x=>/cqVai/.test(x[1]))||v.find(x=>/salta|ho capito|continua|avanti|inizia|ok$/i.test(x[1]));if(!s)break;console.log(s[1]);await clic(s[0]);await p.waitForTimeout(900)}
await p.waitForTimeout(3500);await sh('mappa');console.log((await vis()).map(x=>x[1]).join(' ; ').slice(0,700));
console.log(await Q("JSON.stringify({io:S.io,t:S.turno,car:S.car,fz:Object.fromEntries(Object.entries(S.fz).map(([k,v])=>[k,[v.monete,v.vivo]])),terre:Object.keys(S.terre).length,mappa:S.mappa,dif:S.dif})"));


const X=JSON.parse(require('fs').readFileSync('trad.json')).find(x=>x.g===18);await p.evaluate(x=>window.__pre=x,X.pre);
await Q("S=JSON.parse(window.__pre);S.evento=null;S.fz[S.io].monete=24;VISTA=null;aggiornaUI()");await p.waitForTimeout(1500);await sh('mappa2');
await Q("{const pp=S.patti[pk(S.io,'sanmartino')];S.evento={k:'matrimonio',d:{g:'sanmartino'}};evento()}");await p.waitForTimeout(900);await sh('proposta');v=await vis();await clic(v.find(x=>/Accetta/.test(x[1]))[0]);await p.waitForTimeout(700);await sh('festa');v=await vis();await clic(v.find(x=>/Continua/.test(x[1]))[0]);await p.waitForTimeout(500);
await Q(`S=JSON.parse(window.__pre);S.evento=null;VISTA=null;{let z=${X.sd};const mr=Math.random;Math.random=()=>{z=(z*1664525+1013904223)%4294967296;return z/4294967296};modo=null;sel=null;const ev=[];PRIMA_SNAP=JSON.parse(JSON.stringify(S.terre));calcolaStagione(ev);Math.random=mr;window.__n=ev.map(e=>e.testo).join(' | ');const e2=ev.filter(e=>/Tradimento/.test(e.testo||''));riproduciEv(e2.length?e2:ev,()=>{notizie(ev)})}`);
for(let j=0;j<60;j++){await sh('T'+j);await p.waitForTimeout(5);if(!(await Q("!!GIOCA"))&&j>8)break}console.log(await p.evaluate(()=>window.__n));await p.waitForTimeout(900);await sh('dopo');
console.log(errs);await b.close()})()
