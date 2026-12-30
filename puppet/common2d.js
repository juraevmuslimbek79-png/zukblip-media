// Shared page helpers for vector 2D Shorts (load after tl.js, bodies.js, duo.js, set_planet2d.js, set_dome2d.js). The page defines SC=[[start,draw(t,local,u)],...], HOT (yellow caption words), SUBT (SUBSCRIBE start), optional over(t).
const c=v.getContext('2d'),END=TL.END,env=t=>TL.env[Math.min(TL.env.length-1,Math.max(0,Math.floor(t*24)))]||0,yell=t=>.35+.6*Math.abs(Math.sin(t*15))*Math.abs(Math.sin(t*4.3+1));
const cl=u=>Math.max(0,Math.min(1,u)),K2=(t,a,b)=>cl((t-a)/(b-a));
function cam(x,y,z,f,q=0,t=0){c.save();c.translate(540,960);c.scale(z,z);c.rotate(q*.0006*Math.sin(t*47));c.translate(-x+Math.sin(t*71)*q,-y+Math.cos(t*63)*q);f();c.restore()}
function sign(s,y,t0,t,o={}){const u=BK((t-t0)*7+(o.pre||0));c.save();c.translate(540,y);c.rotate((o.r??-.04)+.012*Math.sin(t*5));c.scale(u,u);c.font=`900 ${o.f||118}px Poppins`;const w=c.measureText(s).width+90,h=(o.f||118)*1.42;sh(c,LP,c=>c.roundRect(-w/2+10,-h/2+14,w,h,26),0);sh(c,o.bg||'#ffd23e',c=>c.roundRect(-w/2,-h/2,w,h,26),9);c.fillStyle=o.fg||LP;c.textAlign='center';c.textBaseline='middle';c.fillText(s,0,8);c.restore()}
const shadow=(x,y,w,f='rgba(70,80,120,.35)')=>{c.fillStyle=f;c.beginPath();c.ellipse(x,y,w,w*.12,0,0,7);c.fill()};
function steam(x,y,t){for(const d of[-1,1])for(let i=0;i<4;i++){const k=(t*1.9+i/4)%1;c.globalAlpha=1-k;sh(c,'#fff',c=>c.arc(x+d*(150+k*170),y-20-k*110,20+k*40,0,7),5)}c.globalAlpha=1}
const caps=[];for(const l of TL.lines){let q=null;for(const w of l.words){const s=w.w.replace(/["…]|\.\.\./g,'').replace(/[.,:]$/,'').toUpperCase();if(q&&(q.s+' '+s).length<=11&&!q.end&&w.t-q.t<.55){q.s+=' '+s;q.e=w.end}else{q={s,t:w.t,e:w.end};caps.push(q)}if(/[.,:?!"]$/.test(w.w))q.end=1}}
caps.forEach((q,i)=>q.e=Math.min(q.e+.18,caps[i+1]?.t??END));
window.renderAt=t=>{const i=SC.findLastIndex(s=>s[0]<=t),s=SC[i],n=SC[i+1]?.[0]??END;s[1](t,t-s[0],(t-s[0])/(n-s[0]));
 const w=caps.find(q=>t>=q.t-.02&&t<q.e);if(w){const p=.82+.18*BK((t-w.t)*9+.2);c.save();c.translate(540,1375);c.scale(p,p);c.font='900 104px Poppins';c.textAlign='center';c.textBaseline='alphabetic';c.lineJoin='round';c.lineWidth=28;c.strokeStyle='#1c1420';c.strokeText(w.s,0,0);c.fillStyle=HOT.test(w.s)?'#ffd23e':'#fff';c.fillText(w.s,0,0);c.restore()}
 if(t>SUBT&&t<END-.15){const p=BK((t-SUBT)/.3)*(1+.03*Math.sin(t*8));c.save();c.translate(540,1555);c.scale(p,p);sh(c,'#e61e1e',c=>c.roundRect(-250,-62,500,124,62),7,'#fff');c.fillStyle='#fff';c.font='900 62px Poppins';c.textAlign='center';c.textBaseline='middle';c.fillText('SUBSCRIBE',0,5);c.restore()}
 window.over?.(t)}
