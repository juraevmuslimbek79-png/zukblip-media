// Clean hand-drawn cartoon office, all vector. officeBg(c,t,{over}) in 1152x2048 space. Lines are coloured (dark brown), softer than the character's ink so Zuk stands out.
const LN='#3a1a14';
function SH(c,f,p,lw=6,st=LN){c.beginPath();p(c);if(f){c.fillStyle=f;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=st;c.lineJoin=c.lineCap='round';c.stroke()}}
const PG=(c,...q)=>{q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath()}, GR=(c,x0,y0,x1,y1,...s)=>{const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach((q,i)=>g.addColorStop(i/(s.length-1),q));return g};
let OFF=null;
function officeStatic(){const k=document.createElement('canvas');k.width=1300;k.height=2200;const c=k.getContext('2d');c.translate(74,60);
 // wall panels
 c.fillStyle=GR(c,0,0,0,1240,'#5c2a22','#8b4630','#a3573a');c.fillRect(-80,-70,1310,1320);
 for(let x=-70,i=0;x<1230;x+=96,i++){c.fillStyle=i%2?'rgba(255,170,90,.07)':'rgba(40,5,20,.10)';c.fillRect(x,-70,96,1320);SH(c,null,c=>{c.moveTo(x,-70);c.lineTo(x,1240)},5,'rgba(50,16,16,.65)');SH(c,null,c=>{c.moveTo(x+30+i%3*14,120+i*53%300);c.quadraticCurveTo(x+38+i%3*14,260+i*53%300,x+28+i%3*14,380+i*53%300)},3,'rgba(50,16,16,.28)')}
 SH(c,'#7a3a28',c=>c.rect(-80,1010,1310,34),6);SH(c,'#6b3022',c=>c.rect(-80,1180,1310,70),6);
 // window
 SH(c,'#c07a45',c=>c.rect(520,120,680,650),8);SH(c,GR(c,0,170,0,730,'#1d1a4d','#3d2f7d','#a4548d'),c=>c.rect(556,160,610,560),7);
 c.save();c.beginPath();c.rect(560,164,602,552);c.clip();c.fillStyle='#ffe9b0';c.beginPath();c.arc(705,290,46,0,7);c.fill();c.fillStyle='rgba(255,233,176,.16)';c.beginPath();c.arc(705,290,84,0,7);c.fill();
 [['#4a3a8c',.6,0],['#2c2560',1,31]].forEach(([col,m,o])=>{for(let i=0;i<10;i++){const x=545+i*66+o,hh=(120+(i*97+o*3)%190)*(m+.25),w=58;c.fillStyle=col;c.fillRect(x,720-hh,w,hh);if(m===1)for(let a=0;a<3;a++)for(let b=0;b<hh/30-1;b++)if((i*7+a*5+b*3)%4<2){c.fillStyle=(i+a+b)%3?'#ffcf6b':'#8fe3ff';c.fillRect(x+8+a*17,732-hh+b*30,9,14)}}});c.restore();
 SH(c,null,c=>{c.moveTo(861,160);c.lineTo(861,720)},14,'#8a4c2c');
 for(let i=0;i<8;i++){const y=168+i*38;SH(c,i%2?'#e19a55':'#d88d4b',c=>PG(c,[552,y],[1170,y],[1170,y+17],[552,y+17]),4)}for(const x of[640,861,1080])SH(c,null,c=>{c.moveTo(x,160);c.lineTo(x,470)},4,'#f1c07c');
 SH(c,'#d08a4e',c=>c.rect(505,100,710,46),7);SH(c,'#d08a4e',c=>c.rect(500,748,720,38),7);
 // picture
 SH(c,'#d9a04f',c=>PG(c,[24,220],[236,236],[230,460],[20,470]),8);SH(c,'#86c2c8',c=>PG(c,[48,246],[212,258],[207,436],[44,444]),5);c.save();c.beginPath();PG(c,[48,246],[212,258],[207,436],[44,444]);c.clip();SH(c,'#4e8b6b',c=>{c.moveTo(20,460);c.lineTo(20,390);c.quadraticCurveTo(80,320,130,390);c.quadraticCurveTo(170,340,230,400);c.lineTo(230,460)},4);SH(c,'#e9574a',c=>c.ellipse(120,392,34,20,0,0,7),4);SH(c,'#e9574a',c=>PG(c,[146,382],[168,352],[178,362],[152,398]),4);c.restore();
 // floor
 c.fillStyle=GR(c,0,1240,0,2100,'#7a3b2b','#a85a37','#8a432e');c.fillRect(-80,1246,1310,1000);for(let i=0;i<9;i++){const y=1250+i*i*9.5+i*22;SH(c,null,c=>{c.moveTo(-80,y);c.lineTo(1230,y)},4,'rgba(60,20,18,.6)');for(let j=0;j<4;j++){const x=(j*347+i*211)%1300-70;SH(c,null,c=>{c.moveTo(x,y);c.lineTo(x+(x-575)*.05,y+22+i*18)},4,'rgba(60,20,18,.6)')}}
 // rug
 [[ '#8f2436',640,250],['#f0b45a',596,226],['#b8323f',578,216],['#2e3a72',470,168],['#f0b45a',440,154],['#c8404a',426,146]].forEach(([f,a,b],i)=>SH(c,f,c=>c.ellipse(560,1745,a,b,0,0,7),i?4:8));for(let i=0;i<30;i++){const a=i/30*6.283;SH(c,'#ffe0a0',c=>{const x=560+Math.cos(a)*522,y=1745+Math.sin(a)*192;PG(c,[x-15,y],[x,y-9],[x+15,y],[x,y+9])},3)}for(let i=0;i<12;i++){const a=i/12*6.283;SH(c,i%2?'#f0b45a':'#2e3a72',c=>c.ellipse(560+Math.cos(a)*250,1745+Math.sin(a)*84,44,15,a,0,7),4)}
 // plant
 SH(c,'#d8694a',c=>PG(c,[-60,1000],[66,1000],[48,1130],[-44,1130]),7);for(let i=0;i<9;i++){const a=-2.75+i*.29,l=210+(i%3)*46,x=6+Math.cos(a)*l,y=1000+Math.sin(a)*l;SH(c,i%2?'#4d9a56':'#6cb75c',c=>{c.moveTo(6,1000);c.quadraticCurveTo(6+Math.cos(a-.35)*l*.7,1000+Math.sin(a-.35)*l*.75,x,y);c.quadraticCurveTo(6+Math.cos(a+.3)*l*.6,1000+Math.sin(a+.3)*l*.6,6,1000)},5);SH(c,null,c=>{c.moveTo(6,1000);c.lineTo(lerpO(6,x,.85),lerpO(1000,y,.85))},3,'#2d6540')}
 // armchair
 const A='#b5532f',Ad='#8c3a28',Al='#d6764a';c.fillStyle='rgba(40,8,20,.35)';c.beginPath();c.ellipse(255,1262,300,34,0,0,7);c.fill();
 SH(c,Ad,c=>c.rect(10,1200,40,54),6);SH(c,Ad,c=>c.rect(452,1200,40,54),6);SH(c,A,c=>{c.moveTo(30,1160);c.lineTo(30,760);c.quadraticCurveTo(40,672,150,672);c.quadraticCurveTo(255,640,360,672);c.quadraticCurveTo(470,672,470,760);c.lineTo(470,1160);c.closePath()},8);
 for(let r=0;r<3;r++)for(let i=0;i<5-r%2;i++){const x=100+i*75+(r%2)*37,y=740+r*66;for(const d of[-1,1])SH(c,null,c=>{c.moveTo(x,y);c.lineTo(x+d*37,y+66)},4,Ad);SH(c,Al,c=>c.arc(x,y,8,0,7),4)}
 SH(c,Al,c=>c.roundRect(92,960,320,92,34),7);SH(c,A,c=>c.rect(80,1050,340,160),7);SH(c,null,c=>{c.moveTo(120,980);c.lineTo(300,980)},7,'rgba(255,215,160,.55)');
 for(const[x,d]of[[-24,1],[400,-1]]){SH(c,A,c=>{c.moveTo(x+8,1215);c.lineTo(x+8,900);c.quadraticCurveTo(x+2,850,x+62,848);c.quadraticCurveTo(x+122,850,x+116,900);c.lineTo(x+116,1215);c.closePath()},8);SH(c,Al,c=>c.arc(x+62,906,42,0,7),6);SH(c,Ad,c=>c.arc(x+62,906,16,0,7),5);for(let i=0;i<6;i++)SH(c,'#f4c46c',c=>c.arc(x+22+(d<0?80:0),975+i*42,6,0,7),3)}
 // desk
 c.fillStyle='rgba(40,8,20,.35)';c.beginPath();c.ellipse(900,1300,380,30,0,0,7);c.fill();SH(c,'#7b3a26',c=>c.rect(560,900,300,300),7);SH(c,'#4d2020',c=>c.rect(590,925,250,275),5);SH(c,'#a2532f',c=>c.rect(826,890,360,400),8);
 for(let i=0;i<3;i++){SH(c,'#bd6a3a',c=>c.roundRect(850,922+i*120,312,98,8),6);SH(c,null,c=>{c.moveTo(970,962+i*120);c.quadraticCurveTo(1006,992+i*120,1042,962+i*120)},10);SH(c,null,c=>{c.moveTo(970,962+i*120);c.quadraticCurveTo(1006,992+i*120,1042,962+i*120)},5,'#f6c66b')}
 SH(c,'#d07c44',c=>PG(c,[532,846],[1210,846],[1210,896],[526,896]),8);SH(c,null,c=>{c.moveTo(560,862);c.lineTo(820,862)},5,'rgba(255,225,170,.6)');
 [['#4a7fa5',600,824,130],['#e2b04c',612,802,112],['#b8323f',596,780,124]].forEach(([f,x,y,w])=>{SH(c,f,c=>c.roundRect(x,y,w,23,4),5);SH(c,'#f7ecd2',c=>c.rect(x+w-26,y+4,22,15),3)});
 [[-.25,'#f2c14e'],[.02,'#e2574c'],[.28,'#5aa6b8']].forEach(([r,f])=>{c.save();c.translate(784,770);c.rotate(r);SH(c,f,c=>c.rect(-6,-76,12,80),4);SH(c,'#f7d9b0',c=>PG(c,[-6,-76],[6,-76],[0,-94]),4);c.restore()});SH(c,'#7f93a8',c=>PG(c,[754,762],[816,762],[810,846],[760,846]),6);
 // lamps
 for(const x of[232,800]){SH(c,null,c=>{c.moveTo(x,-70);c.lineTo(x,34)},10);SH(c,'#2f5a5c',c=>{c.moveTo(x-74,100);c.quadraticCurveTo(x-62,22,x,20);c.quadraticCurveTo(x+62,22,x+74,100);c.closePath()},7);SH(c,'#fff3c4',c=>c.ellipse(x,102,34,22,0,0,Math.PI),5)}
 // painted light
 c.globalCompositeOperation='soft-light';for(const x of[232,800]){const g=c.createRadialGradient(x,110,10,x,560,820);g.addColorStop(0,'rgba(255,226,150,.95)');g.addColorStop(1,'rgba(255,200,110,0)');c.fillStyle=g;c.fillRect(-80,-70,1310,2200)}c.fillStyle=GR(c,0,0,0,2100,'rgba(30,10,70,.25)','rgba(30,10,70,0)','rgba(30,8,60,.55)');c.fillRect(-80,-70,1310,2200);c.globalCompositeOperation='screen';for(const x of[232,800]){c.fillStyle=GR(c,0,100,0,900,'rgba(255,214,120,.26)','rgba(255,200,110,0)');c.beginPath();PG(c,[x-60,104],[x+60,104],[x+330,900],[x-330,900]);c.fill()}
 return k}
const lerpO=(a,b,u)=>a+(b-a)*u;
function officeBg(c,t,o={}){OFF=OFF||officeStatic();c.drawImage(OFF,-74,-60);const ov=o.over,fl=Math.sin(t*26);
 SH(c,'#59617a',c=>PG(c,[700,846],[1010,846],[1040,828],[742,828]),6);SH(c,'#474e66',c=>PG(c,[876,596],[1108,586],[1064,830],[838,830]),8);
 c.save();c.shadowColor=ov?'#ff3018':'#3fb4ff';c.shadowBlur=60;SH(c,ov?(fl>-.4?'#e3211a':'#8e0f12'):GR(c,880,600,1060,830,'#2f8fe6','#1b4fb0'),c=>PG(c,[894,614],[1088,606],[1050,814],[858,814]),5);c.restore();c.save();c.translate(973,712);c.transform(1,-.02,-.17,1,0,0);
 if(ov){c.fillStyle='#fff';c.font='900 50px Poppins';c.textAlign='center';c.fillText('TRIAL',0,-6);c.fillText('OVER',0,46)}else{const b=Math.sin(t*3)*4;c.translate(0,b);SH(c,'#9fe4ff',c=>c.roundRect(-52,-34,104,88,20),5,'#143a80');SH(c,null,c=>{c.moveTo(0,-34);c.lineTo(0,-58)},5,'#143a80');SH(c,'#9fe4ff',c=>c.arc(0,-64,8,0,7),4,'#143a80');c.fillStyle='#143a80';const k=(t%2.3)<.12?.15:1;for(const x of[-22,22]){c.beginPath();c.ellipse(x,4,9,12*k,0,0,7);c.fill()}SH(c,null,c=>c.arc(0,46,18,Math.PI*1.18,Math.PI*1.82),6,'#143a80')}c.restore()}
