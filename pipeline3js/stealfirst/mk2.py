import re
T=open('/home/claude/zukblip-media/pipeline3js/potato/shots.js').read(); G=open('/home/claude/zukblip-media/pipeline3js/grapefruit/mk.py').read()
def cut(a,b): i=T.index(a);return T[i:T.index(b,i)]
top=cut("const END=","const run=").replace("END=37.95","END=35.75")
top=top.replace("ZUK.rotation.set(0,Math","ZUK.rotation.order='YXZ';ZUK.rotation.set(-(o.tilt||0),Math").replace("[[.62,.55,.66],[1.12,1.0,.95],[1.6,.8,.38]]","[[.92,.88,.92],[1.30,1.22,1.12],[1.2,.95,.62]]")
top=top.replace("ZUK.visible=true;zm.uniforms.m.value=zt[pose]","ZUK.visible=true;zm.uniforms.rd.value.set(-.02,.012);zm.uniforms.m.value=zt[pose]");assert "rd.value.set(-.02" in top
i=top.index("// lights")
lit=G[G.index('"""function lit')+3:G.index('"""',G.index('"""function lit')+3)]
lit=lit.replace("0xffe2b4","0xffd9a0").replace("V(-.62,.62,-.62)","V(-.62,.55,-.62)")
top=top[:i]+"""function zrun(pose,p,h,t,o={}){if(pose==='T'){const e=env(t);pose=e>.62?'oh':e>.22?'talk':'calm'}const f0=drawRun(pose,o.ph??t*2.6,o),f=o.flip?-1:1,c=TINT[tint];ZUK.visible=true;zm.uniforms.rd.value.set(-.007,.008);zm.uniforms.m.value=RT;zdm.map=RT;zm.uniforms.lo.value.setRGB(...c[0]);zm.uniforms.hi.value.setRGB(...c[1]);zm.uniforms.rm.value.setRGB(...c[2]);const k=h/1370;ZUK.scale.set(f*1400*k,1560*k,1);ZUK.rotation.order='YXZ';ZUK.rotation.set(-(o.tilt||0),Math.atan2(camP.x-p[0],camP.z-p[2]),o.rot||0);ZUK.position.set(p[0],p[1]+(780-60)*k,p[2]);ZUK.updateMatrixWorld();return(x,y,z=.03)=>{const q=f0(x,y);return ZUK.localToWorld(V(q[0]-.5,q[1]-.5,0)).add(V(camP.x-p[0],0,camP.z-p[2]).normalize().multiplyScalar(z))}}
"""+lit
mid=cut("const run=","// potato flight"); sc=cut("const setC=","// ----"); ov=cut("// ------------------------------------------------------------------ overlay","window.SHT"); end=T[T.index("window.ready2="):]
i=ov.index("const SG=");j=ov.index("];",i)+2; ov=ov[:i]+open('signs.js').read()+ov[j:]
ov=re.sub(r"const HOT=.*?;","const HOT=/FIRST|1911|THIRD|SECOND|TRAP|HOME|HOLDS|BACKWARDS|SCREAMING|LEGAL|AGAIN|CHASE|OUT|1920|BANNED|YELL/;",ov)
i=ov.index("if(s==='#')");j=ov.index("else sign(s,a",i);ov=ov[:i]+ov[j+5:]
ov=ov.replace("t>32.9&&t<END-.12","t>31.2&&t<END-.1").replace("(t-32.9)","(t-31.2)")
end=re.sub(r"const HIDE=.*?;","",end); end="const HIDE=[ZUK,...SPT,BALL,MITT,SL,BN,BNF,CONF,BAG,...ARW.flat()];\n"+end.replace("pmH.u.uR.value=0;","").replace("U.uT.value=t;","U.uT.value=t;FLG.forEach(([m,i])=>{const a=m.geometry.attributes.position;for(let k=0;k<a.count;k++){const x=a.getX(k)+.75;a.setZ(k,.16*x*Math.sin(x*4-t*9+i))}a.needsUpdate=true});")
open('shots.js','w').write("import TL from './tl.json';\n"+top+mid+sc+open('story.js').read()+ov+end)
