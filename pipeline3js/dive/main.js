import * as THREE from 'three';
import {mergeGeometries as MG} from 'three/addons/utils/BufferGeometryUtils.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
const W=+(new URLSearchParams(location.search).get('w')||540),HH=Math.round(W*16/9);
const v=document.getElementById('v');v.width=W;v.height=HH;const cx=v.getContext('2d');window.v=v;
let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},ru=(a,b)=>a+(b-a)*rnd(),pick=a=>a[Math.floor(rnd()*a.length)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,HH,false);
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.92;
const S=new THREE.Scene(),C=new THREE.PerspectiveCamera(78,9/16,.05,40000);
const HAZE=new THREE.Color(.60,.74,.88);S.fog=new THREE.FogExp2(HAZE,.000105);
const SD=new THREE.Vector3(.55,.72,.42).normalize();
const SUN=new THREE.DirectionalLight(0xfff0d8,4.1);SUN.castShadow=true;SUN.shadow.mapSize.set(4096,4096);SUN.shadow.bias=-.0004;SUN.shadow.normalBias=.03;S.add(SUN,SUN.target);
S.add(new THREE.HemisphereLight(0xbfdcff,0x7d8a63,1.15));
// sky
const sky=new THREE.Mesh(new THREE.SphereGeometry(30000,32,20),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:{s:{value:SD}},vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
fragmentShader:'varying vec3 d;uniform vec3 s;void main(){vec3 n=normalize(d);float h=max(n.y,0.);vec3 c=mix(vec3(.62,.77,.92),vec3(.06,.24,.62),pow(h,.55));float q=max(dot(n,s),0.);c+=vec3(1.,.85,.6)*(pow(q,900.)*12.+pow(q,12.)*.18);gl_FragColor=vec4(c,1.);}'}));S.add(sky);
{const pm=new THREE.PMREMGenerator(R),es=new THREE.Scene();es.add(sky.clone());const g=new THREE.Mesh(new THREE.CircleGeometry(20000,24),new THREE.MeshBasicMaterial({color:0x6f8a66}));g.rotation.x=-Math.PI/2;g.position.y=-200;es.add(g);S.environment=pm.fromScene(es,.02,1,40000).texture;S.environmentIntensity=.5}
const TL=new THREE.TextureLoader(),wait=[];const tx=(f,r,s=1)=>{let t;wait.push(new Promise(k=>{t=TL.load('tex/'+f+'.jpg',()=>k())}));t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(r,r);if(s)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const M=(c,r=.7,m=0,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
const NG=`float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return ns(p)*.5+ns(p*2.1+7.)*.25+ns(p*4.3+3.)*.15+ns(p*9.1)*.1;}
float river(vec2 p){return abs(p.x+760.-260.*sin(p.y*.0019)-90.*sin(p.y*.0052+2.))-58.-14.*sin(p.y*.004);}
float wood(vec2 p){float k=1e5;vec3 f[6];f[0]=vec3(560.,-330.,190.);f[1]=vec3(1350.,420.,420.);f[2]=vec3(-1500.,-150.,330.);f[3]=vec3(-180.,1500.,360.);f[4]=vec3(-1650.,1350.,450.);f[5]=vec3(1700.,1700.,430.);for(int i=0;i<6;i++)k=min(k,length(p-f[i].xy)-f[i].z*(1.+.12*sin(4.*atan(p.y-f[i].y,p.x-f[i].x)+float(i))));return k;}
float coast(float x){return -930.+110.*sin(x*.0011)+60.*sin(x*.0031+1.);}`;
const river=(x,z)=>Math.abs(x+760-260*Math.sin(z*.0019)-90*Math.sin(z*.0052+2))-58-14*Math.sin(z*.004),WD=[[560,-330,190],[1350,420,420],[-1500,-150,330],[-180,1500,360],[-1650,1350,450],[1700,1700,430]],wood=(x,z)=>Math.min(...WD.map(([a,b,c],i)=>Math.hypot(x-a,z-b)-c*(1+.12*Math.sin(4*Math.atan2(z-b,x-a)+i)))),dtn=(x,z)=>Math.hypot(x-760,z-980)<430;
const coast=x=>-930+110*Math.sin(x*.0011)+60*Math.sin(x*.0031+1);
// ---------- ground (procedural town plan, metres)
const gm=M(0xffffff,.95);gm.onBeforeCompile=s=>{s.uniforms.uT=uT;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 wp;').replace('#include <begin_vertex>','#include <begin_vertex>\nwp=(modelMatrix*vec4(position,1.)).xyz;');
s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 wp;uniform float uT;\n'+NG+`
vec3 gcol(vec2 p,float d,out float rg){rg=.95;float fw=clamp(d*.0016,.05,8.);float n=fb(p*.012),n2=fb(p*.9),n3=fb(p*.13);
 vec3 gr=mix(vec3(.085,.16,.035),vec3(.17,.25,.06),n3);gr*=.72+.6*mix(n2,.5,smoothstep(60.,500.,d));
 vec3 c=gr;float town=1.-smoothstep(2600.,3100.,length(p*vec2(.85,1.)));
 // farmland outside
 vec2 fc=floor(p/vec2(420.,300.)),ff=fract(p/vec2(420.,300.));float fr=h2(fc);vec3 fa=fr<.3?vec3(.30,.27,.10):fr<.55?vec3(.12,.22,.05):fr<.8?vec3(.20,.25,.08):vec3(.05,.10,.03);fa*=.85+.3*sin((fr>.5?p.x:p.y)*.35)*smoothstep(1800.,200.,d)+.25*n;float fe=min(min(ff.x,1.-ff.x)*420.,min(ff.y,1.-ff.y)*300.);fa=mix(vec3(.33,.29,.2),fa,smoothstep(3.,3.+fw*2.,fe));c=mix(fa,c,town);
 // streets
 float sx=abs(mod(p.x-100.,200.)-100.);sx=100.-sx;float sz=abs(mod(p.y-40.,80.)-40.);sz=40.-sz;
 float ax=sx,az=sz;float rd=min(ax-5.,az-4.);float lawn=step(0.,rd);
 vec3 asph=vec3(.10,.10,.105)*(.8+.5*n2);vec3 walk=vec3(.47,.45,.41)*(.85+.25*n2);
 vec3 st=asph;float cz=abs(az),cxn=abs(ax);float dash=step(.5,fract(p.x/6.)),dashz=step(.5,fract(p.y/6.));
 if(cz<4.&&cxn>7.)st=mix(st,vec3(.75,.6,.15),(1.-smoothstep(.1,.1+fw,cz))*dash*.9);
 if(cxn<5.&&cz>6.)st=mix(st,vec3(.8),(1.-smoothstep(.1,.1+fw,cxn))*dashz*.9);
 if(cxn<4.6&&cz>4.6&&cz<7.)st=mix(st,vec3(.8),step(.5,fract(p.x/1.1))*.85);
 float sw=1.-smoothstep(2.,2.+fw,rd);vec3 tn=mix(c,walk,sw*smoothstep(0.,.0+fw,rd+.01));tn=mix(st,tn,smoothstep(-fw*.5,fw*.5,rd));
 // driveways
 float lot=mod(p.x+10.,20.);float fz=sz; if(fz>6.&&fz<15.&&ax>10.){float dv=1.-smoothstep(1.5,1.5+fw,abs(lot-15.5));tn=mix(tn,walk*.95,dv);}
 c=mix(c,tn,town);
 // pool park block
 if(abs(p.x)<93.&&abs(p.y)<34.){c=gr*1.08;float pk=smoothstep(-.3,.3,sin(p.x*1.4)*.5)*.12;c*=1.+pk;
  vec2 q=p-vec2(0.,-3.);float path=min(abs(abs(q.x)-42.),abs(q.y-22.+4.*sin(q.x*.06)));c=mix(c,vec3(.55,.48,.38),1.-smoothstep(1.3,1.5+fw,path));
  if(p.x>58.){c=asph*1.1;float ln=abs(mod(p.x,3.)-1.5);float rw=abs(abs(p.y)-16.);if(rw<5.5&&rw>.3)c=mix(c,vec3(.8),1.-smoothstep(.06,.07+fw,abs(ln-1.45)));}
  if(p.x<-50.&&p.x>-86.){vec2 t=p-vec2(-68.,0.);c=vec3(.08,.20,.34);vec2 a=abs(t);if(a.x<5.5*1.&&a.y<12.)c=vec3(.10,.30,.16);float l=min(abs(a.x-5.5),abs(a.y-12.));if(a.x<5.6&&a.y<12.1)c=mix(c,vec3(.9),1.-smoothstep(.05,.06+fw,min(l,min(abs(a.x-4.1),abs(a.y-6.4)))));}
 }
 if(length(p-vec2(760.,980.))<450.&&rd>0.)c=mix(walk*.8,asph*1.8,step(.5,ns(p*.03)));
 float wd=wood(p);c=mix(vec3(.035,.085,.02)*(.7+.7*n2),c,smoothstep(0.,6.+fw,wd));
 {float rv=river(p);if(p.y>coast(p.x)){bool br=(az<5.&&mod(floor((p.y-40.)/80.+.5),4.)<.5);c=mix(c,vec3(.30,.36,.16),1.-smoothstep(0.,16.,rv));if(!br){vec3 rw=mix(vec3(.03,.17,.22),vec3(.07,.30,.30),smoothstep(-45.,0.,rv));c=mix(rw,c,smoothstep(-1.,1.+fw,rv));if(rv<0.)rg=.15;}}}
 // beach + sea
 float k=p.y-coast(p.x);vec3 sand=vec3(.72,.60,.42)*(.9+.2*n2);c=mix(c,sand,1.-smoothstep(70.,76.+fw,k));c=mix(c,sand*.62,1.-smoothstep(4.,16.,k));
 if(k<2.){float dp=-k;vec3 w=mix(vec3(.10,.52,.50),vec3(.02,.20,.34),smoothstep(0.,260.,dp));w=mix(w,vec3(.008,.07,.19),smoothstep(200.,1700.,dp));w*=.85+.35*fb(p*.006+uT*.01);float wv=ns(p*vec2(.03,.16)+vec2(uT*.1,uT*.5));w+=.05*(wv-.5)*smoothstep(3000.,300.,d);
  float f1=abs(dp-6.-5.*sin(p.x*.05+uT*.7)-10.*ns(p*.03)),f2=abs(dp-38.-9.*sin(p.x*.02-uT*.5)-26.*ns(p*.02+4.));w=mix(w,vec3(.92),(1.-smoothstep(1.,4.+fw,f1))*.9+(1.-smoothstep(.6,3.+fw,f2))*.75*ns(p*.05+9.));c=w;rg=.22;}
 float cs=smoothstep(.56,.72,fb(p*.00085+vec2(uT*.002,3.)));c*=1.-.42*cs*smoothstep(120.,900.,length(p));return c;}`)
.replace('#include <map_fragment>','float rgg;diffuseColor.rgb=gcol(wp.xz,length(vViewPosition),rgg);').replace('#include <roughnessmap_fragment>','float roughnessFactor=rgg;')};
const uT={value:0};
const PX=6.5,PZ0=-19,PZ1=7; // pool x half width, z range
{const sh=new THREE.Shape();sh.moveTo(-30000,-30000);sh.lineTo(30000,-30000);sh.lineTo(30000,30000);sh.lineTo(-30000,30000);const ho=new THREE.Path();ho.moveTo(-PX,-PZ0);ho.lineTo(PX,-PZ0);ho.lineTo(PX,-PZ1);ho.lineTo(-PX,-PZ1);sh.holes.push(ho);const g=new THREE.ShapeGeometry(sh);g.rotateX(-Math.PI/2);const m=new THREE.Mesh(g,gm);m.receiveShadow=true;S.add(m);
}
// ---------- pool
const add=(g,m,x=0,y=0,z=0,o={})=>{const q=new THREE.Mesh(g,m);q.position.set(x,y,z);q.castShadow=o.c!==0;q.receiveShadow=true;if(o.r)q.rotation.set(...o.r);(o.p||S).add(q);return q};
const B=(w,h,d)=>new THREE.BoxGeometry(w,h,d);
{const dk=M(0xffffff,.8,0,{map:tx('concrete_floor_02',1)});dk.color.set(0xe9dcc4);const sh=new THREE.Shape();const rr=(s,x0,y0,x1,y1)=>{s.moveTo(x0,y0);s.lineTo(x1,y0);s.lineTo(x1,y1);s.lineTo(x0,y1)};rr(sh,-15,-16,15,27);const ho=new THREE.Path();rr(ho,-PX,-PZ1,PX,-PZ0);sh.holes.push(ho);const g=new THREE.ExtrudeGeometry(sh,{depth:.12,bevelEnabled:false});g.rotateX(-Math.PI/2);const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*.28,u.getY(i)*.28);add(g,dk,0,0,0);
 // paving joints + coping
 const jm=M(0x8f8470,.9),jj=[];for(let x=-15;x<=15;x+=1.5)for(const[a,b]of Math.abs(x)<PX?[[-27,PZ0],[PZ1,16]]:[[-27,16]]){const q=B(.03,.01,b-a);q.translate(x,.123,(a+b)/2);jj.push(q)}for(let z=-27;z<=16;z+=1.5)for(const[a,b]of z>PZ0&&z<PZ1?[[-15,-PX],[PX,15]]:[[-15,15]]){const q=B(b-a,.01,.03);q.translate((a+b)/2,.123,z);jj.push(q)}add(MG(jj),jm,0,0,0,{c:0});
 const cp=M(0xf6f3ea,.45),L=PZ1-PZ0,zc=(PZ1+PZ0)/2,cc=[];const c1=(w,d,x,z)=>{const q=B(w,.1,d);q.translate(x,.15,z);cc.push(q)};c1(.45,L+.9,-PX-.2,zc);c1(.45,L+.9,PX+.2,zc);c1(2*PX+.9,.45,0,PZ0-.2);c1(2*PX+.9,.45,0,PZ1+.2);add(MG(cc),cp)}
const wm=new THREE.ShaderMaterial({fog:false,uniforms:{uT,s:{value:SD},uh:{value:HAZE},fd:{value:.000105},tw:{value:0}},vertexShader:'varying vec3 w;void main(){vec4 q=modelMatrix*vec4(position,1.);w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',
fragmentShader:NG+`varying vec3 w;uniform float uT,fd,tw;uniform vec3 s,uh;
float ht(vec2 p){return .5*sin(p.x*1.9+uT*2.1+1.3*sin(p.y*.9+uT))+.5*sin(p.y*2.3-uT*1.7+1.2*sin(p.x*1.1-uT*.8))+.35*sin(dot(p,vec2(3.1,2.3))+uT*3.)+.5*(ns(p*3.+uT)-.5);}
float vor(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y);vec2 o=vec2(h2(i+g),h2(i+g+31.));o=.5+.42*sin(uT*1.6+6.28*o);float d=length(g+o-f);if(d<a){b=a;a=d;}else if(d<b)b=d;}return b-a;}
vec3 flo(vec2 p){vec3 c=vec3(.62,.90,.93);vec2 t=fract(p*3.);float e=min(min(t.x,1.-t.x),min(t.y,1.-t.y));c*=mix(.86,1.,smoothstep(.02,.07,e));c*=.94+.1*h2(floor(p*3.));
 for(int k=-1;k<2;k++){float d=abs(p.x-float(k)*4.3);if(d<.16&&p.y>-17.5&&p.y<5.5)c=vec3(.03,.10,.30);}
 float r=length(p-vec2(0.,-3.5));if(r<2.6)c=mix(r<.55?vec3(.95,.12,.08):r<1.25?vec3(.97):r<1.95?vec3(.95,.12,.08):vec3(.97),c,smoothstep(2.5,2.6,r));return c;}
void main(){vec2 p=w.xz;vec3 V=normalize(cameraPosition-w);float d=length(cameraPosition-w);float lod=1.-smoothstep(60.,500.,d);float e=.06;float h=ht(p);vec3 n=normalize(vec3((h-ht(p+vec2(e,0.)))*.10/e*lod,1.,(h-ht(p+vec2(0.,e)))*.10/e*lod));
 vec3 rf=refract(-V,n,1./1.33);float dp=p.y>-8.?3.6:mix(3.6,1.4,smoothstep(-8.,-18.,p.y));vec2 b=p+rf.xz/max(-rf.y,.25)*dp;
 vec3 c=flo(clamp(b,vec2(-6.5,-19.),vec2(6.5,7.)));bool wl=b.x<-6.5||b.x>6.5||b.y<-19.||b.y>7.;if(wl)c*=.78;
 float ca=pow(1.-smoothstep(0.,.22,vor(b*.75+h*.1)),2.)*lod;c*=.80+.42*ca;c*=exp(-vec3(.34,.055,.03)*(dp+1.2));c*=vec3(.95,1.06,1.1);{float q=length(b-vec2(0.,-3.5));if(!wl&&q<2.6){vec3 t=(q<.55||(q>1.2&&q<1.9))?vec3(.80,.07,.06):vec3(.78,.88,.90);c=mix(t*(.85+.3*ca),c,smoothstep(2.5,2.6,q));}}
 float tws=step(9.,0.);float F=.02+.98*pow(1.-max(dot(n,V),0.),5.);vec3 r=reflect(-V,n);vec3 sk=mix(vec3(.62,.77,.92),vec3(.10,.30,.66),pow(max(r.y,0.),.55));c=mix(c,sk,F);
 float g=pow(max(dot(r,s),0.),500.);c+=vec3(1.,.95,.85)*g*9.;
 c=mix(c,uh,1.-exp(-fd*fd*d*d));gl_FragColor=vec4(c*1.15,1.);}`});
{const g=new THREE.PlaneGeometry(2*PX,PZ1-PZ0);g.rotateX(-Math.PI/2);const m=new THREE.Mesh(g,wm);m.position.set(0,.02,(PZ0+PZ1)/2);S.add(m)}
// lane ropes at the shallow side, ladders
{const f=[new THREE.SphereGeometry(.07,8,6)],A=new THREE.InstancedMesh(f[0],M(0xffffff,.4),400);let i=0;const c=new THREE.Color(),m=new THREE.Matrix4();for(const x of[-4.9,4.9])for(let k=0;k<160;k++){m.setPosition(x,.06,PZ0+.2+k*.16);A.setMatrixAt(i,m);A.setColorAt(i++,c.set(k%12<6?0xe8332a:0xffffff))}A.count=i;A.castShadow=true;S.add(A)
const st=M(0xe6ebee,.15,1);for(const[x,z]of[[PX,-13],[-PX,-13],[PX,3],[-PX,3]]){const s=Math.sign(x);for(const q of[-.28,.28]){const t=new THREE.TorusGeometry(.38,.025,8,20,Math.PI);add(t,st,x+s*.1,.5,z+q);add(new THREE.CylinderGeometry(.025,.025,.5,8),st,x-s*.28,.25,z+q);add(new THREE.CylinderGeometry(.025,.025,.4,8),st,x+s*.48,.32,z+q)}}}
// inflatables
const ring=add(new THREE.TorusGeometry(.62,.24,16,40),M(0xffc928,.25),3.4,.16,-9,{r:[Math.PI/2,0,0]});
const duck=new THREE.Group();{const y=M(0xffb7cf,.28);add(new THREE.TorusGeometry(.8,.34,16,36),y,0,.2,0,{p:duck,r:[Math.PI/2,0,0]});const cv=new THREE.CatmullRomCurve3([[0,.3,-.85],[0,.9,-1.05],[0,1.45,-.95],[0,1.6,-1.25],[0,1.45,-1.45]].map(a=>new THREE.Vector3(...a)));add(new THREE.TubeGeometry(cv,24,.15,12),y,0,0,0,{p:duck});add(new THREE.SphereGeometry(.2,16,12),y,0,1.5,-1.35,{p:duck});add(new THREE.ConeGeometry(.1,.3,12),M(0x222222,.4),0,1.38,-1.6,{p:duck,r:[-2.3,0,0]})}duck.position.set(-3,0,-12);S.add(duck);
// ---------- people (simple, smooth)
const cap=(r,l)=>new THREE.CapsuleGeometry(r,l,6,12);
function man(x,z,ry,lie,sk,cl1,hat){const g=new THREE.Group(),s=M(sk,.6),c=M(cl1,.8),P={p:g};if(lie){add(cap(.17,.35),s,0,.52,0,{p:g,r:[Math.PI/2,0,0]});add(cap(.17,.16),c,0,.52,.38,{p:g,r:[Math.PI/2,0,0]});for(const q of[-.1,.1])add(cap(.07,.66),s,q,.5,.9,{p:g,r:[Math.PI/2,0,0]});for(const q of[-1,1])add(cap(.05,.5),s,q*.3,.48,.05,{p:g,r:[Math.PI/2,0,q*.3]});add(new THREE.SphereGeometry(.12,14,10),s,0,.58,-.5,P);add(new THREE.SphereGeometry(.13,14,10),M(hat,.9),0,.57,-.56,P)}
else{add(cap(.17,.36),s,0,1.2,0,P);add(cap(.17,.14),c,0,.9,0,P);for(const q of[-.1,.1])add(cap(.075,.62),s,q,.45,0,P);for(const q of[-1,1])add(cap(.05,.42),s,q*.27,1.5,-.12,{p:g,r:[-.5,0,-q*.5]});add(new THREE.SphereGeometry(.12,14,10),s,0,1.68,0,P);add(new THREE.SphereGeometry(.128,14,10),M(hat,.9),0,1.71,.03,P)}g.position.set(x,.12,z);g.rotation.y=ry;S.add(g);return g}
const SK=[0xe0a582,0xc98a63,0x8a5a3c,0xf0c0a0,0x6b4630],CO=[0xe23b2e,0x1f6fd6,0xffc21c,0x12a67c,0xf25c9a,0xffffff],HA=[0x2a1a10,0x6b4423,0xd9b26a,0x111111];
{const wood=M(0xffffff,.7,0,{map:tx('wood_planks_grey',.5)});wood.color.set(0xd9b48a);const cu=()=>M(pick(CO),.85);
for(const s of[-1,1])for(let k=0;k<9;k++){const z=-24+k*3.9,x=s*11;const g=new THREE.Group();add(B(.75,.08,2),wood,0,.34,0,{p:g});for(const[a,b]of[[-.3,-.85],[.3,-.85],[-.3,.85],[.3,.85]])add(B(.07,.32,.07),wood,a,.16,b,{p:g});add(B(.68,.1,1.9),M(k%2?0xffffff:0x2f86d1,.9),0,.42,0,{p:g});add(B(.5,.09,.3),cu(),0,.5,-.8,{p:g});g.position.set(x,.12,z);S.add(g);if(rnd()<.6)man(x,z-.2,0,1,pick(SK),pick(CO),pick(HA));
 if(k%2===0){const u=new THREE.Group(),n=8,c1=M(pick(CO),.8,0,{side:2}),c2=M(0xffffff,.8,0,{side:2});for(let i=0;i<n;i++)add(new THREE.ConeGeometry(1.5,.5,3,1,true,i*Math.PI*2/n,Math.PI*2/n),i%2?c1:c2,0,2.5,0,{p:u});add(new THREE.CylinderGeometry(.035,.035,2.5,8),M(0xeeeeee,.4),0,1.25,0,{p:u});u.position.set(x+s*1.5,.12,z+1.7);S.add(u)}}
for(const[x,z,r]of[[-8.5,-4,-1.2],[-8.9,-2.9,-1.3],[8.2,-6,1.2],[8.6,-5,1.3],[8.3,1,1.6],[-8.3,-15,-1.5],[-3,-21,Math.PI],[-1.8,-21.4,Math.PI],[2.5,-21.2,Math.PI],[3.4,-20.8,Math.PI]])man(x,z,r,0,pick(SK),pick(CO),pick(HA));
const hd=M(0x35602a,.95);for(const[x,z,w,d]of[[-15.6,-5.5,1,43],[15.6,-5.5,1,43],[0,-27.6,32,1]])add(B(w,1.1,d),hd,x,.55,z)}
// ---------- town instancing
const col=(g,c)=>{g=g.index?g.toNonIndexed():g;const n=g.attributes.position.count,a=new Float32Array(n*3),k=new THREE.Color(c);for(let i=0;i<n;i++)a.set([k.r,k.g,k.b],i*3);g.setAttribute('color',new THREE.BufferAttribute(a,3));g.deleteAttribute('uv');return g};
const bx=(w,h,d,x,y,z,c,r)=>{const g=B(w,h,d);if(r)g.rotateX(r);g.translate(x,y,z);return col(g,c)};
const gable=(w,h,d,y,c,o=.5,x=0,z=0)=>{const a=w/2+o,b=d/2+o,p=[-a,0,b,a,0,b,a,h,0,-a,0,b,a,h,0,-a,h,0,a,0,-b,-a,0,-b,-a,h,0,a,0,-b,-a,h,0,a,h,0,-a,0,-b,-a,0,b,-a,h,0,a,0,b,a,0,-b,a,h,0];const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.computeVertexNormals();g.translate(x,y,z);return col(g,c)};
const RC=[0x6b3b2a,0x8a4a32,0x4a4a4e,0x3b3f47,0x7a5a44,0x9a5a3a],WC=[0xe9e2d2,0xd8c7a6,0xc9d3d6,0xf0ece4,0xb9a58a,0xa9b9a4];
const house=(rc,wc,L)=>{const a=[bx(10,4.6,8,0,2.3,0,wc),gable(10,2.5,8,4.6,rc)];if(L)a.push(bx(5,3.2,6,6.5,1.6,2,wc),gable(5,1.6,6,3.2,rc,.4,6.5,2),bx(3.4,2.3,.1,7,1.2,5.05,0xf4f4f0),bx(1.1,2.2,.12,0,1.1,4.05,0x5a2d1c),bx(.8,1.6,.8,-3,7,.8,0x7d4a3a),...[-3.2,-1.6,1.8,3.4].flatMap(x=>[bx(1.05,1.1,.1,x,1.9,4.04,0x23323f),bx(1.05,1.1,.1,x,3.6,4.04,0x23323f),bx(1.05,1.1,.1,x,2.4,-4.04,0x23323f)]),bx(3.2,.1,1.9,-.5,5.95,2.2,0x101c38,.52),bx(5,.15,3,0,.1,-6,0xb89a78));return MG(a)};
const VM=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85});
const inBlock=(x,z)=>Math.abs(x)<100&&Math.abs(z)<40;
const near={},farh={},trN=[],trF=[],cars=[],pools=[],shd=[];
for(let bxk=-16;bxk<=16;bxk++)for(let bz=-11;bz<=36;bz++){const X=bxk*200,Z=bz*80;if(!bxk&&!bz)continue;if(Math.hypot(X*.85,Z)>2700)continue;const park=rnd()<.035;
 for(const s of[-1,1])for(let k=0;k<9;k++){const x=X-80+k*20,z=Z+s*19;if(z-coast(x)<150||river(x,z)<22||dtn(x,z)||wood(x,z)<12)continue;const d=Math.hypot(x,z);if(!park&&rnd()<.96){const t=Math.floor(rnd()*6),o=[x+ru(-1,0),z+ru(-1,1),s>0?0:Math.PI,ru(.9,1.1)];(d<520?near:farh)[t]??=[];(d<520?near:farh)[t].push(o);if(rnd()<.22)pools.push([x-5,Z+s*6,ru(.8,1.2)]);if(d<520&&rnd()<.7)cars.push([x+6.5,Z+s*29.5,0])}
  const nt=park?4:d<520?2:1;for(let q=0;q<nt;q++){const tx_=x+ru(-9,9),tz=park?Z+ru(-28,28):Z+s*(rnd()<.5?ru(2,8):ru(29.5,31));(d<420?trN:trF).push([tx_,tz,ru(.75,1.35)])}}}
for(let i=0;i<46;i++){const x=ru(-92,54),z=rnd()<.5?ru(-33,-29):ru(21,33);trN.push([x,z,ru(.8,1.3)])}for(let i=0;i<26;i++)trN.push([ru(-48,-18),ru(-33,33),ru(.8,1.3)],[ru(19,55),ru(-33,33),ru(.8,1.3)]);
for(let i=0;i<60;i++){const s=pick([-1,1]);cars.push([60+Math.floor(rnd()*11)*3+1.5,s*16+pick([-1,1])*2.9,0])}
for(let i=0;i<1400;i++){const z=Math.round(ru(-9,30))*80+40,x=ru(-2300,2300),sd_=pick([-1,1]);if(z-coast(x)<110||river(x,z)<8||wood(x,z)<5)continue;cars.push([x,z+sd_*1.9,Math.PI/2])}for(let i=0;i<500;i++){const x=Math.round(ru(-12,12))*200+100,z=ru(-700,2300),q=pick([-1,1]);if(z-coast(x)<110||river(x,z)<8||wood(x,z)<5)continue;cars.push([x+q*2.4,z,0])}
for(const[a,b,c]of WD)for(let i=0;i<c*c*.021;i++){const q=ru(0,6.283),e=c*1.1*Math.sqrt(rnd()),x=a+e*Math.cos(q),z=b+e*Math.sin(q);if(wood(x,z)<-2&&river(x,z)>4)trF.push([x,z,ru(1,1.9)])}
const O=new THREE.Object3D(),K=new THREE.Color();
const inst=(g,m,a,f,sh=1)=>{const I=new THREE.InstancedMesh(g,m,a.length);a.forEach((e,i)=>{O.position.set(0,0,0);O.rotation.set(0,0,0);O.scale.set(1,1,1);f(e,i,I);O.updateMatrix();I.setMatrixAt(i,O.matrix)});I.castShadow=!!sh;I.receiveShadow=true;I.frustumCulled=false;S.add(I);return I};
for(let t=0;t<6;t++){if(near[t])inst(house(RC[t],WC[t],1),VM,near[t],([x,z,r,s])=>{O.position.set(x,0,z);O.rotation.y=r;O.scale.setScalar(s)});if(farh[t])inst(house(RC[t],WC[t],0),VM,farh[t],([x,z,r,s])=>{O.position.set(x,0,z);O.rotation.y=r;O.scale.set(s*1.15,s,s)})}
const blob=(n,d,sp)=>{const a=[];for(let i=0;i<n;i++){const g=new THREE.IcosahedronGeometry(ru(1.5,2.3)*(n>1?1:1.7),d),p=g.attributes.position,o=[ru(-sp,sp),ru(4.3,6.6),ru(-sp,sp)];const cc=new Float32Array(p.count*3);for(let k=0;k<p.count;k++){const x=p.getX(k),y=p.getY(k),z=p.getZ(k),q=1+.16*Math.sin(x*4.1+i)*Math.sin(y*3.7+i*2)*Math.cos(z*4.3);p.setXYZ(k,x*q+(n>1?o[0]:0),y*q*.85+(n>1?o[1]:5.3),z*q+(n>1?o[2]:0));const l=.55+.3*(y/2.3)+.25*rnd();cc.set([.10*l,.215*l,.045*l],k*3)}g.setAttribute('color',new THREE.BufferAttribute(cc,3));g.deleteAttribute('uv');const nn=g.attributes.normal,ox=n>1?o[0]:0,oy=n>1?o[1]:5.3,oz=n>1?o[2]:0;for(let k=0;k<p.count;k++){const w=new THREE.Vector3(p.getX(k)-ox,p.getY(k)-oy,p.getZ(k)-oz).normalize();nn.setXYZ(k,w.x,w.y,w.z)}a.push(g.index?g.toNonIndexed():g)}const tr=new THREE.CylinderGeometry(.16,.28,4.4,6);tr.translate(0,2.2,0);a.push(col(tr,0x4a3626));return MG(a)};
const tm=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.95});for(const q of[tm])q.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 wp;').replace('#include <project_vertex>','#include <project_vertex>\nwp=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 wp;\n'+NG).replace('#include <color_fragment>','#include <color_fragment>\nfloat lf=ns(wp.xz*3.1+wp.y*2.)*.6+ns(wp.zx*7.3-wp.y*5.)*.4;float lw=smoothstep(900.,40.,length(vViewPosition));diffuseColor.rgb*=mix(1.,.35+1.35*lf,lw);').replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nnormal=normalize(normal+lw*.9*(vec3(ns(wp.xz*2.7+wp.y),ns(wp.yx*2.9+4.),ns(wp.zy*3.1+9.))-.5));')};
for(let q=0;q<3;q++){const g=blob(8,2,1.9);inst(g,tm,trN.filter((_,i)=>i%3===q),([x,z,s],i,I)=>{O.position.set(x,0,z);O.rotation.y=i*1.7;O.scale.setScalar(s);I.setColorAt(i,K.setRGB(ru(.8,1.35),ru(.85,1.2),ru(.7,1.1)))})}
inst(blob(3,1,1.5),tm,trF,([x,z,s],i,I)=>{O.position.set(x,0,z);O.rotation.y=i;O.scale.setScalar(s*1.1);I.setColorAt(i,K.setRGB(ru(.8,1.35),ru(.85,1.2),ru(.7,1.1)))});
{const g=MG([bx(1.8,.7,4.3,0,.65,0,0xffffff),bx(1.6,.6,2.2,0,1.25,-.2,0x18222c),bx(1.45,.08,1.7,0,1.57,-.2,0xffffff)]);inst(g,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.25,metalness:.2}),cars,([x,z,r],i,I)=>{O.position.set(x,0,z);O.rotation.y=r;I.setColorAt(i,K.set(pick([0xffffff,0xdddddd,0x15171a,0xb3221c,0x1d4f9a,0x8a8f94,0x3c4043])))})}
inst((()=>{const g=new THREE.CylinderGeometry(2.6,2.6,.16,20);g.scale(1,1,.65);return col(g,0x35c3d8)})(),new THREE.MeshStandardMaterial({vertexColors:true,roughness:.1,emissive:0x0a3a44}),pools,([x,z,s])=>{O.position.set(x,.1,z);O.scale.setScalar(s)},0);
// beach hotels
{const cv=document.createElement('canvas');cv.width=128;cv.height=256;const c=cv.getContext('2d');c.fillStyle='#efe9df';c.fillRect(0,0,128,256);for(let y=0;y<16;y++)for(let x=0;x<8;x++){c.fillStyle=pick(['#27506e','#1d3f5a','#3b6f8f','#8fb5c9']);c.fillRect(x*16+2,y*16+4,12,9);c.fillStyle='#cfc8bb';c.fillRect(x*16,y*16+13,16,2)}const t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;const mt=M(0xffffff,.5,0,{map:t}),H=[];for(let x=-3000;x<3000;x+=ru(45,95)){const h=ru(22,105)*(Math.abs(x)<1400?1:.6),w=ru(20,38),z=coast(x)+ru(95,128);const g=B(w,h,ru(16,24)),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*Math.round(w/12),u.getY(i)*Math.round(h/48+.5));g.translate(x,h/2,z);H.push(g);const r=B(w*.4,4,7);r.translate(x,h+2,z);H.push(r)}for(let i=0;i<9;i++)for(let j=0;j<10;j++)for(const q of[-1,1]){const x=400+i*96-20,z=560+j*80+q*18;if(!dtn(x,z))continue;const e=Math.hypot(x-760,z-980),h=ru(14,40)+Math.max(0,1-e/300)*ru(10,190),w=ru(24,40);const g=B(w,h,ru(18,26)),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*Math.round(w/12),u.getY(i)*Math.max(1,Math.round(h/48)));g.translate(x,h/2,z);H.push(g);const r=B(w*.35,3,8);r.translate(x+ru(-5,5),h+1.5,z);H.push(r)}add(MG(H),mt)
// pier + boats
const pz=coast(260);add(B(9,2,330),M(0x9a7a58,.9),260,4,pz-120);add(B(34,8,34),M(0xd9e2e6,.7),260,8,pz-280);
inst(MG([bx(3,1.6,10,0,.8,0,0xffffff),bx(2.2,1.6,4,0,2.3,1,0xdfe7ec)]),VM,[...Array(70)].map(()=>{const x=ru(-2600,2600);return[x,coast(x)-ru(120,1900),ru(0,6.3),ru(1,3)]}),([x,z,r,s])=>{O.position.set(x,0,z);O.rotation.y=r;O.scale.setScalar(s)});
const wk=new THREE.BufferGeometry();wk.setAttribute('position',new THREE.Float32BufferAttribute([0,.3,0,-9,.3,120,9,.3,120],3));inst(wk,new THREE.MeshBasicMaterial({color:0xe8f4f8,transparent:true,opacity:.5,side:2}),[...Array(26)].map(()=>{const x=ru(-2400,2400);return[x,coast(x)-ru(200,1700),ru(0,6.3),ru(.6,1.6)]}),([x,z,r,s])=>{O.position.set(x,0,z);O.rotation.y=r;O.scale.setScalar(s)},0)}
// ---------- tower
const SEG=4,TZ=12.5,seg=(()=>{const a=[],c=0xffffff,t=(p,q,r)=>{const A=new THREE.Vector3(...p),Bb=new THREE.Vector3(...q),l=A.distanceTo(Bb),g=new THREE.CylinderGeometry(r,r,l,6);g.translate(0,l/2,0);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),Bb.clone().sub(A).normalize()));g.translate(...p);a.push(col(g,c))};const s=1.7,P=[[-s,-s],[s,-s],[s,s],[-s,s]];P.forEach(([x,z],i)=>{const[u,w]=P[(i+1)%4];t([x,0,z],[x,SEG,z],.13);t([x,SEG,z],[u,SEG,w],.07);t(i%2?[x,0,z]:[u,0,w],i%2?[u,SEG,w]:[x,SEG,z],.055)});for(const q of[-.3,.3])t([q,0,-s-.12],[q,SEG,-s-.12],.03);for(let k=0;k<12;k++)t([-.3,k/3,-s-.12],[.3,k/3,-s-.12],.018);return MG(a)})();
const TW=new THREE.InstancedMesh(seg,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.4,metalness:.25}),780);for(let i=0;i<780;i++){O.position.set(0,0,TZ);O.rotation.set(0,0,0);O.scale.set(1,1,1);O.position.y=i*SEG;O.updateMatrix();TW.setMatrixAt(i,O.matrix);TW.setColorAt(i,K.set(Math.floor(i/3)%2?0xf7f7f4:0xe0301e))}TW.castShadow=true;TW.receiveShadow=true;TW.frustumCulled=false;S.add(TW);
const TOP=new THREE.Group();S.add(TOP);{const mt=M(0x9aa3aa,.5,.7),bl=M(0xffffff,.75,0,{map:(()=>{const c=document.createElement('canvas');c.width=128;c.height=512;const q=c.getContext('2d');q.fillStyle='#1579b8';q.fillRect(0,0,128,512);for(let i=0;i<5000;i++){q.fillStyle=`rgba(${rnd()<.5?'255,255,255':'0,20,50'},.13)`;q.fillRect(rnd()*128,rnd()*512,2,2)}q.fillStyle='#ffc21c';q.fillRect(0,0,128,12);q.fillRect(0,0,7,512);q.fillRect(121,0,7,512);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t})()});
add(B(4.4,.14,4.4),mt,0,-.16,TZ,{p:TOP});add(B(.62,.07,7.4),bl,0,-.035,8.1,{p:TOP});add(B(.5,.12,3),mt,0,-.13,9.8,{p:TOP});const rl=M(0xf2f4f5,.2,.9);for(const s of[-1,1]){for(const y of[.5,1.05])add(new THREE.CylinderGeometry(.028,.028,4.6,8),rl,s*.62,y,10.4,{p:TOP,r:[Math.PI/2,0,0]});for(const z of[8.2,9.6,11,12.6])add(new THREE.CylinderGeometry(.025,.025,1.1,8),rl,s*.62,.5,z,{p:TOP})}}
// ---------- clouds
const ct=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const q=c.getContext('2d'),d=q.createImageData(256,256);const N=[];const vn=(x,y,f)=>{const X=x*f,Y=y*f,i=Math.floor(X),j=Math.floor(Y),u=X-i,w=Y-j,h=(a,b)=>{let n=Math.sin(a*127.1+b*311.7+f*13)*43758.5;return n-Math.floor(n)},s=t=>t*t*(3-2*t);return mix(mix(h(i,j),h(i+1,j),s(u)),mix(h(i,j+1),h(i+1,j+1),s(u)),s(w))};for(let y=0;y<256;y++)for(let x=0;x<256;x++){const a=x/256,b=y/256,r=Math.hypot(a-.5,b-.5)*2,n=vn(a,b,4)*.5+vn(a,b,9)*.28+vn(a,b,20)*.15+vn(a,b,44)*.07;const al=cl((1-r)*1.7+(n-.5)*1.5-.28);const i=(y*256+x)*4;const l=cl(.93+.12*(n-.4)+.10*(.5-b));d.data[i]=255*Math.min(1,l*.985);d.data[i+1]=255*Math.min(1,l);d.data[i+2]=255*Math.min(1,l*1.03);d.data[i+3]=255*al*al*(3-2*al)}q.putImageData(d,0,0);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t})();
const CL=[];{const put=(x,y,z,s,o)=>{const m=new THREE.SpriteMaterial({map:ct,transparent:true,depthWrite:false,opacity:o,rotation:ru(0,6.28),fog:false});const p=new THREE.Sprite(m);p.position.set(x,y,z);p.scale.setScalar(s);p.userData={o,s};S.add(p);CL.push(p)};
for(let k=0;k<44;k++){const a=ru(0,6.28),r=k<9?ru(150,520):ru(500,4600),x=r*Math.cos(a),z=r*Math.sin(a)-200,w=ru(120,360);for(let i=0;i<9;i++)put(x+ru(-w,w),1500+ru(-60,90),z+ru(-w,w)*.7,ru(170,420),ru(.7,.95))}for(let i=0;i<9;i++)put(ru(-60,60),1470+i*16,ru(-70,50),ru(150,260),.85)}
// ---------- diver
const DV=new THREE.Group();S.add(DV);const skm=new THREE.MeshPhysicalMaterial({color:0xd99a76,roughness:.52,sheen:.3,sheenColor:new THREE.Color(.9,.4,.3)}),shm=M(0xffffff,.85,0,{map:(()=>{const c=document.createElement('canvas');c.width=c.height=256;const q=c.getContext('2d');q.fillStyle='#ff5a1f';q.fillRect(0,0,256,256);q.fillStyle='#ffd23a';for(let i=0;i<6;i++)for(let j=0;j<5;j++){q.beginPath();q.arc(i*46+(j%2)*23,j*54+20,9,0,7);q.fill()}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;return t})()}),hair=M(0x3a2415,.8);
const lath=(pts,m,p,sx=1,sz=1)=>{const g=new THREE.LatheGeometry(new THREE.CatmullRomCurve3(pts.map(([r,y])=>new THREE.Vector3(r,y,0))).getPoints(28).reverse().map(q=>new THREE.Vector2(Math.max(q.x,.001),q.y)),28);const q=add(g,m,0,0,0,{p});q.scale.set(sx,1,sz);return q};
const body=new THREE.Group();DV.add(body);
const ws=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const q=c.getContext('2d');q.fillStyle='#14233c';q.fillRect(0,0,256,256);for(let i=0;i<9000;i++){q.fillStyle=rnd()<.5?'rgba(255,255,255,.05)':'rgba(0,0,0,.10)';q.fillRect(rnd()*256,rnd()*256,1.5,1.5)}q.fillStyle='#ff6a1a';for(const x of[52,180])q.fillRect(x,0,24,256);q.fillStyle='rgba(255,255,255,.85)';for(const x of[48,76,176,204])q.fillRect(x,0,3,256);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t})(),wsm=new THREE.MeshPhysicalMaterial({map:ws,roughness:.5,sheen:.4,sheenRoughness:.5,sheenColor:new THREE.Color(.35,.5,.8)});
const pl=new THREE.MeshPhysicalMaterial({color:0x14233c,roughness:.55,sheen:.4,sheenRoughness:.5,sheenColor:new THREE.Color(.35,.5,.8)});{const bd=y=>.34*Math.pow(Math.max(0,y+.93),1.35),q=lath([[.12,-.16],[.138,-.28],[.135,-.45],[.122,-.62],[.120,-.74],[.138,-.87],[.148,-.95],[.12,-1.03],[.03,-1.06]],pl,body,1.1,.74),p=q.geometry.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i);p.setZ(i,p.getZ(i)+bd(y)/.74)}q.geometry.computeVertexNormals();
const zc=new THREE.CatmullRomCurve3([-.16,-.28,-.45,-.62,-.74,-.87,-.93].map((y,i)=>new THREE.Vector3(0,y,bd(y)-.74*[.12,.138,.135,.122,.12,.138,.147][i]-.002)));add(new THREE.TubeGeometry(zc,40,.0045,6),M(0xff6a1a,.45),0,0,0,{p:body})}
function leg(s){const h=new THREE.Group();h.position.set(s*.098,-.94,-.01);body.add(h);add(new THREE.SphereGeometry(.098,20,14),wsm,0,0,0,{p:h});lath([[.09,.06],[.1,-.06],[.09,-.2],[.074,-.34],[.062,-.43],[.02,-.46]],wsm,h);const k=new THREE.Group();k.position.set(0,-.43,0);h.add(k);add(new THREE.SphereGeometry(.064,18,14),wsm,0,0,-.006,{p:k});lath([[.055,.03],[.06,-.06],[.066,-.14],[.052,-.27],[.043,-.345],[.041,-.36]],wsm,k);add(new THREE.TorusGeometry(.04,.006,8,24),M(0xff6a1a,.5),0,-.36,0,{p:k,r:[Math.PI/2,0,0]});lath([[.036,-.33],[.034,-.39],[.036,-.43]],skm,k);const f=new THREE.Group();f.position.set(0,-.42,0);k.add(f);const ft=new THREE.SphereGeometry(1,22,16);ft.scale(.047,.036,.115);add(ft,skm,0,-.022,-.07,{p:f});const hl=new THREE.SphereGeometry(.041,16,12);add(hl,skm,0,-.02,.02,{p:f});add(cap(.033,.09),skm,0,.004,-.045,{p:f,r:[1.15,0,0]});for(let i=0;i<5;i++){const r=[.021,.0155,.0145,.0135,.012][i],x=-s*(.033-i*.0172),z=-.178+[0,.002,.01,.02,.034][i];add(cap(r,.028),skm,x,-.034,z,{p:f,r:[Math.PI/2,0,0]});add(new THREE.SphereGeometry(r*.72,10,8),M(0xf0c4ad,.25),x,-.034+r*.55,z-.014,{p:f}).scale.set(1,.45,1)}return{h,k,f}}
function arm(s){const h=new THREE.Group();h.position.set(s*.20,-.24,-.02);body.add(h);add(new THREE.SphereGeometry(.066,16,12),wsm,0,0,0,{p:h});lath([[.06,0],[.054,-.1],[.046,-.26],[.02,-.29]],wsm,h);const k=new THREE.Group();k.position.y=-.27;h.add(k);add(new THREE.SphereGeometry(.045,14,10),wsm,0,0,0,{p:k});lath([[.044,0],[.047,-.06],[.037,-.18],[.033,-.21]],wsm,k);lath([[.029,-.19],[.026,-.23],[.026,-.27]],skm,k);const f=new THREE.Group();f.position.y=-.25;k.add(f);const pm=new THREE.SphereGeometry(1,16,12);pm.scale(.018,.05,.042);add(pm,skm,0,-.045,0,{p:f});for(let i=0;i<4;i++)add(cap(.0095,.055),skm,0,-.115+(i===0||i===3?.01:0),-.03+i*.02,{p:f,r:[(i-1.5)*.14,0,0]});add(cap(.011,.04),skm,0,-.055,-.05,{p:f,r:[.9,0,0]});return{h,k,f}}
const LL=leg(-1),LR=leg(1),AL=arm(-1),AR=arm(1);
// ---------- post
const EC=new EffectComposer(R,new THREE.WebGLRenderTarget(W,HH,{type:THREE.HalfFloatType,samples:4}));EC.addPass(new RenderPass(S,C));EC.addPass(new UnrealBloomPass(new THREE.Vector2(W/2,HH/2),.16,.5,.92));EC.addPass(new OutputPass());
const PP=new ShaderPass({uniforms:{tDiffuse:{value:null},k:{value:0},c:{value:new THREE.Vector2(.5,.5)},uw:{value:0},fl:{value:0},T:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
fragmentShader:`varying vec2 u;uniform sampler2D tDiffuse;uniform float k,uw,fl,T;uniform vec2 c;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+T)*43758.5);}
void main(){vec2 q=u;if(uw>0.)q+=.012*uw*vec2(sin(u.y*22.+T*6.),cos(u.x*19.+T*5.));vec3 o=texture2D(tDiffuse,q).rgb;float body=0.;if(k>0.){vec2 d=(q-c);float r=smoothstep(.06,.6,length(d*vec2(.5625,1.)));vec3 a=vec3(0.);float j=h(u);for(int i=0;i<10;i++)a+=texture2D(tDiffuse,q-d*k*r*(float(i)+j)/10.).rgb;o=a/10.;}
 o=mix(o,o*o*(3.-2.*o),.35);float l=dot(o,vec3(.3,.6,.1));o=mix(vec3(l),o,1.16);o*=1.-.25*smoothstep(.45,.95,length((u-.5)*vec2(.75,1.)));
 vec3 w=mix(vec3(.01,.22,.36),vec3(.25,.78,.86),pow(u.y,1.3));o=mix(o,w+.10*o,uw*.93);o=mix(o,vec3(.95,.99,1.),fl);o+=(h(u+.3)-.5)*.022;gl_FragColor=vec4(o,1.);}`});EC.addPass(PP);
// ---------- story
const FT=.3048,SH=[[10,0,.95,.62,.42],[100,0,.95,1.45,.45],[1000,0,1.1,3.5,.5],[10000,0,1.7,6.9,1.9]];{let t=0;for(const s of SH){s[1]=t;t+=s[2]+s[3]+s[4]}window.END=t}
const fallF=(u,n)=>n<2?1-u*u:n===2?Math.pow(1-Math.pow(u,1.45),1.12):Math.pow(1-Math.pow(u,1.5),1.38);
const bub=[...Array(520)].map(()=>[rnd(),rnd(),rnd(),rnd()]);
const fmt=n=>Math.round(n).toLocaleString('en-US');
const noise=t=>Math.sin(t*1.7)+.5*Math.sin(t*3.9+1)+.25*Math.sin(t*8.3+2);
window.renderAt=t=>{t=Math.min(t,END-.001);let n=SH.findIndex(s=>t<s[1]+s[2]+s[3]+s[4]);const[ft,t0,tb,tf,tu]=SH[n],H=ft*FT,lt=t-t0;uT.value=t+3;
 const segs=Math.max(1,Math.round(H/SEG));TW.count=segs;TW.scale.y=1;const rs=H/(segs*SEG);TW.scale.set(1,rs,1);TOP.position.y=H;
 let X=0,yw=0,y=H,z=4.85,u=0,uw=0,fl=0,pitch,roll=0,mph=0,d=0;const b=cl(lt/tb),f=lt-tb;
 if(f<0){const look=n<2?1:sm(.28,.72,b);pitch=mix(n===3?-.50:-.34,-1.16,look);y=H-(n<1?0:.0);if(b>.86)y-=.10*sm(.86,.95,b)-.0}
 else if(f<tf){u=f/tf;y=(H+.35*Math.sin(Math.PI*cl(u*(n<2?2.2:7))))*fallF(u,n)-1.5*sm(.9,1,u)*(n?1:1);yw=(n===0?.12:n===1?.42:.62)*sm(0,n>1?.22:.6,u)+(n===3?.35*sm(.3,.9,u):0);X=(n?1.2:.5)*sm(0,.25,u)*(1-.5*sm(.7,1,u));z=mix(4.85,-1.6,1-Math.pow(1-cl(u*(n<2?1:2.2)),2));pitch=mix(-1.20,-1.47,sm(0,.35,u));d=Math.max(0,H-y);mph=Math.min(120,Math.sqrt(2*9.81*d)*2.237);roll=.10*noise(t*1.1)*(n>1?1:.3)*sm(0,.2,u)*(1-sm(.85,1,u));y=Math.max(y,-1.5)}
 else{uw=1;y=-1.5;z=-1.6;pitch=-1.45}
 const ey=y+1.62;if(f>=0&&f<tf&&ey<.25){uw=0;fl=.5}
 const sh=(n>1?.004:.002)*(f>0&&f<tf?1+mph/50:.6);
 C.position.set(X+.012*noise(t*2)+sh*noise(t*17),Math.max(ey,.25)+sh*noise(t*19+4),z-.1*Math.cos(yw)+.0);C.position.x-=.1*Math.sin(yw);C.rotation.set(0,0,0);C.rotation.order='YXZ';C.rotation.set(pitch+.5*sh*noise(t*13),yw+.02*noise(t)+.06*Math.sin(t*.6)*(f>0?1:.3),roll);C.fov=f<0?76:mix(76,n>1?88:80,sm(0,.25,u));C.near=.06;C.updateProjectionMatrix();
 DV.visible=uw===0&&ey>.3;{const o=mix(.10,.16,f<0?0:sm(0,.25,u));DV.position.set(X+o*Math.sin(yw),ey,z+o*Math.cos(yw))};DV.rotation.set(0,yw+(C.rotation.y-yw)*.6,0);body.rotation.x=f<0?.04:mix(.04,.2,sm(0,.3,u));
 const A=f>0?sm(0,.12,f):0,w=f>0?t*(n>1?4.2:8):t*1.2;for(const[L,s]of[[LL,-1],[LR,1]]){const q=Math.sin(w+(s>0?Math.PI:0));L.h.rotation.set(mix(.0,.50+.34*q,A),0,s*mix(.03,.20,A));L.k.rotation.x=mix(0,-.55-.28*Math.sin(w+1+(s>0?Math.PI:0)),A);L.f.rotation.x=mix(f<0?-.04:0,-.35,A)}
 for(const[a,s]of[[AL,-1],[AR,1]]){const q=Math.sin(w*1.13+(s>0?1.9:0));a.h.rotation.set(mix(.42+.08*Math.sin(t*3+s),.55+.30*q,A),0,s*mix(.30,.22+.12*Math.cos(w*.9+s),A));a.k.rotation.set(mix(.35,.5+.2*q,A),0,-s*.12);a.f.rotation.set(0,0,-s*.3)}
 ring.position.x=3.4+.3*Math.sin(t*.5);duck.position.y=.05*Math.sin(t*1.4);duck.rotation.y=.5+.2*Math.sin(t*.4);
 for(const p of CL){const q=p.position.distanceTo(C.position);p.material.opacity=p.userData.o*sm(25,190,q);p.visible=p.material.opacity>.01&&(ey>250||p.position.length()>900)}
 const ss=Math.max(34,Math.min(1500,Math.pow(1.5,Math.ceil(Math.log(Math.max(ey,10)*1.25+22)/Math.log(1.5)))));const cz=f<0&&n<2?-4:-3;SUN.target.position.set(0,0,cz);SUN.position.copy(SD).multiplyScalar(ss*3+(ey<160?ey*1.6:0)).add(SUN.target.position);const sc=SUN.shadow.camera;sc.left=sc.bottom=-ss;sc.right=sc.top=ss;sc.near=1;sc.far=ss*7+ey*3;sc.updateProjectionMatrix();SUN.shadow.normalBias=ss*.0009;
 // close-up sun on the diver when he is above the shadow box
 sky.position.copy(C.position);S.fog.density=mix(.000105,.000052,sm(200,2500,ey));wm.uniforms.fd.value=S.fog.density;
 PP.uniforms.k.value=f>0&&f<tf?.028*sm(0,.3,u)*(mph/120)+(n>1?.16*sm(.86,1,u):.10*sm(.5,1,u)):0;PP.uniforms.uw.value=uw;PP.uniforms.T.value=t%7;
 if(uw)fl=Math.max(0,.9*(1-(f-tf)/.09));PP.uniforms.fl.value=fl;const vp=new THREE.Vector3(0,0,-3).project(C);PP.uniforms.c.value.set(cl(vp.x*.5+.5),cl(vp.y*.5+.5));
 EC.render();const k=W/1080;cx.setTransform(1,0,0,1,0,0);cx.drawImage(R.domElement,0,0);cx.setTransform(k,0,0,k,0,0);
 if(uw){const q=(f-tf);for(const[a,bb,c,e]of bub){const an=a*6.283,r0=(.05+bb*.95),rr=(120+1150*Math.pow(r0,.7))*(1-Math.exp(-q*7)),x=540+Math.cos(an)*rr*.85+14*Math.sin(q*9+a*40),yy=1000+Math.sin(an)*rr-q*(260+900*c),s=(5+44*e*e*e+12*c)*(1-.35*q);if(s<1)continue;const g=cx.createRadialGradient(x-s*.3,yy-s*.35,s*.1,x,yy,s);const o=cl(1.25-q*.75);g.addColorStop(0,`rgba(255,255,255,${.95*o})`);g.addColorStop(.55,`rgba(225,248,255,${.35*o})`);g.addColorStop(.88,`rgba(255,255,255,${.75*o})`);g.addColorStop(1,'rgba(255,255,255,0)');cx.fillStyle=g;cx.beginPath();cx.arc(x,yy,s,0,7);cx.fill()}}
 // HUD
 const T=(s,x,yy,z,o={})=>{cx.font=`900 ${z}px Poppins`;cx.textAlign='center';cx.textBaseline='alphabetic';cx.lineJoin='round';cx.shadowColor='rgba(0,20,40,.55)';cx.shadowBlur=22;cx.shadowOffsetY=5;if(o.sw){cx.strokeStyle='rgba(6,18,34,.92)';cx.lineWidth=o.sw;cx.strokeText(s,x,yy)}cx.shadowBlur=o.sw?0:22;cx.fillStyle=o.c||'#fff';cx.fillText(s,x,yy);cx.shadowBlur=0;cx.shadowOffsetY=0};
 const last=n===3&&uw;if(!last){T('Every board is 10x higher',540,262,58,{sw:10});const alt=f<0?ft:Math.max(0,Math.min(ft,(Math.max(y,0))/FT));const pop=1+.22*Math.exp(-lt*9);cx.save();cx.translate(540,418);cx.scale(pop,pop);T(uw?'SPLASH!':fmt(alt)+' ft',0,0,148,{sw:20,c:'#ffd93b'});cx.restore();if(!uw)T(f>0?fmt(mph)+' mph':fmt(ft*FT)+' m',540,492,48,{sw:9})}
 else{const q=f-tf-.45;if(q>0){const p=Math.min(1,q*5),e=1+.25*Math.sin(Math.PI*p)*(1-p);cx.save();cx.translate(540,760);cx.scale(p*e,p*e);T('100,000 ft',0,0,150,{sw:20,c:'#ffd93b'});T('next?',0,130,104,{sw:16});cx.restore()}}
};
window.ready=Promise.all(wait).then(()=>new Promise(r=>setTimeout(r,200)));
