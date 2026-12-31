import re
s=open('/home/claude/zukblip-media/pipeline3js/potato/world.js').read()
def r(a,b,c=1):
    global s
    assert a in s,a[:70]; s=s.replace(a,b) if c==0 else s.replace(a,b,c)
# daylight
r("new T.Vector3(-.62,.17,-.77)","new T.Vector3(-.60,.40,-.70)")
i=s.index('vec3 airCol');j=s.index('\n',i)
s=s[:i]+"vec3 airCol(vec3 rd,vec3 sun){float k=max(dot(rd,sun),0.);return mix(vec3(.34,.58,.92),vec3(.70,.78,.86),smoothstep(-.3,1.,dot(rd,sun)))+vec3(1.,.72,.4)*pow(k,40.)*.5+vec3(.5,.34,.18)*pow(k,6.)*.3;}"+s[j:]
r("d*.0062,1.3","d*.0030,1.3",0);r("dst*.0062,1.3","dst*.0030,1.3",0)
r("mix(vec3(.5,.6,.95),vec3(1.5,.75,.35)","mix(vec3(.55,.7,.95),vec3(1.3,1.0,.7)")
r("z=vec3(.055,.085,.25)","z=vec3(.045,.20,.62)")
r("float cl=smoothstep(.40,.72,n*.75+m*.3)*smoothstep(.0,.12,r.y);vec3 cc=mix(vec3(.20,.17,.30),vec3(1.25,.52,.30),pow(.5+.5*dot(r,uSun),2.)*(1.15-n*.9));c=mix(c,cc,cl*.85);","float cl=smoothstep(.50,.66,n*.75+m*.3)*smoothstep(.02,.2,r.y);vec3 cc=mix(vec3(1.15,1.14,1.12),vec3(.58,.66,.82),smoothstep(.55,.85,n*.75+m*.3));c=mix(c,cc,cl*.92);")
r("c+=vec3(1.,.9,.8)*step(.9982,h3(floor(r*260.)))*smoothstep(.35,.7,r.y)*(1.-cl)*.5;","")
# materials
r("const FIELD=G(),KIT=G(),OFF=G();S.add(FIELD,KIT,OFF);KIT.position.x=300;OFF.position.x=600;","const FIELD=G();S.add(FIELD);")
r("wall:std(0x0f3d2c,.55,0,{sc:.7}),blue:std(0x14305f,.6,0,{sc:.7})","wall:pbr('weathered_planks',1,{sc:.8},{color:0x5f9a78}),blue:pbr('weathered_planks',1,{sc:.8},{color:0x6f9ac0})")
r("conc:std(0x8d8a92,.9,0,{sc:.6})","conc:pbr('weathered_planks',1,{sc:1.1},{color:0xd8b48a})")
# ground: sand + ocean
r("""gc=mix(vec3(.055,.15,.035)""","""gc=mix(vec3(.06,.17,.03)""")
r("""vec3(.88,.86,.80),clamp(ff.y,0.,1.)*.92);`""","""vec3(.88,.86,.80),clamp(ff.y,0.,1.)*.92);
 {float R=length(w),b0=fbm(vec3(w*.045,5.)),b1=fbm(vec3(w*.3,8.));float shore=w.y+128.+b0*16.+sin(w.x*.02)*5.;vec3 sand=vec3(.86,.70,.47)*(.62+dl*.8)*(.85+.3*b1);vec3 scrub=mix(vec3(.13,.24,.06),vec3(.42,.38,.20),smoothstep(.35,.62,b0))*(.6+.9*b1);
 float s0=smoothstep(66.,71.,R+b1*5.);vec3 oc=mix(scrub,sand,smoothstep(62.,40.,shore));diffuseColor.rgb=mix(diffuseColor.rgb,oc,s0);diffuseColor.rgb*=mix(1.,.72,smoothstep(7.,1.5,shore));
 float sea=smoothstep(.6,-.6,shore);float dp=clamp(-shore/70.,0.,1.);vec3 wt=mix(vec3(.16,.62,.60),vec3(.015,.17,.36),pow(dp,.55))*(.85+.35*n3(vec3(w*.5,uT*.8)));float wv=sin(shore*.42+uT*.9+b1*5.);float foam=smoothstep(.86,.99,wv)*smoothstep(-55.,-3.,shore)+smoothstep(3.2,.0,abs(shore+1.4+sin(uT*.9)))*.9;wt=mix(wt,vec3(.95),clamp(foam*(.4+.9*n3(vec3(w*1.4,uT*.5))),0.,1.));diffuseColor.rgb=mix(diffuseColor.rgb,wt,sea);}`""")
r("varying vec3 vWP;uniform sampler2D tD,tG;uniform vec3 uSun;uniform float uFog;","varying vec3 vWP;uniform sampler2D tD,tG;uniform vec3 uSun;uniform float uFog,uT;")
r("new T.PlaneGeometry(520,520)","new T.PlaneGeometry(2400,2400)")
# wooden stand, fence
r("stand(0,0,64.3,8,Math.PI-.62,Math.PI+.62,3.3,1.05,.55,.95);","")
r("stand(0,-12,24.6,13,-A,A,1.35,1.05,.52,.93)","stand(0,-12,24.6,9,-A,A,1.35,1.05,.52,.9)")
i=s.index("arcW(0,-12,24.4,1.3");j=s.index("// roof, posts")
s=s[:i]+"""for(const m of[M.wall,M.blue,M.conc]){m.map.repeat.set(40,1);m.normalMap.repeat.set(40,1);m.roughnessMap.repeat.set(40,1)}
arcW(0,-12,24.4,1.3,-A,A,0,M.blue,M.white);arcW(0,0,62.5,2.7,Math.PI-.98,Math.PI+.98,0,M.wall,M.white);arcW(0,-12,34.3,7.6,-A,A,0,M.conc);
"""+s[j:]
r("new T.RingGeometry(29.5,40,96,1,0,2*A)","new T.RingGeometry(28.2,35.4,96,1,0,2*A)");r("const m=M.iron.clone();wx(m,{sc:.4});m.side=T.DoubleSide;const r=mk(g,m,[0,13.4,-12],FIELD);","const m=std(0x3f7a62,.85,0,{sc:.5});m.side=T.DoubleSide;const r=mk(g,m,[0,9.7,-12],FIELD);")
r("arcW(0,-12,29.5,.9,-A,A,12.7,M.wall);","arcW(0,-12,28.2,.7,-A,A,9.1,M.white);")
r("const c=cy(.13,.13,10,10);c.translate(x,8.4,z)","const c=cy(.11,.13,7.4,10);c.translate(x,6.0,z)");r("d.translate(x,12.4,z)","d.translate(x,8.7,z)");r("pol(0,-12,30.6,a)","pol(0,-12,29.6,a)")
r("mk(mergeGeometries(PO),M.iron","mk(mergeGeometries(PO),M.white")
i=s.index("for(let i=0;i<60;i++){const a=-A+(i+.5)/60");j=s.index("mk(mergeGeometries(PO)");s=s[:i]+s[j:]
r("mk(mergeGeometries(L),M.lamp,[0,0,0],FIELD).castShadow=false;","")
# bunting on the stand + flags on the roof
r("// ads on both walls (invented brands)","""{const bt=cvt(256,128,(c)=>{for(let k=0;k<3;k++){c.fillStyle=['#c9352c','#fff8ea','#1c3f8a'][k];c.beginPath();c.ellipse(128,0,126-k*38,122-k*38,0,0,Math.PI);c.fill()}});const m=wx(new T.MeshStandardMaterial({map:bt,transparent:true,alphaTest:.4,roughness:.9,side:T.DoubleSide}),{sc:2,flat:1});for(let i=0;i<34;i++){const a=-A+(i+.5)/34*2*A;for(const[r,y,s]of[[24.25,.92,1],[28.05,8.8,1.35]]){const[x,z]=pol(0,-12,r,a);const q=mk(new T.PlaneGeometry(2.4*s*(r/26),.95*s),m,[x,y,z],FIELD,[0,a+Math.PI,0]);q.castShadow=false}}
 for(let i=0;i<13;i++){const a=-A+(i+.5)/13*2*A,[x,z]=pol(0,-12,28.4,a);mk(cy(.04,.05,3,6),M.white,[x,11.2,z],FIELD);FLG.push([mk(new T.PlaneGeometry(1.5,.85,10,2),std([0xc9352c,0xffd23e,0x1c3f8a][i%3],.8,0,{sc:2,flat:1},{side:T.DoubleSide}),[x+.75,12.2,z],FIELD),i])}}
// ads on both walls (invented brands)""")
r("const crowd=[];","const crowd=[],FLG=[];")
i=s.index("const ADS=[");j=s.index("];",i)+2
s=s[:i]+"const ADS=[['SUNNY GROVE CITRUS','#f7c948','#7c3a10'],['OAK & SONS HARDWARE','#f4efe0','#14305f'],['FIZZO ROOT BEER','#a51f1a','#fff3d0'],['DAYTONA','#f4efe0','#1f6a58'],['1915','#1f6a58','#ffe9b0'],['PALM VIEW HOTEL','#ffe3c2','#a33b20'],['FRESH LEMONADE 5c','#fff4b8','#2f6b3a'],['STRAW HATS $1','#17324f','#ffd98a']];"+s[j:]
r("q.position.y=1.65;","q.position.y=1.4;");r("new T.CylinderGeometry(62.3,62.3,2.6","new T.CylinderGeometry(62.3,62.3,2.2")
# remove scoreboard + light towers
i=s.index("// scoreboard");j=s.index("// crowd\n");s=s[:i]+s[j:]
# crowd 1915: hats and calm colours
r("pick([0xc9352c,0xf0ece2,0x1c4a86,0xe8b93a,0x2f7f58,0xd97a3a,0x6a4a9a,0x9fb7cf,0xf0ece2,0x33363f])","pick([0xf0ece2,0xd8c8a4,0x5a4632,0x2f3d58,0xf6efe0,0x8aa4b8,0xb5563c,0xe6d2b8,0x6a7a5a,0x3a3a44])")
r("pick([0x1c3a78,0x1c3a78,0xb52a22,0x3b2416,0x161616,0xe8d9a0,0x5a3a20])","pick([0xf0dca0,0xf0dca0,0xe8d090,0x4a3420,0x2a2a2e,0xf6e6b4,0x7a5a3a])")
r("const a=new T.SphereGeometry(.205,12,6,0,6.283,0,1.45);a.translate(0,1.0,0);const b=cy(.13,.13,.03,10);b.translate(0,1.03,.2)","const a=cy(.16,.18,.14,12);a.translate(0,1.16,0);const b=cy(.31,.31,.025,14);b.translate(0,1.09,0)")
# palms instead of trees/hills
i=s.index("// trees + hills");s=s[:i]+"""// palms
{const tg=(()=>{const g=new T.CylinderGeometry(.16,.3,8,9,16),p=g.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i)+4,k=y/8,b=1+.10*Math.sin(y*11);p.setXYZ(i,p.getX(i)*b+1.5*k*k,y,p.getZ(i)*b)}g.computeVertexNormals();return g})();
 const fr=[];for(let f=0;f<13;f++){const a=f/13*6.283*1.0+(f%2)*.3,up=.75-.5*(f%3),L=3.3,v=[],ix=[];const at=k=>{const r=L*k*(1-.12*k);return[r,up*r*.9-1.9*k*k*(1.1+.3*(f%3))]};for(let k=0;k<15;k++){const[x,y]=at((k+.4)/15),[x1,y1]=at((k+1.5)/15);const w=.95*Math.sin(Math.PI*Math.min(1,(k+2.2)/17.5));for(const s of[-1,1]){const n=v.length/3;v.push(x,y,0,x1,y1,0,x1+.28,y1-.32*w,s*w);ix.push(n,n+1,n+2)}}const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);g.rotateY(a);g.translate(1.5,8,0);g.computeVertexNormals();fr.push(g.toNonIndexed())}const nuts=[];for(let i=0;i<5;i++){const c=sp(.17,8,6);c.translate(1.5+.28*Math.cos(i*1.26),7.72,.28*Math.sin(i*1.26));nuts.push(c)}
 const N=330,o=new T.Object3D,c=new T.Color,ms=[new T.InstancedMesh(tg,std(0x9a7a55,.95,0,{sc:3,bump:[5,.8]}),N),new T.InstancedMesh(mergeGeometries(fr),std(0x4f8f2c,.7,0,{sc:1.3},{side:T.DoubleSide}),N),new T.InstancedMesh(mergeGeometries(nuts),std(0x6a4a24,.8),N)];let i=0,g2=0;while(i<N&&g2++<9000){const a=rnd(0,6.283),r=rnd(67,150)+(rnd()>.7?rnd(0,120):0),x=Math.sin(a)*r,z=Math.cos(a)*r;if(z<-104||(z>-4&&Math.hypot(x,z+12)<40))continue;o.position.set(x,-.1,z);o.rotation.set(0,rnd(0,6.28),0);const s=rnd(.85,1.5);o.scale.set(s,s*rnd(.9,1.2),s);o.updateMatrix();for(const m of ms)m.setMatrixAt(i,o.matrix);ms[1].setColorAt(i,c.setRGB(rnd(.8,1.3),rnd(.85,1.15),rnd(.6,1)));i++}for(const m of ms){m.count=i;m.frustumCulled=false;m.castShadow=true;FIELD.add(m)}}
// town houses behind the palms + pier in the sea
for(let i=0;i<16;i++){const a=(i/16-.5)*4.2,r=rnd(92,125),q=G();q.position.set(Math.sin(a)*r,0,Math.cos(a)*r);q.rotation.y=a+Math.PI;FIELD.add(q);const h=rnd(5,9),w=rnd(9,14),c=[0xf3e3c3,0xe9b9a0,0xbcd4d0,0xf6f0e0,0xe8d08a][i%5];mk(bx(w,h,8),std(c,.8,0,{sc:.6}),[0,h/2,0],q);const g=cy(.1,w*.78,3,4);g.rotateY(Math.PI/4);mk(g,std([0x9a4a34,0x4a6a62,0x6a5a4a][i%3],.8,0,{sc:.8}),[0,h+1.5,0],q);for(let k=0;k<3;k++)for(let y=2;y<h-1;y+=2.6)mk(bx(1.1,1.5,.1),std(0x38506a,.2,.3),[(k-1)*w*.29,y,4.03],q)}
{const g=[];for(let i=0;i<22;i++)for(const x of[-2,2]){const c=cy(.2,.2,6,6);c.translate(30+x,.5,-126-i*6);g.push(c)}mk(mergeGeometries(g),M.woodd,[0,0,0],FIELD);mk(bx(5,.3,134),M.woodd,[30,3.3,-190],FIELD)}
"""
open('world.js','w').write(s)
a=open('/home/claude/zukblip-media/pipeline3js/potato/actors.js').read()
q0="mk(cy(.25,.27,.03,30),hm,[0,.09,.19],hd,[.12,0,0],[1,1,.95]);";assert q0 in a;a=a.replace(q0,"")
a=a.replace("mk(new T.SphereGeometry(.345,36,18,0,6.283,0,1.55),hm,[0,.06,-.02],hd,[-.05,0,0])","mk(new T.SphereGeometry(.335,36,18,0,6.283,0,1.62),hm,[0,.05,-.035],hd,[-.52,0,0])")
a=a.replace('br.push(b)}','br.push(b);if(!o.helmet)b.visible=false}')
i=a.index("const UMP=person");j=a.index("const BALL=G()")
a=a[:i]+"""const bk=(o)=>person({shirt:0xf3ecdc,pants:0xf3ecdc,cap:0x1f4fa8,brim:0x17397c,sock:0x1f4fa8,num:'B',nbg:'#ffffff',nfg:'#1f4fa8',collar:0x1f4fa8,...o});
const P1=bk({skin:0xe8b08c,stache:1,hair:0x3a2416,belly:.12}),P2=bk({skin:0xf0c09c,hair:0xc08a3a}),P3=bk({skin:0xd99a72,hair:0x1c120c,long:1,sleeve:0x1f4fa8}),P4=bk({skin:0xe3a47e,hair:0x8a3a1a,belly:.2});
const RUTH=person({shirt:0x7a4a28,pants:0x4a3626,cap:0x5a3218,helmet:1,flap:[-1,1],plain:1,skin:0xf2c4a4,long:1,hair:0x6a3a1a,collar:0xf4efe4,sock:0x3a2416});
{const h=RUTH.hd,fr=std(0x2a2a2e,.3,.7,{flat:1}),gl=std(0x9fd4e8,.08,.2,{flat:1,rim:.6});for(const x of[-1,1]){mk(new T.TorusGeometry(.082,.022,10,28),fr,[x*.105,.285,.235],h,[-.75,0,0]);mk(sp(.078,18,12),gl,[x*.105,.285,.225],h,[-.75,0,0],[1,1,.35])}mk(new T.TorusGeometry(.345,.018,8,40),std(0x2a1a10,.6),[0,.20,-.05],h,[Math.PI/2-.30,0,0])}
"""+a[j:]
i=a.index("const MITT=mitt(),MITT2");j=a.index("// speed lines");a=a[:i]+"const MITT=mitt();\n"+a[j:]
i=a.index("const peelG=");j=a.index("// banner 59");a=a[:i]+a[j:]
i=a.index("zt[p]=tx");a=a.replace("const zm=new T.ShaderMaterial","""const zw={};const wetT=p=>{if(zw[p])return zw[p];const im=zt[p].image,k=document.createElement('canvas');k.width=im.width;k.height=im.height;const c=k.getContext('2d');c.drawImage(im,0,0);c.globalCompositeOperation='source-atop';let s=7;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};
 for(let i=0;i<46;i++){const x=r()*k.width,y=(r()**1.25)*k.height*.78,R=10+r()*r()*70;const g=c.createRadialGradient(x-R*.3,y-R*.35,R*.05,x,y,R);const pu=r()>.35;g.addColorStop(0,pu?'rgba(255,214,178,.98)':'rgba(255,240,170,.98)');g.addColorStop(.35,pu?'rgba(255,146,104,.93)':'rgba(250,205,80,.93)');g.addColorStop(1,pu?'rgba(238,104,78,.9)':'rgba(226,160,40,.9)');c.fillStyle=g;c.beginPath();const n=48;for(let q=0;q<=n;q++){const a=q/n*6.283,w=R*(.82+.13*Math.sin(a*3+i)+.09*Math.sin(a*5+i*2.3));c[q?'lineTo':'moveTo'](x+Math.cos(a)*w,y+Math.sin(a)*w)}c.fill();const L=R*(.8+2.4*r()),w=R*.2;c.beginPath();c.roundRect(x-w,y,w*2,L+R*.3,w);c.fill();c.beginPath();c.arc(x,y+L+R*.25,w*1.4,0,7);c.fill();c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.ellipse(x-R*.3,y-R*.35,R*.16,R*.09,-.6,0,7);c.fill()}
 for(let i=0;i<34;i++){c.save();c.translate(r()*k.width,r()*k.height*.75);c.rotate(r()*6);c.fillStyle=r()>.5?'#ffb48c':'#fbeec0';c.beginPath();c.ellipse(0,0,14,6,0,0,7);c.fill();c.restore()}
 const t=new T.CanvasTexture(k);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return zw[p]=t};
const zm=new T.ShaderMaterial""")
i=a.index("c.fillStyle='#1c3a78';c.fillRect(0,0,w,h);c.strokeStyle='#f4efe0';c.lineWidth=36");j=a.index("})}),{sc:.8,flat:1}",i)
a=a[:i]+"c.fillStyle='#17614f';c.fillRect(0,0,w,h);c.strokeStyle='#fff4d6';c.lineWidth=36;c.strokeRect(44,44,w-88,h-88);c.save();c.translate(512,735);c.fillStyle='#ffb52e';c.beginPath();c.arc(0,0,215,0,7);c.fill();c.fillStyle='#fff0d2';c.beginPath();c.arc(0,0,192,0,7);c.fill();for(let k=0;k<10;k++){c.save();c.rotate(k*.6283);c.fillStyle='#ff7a5c';c.beginPath();c.moveTo(16,0);c.arc(0,0,172,-.26,.26);c.closePath();c.fill();c.restore()}c.restore();c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=34;c.strokeStyle='#12332c';let f=170;do{c.font=`900 ${f-=4}px Poppins`}while(c.measureText('GRAPEFRUIT').width>850);c.strokeText('GRAPEFRUIT',w/2,200);c.fillStyle='#ffd23e';c.fillText('GRAPEFRUIT',w/2,200);c.font='900 190px Poppins';c.strokeText('LEAGUE',w/2,400);c.fillStyle='#fff';c.fillText('LEAGUE',w/2,400);"+a[j:]
open('actors.js','w').write(a)
t=open('/home/claude/zukblip-media/pipeline3js/potato/sets.js').read()
i=t.index("// lights\n");t=t[i:]
t=t.replace("vec3 base=mix(vec3(.55,.34,.20),vec3(.85,.86,.92),vb.w),c=base","vec3 base=vb.w>1.5?vec3(1.05,.62,.42):mix(vec3(.72,.52,.34),vec3(1.15,1.17,1.22),vb.w),c=base").replace("vec3(.16,.20,.42),smoothstep(0.,.8,r.y)","vec3(.25,.45,.85),smoothstep(0.,.8,r.y)").replace("vec3(.16,.13,.09)","vec3(.30,.28,.18)")
i=t.index("// ---------- fireworks");j=t.index("// ---------- post");t=t[:i]+t[j:]
open('sets.js','w').write(t)
