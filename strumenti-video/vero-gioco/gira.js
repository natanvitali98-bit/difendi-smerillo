const fs=require('fs');const [,,F,DA,A,dir]=process.argv;(async()=>{const {b,p}=await require('./base.js')();const u=(f,t)=>'data:image/'+t+';base64,'+fs.readFileSync(f).toString('base64');
await p.addScriptTag({content:fs.readFileSync('mappa.js','utf8')});await p.addScriptTag({content:fs.readFileSync('film.js','utf8')});await p.evaluate(f=>window.REGIA_MAPPA(f),u('foto.jpg','jpeg'));await p.evaluate(([a,m,l])=>window.FILM(a,m,l),[u('aerea_g2.jpg','jpeg'),u('mappa_g.png','png'),u('logo.png','png')]);
fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);if(+DA>9)for(let t=9;t<+DA;t+=1/30)await p.evaluate(t=>window.FOTOGRAMMA(t,0),t);
else await p.evaluate(()=>0);
let k=0;for(let i=Math.round(+DA*+F);i<Math.round(+A*+F);i++){const v=i/+F;const d=await p.evaluate(v=>window.FOTOGRAMMA(v,.93),v);fs.writeFileSync(dir+'/'+String(k++).padStart(5,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(dir,k);await b.close()})()
