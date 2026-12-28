// Shared cartoon drawing helpers (cel shading, mushrooms, fur, dust). Needs a global 2d context `c` and duo.js
const K='#2a1730';let sd=7;const rn=(a=0,b=1)=>{sd=(sd*16807)%2147483647;return a+(b-a)*(sd/2147483647)};
const G=(x0,y0,x1,y1,...s)=>{const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach((q,i)=>g.addColorStop(i/(s.length-1),q));return g},RG=(x,y,r,a,b)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,a);g.addColorStop(1,b);return g};
const D=(f,p,lw=4,st=K)=>dr(c,f,p,lw,st);
// base colour + one hard cartoon shadow + outline
function cel(p,base,shade,lw=5,dx=-14,dy=-16,st=K){c.save();c.beginPath();p(c);c.clip();c.fillStyle=shade;c.fillRect(-2000,-2000,6000,6000);c.translate(dx,dy);c.beginPath();p(c);c.fillStyle=base;c.fill();c.restore();D(null,p,lw,st)}
const poly=q=>c=>{q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath()};
const hill=(y,a,f,ph)=>c=>{c.moveTo(-60,2000);c.lineTo(-60,y);for(let x=-60;x<=1140;x+=30)c.lineTo(x,y+a*Math.sin(x*f+ph)+a*.4*Math.sin(x*f*2.7+ph));c.lineTo(1140,2000);c.closePath()};
function shroom(x,y,h,r,cap,sh,stem,lw,st,glow){if(glow){c.fillStyle=RG(x,y-h,r*2.2,glow,'rgba(0,0,0,0)');c.fillRect(x-r*3,y-h-r*3,r*6,r*6)}const b=r*.1*Math.sin(x);
 cel(c=>{c.moveTo(x-r*.2,y);c.quadraticCurveTo(x-r*.12+b,y-h*.5,x-r*.16,y-h);c.lineTo(x+r*.16,y-h);c.quadraticCurveTo(x+r*.14+b,y-h*.5,x+r*.26,y);c.closePath()},stem,sh,lw,-r*.09,0,st);
 cel(c=>{c.moveTo(x-r,y-h+r*.12);c.bezierCurveTo(x-r*.95,y-h-r*.85,x+r*.95,y-h-r*.85,x+r,y-h+r*.12);c.quadraticCurveTo(x,y-h+r*.42,x-r,y-h+r*.12);c.closePath()},cap,sh,lw,-r*.1,-r*.12,st);
 for(const[a,b2,q]of[[-.45,-.2,.13],[.02,-.4,.17],[.5,-.16,.12],[-.12,-.08,.08]])D('rgba(255,250,215,.85)',c=>c.ellipse(x+a*r,y-h+b2*r,q*r,q*r*.72,0,0,7),lw*.6,st)}
function fur(cx,cy,rx,ry,n,d,f,sh,lw=6,a0=0,a1=6.2832){const P=c=>{for(let i=0;i<=n;i++){const a=a0+(a1-a0)*i/n,b=a0+(a1-a0)*(i+.5)/n,k=d*(.7+.5*Math.abs(Math.sin(i*2.3)));const x=cx+Math.cos(a)*rx,y=cy+Math.sin(a)*ry;i?c.lineTo(x,y):c.moveTo(x,y);if(i<n)c.quadraticCurveTo(cx+Math.cos(b-.02)*(rx+k*.55),cy+Math.sin(b-.02)*(ry+k*.55),cx+Math.cos(b+.06)*(rx+k),cy+Math.sin(b+.06)*(ry+k)+k*.25)}c.closePath()};cel(P,f,sh,lw,-34,-36)}
function puff(x,y,r,f,sh,lw=4){cel(c=>{for(let i=0;i<7;i++){const a=i/7*6.283;c.moveTo(x+Math.cos(a)*r*.6+r*.5,y+Math.sin(a)*r*.5);c.arc(x+Math.cos(a)*r*.6,y+Math.sin(a)*r*.5,r*.5,0,7)}},f,sh,0,-r*.12,-r*.14);for(let i=0;i<7;i++){const a=i/7*6.283;D(null,c=>c.arc(x+Math.cos(a)*r*.6,y+Math.sin(a)*r*.5,r*.5,a-1.0,a+.85),lw)}}

// clean night planet: calm background so the characters read clearly. World 1150x2048, ground line ~1235
function nightPlanet(t){sd=7;c.fillStyle=G(0,-100,0,1250,'#1b1a4b','#45297a','#93408a','#ee7a72','#ffc978');c.fillRect(-300,-300,1800,1900);
 for(let i=0;i<110;i++){const a=rn(.3,1),x=rn(-200,1350),y=rn(-200,640),r=rn(1,3.2);c.fillStyle=`rgba(255,240,215,${a*(.7+.3*Math.sin(t*2+i))})`;c.beginPath();c.arc(x,y,r,0,7);c.fill()}
 c.fillStyle=RG(840,330,420,'rgba(255,235,190,.5)','rgba(255,220,180,0)');c.fillRect(300,-160,1100,900);cel(c=>c.arc(840,330,150,0,7),'#ffe9b8','#eab98c',5,-24,-20,'#7a3f63');for(const[x,y,r]of[[790,290,30],[880,382,36],[900,275,17],[800,398,15]])D('#e7b588',c=>c.ellipse(x,y,r,r*.82,.3,0,7),4,'#a86a70');
 for(const[x,y,w]of[[(t*9)%1500-250,560,150],[(t*6+800)%1500-250,690,190]])D('rgba(255,214,190,.55)',c=>{c.moveTo(x-w,y);c.quadraticCurveTo(x-w*.8,y-40,x-w*.4,y-34);c.quadraticCurveTo(x,y-80,x+w*.4,y-36);c.quadraticCurveTo(x+w*.9,y-40,x+w,y);c.closePath()},0);
 D('#8a4a8f',poly([[-300,1300],[-300,900],[-120,820],[20,930],[170,790],[330,950],[520,860],[700,980],[880,840],[1040,950],[1220,820],[1450,960],[1450,1300]]),4,'#6c3780');
 for(let i=0;i<13;i++)shroom(-190+i*122+rn(-20,20),1200+rn(-14,14),rn(90,220),rn(42,78),'#b65c9c','#7f3f86','#c98ab4',3,'#6c3780');c.fillStyle=G(0,900,0,1220,'rgba(255,170,130,0)','rgba(255,185,135,.55)');c.fillRect(-300,900,1800,360);
 shroom(20,1290,520,165,'#e2566a','#8a2f62','#ffd9ad',6,K);shroom(1150,1300,430,150,'#37a7a0','#23636f','#ffd9ad',6,K)}
function nightGround(t){sd=99;cel(c=>{c.moveTo(-360,2300);c.lineTo(-360,1262);for(let x=-350;x<=1500;x+=50)c.lineTo(x,1250+16*Math.sin(x*.006+1));c.lineTo(1510,2300);c.closePath()},'#ee9a62','#c96a55',6,0,-24);D('#f7b878',c=>{c.moveTo(-360,1410);c.bezierCurveTo(200,1360,800,1470,1510,1410);c.lineTo(1510,2300);c.lineTo(-360,2300);c.closePath()},0);
 for(let i=0;i<34;i++){const x=rn(-250,1400),y=rn(1310,2050);D(i%3?'#e08c58':'#ffd9a0',c=>c.ellipse(x,y,rn(8,26),rn(4,10),0,0,7),i%3?3:0,'#a8485f')}for(let i=0;i<9;i++){const x=rn(-200,1350),y=rn(1300,1400);D(null,c=>{for(let k=-2;k<3;k++){c.moveTo(x,y);c.quadraticCurveTo(x+k*7,y-22,x+k*16+5*Math.sin(t*2+i),y-40-(2-Math.abs(k))*10)}},5,'#3aa08f')}}
