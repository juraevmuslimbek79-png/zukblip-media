// Animates the cut-out poses made from the approved Zuk artwork (no credits needed). Needs: IMG{pose:Image}, META, canvas 2d context.
const clampP=(u,a=0,b=1)=>Math.max(a,Math.min(b,u)), easeP=u=>{u=clampP(u);return u*u*(3-2*u)}, mixP=(a,b,u)=>a+(b-a)*u, back=u=>{u=clampP(u);const k=1.9;return 1+(k+1)*(u-1)**3+k*(u-1)**2};
const TMP=document.createElement('canvas');TMP.width=1500;TMP.height=1700;const RIM=document.createElement('canvas');RIM.width=1500;RIM.height=1700;const R2=RIM.getContext('2d');const T2=TMP.getContext('2d');
// o:{pose,x,y(feet),s,t,since(sec since this pose began),e(voice loudness 0..1),flip,light}
function puppet(c,o){const M=META[o.pose],t=o.t,e=o.e||0,sn=o.since??9;let head=o.pose;
  if(['calm','talk','oh','point','shrug'].includes(o.pose))head=e>.72?'oh':e>.22?'talk':'calm';
  const bk=(t+.9)%2.7<.11||(t+.9)%8.1>7.9,B=n=>bk&&IMG[n+'_b']||IMG[n];
  T2.clearRect(0,0,1500,1700);const ox=600-M.fx,oy=250,cut=M.by-168;            // assemble: body + the talking head
  if(head!==o.pose&&M.cx&&(o.pose==='point'||o.pose==='shrug')){const H=META[head],dx=ox+M.cx-H.cx,dy=oy+M.cy-H.cy;const cl=o.pose==='point'?328:452;T2.drawImage(IMG[o.pose],0,cl,M.w,M.h-cl,ox,oy+cl,M.w,M.h-cl);T2.save();T2.beginPath();T2.ellipse(ox+M.cx,oy+M.cy,211,206,0,0,7);T2.rect(dx,dy,H.w,H.cy-120);T2.ellipse(ox+M.cx-205,oy+M.cy-14,52,52,0,0,7);T2.clip();T2.drawImage(B(head),dx,dy);T2.restore()}else if(head!==o.pose){const H=META[head],hc=H.by-168;T2.drawImage(IMG[o.pose],0,cut,M.w,M.h-cut,ox,oy+cut,M.w,M.h-cut);T2.drawImage(B(head),0,0,H.w,hc+3,ox+M.hx-H.hx,oy+cut-hc,H.w,hc+3);if(o.pose==='point'){const a=M.bx+300;T2.drawImage(IMG.point,a,0,M.w-a,cut+1,ox+a,oy,M.w-a,cut+1)}}else T2.drawImage(B(o.pose),ox,oy);
  if(o.tint){T2.globalCompositeOperation='source-atop';const g=T2.createLinearGradient(ox,0,ox+M.w,0);o.tint.forEach((q,i)=>g.addColorStop(i/(o.tint.length-1),q));T2.fillStyle=g;T2.fillRect(0,0,1500,1700);const f=T2.createLinearGradient(0,oy,0,oy+M.h);f.addColorStop(.5,'rgba(20,6,0,0)');f.addColorStop(1,o.rim?'rgba(40,6,40,.16)':'rgba(20,6,0,.38)');T2.fillStyle=f;T2.fillRect(0,0,1500,1700);T2.globalCompositeOperation='source-over'}
  if(o.rim){R2.globalCompositeOperation='source-over';R2.clearRect(0,0,1500,1700);R2.drawImage(TMP,0,0);R2.globalCompositeOperation='source-in';R2.fillStyle=o.rim;R2.fillRect(0,0,1500,1700);R2.globalCompositeOperation='destination-out';R2.drawImage(TMP,-(o.rimW||22),5);T2.globalCompositeOperation='source-atop';T2.drawImage(RIM,-14,3);T2.globalCompositeOperation='source-over'}
  // squash on pose change, breathing, head nod: drawn as thin rows so the body bends instead of sliding
  const settle=Math.exp(-sn*9)*Math.cos(sn*30),sy=1-.16*settle+.007*Math.sin(t*3.4),sx=1+.10*settle, top=oy-30,H=M.h+40,step=4,neck=(M.h-M.by+150)/M.h;
  c.save();c.translate(o.x,o.y);c.scale((o.flip?-1:1)*o.s,o.s);let yy=0;
  for(let r=H-step;r>=0;r-=step){const h=1-(r-30)/M.h,hd=easeP((h-neck)/.12),bend=(Math.sin(t*2.3)*20+(o.lean||0))*h*h+hd*(Math.sin(t*5.1)*7+e*13)*(h-neck)*3, sc=sy*(1+hd*(e*.055));yy-=step*sc;
    c.drawImage(TMP,0,top+r,1500,step+1,-600*sx+bend,yy,1500*sx,step*sc+1.6)}
  c.restore()}
function shadowP(c,x,y,w,a=.55){const g=c.createRadialGradient(0,0,w*.25,0,0,w);g.addColorStop(0,`rgba(0,0,0,${a})`);g.addColorStop(1,'rgba(0,0,0,0)');c.save();c.translate(x,y);c.scale(1,.17);c.fillStyle=g;c.beginPath();c.arc(0,0,w,0,7);c.fill();c.restore()}
