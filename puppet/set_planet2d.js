// Original alien planet with a talking pay-robot. Flat colours, thin even lines. planetBg(c,t,{over}) in 1152x2048 space.
const LP='#2b2333';
function sh(c,f,p,lw=4,st=LP){c.beginPath();p(c);if(f){c.fillStyle=f;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=st;c.lineJoin=c.lineCap='round';c.stroke()}}
const pp=(c,q)=>{q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath()};
const blob=(c,x,y,rx,ry,s,n=9)=>{const P=[];for(let i=0;i<n;i++){const a=i/n*6.283,k=1+.09*Math.sin(s*7+i*2.7);P.push([x+Math.cos(a)*rx*k,y+Math.sin(a)*ry*k])}c.moveTo((P[n-1][0]+P[0][0])/2,(P[n-1][1]+P[0][1])/2);for(let i=0;i<n;i++){const q=P[(i+1)%n];c.quadraticCurveTo(P[i][0],P[i][1],(P[i][0]+q[0])/2,(P[i][1]+q[1])/2)}c.closePath()};
function eye(c,x,y,r,t,seed,look=[0,0]){const b=((t+seed*1.7)%3.3)<.13;sh(c,b?'#c98bb5':'#fffef6',c=>c.arc(x,y,r,0,7));if(b)sh(c,null,c=>{c.moveTo(x-r,y);c.quadraticCurveTo(x,y+r*.5,x+r,y)});else{c.fillStyle=LP;c.beginPath();c.arc(x+look[0]*r*.45,y+look[1]*r*.45,r*.2,0,7);c.fill()}}
let PST=null;
function planetStatic(){const k=document.createElement('canvas');k.width=1300;k.height=2200;const c=k.getContext('2d');c.translate(74,60);
 ['#4aa7a5','#5fb7ab','#7bc7ae','#9dd6b0','#c3e3b1','#e4ecb4'].forEach((f,i)=>{c.fillStyle=f;c.beginPath();c.moveTo(-80,i?i*205-90:-70);for(let x=-80;x<=1240;x+=110)c.quadraticCurveTo(x+55,(i?i*205-90:-70)+(i?((x+80)/110+i)%2?-26:26:0),x+110,i?i*205-90:-70);c.lineTo(1240,2200);c.lineTo(-80,2200);c.fill()});
 for(let i=0;i<46;i++){c.fillStyle='rgba(255,255,240,.8)';c.beginPath();c.arc(-60+(i*271)%1280,-50+(i*149)%520,2+i%3,0,7);c.fill()}
 // moons
 sh(c,'#f2d9a0',c=>c.arc(250,190,118,0,7));for(const[x,y,r]of[[210,150,24],[290,220,34],[230,250,14],[310,140,11]])sh(c,'#dfc088',c=>c.ellipse(x,y,r,r*.8,0,0,7),3);
 c.save();c.translate(900,215);c.rotate(-.28);sh(c,'#d98fb0',c=>c.ellipse(0,0,196,44,0,0,7));sh(c,'#7bc7ae',c=>c.ellipse(0,0,142,24,0,0,7),3);sh(c,'#b86f9e',c=>c.arc(0,0,92,0,7));c.save();c.beginPath();c.arc(0,0,90,0,7);c.clip();for(const y of[-48,-6,38])sh(c,'#cf8ab4',c=>c.ellipse(0,y,110,13,0,0,7),3);c.restore();c.beginPath();c.rect(-200,0,400,60);c.save();c.clip();sh(c,'#d98fb0',c=>{c.ellipse(0,0,196,44,0,0,Math.PI);c.ellipse(0,0,142,24,0,Math.PI,0,true);c.closePath()});c.restore();c.restore();
 // far mesas, arch
 sh(c,'#8fb6a6',c=>{c.moveTo(-80,1140);c.lineTo(-80,820);c.lineTo(20,800);c.lineTo(40,880);c.lineTo(120,880);c.lineTo(150,700);c.lineTo(300,690);c.lineTo(330,930);c.lineTo(480,960);c.lineTo(510,860);c.lineTo(640,850);c.lineTo(680,980);c.lineTo(860,960);c.lineTo(1240,880);c.lineTo(1240,1200);c.lineTo(-80,1200)},3,'#5d8278');for(const[x,y,w]of[[160,760,130],[158,820,140],[520,900,100],[-70,880,90]])sh(c,null,c=>{c.moveTo(x,y);c.lineTo(x+w,y+6)},3,'#5d8278');
 sh(c,'#c98a86',c=>{c.moveTo(560,1230);c.quadraticCurveTo(540,860,700,800);c.quadraticCurveTo(900,720,1080,800);c.quadraticCurveTo(1230,860,1240,1230);c.lineTo(1090,1230);c.quadraticCurveTo(1100,980,1010,930);c.quadraticCurveTo(880,880,780,940);c.quadraticCurveTo(700,1000,710,1230);c.closePath()});for(const[x,y]of[[640,980],[700,870],[900,810],[1100,880],[1160,1010]])sh(c,'#b07472',c=>c.ellipse(x,y,26,15,.3,0,7),3);
 // ground
 sh(c,'#a8688f',c=>{c.moveTo(-80,1190);c.quadraticCurveTo(200,1130,520,1190);c.quadraticCurveTo(860,1240,1240,1170);c.lineTo(1240,2200);c.lineTo(-80,2200);c.closePath()});sh(c,'#b97a9d',c=>{c.moveTo(-80,1420);c.quadraticCurveTo(300,1350,640,1420);c.quadraticCurveTo(960,1480,1240,1400);c.lineTo(1240,2200);c.lineTo(-80,2200);c.closePath()},3,'#81496d');
 for(const[x,y,r]of[[150,1330,72],[930,1395,60],[60,1840,110],[1010,1790,150],[520,1960,120],[620,1300,40]]){sh(c,'#cd90b0',c=>c.ellipse(x,y,r*1.16,r*.36,0,0,7));sh(c,'#7d4568',c=>c.ellipse(x,y+3,r*.9,r*.24,0,0,7),3)}
 for(let i=0;i<30;i++){const x=-60+(i*233)%1270,y=1260+(i*97)%900;sh(c,i%3?'#cd90b0':'#8f5479',c=>c.ellipse(x,y,9+i%4*4,5+i%3*2,0,0,7),3)}
 return k}
function planetBg(c,t,o={}){PST=PST||planetStatic();c.drawImage(PST,-74,-60);
 // flying creature
 {const x=1250-((t*95+260)%1500),y=470+Math.sin(t*2)*26,f=Math.sin(t*13);for(const d of[-1,1])sh(c,'#8d7cc4',c=>{c.moveTo(x+d*20,y);c.quadraticCurveTo(x+d*70,y-70*f,x+d*122,y-34*f);c.quadraticCurveTo(x+d*70,y-10*f,x+d*20,y+16)});sh(c,'#a795da',c=>c.ellipse(x,y+6,44,32,0,0,7));eye(c,x-12,y-2,15,t,1,[-1,0]);sh(c,null,c=>{c.moveTo(x-26,y+20);c.quadraticCurveTo(x-10,y+28,x+6,y+18)},3);for(let i=0;i<3;i++)sh(c,null,c=>{c.moveTo(x-10+i*14,y+36);c.quadraticCurveTo(x-10+i*14+8*Math.sin(t*6+i),y+56,x-6+i*14,y+70)})}
 // eye-stalk plants
 for(const[X,Y,s,n]of[[70,1290,1,4],[470,1235,.62,3]])for(let i=0;i<n;i++){const a=(i-(n-1)/2)*.36+.07*Math.sin(t*1.8+i),l=(250+i*67%130)*s,ex=X+Math.sin(a)*l,ey=Y-Math.cos(a)*l;for(const[w,f]of[[26*s+8,LP],[26*s,'#5fa36b']]){c.beginPath();c.moveTo(X,Y);c.quadraticCurveTo(X+Math.sin(a)*l*.2,Y-l*.6,ex,ey);c.lineWidth=w;c.strokeStyle=f;c.lineCap='round';c.stroke()}sh(c,'#c98bb5',c=>blob(c,ex,ey-10,48*s,46*s,i));eye(c,ex+3,ey-12,33*s,t,i+X,[.8,.35])}
 sh(c,'#4d8a5b',c=>blob(c,78,1296,120,38,3));sh(c,'#4d8a5b',c=>blob(c,470,1238,74,22,4));
 // little walker crossing
 {const x=-120+((t*70+330)%1400),y=1262,b=Math.abs(Math.sin(t*9))*9;for(let i=0;i<4;i++)sh(c,null,c=>{c.moveTo(x-24+i*16,y-14-b);c.lineTo(x-24+i*16+9*Math.sin(t*9+i*1.6),y+14)},6);sh(c,'#e7c75c',c=>blob(c,x,y-42-b,44,34,6));eye(c,x+16,y-54-b,13,t,5,[1,0]);sh(c,null,c=>{c.moveTo(x+10,y-28-b);c.lineTo(x+32,y-31-b)},3)}
 // pay robot
 const ov=o.over,j=ov?Math.sin(t*47)*4:0,b=Math.sin(t*2.6)*6;c.save();c.translate(j,0);c.fillStyle='rgba(70,30,70,.35)';c.beginPath();c.ellipse(976,1322,170,26,0,0,7);c.fill();
 sh(c,'#6c7488',c=>c.roundRect(866,1262,220,56,26));for(let i=0;i<3;i++)sh(c,'#a9b2c2',c=>c.arc(904+i*72,1290,17,0,7),3);sh(c,'#8b95a8',c=>pp(c,[[936,1262],[1016,1262],[1006,1160],[946,1160]]));
 sh(c,'#cfd8dc',c=>c.roundRect(836,900+b,280,270,30));sh(c,'#aab6be',c=>c.roundRect(868,1066+b,216,72,10),3);sh(c,'#3a3444',c=>c.roundRect(900,1090+b,152,16,8),3);c.fillStyle=LP;c.font='900 26px Poppins';c.textAlign='center';c.fillText('INSERT $',976,1056+b);for(const[x,f]of[[880,'#e2645c'],[918,'#e7c75c'],[1034,'#6fbf8a'],[1072,'#6aa9d8']])sh(c,f,c=>c.arc(x,950+b,13,0,7),3);sh(c,'#e9eef0',c=>c.roundRect(940,930+b,72,42,6),3);
 const w=Math.sin(t*(ov?16:3))*(ov?.5:.16);for(const d of[-1,1]){const x=976+d*140,y=960+b,ex=x+d*62*Math.cos(w),ey=y+(ov?-70:66)+30*w;for(const[lw,f]of[[24,LP],[16,'#8b95a8']]){c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+d*58,y+4,ex,ey);c.lineWidth=lw;c.strokeStyle=f;c.stroke()}sh(c,'#e2a24c',c=>c.arc(ex,ey,21,0,7))}
 sh(c,'#8b95a8',c=>c.rect(946,846+b,60,56));sh(c,'#cfd8dc',c=>c.roundRect(826,570+b,300,284,34));sh(c,null,c=>{c.moveTo(976,570+b);c.lineTo(976+j*2,516+b)},7);sh(c,ov&&Math.sin(t*26)>0?'#ff5147':'#e7c75c',c=>c.arc(976+j*2,504+b,17,0,7));
 sh(c,ov?(Math.sin(t*26)>-.4?'#d9382f':'#8f1f24'):'#27455c',c=>c.roundRect(852,598+b,248,228,18));
 if(ov){c.fillStyle='#fff';c.font='900 58px Poppins';c.fillText('TRIAL',976,705+b);c.fillText('OVER',976,768+b)}else{eye(c,926,690+b,36,t,2,[-.9,.1]);eye(c,1026,690+b,36,t,2,[-.9,.1]);sh(c,null,c=>{c.moveTo(930,778+b);c.quadraticCurveTo(976,756+b+Math.sin(t*4)*6,1022,778+b)},7,'#9be0d0')}c.restore()}
