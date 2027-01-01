// Vector Zuk + Blip (original ZukBlip characters). Sharp at any zoom. Needs bodies.js (BODY). actor(c,{who,pose,x,y,s,t,e,mood,gaze,flip,since,lean})
const INKD='#231a22', E3=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)}, BK=u=>{u=Math.max(0,Math.min(1,u));const k=1.9;return 1+(k+1)*(u-1)**3+k*(u-1)**2}, MX=(a,b,u)=>a+(b-a)*u;
function dr(c,f,p,lw=9,st=INKD){c.beginPath();p(c);if(f){c.fillStyle=f;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=st;c.lineJoin=c.lineCap='round';c.stroke()}}
const curve=(c,q)=>{const n=q.length/2,X=i=>q[(i%n)*2],Y=i=>q[(i%n)*2+1];c.moveTo((X(0)+X(1))/2,(Y(0)+Y(1))/2);for(let i=1;i<=n;i++)c.quadraticCurveTo(X(i),Y(i),(X(i)+X(i+1))/2,(Y(i)+Y(i+1))/2);c.closePath()};
const open=(c,q)=>{const n=q.length/2;c.moveTo(q[0],q[1]);for(let i=1;i<n-1;i++)c.quadraticCurveTo(q[i*2],q[i*2+1],(q[i*2]+q[i*2+2])/2,(q[i*2+1]+q[i*2+3])/2);c.lineTo(q[n*2-2],q[n*2-1])};
const PAL={zuk:{top:'#ee8433',mark:'#35262a',pants:'#56627f',skin:'#f3c9a5',shade:'#dfa682',shoe:'#f3f0e6',sole:'#cfc9bd',lace:'#231a22'},
 blip:{top:'#5bb7a6',mark:'#2f7f78',pants:'#c98a4a',skin:'#f6d3b4',shade:'#e3ae8b',shoe:'#e2574f',sole:'#f3efe2',lace:'#fff6e0'},
 // extra people: same rig, own colours (plain = no fur marks, hat, stache, brow)
 ump:{top:'#3b4668',mark:'#2b334d',pants:'#8b8fa0',skin:'#e6b48e',shade:'#c98f6c',shoe:'#3a3444',sole:'#8b8fa0',lace:'#cfd8dc',plain:1,hat:'#2b334d',hatText:'UMP',brow:'#3a2a26',stache:'#3a2a26'},
 mgr:{top:'#86b4d6',mark:'#5f8fb5',pants:'#e9e6da',skin:'#f0bfa0',shade:'#d99a7c',shoe:'#3a3444',sole:'#e9e6da',lace:'#fff',plain:1,hat:'#3f63a6',hatText:'KC',brow:'#d9d5cc',stache:'#d9d5cc'},
 inm:{top:'#f3f0e6',stripe:'#35303f',pants:'#35303f',skin:'#f6d3b4',shade:'#e3ae8b',shoe:'#e2574f',sole:'#f3efe2',lace:'#fff6e0',plain:1},
 coach:{top:'#3fa7a0',mark:'#2f7f78',pants:'#6c5a4a',skin:'#eab795',shade:'#cf9675',shoe:'#3a3444',sole:'#8b8fa0',lace:'#fff',plain:1,hat:'#ee8433',hatText:'MIAMI',brow:'#4a352e'},
 ref:{vert:1,top:'#f3f0e6',stripe:'#2b2333',pants:'#f3f0e6',skin:'#c98f6c',shade:'#a87252',shoe:'#3a3444',sole:'#8b8fa0',lace:'#fff',plain:1,hat:'#2b2333',hatText:'REF',brow:'#2b2333'},
 elec:{top:'#7a8f6a',mark:'#5d7050',pants:'#6c5a4a',skin:'#eab795',shade:'#cf9675',shoe:'#3a3444',sole:'#8b8fa0',lace:'#fff',plain:1,hat:'#8a6a48',hatText:'ϟ',brow:'#5a3a2a',stache:'#5a3a2a'},
 city:{top:'#35436e',mark:'#2b334d',pants:'#35436e',skin:'#f0bfa0',shade:'#d99a7c',shoe:'#3a3444',sole:'#8b8fa0',lace:'#fff',plain:1,hat:'#27304f',hatText:'CITY',brow:'#8f6a3a',stache:'#8f6a3a'},
 sailor:{top:'#e9eef6',stripe:'#3f63a6',pants:'#35436e',skin:'#dba27c',shade:'#bd8360',shoe:'#3a3444',sole:'#8b8fa0',lace:'#fff',plain:1,hat:'#f3f0e6',hatText:'',brow:'#8c8c8c',stache:'#d9d5cc'},
 waiter:{top:'#2f2a3c',mark:'#201c2a',pants:'#2f2a3c',skin:'#f3c9a5',shade:'#dfa682',shoe:'#201c2a',sole:'#8b8fa0',lace:'#fff',plain:1,hat:'#2b2333',topHat:1,brow:'#2b2333',stache:'#2b2333'}};
const stripes=(c,P,h)=>{if(!P.stripe)return;c.fillStyle=P.stripe;if(P.vert){for(let x=0;x<1200;x+=92)c.fillRect(x,-100,42,h*.62+60);return}for(let y=40;y<h*.62;y+=92)c.fillRect(-300,y,1800,44)};
function bodyV(c,o){const B=BODY[o.pose],P=PAL[o.who];
 for(const[n,S]of B.shapes)if(n==='sil')dr(c,P.top,c=>S.forEach(q=>curve(c,q)),18);
 c.save();c.beginPath();for(const[n,S]of B.shapes)if(n==='sil')S.forEach(q=>curve(c,q));c.clip('evenodd');stripes(c,P,B.h);c.fillStyle=P.skin;c.fillRect(-50,B.h*.76,1200,400);
 for(const[n,S]of B.shapes){if(n==='sil')continue;
  if(n==='mark'){if(!P.plain)dr(c,P.mark,c=>S.forEach(q=>curve(c,q)),0);continue}
  if(n==='crease'){for(const q of S)dr(c,null,c=>open(c,q),7);continue}
  if(n==='top'){dr(c,P.top,c=>S.forEach(q=>curve(c,q)),9);if(P.stripe){c.save();c.beginPath();S.forEach(q=>curve(c,q));c.clip();stripes(c,P,B.h);c.restore();dr(c,null,c=>S.forEach(q=>curve(c,q)),9)}continue}
  dr(c,P[n],c=>S.forEach(q=>curve(c,q)),9);
  if(n==='shoe')for(const q of S){let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(let i=0;i<q.length;i+=2){x0=Math.min(x0,q[i]);x1=Math.max(x1,q[i]);y0=Math.min(y0,q[i+1]);y1=Math.max(y1,q[i+1])}const w=x1-x0,h=y1-y0;if(w<120)continue;const wide=w>h*1.2;
   c.save();c.beginPath();curve(c,q);c.clip();dr(c,P.sole,c=>{c.moveTo(x0-20,y1-52);c.quadraticCurveTo(x0+w/2,y1-(wide?44:36),x1+20,y1-(wide?66:48));c.lineTo(x1+20,y1+30);c.lineTo(x0-20,y1+30);c.closePath()},8);
   const L=(a,b,d,e2)=>dr(c,null,c=>{c.moveTo(a,b);c.lineTo(d,e2)},8,P.lace);
   if(wide){for(const f of[.43,.53,.63]){const x=x0+w*f,y=y0+h*(.16+(f-.43)*1.15);L(x-34,y+38,x+16,y+16)}dr(c,null,c=>{c.moveTo(x0+w*.74,y1-60);c.quadraticCurveTo(x0+w*.76,y1-100,x0+w*.86,y1-128)},7)}else{for(const f of[.26,.40,.54])L(x0+w*.34,y0+h*f,x0+w*.74,y0+h*f-5);dr(c,null,c=>{c.moveTo(x0+w*.18,y1-52);c.quadraticCurveTo(x0+w*.52,y1-120,x0+w*.86,y1-50)},7)}c.restore();dr(c,null,c=>curve(c,q),9)}}
 c.restore();
 const bx=B.bx-(o.who==='blip'?0:0),by=B.by;if(o.who==='zuk'){dr(c,null,c=>{c.moveTo(B.cx-70,B.cy+196);c.quadraticCurveTo(bx-40,by-40,bx,by-8);c.quadraticCurveTo(bx+40,by-60,B.cx+80,B.cy+190)},6);dr(c,'#fffaf0',c=>{c.moveTo(bx-26,by-10);c.lineTo(bx+26,by-12);c.arc(bx+36,by-16,14,2.6,.6);c.arc(bx+38,by+8,14,-.6,2.9);c.lineTo(bx-26,by+11);c.arc(bx-38,by+13,14,.2,3.7);c.arc(bx-37,by-11,14,2.5,.2);c.closePath()},6)}
 else if(P.plain){dr(c,null,c=>{c.moveTo(bx+6,by-70);c.quadraticCurveTo(bx+16,by+60,bx+4,by+215)},7);dr(c,'#fff',c=>c.roundRect(bx+34,by+4,62,44,6),6)}
 else dr(c,'#f7e08a',c=>{for(let i=0;i<10;i++){const a=-1.57+i*.628,r=i%2?17:38;c.lineTo(bx+Math.cos(a)*r,by-6+Math.sin(a)*r)}c.closePath()},6)}
function headV(c,o){const P=PAL[o.who],z=o.who==='zuk',t=o.t,e=o.e||0,m=o.mood||'calm',g=o.gaze||[.3,0],bl=((t*1+(z?.7:1.9))%2.9)<.12;
 // ear
 dr(c,P.skin,c=>c.ellipse(-204,6,42,56,-.12,0,7),10);dr(c,null,c=>{c.moveTo(-220,-16);c.quadraticCurveTo(-184,-22,-196,8);c.quadraticCurveTo(-184,22,-208,34)},7);
 // hair behind
 if(z)dr(c,'#ee7a24',c=>{const T=[[-96,-176],[-128,-262],[-88,-244],[-92,-330],[-46,-276],[-30,-362],[8,-290],[42,-366],[62,-288],[112,-344],[112,-270],[168,-296],[146,-236],[188,-226],[128,-150]];const s=i=>Math.sin(t*4+i)*5;T.forEach((p,i)=>i?c.lineTo(p[0]+(i%2?s(i):0),p[1]):c.moveTo(p[0],p[1]));c.closePath()},10);
 else if(!P.hat)dr(c,'#f4d95f',c=>{const T=[[-190,-70],[-262,-96],[-206,-134],[-250,-196],[-176,-190],[-184,-272],[-112,-222],[-84,-308],[-34,-236],[18,-318],[46,-232],[112,-288],[118,-210],[180,-226],[164,-150],[196,-90]];const s=i=>Math.sin(t*4+i)*4;T.forEach((p,i)=>i?c.lineTo(p[0]+(i%2?s(i):0),p[1]):c.moveTo(p[0],p[1]));c.closePath()},10);
 dr(c,P.skin,c=>{c.moveTo(-206,0);c.bezierCurveTo(-206,-120,-116,-206,4,-206);c.bezierCurveTo(126,-206,208,-118,206,4);c.bezierCurveTo(204,124,z?130:112,212,z?10:8,212);c.bezierCurveTo(-120,212,-206,120,-206,0)},10);
 c.save();c.beginPath();c.ellipse(0,2,202,206,0,0,7);c.clip();c.fillStyle=P.shade;c.globalAlpha=.55;c.beginPath();c.ellipse(26,-24,214,212,0,0,7);c.rect(400,-400,-800,800);c.fill('evenodd');c.globalAlpha=1;
 if(z){c.fillStyle='rgba(120,80,70,.38)';for(let i=0;i<40;i++){c.beginPath();c.arc(-120+(i*67)%300,96+(i*31)%104,3.4,0,7);c.fill()}dr(c,'#ee7a24',c=>{c.moveTo(-104,-240);c.lineTo(-92,-172);c.quadraticCurveTo(30,-196,104,-116);c.lineTo(190,-240);c.closePath()},9)}
 else if(P.hat){c.fillStyle='rgba(90,60,60,.22)';for(let i=0;i<34;i++){c.beginPath();c.arc(-120+(i*67)%300,100+(i*31)%100,3.4,0,7);c.fill()}dr(c,P.brow,c=>{c.moveTo(-230,-90);c.lineTo(-120,-90);c.lineTo(-138,-30);c.lineTo(-166,20);c.lineTo(-230,-10);c.closePath()},8)}
 else{dr(c,'#f4d95f',c=>{c.moveTo(-230,-60);c.lineTo(-156,-96);c.lineTo(-128,-134);c.lineTo(-92,-112);c.lineTo(-44,-160);c.lineTo(6,-128);c.lineTo(62,-168);c.lineTo(104,-130);c.lineTo(168,-140);c.lineTo(230,-240);c.lineTo(-230,-260);c.closePath()},9);c.fillStyle='rgba(224,120,96,.55)';for(const[x,y]of[[-68,72],[-44,88],[-82,96],[176,72],[160,90]]){c.beginPath();c.arc(x,y,6,0,7);c.fill()}}
 c.restore();
 if(!P.hat){c.save();c.lineCap='butt';c.lineWidth=16;c.strokeStyle=z?'#ee7a24':'#f4d95f';c.beginPath();z?c.arc(2,2,207,-2.02,-1.06):c.arc(2,2,207,-2.86,-.62);c.stroke();c.restore()}
 // eyes
 const wide=m==='shock',sq=wide?1.16:1,gx=g[0],gy=g[1];
 for(const[i,ex,ey,rx,ry]of[[0,26,-14,64,z?64:70],[1,140,-8,54,z?60:66]]){const lid=bl?1:{calm:z?.40:.10,angry:.34,happy:z?.22:.04,shock:0,sad:.26}[m]??.2;c.save();c.translate(ex,ey);
  dr(c,'#fff',c=>c.ellipse(0,0,rx*sq,ry*sq,0,0,7),0);c.beginPath();c.ellipse(0,0,rx*sq,ry*sq,0,0,7);c.save();c.clip();c.fillStyle=INKD;c.beginPath();c.arc(gx*rx*.52,gy*ry*.5+6,wide?9:15,0,7);c.fill();
  if(lid){const y=-ry*sq+lid*2*ry*sq,k=m==='angry'?(i?-16:20):m==='calm'&&z?(i?-4:8):m==='sad'?(i?12:-10):0;dr(c,P.shade,c=>{c.moveTo(-90,-110);c.lineTo(90,-110);c.lineTo(90,y+k);c.lineTo(-90,y-k);c.closePath()},9)}c.restore();dr(c,null,c=>c.ellipse(0,0,rx*sq,ry*sq,0,0,7),9);if(z&&!wide)dr(c,null,c=>{c.moveTo(-rx*.62,ry+13);c.quadraticCurveTo(0,ry+25,rx*.55,ry+11)},5);c.restore()}
 // brows
 const by={angry:-60,calm:-82,shock:-132,happy:-98,sad:-96}[m]??-84;
 if(z&&!wide)dr(c,null,c=>{const d=m==='angry'?26:m==='sad'?-22:4;c.moveTo(-48,by-d*.7);c.quadraticCurveTo(80,by+d+8,198,by-d*.3+14)},38);
 else for(const[a,b,k]of[[-34,72,-1],[106,186,1]]){const d=m==='angry'?-20*k:m==='sad'?16*k:0;dr(c,null,c=>{c.moveTo(a,by+(k<0?-d:d)+10);c.quadraticCurveTo((a+b)/2,by-18,b,by+(k<0?d:-d)+10)},z?28:P.brow?28:15,z?INKD:P.brow||'#b98a2c')}
 if(P.topHat){dr(c,'#2b2333',c=>{c.moveTo(-176,-120);c.lineTo(-204,-452);c.quadraticCurveTo(0,-496,204,-452);c.lineTo(182,-120);c.closePath()},10,o.lit?'#ffd23e':'#171320');dr(c,'#e2574f',c=>{c.moveTo(-180,-150);c.quadraticCurveTo(0,-196,186,-150);c.lineTo(182,-104);c.quadraticCurveTo(0,-150,-176,-104);c.closePath()},8);dr(c,'#2b2333',c=>c.ellipse(4,-104,290,38,0,0,7),10,'#171320');
  c.save();c.translate(0,-300);if(o.flip)c.scale(-1,1);c.font='900 156px Poppins';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';if(o.lit){c.lineWidth=30;c.strokeStyle='#e2574f';c.strokeText('1908',0,8);c.fillStyle=Math.sin(t*24)>-.6?'#ffe98a':'#fff'}else c.fillStyle='#57506a';c.fillText('1908',0,8);c.restore()}
 else if(P.hat){dr(c,P.hat,c=>{c.moveTo(-214,-62);c.bezierCurveTo(-222,-300,190,-330,204,-96);c.quadraticCurveTo(0,-158,-214,-62);c.closePath()},10);dr(c,P.hat,c=>{c.moveTo(10,-128);c.quadraticCurveTo(150,-168,296,-104);c.quadraticCurveTo(318,-80,280,-78);c.quadraticCurveTo(160,-122,10,-128);c.closePath()},10);if(P.hatText){c.save();c.fillStyle='#fff';c.font='900 72px Poppins';c.textAlign='center';c.translate(60,-168);c.rotate(-.04);if(o.flip)c.scale(-1,1);c.fillText(P.hatText,0,0);c.restore()}}
 // nose
 dr(c,P.skin,c=>{c.moveTo(84,32);c.quadraticCurveTo(z?126:116,56,96,72);c.quadraticCurveTo(84,78,74,68)},8);
 // mouth: shape follows the voice
 if(P.stache)dr(c,P.stache,c=>{c.moveTo(-22,112);c.quadraticCurveTo(30,62,84,82);c.quadraticCurveTo(140,60,176,108);c.quadraticCurveTo(120,112,82,100);c.quadraticCurveTo(30,118,-22,112);c.closePath()},7);
 c.save();c.translate(72,P.stache?138:124);const talk=e>.12&&m!=='blow';
 if(m==='blow'){const p=o.puff??1,w=Math.sin(t*38)*3;for(const[x,y,rx,ry]of[[-34,-4,70+w,64],[92,-8,62+w,58]]){dr(c,'#f0a58c',c=>c.ellipse(x,y,rx*p,ry*p,0,0,7),9);dr(c,'rgba(255,255,255,.4)',c=>c.ellipse(x-18,y-22,14,9,-.5,0,7),0)}dr(c,'#d9705f',c=>c.ellipse(40,8,31+w,34-w,0,0,7),9);dr(c,'#4a1826',c=>c.ellipse(44,8,13,17,0,0,7),6)}
 else  if(talk){const o1=Math.min(1,e),w=MX(70,50,o1)*(m==='happy'?1.15:1),h=14+o1*46,u=m==='angry'||m==='calm'&&z?-8:10;const p=c=>{c.moveTo(-w,-u*.6);c.quadraticCurveTo(0,-h*.7-u*.4,w,-u);c.quadraticCurveTo(w*.86,h*1.05,0,h*1.12);c.quadraticCurveTo(-w*.86,h,-w,-u*.6);c.closePath()};dr(c,'#4a1826',p,0);c.save();c.beginPath();p(c);c.clip();dr(c,'#fff',c=>c.roundRect(-w*.74,-h*.8-10,w*1.46,h*.42+13,8),5);dr(c,'#dd6a72',c=>c.ellipse(4,h*1.15,w*.6,h*.55,0,0,7),0);if(!z)dr(c,null,c=>{c.moveTo(6,-h);c.lineTo(6,-h*.3)},5);c.restore();dr(c,null,p,9)}
 else if(m==='shock'){dr(c,'#4a1826',c=>c.ellipse(0,18,44,56,0,0,7),9);dr(c,'#dd6a72',c=>c.ellipse(0,52,26,16,0,0,7),0)}
 else if(m==='angry'){const p=c=>c.roundRect(-72,-20,142,46,18);dr(c,'#fff',p,9);dr(c,null,c=>{c.moveTo(-70,3);c.lineTo(68,3);for(const x of[-42,-14,14,42]){c.moveTo(x,-18);c.lineTo(x,24)}},5)}
 else if(m==='happy'){const p=c=>{c.moveTo(-76,-22);c.quadraticCurveTo(4,14,82,-30);c.quadraticCurveTo(66,46,4,48);c.quadraticCurveTo(-60,44,-76,-22);c.closePath()};dr(c,'#fff',p,9);if(!z)dr(c,null,c=>{c.moveTo(4,0);c.lineTo(4,24)},6)}
 else dr(c,null,c=>{c.moveTo(-46,z?12:0);c.quadraticCurveTo(6,z?-14:14,54,z?6:-4)},9);
 c.restore();if(m!=='shock'&&m!=='blow'&&z)dr(c,null,c=>{c.moveTo(44,180);c.quadraticCurveTo(72,190,98,178)},5)}
function actor(c,o){const B=BODY[o.pose],t=o.t,e=o.e||0,sn=o.since??9,st=Math.exp(-sn*9)*Math.cos(sn*30),br=Math.sin(t*3.2+(o.who==='blip'?1:0));
 c.save();c.translate(o.x,o.y);c.scale((o.flip?-1:1)*o.s*(1+.09*st),o.s*(1-.14*st+.006*br));if(o.who==='blip')c.scale(.9,.96);
 c.transform(1,0,-((o.lean||0)+Math.sin(t*2.1)*.012),1,0,0);c.translate(-B.fx,-B.foot);bodyV(c,o);if(o.glove&&GL[o.pose]){const g=GL[o.pose];glove(c,B.fx+g[0],B.foot+g[1],1.3,g[2])}
 c.translate(B.cx+e*4,B.cy+8);c.rotate((o.tilt||0)+Math.sin(t*4.7)*.018*(1+e*2)-e*.05);c.translate(0,-8-e*10);c.scale(1-e*.012,1+e*.03);headV(c,o);c.restore()}

const GL={talk:[268,-520,.3],calm:[126,-440,1.2],shock:[330,-900,-.5],point:[300,-760,0]};
function glove(c,x,y,s,r){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);for(const[a,l]of[[-.75,92],[-.35,112],[.05,116],[.42,104]])dr(c,'#b9703c',c=>{c.save();c.rotate(a);c.roundRect(-27,-l-30,54,l+30,27);c.restore()},9);dr(c,'#c98249',c=>c.ellipse(0,6,84,78,0,0,7),9);dr(c,'#b9703c',c=>{c.save();c.rotate(-1.35);c.roundRect(-28,-122,56,100,28);c.restore()},9);dr(c,null,c=>{c.arc(0,14,50,2.6,5.2)},5);c.restore()}
// Zuk on hands and knees, facing right. (x,y)=ground under his hands. o:{x,y,s,t,puff,mood,gaze,wind}
function crawl(c,o){const t=o.t,P=PAL.zuk,b=Math.sin(t*16)*4*(o.shake??1),sn=o.since??9,q=Math.exp(-sn*8)*Math.cos(sn*24);c.save();c.translate(o.x,o.y);c.scale(o.s*(1+.1*q),o.s*(1-.16*q));
 const limb=(p,w,f)=>{for(const[lw,k]of[[w+18,INKD],[w,f]]){c.beginPath();c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5]);c.lineWidth=lw;c.strokeStyle=k;c.lineCap='round';c.stroke()}};
 const hand=(x,y)=>{dr(c,P.skin,c=>{c.moveTo(x-44,y+4);c.quadraticCurveTo(x-46,y-56,x,y-56);c.quadraticCurveTo(x+40,y-54,x+62,y-28);c.quadraticCurveTo(x+88,y-22,x+84,y+4);c.closePath()},9);for(const k of[18,42,62])dr(c,null,c=>{c.moveTo(x+k-6,y-26);c.lineTo(x+k,y+2)},6)};
 const shoe=(x,y)=>{dr(c,P.shoe,c=>{c.moveTo(x-20,y-120);c.quadraticCurveTo(x-120,y-150,x-170,y-90);c.quadraticCurveTo(x-196,y-30,x-150,y);c.lineTo(x-104,y+6);c.quadraticCurveTo(x-60,y-20,x+20,y-24);c.quadraticCurveTo(x+34,y-90,x-20,y-120);c.closePath()},10);dr(c,P.sole,c=>{c.moveTo(x-152,y-118);c.quadraticCurveTo(x-216,y-60,x-160,y+4);c.quadraticCurveTo(x-140,y+10,x-130,y-4);c.quadraticCurveTo(x-168,y-56,x-126,y-108);c.closePath()},9);for(let k=0;k<3;k++)dr(c,null,c=>{c.moveTo(x-86+k*26,y-122+k*3);c.lineTo(x-78+k*26,y-88+k*4)},7)};
 // far side
 c.save();c.translate(70,-26);limb([-330,-400,-250,-160,-290,-60],120,'#475170');limb([-290,-52,-400,-40,-500,-66],54,P.shade);shoe(-500,0);limb([-20,-330,70,-200,60,-70],84,'#cf6d26');hand(66,-6);c.restore();
 // near leg
 limb([-290,-46,-400,-34,-500,-62],62,P.skin);shoe(-500,6);limb([-360,-430,-250,-190,-292,-70],150,P.pants);
 // torso
 const T=c=>{c.moveTo(-452,-420);c.bezierCurveTo(-470,-600+b,-270,-660+b,-150,-590+b);c.bezierCurveTo(-20,-560,110,-470,120,-330);c.bezierCurveTo(60,-190,-60,-200,-150,-260);c.bezierCurveTo(-240,-310,-290,-330,-318,-330);c.quadraticCurveTo(-400,-350,-452,-420);c.closePath()};dr(c,P.top,T,10);c.save();c.beginPath();T(c);c.clip();
 for(const[x,y,r,l]of[[-400,-520,.5,70],[-340,-600,1.2,60],[-300,-480,.2,74],[-250,-570,1.0,80],[-210,-420,.5,60],[-160,-540,1.1,84],[-120,-400,.1,64],[-70,-500,.9,80],[-10,-420,1.3,70],[-250,-340,.4,56],[-60,-300,.6,60],[50,-440,1.1,70],[-385,-420,.1,50]])dr(c,P.mark,c=>{c.save();c.translate(x,y);c.rotate(r);c.moveTo(-l/2,0);c.quadraticCurveTo(0,-26,l/2,-4);c.quadraticCurveTo(4,8,-l/2,0);c.restore()},0);dr(c,P.mark,c=>{c.moveTo(-470,-440);c.lineTo(-300,-310);c.lineTo(-330,-290);c.lineTo(-490,-400);c.closePath()},7);c.restore();dr(c,null,T,10);
 // hood
 dr(c,P.top,c=>{c.moveTo(-90,-560);c.bezierCurveTo(-60,-640,90,-600,120,-470);c.quadraticCurveTo(60,-400,0,-440);c.closePath()},10);
 // near arm + glove
 limb([-10,-330,-70,-190,10,-70],98,P.top);for(const y of[-250,-190,-140])dr(c,P.mark,c=>{c.moveTo(-86,y);c.quadraticCurveTo(-50,y-18,-24,y+4);c.quadraticCurveTo(-50,y+4,-86,y)},0);if(o.glove)glove(c,10,-50,.86,1.5);else hand(10,0);
 // bone necklace hangs down
 c.save();c.translate(120,-250);c.rotate(.25*Math.sin(t*5));dr(c,null,c=>{c.moveTo(-40,-60);c.lineTo(0,96);c.lineTo(50,-50)},6);dr(c,'#fffaf0',c=>{c.roundRect(-34,88,68,20,9)},6);for(const x of[-38,38])for(const y of[90,106])dr(c,'#fffaf0',c=>c.arc(x,y,13,0,7),5);c.restore();
 c.translate(215,-300+b);c.rotate(.13+(o.tilt||0));c.scale(1.06,1.06);headV(c,{who:'zuk',t,mood:o.mood||'blow',gaze:o.gaze||[.75,.7],puff:o.puff,e:o.e||0});c.restore()}
