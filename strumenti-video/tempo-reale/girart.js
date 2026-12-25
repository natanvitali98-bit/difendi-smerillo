const fs=require('fs');const [,,F,DA,A,dir]=process.argv;const FPS=+F;const warp=t=>t;(async()=>{const {b,p}=await require('./base_rt.js')();
await p.evaluate(()=>{__rt("CMIS=1");__rt("nuovaPartita('normale')")});await p.waitForTimeout(1500);await p.addScriptTag({content:fs.readFileSync('rtfilm.js','utf8')});await p.evaluate(l=>window.RTFILM(l),'data:image/png;base64,'+fs.readFileSync('logo.png').toString('base64'));
fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);let k=0;const t0=Date.now();const G=Math.max(60,FPS),passo=Math.round(G/FPS);
for(let i=0;i<Math.round(+A*G);i++){const v=warp(i/G),vedi=i/G>=+DA-1e-6&&i%passo===0;const d=await p.evaluate(([v,q])=>window.FOTOGRAMMA(v,q),[v,vedi?.93:0]);if(vedi){fs.writeFileSync(dir+'/'+String(i/passo).padStart(5,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'));k++}}
console.log(dir,k,'ms',(Date.now()-t0)/k|0);await b.close()})();
