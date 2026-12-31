T=open('/home/claude/zukblip-media/pipeline3js/potato/shots.js').read()
def cut(a,b): i=T.index(a);return T[i:T.index(b,i)]
top=cut("const END=","const run=").replace("END=37.95","END=38.35")
top=top.replace("zm.uniforms.m.value=zt[pose]","zm.uniforms.m.value=o.wet?wetT(pose):zt[pose]").replace("ZUK.rotation.set(0,Math","ZUK.rotation.order='YXZ';ZUK.rotation.set(-(o.tilt||0),Math")
top=top.replace("[[.62,.55,.66],[1.12,1.0,.95],[1.6,.8,.38]]","[[.92,.88,.92],[1.30,1.24,1.16],[1.1,.95,.7]]")
i=top.index("// lights");top=top[:i]+"""function lit(tg,ext,o={}){const T0=V(...tg);sun.target.position.copy(T0);const c=sun.shadow.camera;c.left=-ext;c.right=ext;c.top=ext;c.bottom=-ext;c.updateProjectionMatrix();sun.shadow.normalBias=ext*.0022;pt.visible=pt2.visible=false;sun.color.set(0xffe2b4);sun.intensity=(o.sun??4.2)*.86;sun.position.copy(T0).add(V(-.62,.62,-.62).multiplyScalar(50));hemi.color.set(0xbcd8ff);hemi.groundColor.set(0x8a7a50);hemi.intensity=.95;fill.color.set(0xfff2dc);fill.intensity=(o.fill??1.1)*.62;S.environmentIntensity=.42;BL.strength=.10;R.toneMappingExposure=.92;fill.target.position.copy(T0);fill.position.copy(camP).add(V(0,o.low?-5:5,0))}
"""
mid=cut("const run=","// potato flight")
sc=cut("const setC=","// ----")
ov=cut("// ------------------------------------------------------------------ overlay","window.SHT")
end=T[T.index("window.ready2="):]
i=ov.index("const SG=");j=ov.index("];",i)+2
ov=ov[:i]+"""const SG=[[0,2.5,'NOT A BALL?!',2],[2.72,3.9,'1915'],[4.4,5.4,'THE BOSS'],[7.2,8.6,'FROM A PLANE?!'],[9.3,10.85,'RUTH LAW'],[11.9,12.85,'WAIT...'],[13.1,14.25,'NO BALL!','#e2574f','#fff'],[15.95,16.75,'HER LUNCH!'],[17.95,18.9,'BALL... RIGHT?'],[19.72,20.82,'I GOT IT!'],[20.98,21.9,'SPLAT!','#ff8a5e','#fff'],[23.85,24.85,'EVERYWHERE!'],[25.66,27.0,'HELP!!!','#e2574f','#fff'],[30.0,31.3,'HA HA HA!'],[33.0,33.88,'BREAKFAST!'],[34.1,35.6,'THE LEGEND'],[37.72,38.36,'ONE DAY...']];"""+ov[j:]
import re
ov=re.sub(r"const HOT=.*?;","const HOT=/WHAT|1915|CATCH|AIRPLANE|RUTH|FORGOT|BALL|GRAPEFRUIT|ROUND|GOT IT|SPLAT|WARM|WET|EVERYWHERE|HELP|BLEEDING|LAUGHING|BREAKFAST|LEGEND/;",ov)
i=ov.index("if(s==='#')");j=ov.index("else sign(s,a",i);ov=ov[:i]+ov[j+5:]
ov=ov.replace("X2.drawImage(cv,0,0,1080,1920);","X2.drawImage(cv,0,0,1080,1920);lens(t);").replace("t>32.9&&t<END-.12","t>33.6&&t<END-.1").replace("(t-32.9)","(t-33.6)")
ov=ov.replace("function over(t)","""function lens(t){const g=t-20.97;if(g<0||g>.98)return;for(let i=0;i<15;i++){const d=hash(i,41)*.10;if(g<d)continue;const a=hash(i,42)*6.283,r=300+hash(i,43)*640,x=540+Math.cos(a)*r*.75,y=900+Math.sin(a)*r*1.15+(g-d)*(g-d)*(90+240*hash(i,44)),R=(24+80*hash(i,45)**2)*BK((g-d)*9),al=sm(.98,.6,g);X2.save();X2.globalAlpha=.86*al;X2.translate(x,y);const q=X2.createRadialGradient(-R*.3,-R*.4,R*.1,0,0,R*1.25);q.addColorStop(0,'#ffe0c4');q.addColorStop(.35,'#ffa478');q.addColorStop(1,'#f0704c');X2.fillStyle=q;X2.beginPath();for(let k=0;k<=30;k++){const b=k/30*6.283,w=R*(1+.16*Math.sin(b*3+i)+.10*Math.sin(b*5+i*2));X2[k?'lineTo':'moveTo'](Math.cos(b)*w,Math.sin(b)*w*1.06)}X2.fill();X2.beginPath();X2.roundRect(-R*.2,0,R*.4,R*1.2+(g-d)*170,R*.2);X2.fill();X2.fillStyle='rgba(255,255,255,.8)';X2.beginPath();X2.ellipse(-R*.38,-R*.42,R*.2,R*.11,-.6,0,7);X2.fill();X2.restore()}}
function over(t)""")
end=re.sub(r"const HIDE=.*?;","",end)
end="const HIDE=[ZUK,GF,HAT,HALF,JD,GFI,BSK,PL,SCF,BALL,MITT,SL,BN,BNF,CONF,SHD,...WG];\n"+end.replace("pmH.u.uR.value=0;","").replace("U.uT.value=t;","U.uT.value=t;FLG.forEach(([m,i])=>{const a=m.geometry.attributes.position;for(let k=0;k<a.count;k++){const x=a.getX(k)+.75;a.setZ(k,.16*x*Math.sin(x*4-t*9+i))}a.needsUpdate=true});")
open('shots.js','w').write("import TL from './tl.json';\n"+top+mid+sc+open('story.js').read()+ov+end)
