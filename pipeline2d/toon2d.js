// ZukBlip 2D adult-cartoon rig. Everything is drawn in code on a 1080x1920 canvas. Origin of a character = between the feet, ~1000 units tall, y up is negative.
const INK='#1d1512', PI=Math.PI;
const ease=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)}, clamp=(u,a=0,b=1)=>Math.max(a,Math.min(b,u)), lerp=(a,b,u)=>a+(b-a)*u;
const pop=u=>{u=clamp(u);return u<=0?0:ease(u)*(1+0.35*Math.sin(u*PI))};
function shape(c,fill,path,lw=9){c.beginPath();path(c);if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=INK;c.lineJoin=c.lineCap='round';c.stroke()}}
const poly=(c,p)=>{p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath()};
const LOOKS={
 zuk:{skin:'#eab48c',top:'#e8741c',stripe:'#2a1a14',sleeve:'long',hood:'#c95f12',pants:'#3a3738',shoe:'#eee6d6',hair:'mohawk',hairC:'#f0671a',brow:'#1d1512',mono:true,stubble:true,bone:true},
 blip:{skin:'#f1c49c',top:'#e3b45c',spot:'#5b3a1c',sleeve:'long',hood:'#c99643',pants:'#46566e',shoe:'#d9534a',hair:'spiky',hairC:'#f6d54a',brow:'#8a6414',bone:true},
 man:{skin:'#e8b68f',top:'#4a78a8',sleeve:'long',pants:'#3d3a45',shoe:'#5a4030',hair:'short',hairC:'#4b2e1e',brow:'#3a2417'}};
// arm/leg angles in radians: 0 = straight down, +PI/2 = toward screen right, PI = up. [upper, lower]
const rot=(x,y,a,l)=>[x+Math.sin(a)*l,y+Math.cos(a)*l];
function limb(c,pts,w,col){const go=(lw,st)=>{c.beginPath();c.moveTo(...pts[0]);c.quadraticCurveTo(pts[1][0],pts[1][1],pts[2][0],pts[2][1]);c.lineWidth=lw;c.strokeStyle=st;c.lineCap=c.lineJoin='round';c.stroke()};go(w+18,INK);go(w,col)}
function hand(c,x,y,a,skin,kind='open'){c.save();c.translate(x,y);c.rotate(-a);
  if(kind==='fist')shape(c,skin,c=>c.ellipse(0,20,30,28,0,0,7));
  else{const F=kind==='point'?[[0,78]]:[[-24,52],[-9,64],[8,64],[23,52]];for(const lw of[25,13]){c.lineWidth=lw;c.strokeStyle=lw>20?INK:skin;c.lineCap='round';for(const[f,l]of F){c.beginPath();c.moveTo(f*0.6,22);c.lineTo(f*1.35,l);c.stroke()}c.beginPath();c.moveTo(16,8);c.lineTo(40,24);c.stroke()}
    shape(c,skin,c=>c.ellipse(0,16,26,24,0,0,7),0)}c.restore()}
// o: x,y,s,look,flip,t(alive motion),mouth(0..1 open | 'grit'|'smile'|'flat'|'sad'),mood('annoyed'|'happy'|'shock'|'angry'),gaze[x,y],blink,armL,armR,legL,legR,handL,handR,tilt,lean,sit
function toon(c,o){const L=typeof o.look==='object'?o.look:LOOKS[o.look||'zuk'],t=o.t||0,s=o.s||1,br=Math.sin(t*3.2)*5,mood=o.mood||'annoyed';
  c.save();c.translate(o.x,o.y);c.scale(s*(o.flip?-1:1),s);if(o.rz)c.rotate(o.rz);
  const hipY=o.sit?-190:-300, lg=k=>o[k]||(o.sit?[k==='legL'?-1.25:1.25,0]:[k==='legL'?-0.1:0.1,0]);
  for(const k of['legL','legR']){const sx=k==='legL'?-42:42,[a,b]=lg(k),kn=rot(sx,hipY,a,125),ft=rot(...kn,b,o.sit?150:130);
    limb(c,[[sx,hipY],kn,ft],22,L.skin);const mid=[lerp(kn[0],ft[0],0.1),lerp(kn[1],ft[1],0.1)];limb(c,[[sx,hipY],[lerp(sx,kn[0],.6),lerp(hipY,kn[1],.6)],mid],74,L.pants);
    const d=k==='legL'?-1:1;c.save();c.translate(...ft);c.rotate(clamp(b,-.5,.5)*-0.6);
    shape(c,L.shoe,c=>{c.moveTo(-34*d,-34);c.lineTo(26*d,-36);c.quadraticCurveTo(44*d,-6,92*d,2);c.quadraticCurveTo(118*d,20,108*d,42);c.lineTo(-42*d,42);c.quadraticCurveTo(-50*d,0,-34*d,-34)});
    shape(c,'#fffaf0',c=>c.roundRect(d>0?-46:-114,30,160,24,10),7);c.lineWidth=6;for(const q of[0,18]){c.beginPath();c.moveTo((14+q)*d,-22+q*.8);c.lineTo((42+q)*d,-30+q);c.stroke()}c.restore()}
  c.save();c.translate(0,hipY);c.rotate(o.lean||0);const top=-270+br;
  const body=c=>{c.moveTo(-88,28);c.quadraticCurveTo(-104,-120,-78,top+30);c.quadraticCurveTo(0,top-26,78,top+30);c.quadraticCurveTo(104,-120,88,28);c.quadraticCurveTo(0,52,-88,28);c.closePath()};
  const arm=(k,front)=>{const sx=k==='armL'?-74:74,[a,b]=o[k]||(k==='armL'?[-.25,-.05]:[.25,.05]),e=rot(sx,top+58,a,118),h=rot(...e,b,112);limb(c,[[sx,top+58],e,h],58,L.top);
    if(L.stripe||L.spot){c.strokeStyle=L.stripe||L.spot;c.lineWidth=11;for(const u of[.32,.52,.72]){const q=1-u,px=q*q*sx+2*q*u*e[0]+u*u*h[0],py=q*q*(top+58)+2*q*u*e[1]+u*u*h[1],dx=2*q*(e[0]-sx)+2*u*(h[0]-e[0]),dy=2*q*(e[1]-top-58)+2*u*(h[1]-e[1]),n=Math.hypot(dx,dy)||1;c.beginPath();c.moveTo(px-dy/n*26,py+dx/n*26);c.lineTo(px+dx/n*8,py+dy/n*8);c.stroke()}}
    const w=rot(...h,b,14);hand(c,...w,b,L.skin,o[k==='armL'?'handL':'handR'])};
  if(o.armsBack){arm('armL');arm('armR')}
  shape(c,L.top,body);c.save();c.beginPath();body(c);c.clip();c.fillStyle='rgba(60,10,30,.16)';c.fillRect(38,-320,90,400);
  if(L.stripe)for(let i=0;i<6;i++){const y=-215+i*46;c.fillStyle=L.stripe;for(const d of[-1,1]){c.beginPath();poly(c,[[d*110,y-13],[d*(30+(i*37)%30),y+8+(i%2)*8],[d*110,y+15]]);c.fill()}}
  if(L.spot)for(let i=0;i<16;i++){c.fillStyle=L.spot;c.beginPath();c.ellipse(-84+(i*61)%172,-220+(i*47)%250,12,8,i,0,7);c.fill()}c.restore();shape(c,null,body);
  if(L.hood){shape(c,L.hood,c=>c.ellipse(0,top+26,86,34,0,0,7));shape(c,null,c=>{c.moveTo(-52,-22);c.lineTo(-40,-74);c.lineTo(40,-74);c.lineTo(52,-22);c.closePath()},7)}
  if(L.bone){c.lineWidth=6;c.beginPath();c.moveTo(-46,top+34);c.lineTo(0,top+96);c.lineTo(46,top+34);c.stroke();shape(c,'#fff7e2',c=>{c.moveTo(-24,top+92);c.lineTo(24,top+92);c.arc(32,top+90,11,2.4,0);c.arc(32,top+108,11,0,3.9);c.lineTo(-24,top+108);c.arc(-32,top+108,11,-.7,3.1);c.arc(-32,top+90,11,3.1,.7);c.closePath()},6)}
  if(!o.armsBack){arm('armL');arm('armR')}
  // head
  c.translate(0,top-128);c.rotate((o.tilt||0)+Math.sin(t*2.1)*.02);const R=140,g=o.gaze||[0,0];
  if(L.hair==='mohawk'){const P=[[-72,-112]];for(let i=0;i<7;i++){const a=-.62+i*.2,w=Math.sin(t*5+i)*4;P.push([Math.sin(a)*(232+(i%3)*18)+w,-Math.cos(a)*(232+(i%3)*18)]);if(i<6)P.push([Math.sin(a+.1)*172,-Math.cos(a+.1)*172])}P.push([72,-112]);shape(c,L.hairC,c=>poly(c,P))}
  if(L.hair==='spiky'){const P=[];for(let i=0;i<=16;i++){const a=-1.55+i*.194,r=i%2?212:148;P.push([Math.sin(a)*r,-Math.cos(a)*r])}shape(c,L.hairC,c=>poly(c,P))}
  for(const d of[-1,1])shape(c,L.skin,c=>c.ellipse(d*(R+2),14,22,30,0,0,7));
  shape(c,L.skin,c=>c.ellipse(0,0,R,R+4,0,0,7));c.save();c.beginPath();c.ellipse(0,0,R-4,R,0,0,7);c.clip();c.fillStyle='rgba(120,40,30,.13)';c.beginPath();c.ellipse(-34,-22,R+22,R+22,0,0,7);c.rect(300,-300,-600,600);c.fill('evenodd');
  if(L.stubble){c.fillStyle='rgba(60,30,20,.55)';for(let i=0;i<34;i++){c.beginPath();c.arc(-92+(i*53)%184,72+(i*29)%60,2.6,0,7);c.fill()}}c.restore();
  if(L.hair==='short')shape(c,L.hairC,c=>{c.arc(0,-4,R+8,PI*1.04,PI*1.96);c.quadraticCurveTo(40,-70,-134,-24);c.closePath()});
  const bl=o.blink??(((t+1.3)%3.1)<.12?1:0),er=mood==='shock'?54:47;
  for(const d of[-1,1]){const ex=d*50+g[0]*14,ey=-18;shape(c,'#fff',c=>c.ellipse(ex,ey,er,er,0,0,7),8);c.fillStyle=INK;c.beginPath();c.arc(ex+g[0]*22,ey+g[1]*22+4,mood==='shock'?7:11,0,7);c.fill();
    const lid=bl?1:{annoyed:.42,angry:.36,happy:.12,shock:0,sad:.34}[mood]??.2;if(lid){c.save();c.beginPath();c.ellipse(ex,ey,er,er,0,0,7);c.clip();const sl=mood==='angry'||mood==='annoyed'?d*-9:mood==='sad'?d*10:0;shape(c,L.skin,c=>poly(c,[[ex-70,ey-80],[ex+70,ey-80],[ex+70,ey-er+lid*er*2+sl],[ex-70,ey-er+lid*er*2-sl]]),7);c.restore();shape(c,null,c=>c.ellipse(ex,ey,er,er,0,0,7),8)}}
  const by=-84+({shock:-26,happy:-14,angry:12,annoyed:2,sad:-6}[mood]||0),in_={angry:20,annoyed:9,sad:-14,shock:-4,happy:-6}[mood]||0;c.lineCap='round';c.lineWidth=24;c.strokeStyle=L.brow;c.beginPath();
  if(L.mono){c.moveTo(-98+g[0]*14,by-in_*.4);c.quadraticCurveTo(g[0]*14,by+in_*1.6,98+g[0]*14,by-in_*.4)}else for(const d of[-1,1]){c.moveTo(d*92,by-in_*.4);c.lineTo(d*24,by+in_)}c.stroke();
  shape(c,L.skin,c=>{c.moveTo(-8+g[0]*18,26);c.quadraticCurveTo(22+g[0]*26,38,4+g[0]*18,48)},7);
  c.save();c.translate(g[0]*16,84);const m=o.mouth??0;
  if(typeof m==='number'){if(m<.08)shape(c,null,c=>{c.moveTo(-40,2);c.quadraticCurveTo(0,mood==='happy'?22:-8,40,2)},8);else{const w=lerp(44,30,m),h=8+m*36;shape(c,'#5a1420',c=>c.ellipse(0,0,w,h,0,0,7),8);c.save();c.beginPath();c.ellipse(0,0,w-3,h-3,0,0,7);c.clip();c.fillStyle='#fff';c.fillRect(-60,-h-4,120,15);c.fillStyle='#d9626a';c.beginPath();c.ellipse(0,h,w*.7,h*.55,0,0,7);c.fill();c.restore()}}
  else if(m==='grit'){const f=c=>c.roundRect(-58,-22,116,42,18);shape(c,'#fff',f,8);c.lineWidth=5;c.beginPath();c.moveTo(-56,-1);c.lineTo(56,-1);for(const x of[-34,-11,12,35]){c.moveTo(x,-20);c.lineTo(x,18)}c.stroke()}
  else if(m==='smile')shape(c,'#fff',c=>{c.moveTo(-54,-14);c.quadraticCurveTo(0,4,54,-14);c.quadraticCurveTo(40,38,0,38);c.quadraticCurveTo(-40,38,-54,-14);c.closePath()},8);
  else shape(c,null,c=>{c.moveTo(-42,6);c.quadraticCurveTo(0,m==='sad'?-22:6,42,6)},8);
  c.restore();c.restore();c.restore()}
function shadow(c,x,y,w){c.fillStyle='rgba(20,8,20,.28)';c.beginPath();c.ellipse(x,y,w,w*.16,0,0,7);c.fill()}
function sign(c,txt,x,y,size,u=1,o={}){const q=pop(u);if(q<=0)return;c.save();c.translate(x,y);c.rotate(o.rz??-.035);c.scale(q,q);c.font=`900 ${size}px Poppins`;c.textAlign='center';c.textBaseline='middle';const w=c.measureText(txt).width;
  shape(c,o.bg||'#fff4dc',c=>c.roundRect(-w/2-44,-size*.78,w+88,size*1.56,22),12);c.fillStyle=o.col||'#d8281e';c.fillText(txt,0,size*.05);c.restore()}
// camera: cam(c,{x,y,z,rz},()=>draw) keeps world point (x,y) at the frame centre with zoom z
function cam(c,k,f){c.save();c.translate(540,960);c.scale(k.z||1,k.z||1);c.rotate(k.rz||0);c.translate(-k.x,-k.y);f();c.restore()}
// talking mouth driven by vo.json word times
function talk(t,words){for(const w of words||[])if(t>=w.t&&t<w.end)return .25+.55*Math.abs(Math.sin((t-w.t)*17));return 0}
