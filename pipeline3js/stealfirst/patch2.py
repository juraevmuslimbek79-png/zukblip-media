# turns the grapefruit daylight park into a 1911 city ballpark (trees, brick houses, wooden scoreboard) + this story's cast
src=open('/home/claude/zukblip-media/pipeline3js/potato/world.js').read()
s=open('world.js').read()
def r(a,b):
    global s
    assert a in s,a[:60]; s=s.replace(a,b,1)
r("new T.Vector3(-.60,.40,-.70)","new T.Vector3(-.62,.34,-.68)")
r("float shore=w.y+128.+b0*16.+sin(w.x*.02)*5.;","float shore=900.+b0;")
i=s.index("// palms")
t=src[src.index("// trees + hills"):]; t=t[:t.index("const h=new T.PlaneGeometry(900")].rstrip()+"}\n"
t=t.replace("const a=rnd(0,6.283),r=rnd(76,150);","const a=rnd(0,6.283),r=rnd(70,84)+(rnd()>.6?rnd(0,70):0);").replace("N=420","N=380")
s=s[:i]+t+"""// brick row houses + smoking chimneys behind the trees
for(let i=0;i<30;i++){const a=(i+.5)/30*6.283,rr0=rnd(92,120);if(Math.abs(Math.sin(a)*rr0)<0)continue;const q=G();q.position.set(Math.sin(a)*rr0,0,Math.cos(a)*rr0);q.rotation.y=a+Math.PI;FIELD.add(q);const h=rnd(9,17),w=rnd(13,20),c=[0xa8553c,0x8c4430,0xc98a62,0xb56a48,0xd8b890][i%5];mk(bx(w,h,9),std(c,.9,0,{sc:.7,bump:[6,.3]}),[0,h/2,0],q);mk(bx(w+.8,.6,9.8),std(0xe8dcc4,.8),[0,h,0],q);for(const x of[-w*.3,w*.3])mk(bx(1.1,2.6,1.1),std(0x7a3a2a,.9),[x,h+1.4,0],q);for(let k=0;k<4;k++)for(let y=2.4;y<h-1.4;y+=3){mk(bx(1.5,1.9,.12),std(0x2f4658,.2,.3),[(k-1.5)*w*.23,y,4.53],q).castShadow=false;mk(bx(1.8,.22,.3),std(0xe8dcc4,.8),[(k-1.5)*w*.23,y-1.06,4.6],q).castShadow=false}}
"""
b=src[src.index("// scoreboard"):src.index("// light towers")]
b=b.replace("'INNING 5'","'INNING 9'").replace("'AUG 31  1987'","'AUG 4  1911'").replace("k<4;k++){c.fillText('0',640+k*105,280);c.fillText('0',640+k*105,410)}","k<4;k++){c.fillText('0',640+k*105,280);c.fillText('0',640+k*105,410)}").replace("emissive:0xffffff,emissiveMap:t,emissiveIntensity:.55","roughness:.8").replace("M.iron","M.woodd").replace("#0b2a1f","#173a2c").replace("#e8b93a","#f4efe0").replace("'#ffb52e'","'#ffe08a'")
b=b.replace("new T.MeshStandardMaterial({map:t,roughness:.8})","new T.MeshStandardMaterial({map:t,roughness:.8,emissive:0xffffff,emissiveMap:t,emissiveIntensity:.28})")
s=s.replace("// crowd\n",b+"// crowd\n",1)
for a,c in [("SUNNY GROVE CITRUS","LUCKY PUP PEANUTS"),("'DAYTONA'","'BULL RUN SOAP'"),("'1915'","'1911'"),("PALM VIEW HOTEL","GRAND CITY HOTEL")]: r(a,c)
open('world.js','w').write(s)
a=open('actors.js').read()
i=a.index("const bk=(o)=>person");j=a.index("const BALL=G()")
a=a[:i]+"""const bk=(o)=>person({shirt:0xf3ecdc,pants:0xf3ecdc,cap:0x1f3f8c,brim:0x152c66,sock:0x1f3f8c,num:'C',nbg:'#ffffff',nfg:'#1f3f8c',collar:0x1f3f8c,...o});
const P1=bk({skin:0xe8b08c,stache:1,hair:0x3a2416,belly:.10}),P2=bk({skin:0xf0c09c,hair:0xc08a3a}),P3=bk({skin:0xd99a72,hair:0x1c120c,long:1,sleeve:0x1f3f8c}),P4=bk({skin:0xe3a47e,hair:0x8a3a1a,belly:.2});
const CAT=bk({skin:0xeab38e,hair:0x4a2c18,protector:1,mask:1,belly:.14,stache:1});
const MGR=bk({shirt:0x1f3f8c,skin:0xf0a68a,belly:.36,stache:1,hair:0xc9c2b6,long:1,num:'',collar:0xf3ecdc});
const UMP=person({shirt:0x23252e,pants:0x2b2d36,cap:0x14151a,sock:0x111111,skin:0xe3a47e,belly:.22,stache:1,hair:0x2a1a10,long:1,collar:0xffffff});
const BUD=person({shirt:0xaab0b8,pants:0xaab0b8,cap:0x8c1c24,brim:0x5e1018,sock:0x8c1c24,skin:0xd99a72,num:'W',nbg:'#ffffff',nfg:'#8c1c24',collar:0x8c1c24,hair:0x24160e,long:1,sleeve:0x8c1c24});
const BAT=person({shirt:0xaab0b8,pants:0xaab0b8,cap:0x8c1c24,brim:0x5e1018,sock:0x8c1c24,skin:0xf0bb96,num:'W',nbg:'#ffffff',nfg:'#8c1c24',collar:0x8c1c24,hair:0x8a5a2a});
const bat=(()=>{const g=new T.LatheGeometry([[0,-.4],[.032,-.4],[.034,-.38],[.017,-.355],[.018,-.1],[.034,.2],[.04,.45],[.036,.5],[0,.52]].map(p=>new T.Vector2(...p)),20);return mk(g,std(0xc48a4e,.35,0,{sc:4}),[0,-.05,.09],BAT.a[1][3],[1.2,0,0])})();
// the stolen bag: stuffed canvas with straps, '1ST' on both faces
const BAG=G();S.add(BAG);{const g=new RoundedBoxGeometry(.62,.62,.22,10,.10),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),b=1+.28*Math.cos(x*4.6)*Math.cos(y*4.6);p.setXYZ(i,x*(1-.05*Math.cos(y*5)),y*(1-.05*Math.cos(x*5)),z*b+.008*Math.sin(x*22+y*9))}g.computeVertexNormals();mk(g,std(0xf2ead6,.85,0,{sc:3,bump:[34,.5]}),[0,0,0],BAG);
 const t=cvt(512,512,c=>{c.clearRect(0,0,512,512);c.fillStyle='rgba(150,96,52,.35)';for(let i=0;i<26;i++){c.beginPath();c.ellipse(rnd(30,480),rnd(30,480),rnd(8,46),rnd(5,24),rnd(0,3),0,7);c.fill()}c.fillStyle='#b3261e';c.font='900 230px Poppins';c.textAlign='center';c.textBaseline='middle';c.fillText('1ST',256,268)});for(const s of[1,-1]){const q=new T.PlaneGeometry(.52,.52,12,12),a=q.attributes.position;for(let i=0;i<a.count;i++)a.setZ(i,.112*(1+.28*Math.cos(a.getX(i)*4.6)*Math.cos(a.getY(i)*4.6))+.004);q.computeVertexNormals();mk(q,new T.MeshStandardMaterial({map:t,transparent:true,roughness:.9}),[0,0,0],BAG,[0,s>0?0:Math.PI,0]).castShadow=false}
 for(const x of[-.325,.325])mk(rb(.03,.5,.07,.01),std(0x6a3a1c,.7),[x,0,0],BAG)}
// plan arrows: marching dashes
const ARW=[0xffd23e,0xff4a3a].map(c=>{const m=new T.InstancedMesh(new T.CapsuleGeometry(.32,1.0,6,12),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(1.25)}),40);m.frustumCulled=false;const k=new T.Mesh(new T.ConeGeometry(1.15,2.2,20),m.material);S.add(m,k);return[m,k]});
"""+a[j:]
i=a.index("c.fillStyle='#17614f'");j=a.index("})}),{sc:.8,flat:1}",i)
a=a[:i]+"""c.fillStyle='#f6ecd2';c.fillRect(0,0,w,h);c.strokeStyle='#7a1a18';c.lineWidth=34;c.strokeRect(40,40,w-80,h-80);c.textAlign='center';c.textBaseline='middle';c.fillStyle='#2a1a14';c.font='900 150px Poppins';c.fillText('1920 RULE',w/2,170);c.font='900 92px Poppins';c.fillText('NO RUNNING',w/2,800);c.fillText('BACKWARDS',w/2,900);c.save();c.translate(512,490);c.rotate(Math.PI/4);c.strokeStyle='#3f8f4a';c.fillStyle='#8fc46a';c.lineWidth=20;c.fillRect(-135,-135,270,270);c.strokeRect(-135,-135,270,270);c.fillStyle='#fff';c.strokeStyle='#2a1a14';c.lineWidth=10;for(const[x,y]of[[-135,-135],[135,-135],[135,135],[-135,135]]){c.fillRect(x-30,y-30,60,60);c.strokeRect(x-30,y-30,60,60)}c.restore();c.lineCap='round';c.lineWidth=34;c.strokeStyle='#1f3f8c';c.beginPath();c.arc(512,490,262,-1.25,-.18);c.stroke();c.fillStyle='#1f3f8c';c.beginPath();c.moveTo(770,520);c.lineTo(706,424);c.lineTo(826,418);c.fill();c.strokeStyle='#d8261e';c.lineWidth=44;c.beginPath();c.moveTo(330,310);c.lineTo(694,672);c.moveTo(694,310);c.lineTo(330,672);c.stroke();"""+a[j:]
# Zuk with running legs: his own picture from the hem up, drawn legs, his own boots (canvas texture, redrawn every frame)
a+="""
const RC=document.createElement('canvas');RC.width=1400;RC.height=1560;const rc=RC.getContext('2d'),RT=new T.CanvasTexture(RC);RT.colorSpace=T.SRGBColorSpace;RT.anisotropy=8;RT.generateMipmaps=false;RT.minFilter=T.LinearFilter;
const HEM={calm:.34,talk:.34,oh:.34,point:.345,shock:.345,laugh:.345,angry:.33,shrug:.345};
const ik=(h,a,l1,l2)=>{const dx=a[0]-h[0],dy=a[1]-h[1],d=Math.min(l1+l2-2,Math.hypot(dx,dy)),A=Math.atan2(dy,dx),B=Math.acos(Math.max(-1,Math.min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))));return[[h[0]+Math.cos(A-B)*l1,h[1]+Math.sin(A-B)*l1],[h[0]+Math.cos(A)*d,h[1]+Math.sin(A)*d]]};
const ftAt=(ph,S1,L)=>{ph=((ph%1)+1)%1;if(ph<.5){const q=ph*2,r=q>.72?(q-.72)*2.6:0;return[S1*(1-2*q),-Math.sin(r)*130,r]}const q=ph*2-1,e=q*q*(3-2*q);return[-S1+2*S1*e,-L*Math.sin(Math.PI*Math.pow(q,.8)),mix(.73,-.32,e)]};
let shP=null;
function drawRun(pose,ph,o){const im=zt[pose].image,Z=ZM[pose],X=700,Y=1500;rc.setTransform(1,0,0,1,0,0);rc.clearRect(0,0,1400,1560);if(!shP){const k=document.createElement('canvas');k.width=k.height=96;k.getContext('2d').drawImage(zt.calm.image,200,860,96,96,0,0,96,96);shP=rc.createPattern(k,'repeat')}
 const S1=o.S??235,L=o.L??190,bob=-58*Math.abs(Math.sin(ph*2*Math.PI+.6))+6,hy=Y-470+bob;
 const leg=k=>{const F=ftAt(ph+k*.5,S1,L),h=[X+(k?40:-40),hy],an=[X+F[0]*1.05,Y-205+F[1]],[kn,a2]=ik(h,an,185,175);return{h,kn,a:a2,r:F[2]}};
 const tub=(p,w0,w1,f)=>{for(let i=0;i<=26;i++){const k=i/26,q=k<.5?[mix(p[0][0],p[1][0],k*2),mix(p[0][1],p[1][1],k*2)]:[mix(p[1][0],p[2][0],k*2-1),mix(p[1][1],p[2][1],k*2-1)];rc.beginPath();rc.arc(q[0],q[1],mix(w0,w1,k),0,7);rc.fillStyle=f;rc.fill()}};
 for(const k of[1,0]){const l=leg(k),dk=k?'rgba(0,0,0,.28)':null;tub([l.h,l.kn,l.a],34,31,k?'#a9643f':'#cf8a5c');if(!k)tub([[l.h[0]+7,l.h[1]],[l.kn[0]+9,l.kn[1]-3],[l.a[0]+9,l.a[1]]],14,12,'#e2a073');
  const e=[mix(l.h[0],l.kn[0],.93),mix(l.h[1],l.kn[1],.93)],md=[(l.h[0]+e[0])/2,(l.h[1]+e[1])/2];tub([l.h,md,e],86,80,shP);if(dk)tub([l.h,md,e],87,81,'rgba(0,0,0,.05)');
  rc.save();rc.translate(l.a[0],l.a[1]);rc.rotate(l.r);rc.scale(.9,.9);if(k)rc.filter='brightness(.72)';rc.drawImage(zt.calm.image,241,1098,385,262,-95,-52,385,262);rc.restore()}
 rc.fillStyle=shP;rc.beginPath();rc.roundRect(X-122,hy-70,244,110,46);rc.fill();
 const ln=o.lean??.16,c=Math.round(Z[1]*(1-HEM[pose])),y0=Y-Z[1]+bob;rc.save();rc.translate(X,hy-20);rc.rotate(ln);rc.translate(-X,-(hy-20));rc.drawImage(im,0,0,Z[0],c,X-Z[2],y0,Z[0],c);rc.restore();RT.needsUpdate=true;
 const cs=Math.cos(ln),sn=Math.sin(ln);return(x,y)=>{const px=X-Z[2]+x*Z[0]-X,py=y0+(1-y)*Z[1]-(hy-20);return[(X+px*cs-py*sn)/1400,1-(hy-20+px*sn+py*cs)/1560]}}
"""
open('actors.js','w').write(a)
