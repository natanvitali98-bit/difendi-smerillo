const fs=require('fs');const [,,F,DA,A,dir]=process.argv;const FPS=+F;(async()=>{const {b,p}=await require('./base.js')();const u=(f,t)=>'data:image/'+t+';base64,'+fs.readFileSync(f).toString('base64');
await p.addScriptTag({content:fs.readFileSync('mappa.js','utf8')});await p.addScriptTag({content:fs.readFileSync('film.js','utf8')});await p.evaluate(f=>window.REGIA_MAPPA(f),u('foto.jpg','jpeg'));await p.evaluate(([f,l])=>window.FILM(f,l),[u('foto2.jpg','jpeg'),u('logo.png','png')]);
fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
// la partita sulla mappa va portata avanti fino all'inizio
if(+DA>9)for(let t=0;t<+DA;t+=1/20)await p.evaluate(t=>window.FOTOGRAMMA(t,0),t);
let k=0;const t0=Date.now();for(let i=Math.round(+DA*FPS);i<Math.round(+A*FPS);i++){const v=i/FPS;const d=await p.evaluate(v=>window.FOTOGRAMMA(v,.93),v);fs.writeFileSync(dir+'/'+String(i).padStart(5,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'));k++}
console.log(JSON.stringify(await p.evaluate(()=>window.__graf)));console.log(dir,'fatti',k,'ms',(Date.now()-t0)/k|0);await b.close()})();
