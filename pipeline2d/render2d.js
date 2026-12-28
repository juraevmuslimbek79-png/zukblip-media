// node render2d.js <page.html> <outdir> <seconds> [fps=24] [t1,t2,... for stills | sheet]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const [,,pg,out,dur,fps=24,st]=process.argv;
(async()=>{fs.mkdirSync(out,{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exit(1)});await p.goto('file://'+path.resolve(pg));await p.evaluate(()=>window.ready);await p.evaluate(()=>document.fonts.load('900 50px Poppins'));
 const shot=async(js,f)=>{const d=await p.evaluate(`${js};v.toDataURL('image/jpeg',.95)`);fs.writeFileSync(`${out}/${f}.jpg`,Buffer.from(d.split(',')[1],'base64'))};
 if(st==='sheet')await shot('sheet()','sheet');else if(st)for(const t of st.split(','))await shot(`renderAt(${t})`,'t'+t);else for(let i=0;i<Math.round(dur*fps);i++)await shot(`renderAt(${i/fps})`,'f'+String(i).padStart(4,'0'));await b.close()})()
