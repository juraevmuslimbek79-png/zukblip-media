# PIG WAR 1859 — coast template: island farm, garden, pig, warships, cannons, tents, flags, map island
import os
SP=open('/home/claude/bl/anim_spin.py').read(); os.environ.setdefault('OUT','/home/claude/bl/anim_pigwar')
def sec(a,b): return SP[SP.index(a):SP.index(b)]
exec(SP[:SP.index('# ---- city prototypes')].replace("/home/claude/bl/anim_spin'","/home/claude/bl/anim_pigwar'"))
exec(sec('def text(',"for i in (0,5,10,15)"))
def par(o,p): o.parent=p; return o
def beam(a,b,w,m,d=None):
    a,b=Vector(a),Vector(b); o=mbox([(w,d or w,(b-a).length,0,0,0)],m); o.location=(a+b)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(b-a).to_track_quat('Z','Y'); return o
def grid(xs,ys,fn,mats,pick=None,name='g'):
    v=[(x,y,fn(x,y)) for y in ys for x in xs]; n=len(xs); f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); [me.materials.append(m) for m in mats]
    for p in me.polygons: p.use_smooth=True; p.material_index=pick(sum(v[k][2] for k in p.vertices)/4) if pick else 0
    o=bpy.data.objects.new(name,me); col.objects.link(o); return o
def rng(a,b,n): return [a+(b-a)*i/(n-1) for i in range(n)]
SAND=flat('sand',(0.78,0.66,0.42),0.95); GRS=tex('grs','aerial_grass_rock',0.16,(1.05,1.5,0.5),0.05); DIRT=tex('dirt','forest_ground_04',0.35,(0.75,0.52,0.38))
def seam(nm,c,sc,st):
    m=flat(nm,c,0.12); nt=m.node_tree; b=nt.nodes['Principled BSDF']; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=3; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=st; bu.inputs['Distance'].default_value=0.6; L=nt.links.new
    L(tc.outputs['Object'],mp.inputs['Vector']); L(mp.outputs['Vector'],n.inputs['Vector']); L(n.outputs['Fac'],bu.inputs['Height']); L(bu.outputs['Normal'],b.inputs['Normal']); return m,mp
SEA,SMAP=seam('seam',(0.015,0.17,0.30),0.35,0.5)
me=bpy.data.meshes.new('sea'); me.from_pydata([(-2500,-2500,-2),(2500,-2500,-2),(2500,900,-2),(-2500,900,-2)],[],[(0,1,2,3)]); me.materials.append(SEA); o=bpy.data.objects.new('sea',me); col.objects.link(o)
for x,y,a,b,h in [(-420,-900,260,60,60),(-60,-1000,300,60,85),(330,-900,240,60,55),(640,-800,200,60,75)]: ball((a,b,h),(x,y,-4),flat('isl%d'%x,(0.16,0.27,0.30),1),4)
endset('sea')
# ---- land
rl=random.Random(4); sh=lambda x:-34+3*math.sin(x*0.07)+1.5*math.sin(x*0.19+1)
def lz(x,y): d=sh(x)-y; return 0 if d<0 else -4.5*ease_(d/18)
def ease_(u): u=max(0,min(1,u)); return u*u*(3-2*u)
grid(rng(-160,240,160),rng(-62,90,90),lz,[GRS,SAND],lambda z:1 if z<-0.35 else 0,'land')
def fir(i):
    P=[cyl(0.22,2,(0,0,1),TK,v=8)]; rr=random.Random(i)
    for j in range(5): o=cyl(2.0-j*0.36,2.3,(0,0,2.4+j*1.25),LEAF[2] if j%2 else LEAF[0],v=14,r2=0.05); P.append(o)
    return P
FIR=[proto(fir(i),'fir%d'%i) for i in range(1)]
for k in range(95):
    x=rl.uniform(-70,130); y=rl.uniform(-30,4)
    if -13<x<14 or 44<x<78: continue
    inst(FIR[0] if rl.random()<0.7 else rl.choice(TREE),(x,y,0),rl.uniform(0,6),rl.uniform(0.9,1.6))
for x,y in [(-15,-18),(15,-20),(43,-22),(80,-20),(-17,-9),(17,-6),(42,-8),(81,-6)]: inst(FIR[0],(x,y,0),0,1.5)
GB=[flat('gb%d'%i,c,0.7) for i,c in enumerate([(0.22,0.45,0.07),(0.42,0.55,0.12)])]
def tuft(i):
    v=[];f=[]; r=random.Random(i)
    for k in range(9): a=r.uniform(0,6.28); l=r.uniform(0.25,0.55); t=r.uniform(0.1,0.35); c,s=math.cos(a),math.sin(a); b=len(v); v+=[(c*.08-s*.03,s*.08+c*.03,0),(c*.08+s*.03,s*.08-c*.03,0),(c*(.08+t),s*(.08+t),l)]; f.append((b,b+1,b+2))
    me=bpy.data.meshes.new('tf'); me.from_pydata(v,[],f); me.materials.append(GB[i%2]); me.use_fake_user=True; return me
TF=[tuft(i) for i in range(4)]; FL=[proto([ball((0.1,0.1,0.06),(0,0,0.38),flat('fl%d'%i,c),1),box(0.02,0.02,0.36,(0,0,0.18),GB[0])],'flw') for i,c in enumerate([(0.95,0.9,0.85),(0.95,0.75,0.1),(0.75,0.3,0.8)])]
for cx in (0,61):
    for k in range(330):
        x=cx+rl.uniform(-14,14); y=rl.uniform(-16,14)
        if cx==0 and abs(x+0.5)<5.2 and abs(y+1)<4: continue
        inst(rl.choice(TF) if rl.random()<0.8 else rl.choice(FL),(x,y,0),rl.uniform(0,6),rl.uniform(0.6,1.2))
endset('land')
# ---- farm: garden, cabin, fence
mbox([(9.6,7.2,0.1,-0.5,-1,0.0)],DIRT); LOG=tex('log','forest_ground_04',0.5,(1.3,0.85,0.5))
for j in range(5): o=ball((4.6,0.42,0.22),(-0.5,-3.8+j*1.4,0.05),DIRT,3)
pl=[]; 
def plant(): return [ball((0.16,0.16,0.06),(0.16*math.cos(a),0.16*math.sin(a),0.2+0.1*(k%3)),LEAF[k%2],1) for k,a in enumerate([i*0.9 for i in range(9)])]+[cyl(0.03,0.3,(0,0,0.15),GB[0],v=6)]
PLN=proto(plant(),'plant'); POT=proto([ball((0.15,0.11,0.1),(0,0,0.08),flat('pot',(0.72,0.47,0.2),0.8),2)],'potato')
for j in range(5):
    for i in range(9):
        if j==3 and 3<=i<=6: continue
        inst(PLN,(-4.5+i*1.0,-3.8+j*1.4,0.2),i+j,rl.uniform(1.2,1.6))
        if rl.random()<0.5: inst(POT,(-4.2+i*1.0,-3.5+j*1.4,0.1),i,1)
CAB=empty((-7.5,-11,0)); CAB.rotation_euler=(0,0,-0.25)
for k in range(9):
    for s in (-1,1): par(cyl(0.19,7.6,(0,s*3,0.2+k*0.36),LOG,(0,math.pi/2,0),10),CAB); par(cyl(0.19,6.6,(s*3.5,0,0.38+k*0.36),LOG,(math.pi/2,0,0),10),CAB)
r=prism(7.6,8.8,2.6,(0,0,4.6),flat('thatch',(0.42,0.3,0.17),0.95)); r.rotation_euler=(0,0,math.pi/2); par(r,CAB); par(mbox([(1.3,0.2,2.2,0,3.2,1.1),(1,0.2,0.9,-2.2,3.2,1.7),(1,0.2,0.9,2.2,3.2,1.7)],DARK),CAB); par(box(1.1,1.1,5.6,(2.6,-0.5,3.1),CONC),CAB)
mbox([(0.16,0.16,1.2,-6+i*1.9,-5.2,0.6) for i in range(7)]+[(12,0.08,0.14,-0.3,-5.2,z) for z in (0.5,0.95)],WOOD); endset('farm')
# ---- pig
PIGM=flat('pigm',(0.95,0.5,0.5),0.55); PIGD=flat('pigd',(0.82,0.32,0.36),0.6); BLK=flat('blk',(0.02,0.02,0.02),0.3)
PIG=empty(); par(ball((1.0,0.62,0.6),(0,0,0.95),PIGM,4),PIG); par(ball((0.4,0.3,0.12),(-0.3,0.28,1.42),PIGD,3),PIG)
HD=empty((0.8,0,1.15)); HD.parent=PIG
for o in [ball((0.5,0.46,0.45),(0.25,0,0.1),PIGM,4),cyl(0.22,0.3,(0.76,0,0),PIGD,(0,math.pi/2,0),20),ball((0.03,0.05,0.07),(0.92,0.08,0.02),BLK,2),ball((0.03,0.05,0.07),(0.92,-0.08,0.02),BLK,2)]+[x for s in (-1,1) for x in (ball((0.12,0.12,0.14),(0.55,s*0.24,0.28),WHITE,3),ball((0.07,0.07,0.08),(0.64,s*0.27,0.29),BLK,2),cyl(0.2,0.42,(0.1,s*0.32,0.58),PIGD,(-s*0.5,0.35,0),4,0.01))]: par(o,HD)
LEG=[]
for x in (-0.55,0.5):
    for s in (-1,1): e=empty((x,s*0.32,0.6)); e.parent=PIG; par(cyl(0.14,0.6,(0,0,-0.3),PIGM,v=12),e); par(cyl(0.15,0.14,(0,0,-0.53),BLK,v=12),e); LEG.append(e)
TL=empty((-0.95,0,1.15)); TL.parent=PIG
for k in range(16): a=k*0.75; par(ball((0.05,)*3,(-0.02*k,0.1*math.cos(a),0.1*math.sin(a)),PIGD,1),TL)
endset('pig')
HALO=emis('halo',(1,0.8,0.25),4); bpy.ops.mesh.primitive_torus_add(major_radius=0.36,minor_radius=0.05,location=(0.3,0,0.95)); HO=bpy.context.object; HO.data.materials.append(HALO); HO.parent=HD
WG=[]
for s in (-1,1):
    e=empty((-0.1,s*0.45,1.35)); e.parent=PIG
    for k in range(5): o=ball((0.2,0.62-k*0.07,0.07),(-0.28*k,s*(0.6-k*0.06),0.12*(2-k)*0.5),WHITE,3); o.parent=e
    WG.append((e,s))
endset('angel')
# ---- flags
def flagm(n):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=16,y_subdivisions=6,size=1); o=bpy.context.object; m=flat('F'+n,(1,1,1),0.8); t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(CH+n+'.png'); m.node_tree.links.new(t.outputs['Color'],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); o.data.materials.append(m); me=o.data; bpy.data.objects.remove(o); me.use_fake_user=True; return me
FUS,FUK=flagm('usflag'),flagm('ukflag'); F0=[v.co.copy() for v in FUS.vertices]
def flagon(me,h=7,w=3.8,p=None):
    e=empty(); par(cyl(0.02*h/2+0.02,h,(0,0,h/2),WOOD,v=10),e); par(ball((0.1+h*0.01,)*3,(0,0,h),YEL,2),e); o=inst(me,(-w/2-0.06,0,h-w*0.27-0.1),0,1,e); o.rotation_euler=(math.pi/2,0,math.pi); o.scale=(w,w*0.526,1); 
    if p: e.parent=p
    return e
def wave(t):
    for me in (FUS,FUK):
        for v,c in zip(me.vertices,F0): v.co.z=0.16*math.sin(c.x*9-t*8)*(c.x+0.5); 
        me.update()
FA,FB=flagon(FUS),flagon(FUK); endset('flags')
# ---- warship
HUL=flat('hul',(0.035,0.035,0.045),0.4); SAIL=flat('sail',(0.93,0.88,0.75),0.9); BAND=flat('band',(0.92,0.9,0.84),0.6)
def ship():
    sec_=[(0.0,-1.8),(0.75,-0.6),(0.95,0.8),(1.0,1.9),(1.0,3.1),(0.94,4.2)]; X=rng(-17,17,27); v=[];f=[];mi=[]
    wd=lambda s:4.1*(1-abs(s)**(3.2 if s<0 else 2.4))**0.75+0.02
    for x in X:
        s=x/17; up=0.9*s*s
        for a,z in sec_: v.append((x+(s*1.6*(z+1.8)/6),a*wd(s*0.995),z+up))
        for a,z in sec_[::-1]: v.append((x+(s*1.6*(z+1.8)/6),-a*wd(s*0.995),z+up))
    n=12
    for i in range(len(X)-1):
        for j in range(n-1): f.append((i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1)); mi.append(1 if j in (3,7) else 2 if j==5 else 0)
    me=bpy.data.meshes.new('hull'); me.from_pydata(v,[],f); [me.materials.append(m) for m in (HUL,BAND,WOOD)]
    for p,m in zip(me.polygons,mi): p.material_index=m
    h=bpy.data.objects.new('hull',me); col.objects.link(h); P=[h]
    P.append(mbox([(0.8,9.1*1,0.7,-11+i*2.4,0,2.55) for i in range(1,9)],HUL))
    P.append(cyl(0.9,4.4,(1.5,0,6),HUL,v=16))
    P.append(beam((16.5,0,5),(25,0,8.5),0.4,WOOD))
    for x,hh in ((-10,19),(-3.2,24),(8,22)):
        P.append(cyl(0.32,hh,(x,0,3.5+hh/2),WOOD,v=10,r2=0.14))
        for k,(zf,w,sh_) in enumerate(((0.28,11,4.6),(0.54,9,4.6),(0.78,6.6,3.4))):
            zt=3.5+hh*zf+sh_*0.55; c,s=math.cos(0.75),math.sin(0.75)
            P.append(beam((x-s*w/2,c*w/2,zt),(x+s*w/2,-c*w/2,zt),0.26,WOOD))
            def fn(a,b): return 0
            o=grid(rng(-1,1,9),rng(0,1,7),fn,[SAIL])
            for vt in o.data.vertices:
                a,b=vt.co.x,vt.co.y; bu=1.6*(1-a*a)*math.sin(b*math.pi*0.85); w2=w/2*(0.94+0.1*b); vt.co=(x-s*a*w2+c*bu+0.2,c*a*w2+s*bu,zt-b*sh_)
            P.append(o)
    for a,b in (((-10,0,21),(-17,0,5)),((-3.2,0,26),(-10,0,21)),((8,0,24),(-3.2,0,26)),((8,0,24),(24,0,8.3))): P.append(beam(a,b,0.09,HUL))
    return P
SHP=proto(ship(),'ship'); SH=[]
for k in range(5):
    e=empty(); inst(SHP,(0,0,0),0,1,e); q=flagon(FUK,5,4.6,e); q.location=(-17.5,0,4.6); SH.append(e)
WK=flat('wk',(0.85,0.93,0.95),0.8); FOAM=[par(ball((1.6,1.0,0.28),(15-k*4.4,s*(3.6+0.2*k),0.05),WK,2),e) for e in SH for k in range(8) for s in (-1,1)]
endset('ships')
def fleet(pos,t,z=-2):
    for k,e in enumerate(SH):
        if k<len(pos): x,y,r=pos[k]; e.location=(x,y,z+0.35*math.sin(t*1.3+k)); e.rotation_euler=(0.04*math.sin(t*1.1+k*2),0.025*math.sin(t*1.6+k),r)
        else: e.location=(0,0,-90)
# ---- cannons (muzzle -y), tents
def wheel(x):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.62,minor_radius=0.07,location=(x,0,0.69),rotation=(0,math.pi/2,0),major_segments=28,minor_segments=6); o=bpy.context.object; o.data.materials.append(WOOD); return [o,mbox([(0.06,0.07,1.2,x,0,0.69),(0.06,1.2,0.07,x,0,0.69)],WOOD),cyl(0.14,0.2,(x,0,0.69),DARK,(0,math.pi/2,0),12)]
BRZ=flat('brz',(0.55,0.36,0.12),0.3,0.8)
CAN=proto([cyl(0.2,2.3,(0,-0.45,1.02),BRZ,(math.pi/2-0.08,0,0),20,0.15),ball((0.21,0.18,0.21),(0,0.72,0.94),BRZ,3),cyl(0.19,0.14,(0,-1.55,1.1),BRZ,(math.pi/2-0.08,0,0),20),cyl(0.11,0.03,(0,-1.63,1.11),BLK,(math.pi/2-0.08,0,0),16),beam((0,0.2,0.75),(0,2.3,0.12),0.3,WOOD)]+wheel(-0.72)+wheel(0.72),'cannon')
CN=[inst(CAN,(0,0,0)) for k in range(14)]
CBL=proto([ball((0.14,)*3,(x,y,z),DARK,2) for x,y,z in [(0,0,0.14),(0.28,0,0.14),(0.14,0.24,0.14),(0.14,0.09,0.36)]],'cbl'); CBS=[inst(CBL,(0,0,0)) for k in range(14)]; endset('cannon')
TNT=proto([prism(3.2,4,2.5,(0,0,1.25),SAIL),box(1.0,0.06,1.6,(0,2.0,0.6),BLK)],'tent'); TN=[inst(TNT,(0,0,0)) for k in range(16)]; endset('tent')
# ---- props
RIF=empty(); par(mbox([(1.5,0.07,0.08,-0.55,0,0.04)],DARK),RIF); par(mbox([(0.95,0.09,0.11,-0.05,0,-0.03),(0.5,0.09,0.2,0.6,0,-0.09)],WOOD),RIF); FLS=par(ball((0.42,0.3,0.3),(-1.55,0,0.05),emis('fls',(1,0.7,0.2),25),2),RIF)
SMK=[ball((0.3,)*3,(0,0,-60),flat('smk',(0.9,0.9,0.9),1) if k==0 else bpy.data.materials['smk'],3) for k in range(12)]
TAB=empty(); par(cyl(1.05,0.1,(0,0,0.95),WOOD,v=28),TAB); par(cyl(0.12,0.9,(0,0,0.45),WOOD),TAB); par(cyl(0.5,0.08,(0,0,0.04),WOOD),TAB)
AMB=flat('amb',(0.75,0.32,0.04),0.1); BTL=empty((0,0.1,1.0)); BTL.parent=TAB; par(cyl(0.13,0.42,(0,0,0.21),AMB),BTL); par(cyl(0.05,0.22,(0,0,0.5),AMB),BTL); par(box(0.2,0.27,0.17,(0,0,0.2),SAIL),BTL)
CUPS=[par(cyl(0.085,0.17,(0,0,0),AMB,v=14),empty()).parent for k in range(2)]; MAPT=par(mbox([(1.2,0.8,0.02,0,0,1.02)],SAIL),empty()).parent; par(mbox([(0.35,0.25,0.03,0.1,0.05,1.03)],GRASS),MAPT); par(mbox([(0.08,0.08,0.3,0.1,0.05,1.18)],RED),MAPT)
CIG=[par(cyl(0.022,0.28,(0,0,0),WOOD,(0,math.pi/2,0),8),empty()).parent for k in range(2)]; [par(ball((0.035,)*3,(0.14*(1 if k else -1),0,0),emis('cg%d'%k,(1,0.25,0.03),8),1),CIG[k]) for k in range(2)]
CAL=empty(); par(box(3.6,0.16,2.6,(0,0,0),WHITE,bev=0.06),CAL); par(box(3.6,0.2,0.7,(0,0.02,1.3),RED,bev=0.06),CAL); YT=text('1860',(0,0.1,-0.2),1.4,DARK,CAL)
GRV=empty(); par(box(1.5,0.35,1.5,(0,0,0.75),CONC,bev=0.05),GRV); o=cyl(0.75,0.35,(0,0,1.5),CONC,(math.pi/2,0,0),32); par(o,GRV); text('PIG',(0,0.19,1.35),0.55,DARK,GRV); text('1859',(0,0.19,0.8),0.42,DARK,GRV)
for k in range(9): par(inst(FL[k%3],(-0.9+k*0.22,0.45+0.1*(k%2),0),k,1.3),GRV)
POTS=[inst(POT,(0,0,-60),0,1.4) for k in range(10)]
MIC=proto([box(0.04,0.04,1.9,(0,0,0.95),DARK),box(0.07,0.07,1.1,(0,0,0.6),WOOD),box(0.02,0.02,0.4,(0,0,2.1),STEEL)],'musk'); GULL=empty()
for o in (ball((0.26,0.15,0.15),(0,0,0.28),WHITE,3),ball((0.11,0.11,0.11),(0.24,0,0.46),WHITE,3),cyl(0.04,0.16,(0.38,0,0.45),YEL,(0,math.pi/2,0),8,0.005),ball((0.025,)*3,(0.3,-0.09,0.49),BLK,1),ball((0.24,0.17,0.07),(-0.08,0,0.36),flat('gw',(0.45,0.48,0.52)),3),mbox([(0.02,0.02,0.16,0,y,0.08) for y in (-0.06,0.06)],YEL)): par(o,GULL)
endset('prop')
PROPS=[GULL,RIF,TAB,MAPT,CAL,GRV]+CUPS+CIG+SMK+POTS
# ---- map island
def isl(x,y,cx,cy,r,sd): d=math.hypot(x-cx,y-cy); a=math.atan2(y-cy,x-cx); R0=r*(1+0.16*math.sin(a*3+sd)+0.1*math.sin(a*5+sd*2)+0.05*math.sin(a*9)); return max(-1.2,1.15*(1-(d/R0)**3) + (0.5*math.sin(x*0.7+sd)*math.sin(y*0.6) if d<R0*0.8 else 0)) 
MY=2000; MP=empty((0,MY,0)); 
SEA2,SMAP2=seam('seam2',(0.02,0.26,0.42),0.5,0.4); par(mbox([(400,300,0.2,0,0,-0.1)],SEA2),MP); pk=lambda z:1 if z<0.35 else 0
par(grid(rng(-9,9,90),rng(-10,10,100),lambda x,y:isl(x,y,0,0,6.6,1),[GRS,SAND],pk),MP)
par(grid(rng(8,50,70),rng(-40,30,90),lambda x,y:isl(x,y,31,-6,19,2.2),[GRS,SAND],pk),MP); par(grid(rng(-50,-8,70),rng(-40,30,90),lambda x,y:isl(x,y,-31,-6,19,4),[GRS,SAND],pk),MP)
for k in range(70):
    a=rl.uniform(0,6.28); d=rl.uniform(1.2,4.6)
    if d*math.sin(a)>1.2: continue
    inst(FIR[0],(d*math.cos(a),d*math.sin(a),0.9),0,rl.uniform(0.12,0.2),MP)
for k in range(150):
    s=rl.choice((-1,1)); x,y=s*rl.uniform(16,38),rl.uniform(-18,6); inst(FIR[0],(x,y,0.9),0,rl.uniform(0.25,0.4),MP)
text('SAN JUAN',(0.2,2.6,2.0),1.7,WHITE,MP,(0.75,0,math.pi)); text('AMERICA',(-18.5,5,2.1),2.2,WHITE,MP,(-0.35,0,math.pi)); text('BRITAIN',(18.5,5,2.1),2.2,WHITE,MP,(-0.35,0,math.pi))
MU,MB=flagon(FUS,7,5.4,MP),flagon(FUK,7,5.4,MP); endset('map')
# ---- people
BB.clear()
for k,n in [('farmer','farmer'),('gov','gov'),('admiral','admiral'),('kaiser','kaiser'),('y1','yank'),('y2','yank'),('r1','redcoat'),('r2','redcoat')]: person(k,n,(0,0,-50),0,1.9)
def unit(n): o=billboard(CH+n+'.png',(0,0,0),1,0); me=o.data; bpy.data.objects.remove(o); me.use_fake_user=True; return me
POOL={n:[(inst(unit(n) if k==0 else bpy.data.meshes[m0],(0,0,-60)),inst(MIC,(0,0,-60))) if 0 else None for k,m0 in []] for n in ('yank','redcoat')}
UM={n:(unit(n),unit(n+'_talk'),unit(n+'_shock')) for n in POOL}
for n in POOL: POOL[n]=[(inst(UM[n][0],(0,0,-60)),inst(MIC,(0,0,-60))) for k in range(44)]
endset('people')
exec(FTS[FTS.index("# ---------- animation helpers"):FTS.index("def spin(ps,t)")])
PEOPLE=list(BB); VIS=set(); USED={}
def P(key,x,y,z,t,h=2.2,img_=None,tk=False,amp=0.07,f=2.2,s=''):
    n=(img_ or {'y':'yank','r':'redcoat'}.get(key[0] if key[1:].isdigit() else '',key))+s
    face(key,n+'_talk' if tk and not s and int(t*6)%2==0 else n); o=BB[key]; VIS.add(key)
    o.scale=(h*600/1100,h,1); o.location=(x,y,z+h/2+abs(math.sin(t*f*math.pi))*amp); o.rotation_euler=(math.pi/2,0.05*math.sin(t*f*math.pi),math.atan2(C.location[1]-y,C.location[0]-x)+math.pi/2)
def crowd(n,pts,t,amp=0.06,f=2.2,md=0,gun=True,h=2.1,z=0):
    for (x,y) in pts:
        i=USED.get(n,0); USED[n]=i+1; o,g=POOL[n][i]; ph=i*0.37%1; b=abs(math.sin((t*f+ph*(0 if gun=='march' else 1))*math.pi))*amp
        o.data=UM[n][md if md!=1 else int(t*6+i)%2]; a=math.atan2(C.location[1]-y,C.location[0]-x)+math.pi/2; o.scale=(h*600/1100,h,1); o.location=(x,y,z+h/2+b); o.rotation_euler=(math.pi/2,0.04*math.sin(t*f*math.pi+ph),a)
        g.location=(x-0.5*math.cos(a),y-0.5*math.sin(a)+0.06,z+0.45+b) if gun else (0,0,-60); g.rotation_euler=(0,0.08,a)
def clr():
    VIS.clear(); USED.clear()
    for e in PROPS+CN+CBS+TN+[FA,FB,PIG]: e.location=(0,0,-60)
    for n in POOL:
        for o,g in POOL[n]: o.location=g.location=(0,0,-60)
def pig(x,y,z,rz,t,walk=0,eat=0,s=0.95):
    PIG.location=(x,y,z); PIG.rotation_euler=(0,0,rz); PIG.scale=(s,)*3
    for k,e in enumerate(LEG): e.rotation_euler=(0,walk*0.6*math.sin(t*12+(k in(1,2))*math.pi),0)
    HD.rotation_euler=(0.12*math.sin(t*3),eat*(0.75+0.25*math.sin(t*16))+0.08*math.sin(t*4),0); TL.rotation_euler=(t*9%6.28,0,0)
    for e,sd in WG: e.rotation_euler=(sd*(0.35+0.6*math.sin(t*14)),0,0)
def cannons(x0,y,n,dx=2.6,r=0):
    for k in range(n): CN[k].location=(x0+k*dx,y,0); CN[k].rotation_euler=(0,0,r); CBS[k].location=(x0+k*dx+1.15,y+0.9,0)
BGW=S.world.node_tree.nodes['Background']
T=[0,4.05,7.85,10.5,12.2,13.45,15.55,18.05,20.05,22.25,26.85,31.55,33.1,35.8,40.45,42.4,45.5,49.15,52.45,54.0,56.6,60.9]
BASE=('sea','land','prop','people'); X=61
def smoke(t,t0,p,n=12):
    for k in range(n):
        q=t-t0
        if q>0: a=k*2.4; r=0.5*(1-math.exp(-q*3))*(0.5+k%3*0.4); SMK[k].location=(p[0]-q*0.5+r*math.cos(a),p[1]+r*math.sin(a)*0.6,p[2]+r*math.sin(a*1.7)*0.7+q*0.5); SMK[k].scale=(max(0.001,0.3+0.5*q-0.9*max(0,q-0.6)),)*3
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); wave(t); mode('day'); C.data.dof.use_dof=True; SMAP.inputs['Location'].default_value=SMAP2.inputs['Location'].default_value=(t*0.5,t*0.25,t*0.12)
    if i==0:
        use(*BASE,'ships','pig','flags'); cam(mix((X+0.9,8.2,1.3),(X-0.5,12.2,2.9),e),mix((X,3,1.5),(X,0,2.4),e),(X,5,1),24,8); pig(X+0.1,5+0.2*math.sin(t*2),0,1.15+0.2*math.sin(t*1.6),t,walk=0.3)
        cr=0.25; crowd('yank',[(X+1.5+k*1.05,-1.2-j*1.5) for j in range(3) for k in range(6)],t,cr,3,1); crowd('redcoat',[(X-1.5-k*1.05,-1.2-j*1.5) for j in range(3) for k in range(6)],t,cr,3,1)
        FA.location=(X+3.4,-6.5,0); FB.location=(X-1.6,-6.5,0); fleet([(X-24+t*2,-92,0.15),(X+14+t*2,-105,0.1),(X-60+t*2,-120,0.1)],t)
    elif i==1:
        use(*BASE,'farm'); cam(mix((1.8,9.2,2.4),(-1.6,7.4,1.8),e),mix((-1.4,0,2.0),(-1.0,0,2.0),e),(-1.2,3.8,1.6),24,8); P('farmer',-1.2,3.8,0,t,2.4,tk=True,amp=0.08)
        for k in range(1): pass
    elif i==2:
        use(*BASE,'farm','pig'); cam(mix((1.2,5.2,1.0),(-1.6,4.8,1.7),e),mix((0.2,0.2,0.7),(0,-0.4,1.0),e),(0.2,0.4,0.8),24,8); pig(0.75+0.25*math.sin(t*1.5),0.4,0.05,2.5+0.25*math.sin(t*2),t,walk=0.25,eat=1)
        for k,o in enumerate(POTS): q=(lt*1.5+k*0.1)%1; a=k*2.1; o.location=(-0.1+q*1.1*math.cos(a),1.0+q*0.8*math.sin(a),0.3+2.6*q-2.9*q*q); o.rotation_euler=(t*8,k,0)
        P('farmer',-2.3,-3.0,0,t,2.2,s='_shock' if lt>1 else '',amp=0.2 if lt>1 else 0.05,f=3)
    elif i==3:
        use(*BASE,'farm'); b=t-11.68; k=0.12*math.exp(-b*6)*math.sin(b*60) if b>0 else 0; rc=0.35*math.exp(-b*5) if b>0 else 0
        cam(mix((1.6+k,8.4,1.7+k),(0.4+k,7.6,1.6+k),e),(-0.3,0,1.9),(0.5,3.8,1.5),24,8); P('farmer',0.85+rc,3.8,0,t,2.4,amp=0.02,s='_shock' if b>0.15 else ''); a=ease(lt/0.7)
        RIF.location=(0.55+rc,4.0,0.95+0.35*a); RIF.rotation_euler=(0,-1.0*(1-a)-0.25*(rc/0.35),0); FLS.hide_render=not(0<=b<0.14); FLS.scale=(0.42,0.3,0.3); smoke(t,11.68,(-1.1,4.0,1.35))
    elif i==4:
        use(*BASE,'farm','pig','angel'); z=0.4+2.6*ease(u); cam(mix((-0.6,6.2,1.5),(0.5,6.8,2.1),e),(0,0,z*0.75+1.3),(0,1,z+1),24,8); pig(0,1,z,1.0+0.5*math.sin(t*3),t,walk=0.3,s=1.0); P('farmer',-1.9,-1.5,0,t,2.2,s='_shock',amp=0.05)
    elif i==5:
        use(*BASE,'flags','pig','angel','tent'); cam(mix((X+1.5,10,1.8),(X-0.3,8.4,1.8),e),(X,0,2.4),(X,4.5,1.5),24,8); P('gov',X-0.7,4.6,0,t,2.4,s='_shock' if lt<1.2 else '',tk=True,amp=0.3,f=3); FB.location=(X+1.9,2.2,0); pig(X+1.0,2.6,2.2+0.15*math.sin(t*4),1.2,t,0.3,s=0.75)
        for k in range(4): TN[k].location=(X-7+k*4.6,-9,0)
    elif i==6:
        use('map'); cam(mix((0.8,MY+24,24),(-0.5,MY+15.5,12),e),mix((0.8,MY-1,0),(0.8,MY,3.0),e),None,24,11); f1=bounce(lt/0.7); f2=bounce((lt-0.45)/0.7); MU.scale=MB.scale=(1,1,1); MU.location=(3.9,-1,0.8+18*f1); MB.location=(-0.6,-1.5,0.8+18*f2)
    elif i==7:
        use(*BASE,'farm'); cam(mix((2.4,8.8,1.9),(-0.4,8.4,1.7),e),(-0.35,0,1.9),(0,3.5,1.5),24,8); P('farmer',-1.35,3.6,0,t,2.25,s='_shock',amp=0.1,f=4); sx=1.3*(1-ease(lt/0.8)); P('r1',0.5+sx,3.4,0,t,2.25,tk=True,amp=0.14,f=3); P('r2',1.7+sx,2.2,0,t+.3,2.25,tk=True,amp=0.14,f=3); crowd('redcoat',[(0.9+sx+k,-0.2) for k in range(3)],t,0.1,3)
    elif i==8:
        use(*BASE,'flags','tent','ships'); w=lt*1.9; cam(mix((X+2.2,11.5,1.0),(X-2.4,11,2.2),e),mix((X+1,0,2.2),(X,0,2.0),e),(X,4,1.5),24,8); crowd('yank',[(X+3.2-k*1.15-j*0.5,w-j*1.5+3.2) for j in range(5) for k in range(6)],t,0.22,3.2,0,'march'); FA.location=(X+1.0,1.6+w,0.4+0.15*abs(math.sin(t*10))); fleet([],t)
        for k in range(5): TN[k].location=(X-9+k*4.4,-13,0)
    elif i==9:
        use(*BASE,'ships'); xs=lt*5; cam(mix((X+14,-52,1.2),(X-4,-46,9),e),mix((X-8,-85,9),(X+4,-95,7),e),(X,-85,6),22,11); fleet([(X-26+xs,-82,0.2),(X-4+xs,-112,0.15),(X+30+xs,-135,0.1),(X-62+xs,-128,0.15),(X-36+xs,-165,0.1)],t)
    elif i==10:
        use(*BASE,'ships','cannon','tent','flags'); x=X-12+20*ease(u)*1.0; cam((x-4.6,-12.2,4.0),(x+2.6,-24,0.9),(x,-19,1.2),24,8); cannons(X-17,-19.5,14); crowd('yank',[(X-18.2+k*2.6,-17.6) for k in range(14)]+[(X-17+k*2.6,-22.5) for k in range(0)],t,0.08,2,0); fleet([(X-40+lt*2,-105,0.15),(X+5+lt*2,-115,0.15),(X+50+lt*2,-110,0.1)],t); FA.location=(X+9,-24,0)
    elif i==11:
        use(*BASE,'ships','flags'); cam(mix((X,8.6,1.6),(X,7.0,1.7),e),(X,0,2.0),(X,3.6,1.5),24,8); q=0.06*math.sin(t*22); P('y1',X+0.68+q,3.6,0,t,2.4,amp=0.03,tk=True); P('r1',X-0.68+q,3.6,0,t+.3,2.4,amp=0.03,tk=True); crowd('yank',[(X+1.9+k,1.2-j*1.4) for j in range(2) for k in range(4)],t,0.1); crowd('redcoat',[(X-1.9-k,1.2-j*1.4) for j in range(2) for k in range(4)],t,0.1); FA.location=(X+3.6,-4,0); FB.location=(X-0.8,-4,0); fleet([(X-20,-100,0.1),(X+25,-110,0.1)],t)
    elif i==12:
        use(*BASE,'flags','tent','ships'); cam(mix((X-2,8.6,2.2),(X+0.8,7.8,2.0),e),(X,0,2.0),(X,3.5,1.5),24,8); P('gov',X+0.75,3.0,0,t,2.4,tk=True,amp=0.22,f=3); P('admiral',X-1.0,2.8,0,t,2.35,amp=0.03); TAB.location=MAPT.location=(X,4.1,0); BTL.scale=(0.001,)*3; FB.location=(X+2.2,-1.5,0); fleet([(X-15+lt,-95,0.1),(X+25+lt,-110,0.1)],t)
    elif i==13:
        no=lt<2.2; cam((mix((X+0.6,7.6,1.5),(X-0.5,6.2,1.8),e)),(X,0,2.2),(X,3,1.5),24,8); g=ease(seg(t,38.3,39.0)); use(*BASE,'flags','ships','pig','angel'); P('admiral',X-0.75*g,3.2,0,t,2.45,tk=True,amp=0.06+0.12*no,f=2.4); BB['admiral'].rotation_euler[1]+=0.14*math.sin(t*9)*(1 if no else 0.3)
        pig(X+0.8,1.6,-3+5.5*g+0.12*math.sin(t*4),1.2+0.3*math.sin(t*2),t,0.3,s=0.62*max(0.01,g)); FB.location=(X+3.2,-4,0); fleet([(X-20+lt*1.5,-88,0.1),(X+22+lt*1.5,-100,0.1)],t)
    elif i==14:
        use(*BASE,'cannon','ships','tent'); cam(mix((X-2.8,-23.6,1.7),(X-1.5,-23.2,1.7),e),(X,-19.8,1.5),(X,-21,1.1),24,8); hp=abs(math.sin(lt*6))*0.3*(lt<1.1); GULL.location=(X+0.0,-20.6+0.5*ease(lt/1.1),1.24+hp); GULL.rotation_euler=(0,0.12*math.sin(t*8),math.pi+0.3*math.sin(t*3)); GULL.scale=(1.5,)*3; cannons(X-5.2,-19.5,6); crowd('yank',[(X-4.2+k*2.6,-17.4) for k in range(5)],t,0.05,1.4,0); fleet([],t)
        for k in range(8): TN[k].location=(X-16+k*4.6,-8-3*(k%2),0)
    elif i==15:
        use(*BASE,'flags','ships','tent'); mode('sunset'); SUN.rotation_euler=(math.radians(66),0,math.radians(150)); BGW.inputs['Strength'].default_value=0.75; cam(mix((X+1.8,7.6,2.0),(X-0.6,6.6,1.9),e),(X,0,1.95),(X,3,1.5),24,8); c=0.5+0.5*math.sin(lt*5-1.5); P('y1',X+1.0,3.0,0,t,2.3,tk=lt<1.5,amp=0.08); P('r1',X-1.0,3.0,0,t+.3,2.3,tk=lt>1.2,amp=0.08); TAB.location=(X,3.3,0); BTL.scale=(1,1,1)
        for k,s in enumerate((1,-1)): CUPS[k].location=(X+s*(0.42-0.32*c),3.75,1.2+0.32*c); CUPS[k].rotation_euler=(0,-s*0.25*c,0); CIG[k].location=(X+s*1.0-s*0.22,3.12,1.50+(abs(math.sin((t+(0 if k==0 else .3))*2.2*math.pi))*0.08)); CIG[k].rotation_euler=(0,0.15*s,0)
        for k in range(8): q=(lt*0.5+k/8)%1; s=1 if k%2 else -1; SMK[k].location=(X+s*(0.62+0.1*math.sin(q*9)),3.1,1.6+1.5*q); SMK[k].scale=(0.03+0.07*q,)*3
        FA.location=(X+3.0,-2,0); FB.location=(X-0.6,-2,0); fleet([(X-10+lt,-95,0.1),(X+25+lt,-105,0.1)],t)
    elif i==16:
        use(*BASE,'flags','tent','ships'); y=1860+int(round(12*seg(lt,0.2,2.9))); YT.data.body=str(y); d=0.5+0.5*math.cos(lt/3.65*4*math.pi); SUN.data.energy=1.4+3.1*d; SUN.data.color=(1,0.6+0.26*d,0.4+0.28*d); SUN.rotation_euler=(math.radians(72-20*d),0,math.radians(145+45*math.sin(lt/3.65*4*math.pi))); BGW.inputs['Strength'].default_value=0.42+0.58*d
        cam(mix((X+3,15.5,5.4),(X-1.5,13.5,4.2),e),(X,0,3.4),(X,3,3),24,8); CAL.location=(X,4.5,5.6+0.12*abs(math.sin(t*14))); CAL.rotation_euler=(0,0.04*math.sin(t*9),0)
        for k in range(12): s=1 if k<6 else -1; q=k%6; TN[k].location=(X+s*(3.6+(q%3)*3.9),-2.5-(q//3)*5,0)
        FA.location=(X+3.2,2.5,0); FB.location=(X-1.9,2.5,0); crowd('yank',[(X+1.4+k*1.3,4.6-(k%2)*1.2) for k in range(5)],t,0.16,2,1,False); crowd('redcoat',[(X-1.4-k*1.3,4.6-(k%2)*1.2) for k in range(5)],t,0.16,2,1,False); fleet([(X-20+lt,-95,0.1),(X+25+lt,-105,0.1)],t)
    elif i==17:
        use(*BASE,'flags'); cam(mix((X-1.6,8.6,1.8),(X+0.6,7.2,1.8),e),(X,0,2.0),(X,3.6,1.5),24,8); P('kaiser',X,3.4,0,t,2.6,tk=lt>1.2,amp=0.06); P('y1',X+1.75,1.6,0,t,2.1,amp=0.12,s='_shock' if lt<1 else ''); P('r1',X-1.75,1.6,0,t+.3,2.1,amp=0.12,s='_shock' if lt<1 else ''); FA.location=(X+2.9,-2.4,0); FB.location=(X-0.6,-2.4,0)
    elif i==18:
        use('map'); g=ease(lt/0.7); cam(mix((2,MY+21,13),(-1,MY+19,11),e),(0,MY,4.2),None,24,11); MU.location=(3.2,-1,0.8+14*bounce(lt/0.6)); MU.scale=(1.5,)*3; MB.location=(-2.5-10*g,-1.5,0.8+9*g)
    elif i==19:
        use(*BASE,'farm','pig','angel'); cam(mix((1.4,10.2,1.6),(-0.2,8.8,1.8),e),(0,0,2.1),(0,5,1.4),24,8); GRV.location=(0.75,5.0,0); GRV.rotation_euler=(0,0,-0.1); pig(-0.75,4.4,1.75+0.18*math.sin(t*4),1.2+0.25*math.sin(t*2),t,0.3,s=0.85)
    else:
        use(*BASE,'ships','pig','flags'); e=ease(min(1,lt/3.6)); cam(mix((X-1.5,10.5,1.6),(X+0.5,14.5,3.4),e),mix((X,0,2.6),(X,0,3.2),e),(X,4,1.5),24,11); pig(X,6.4,0.35*abs(math.sin(t*7)),1.15+0.3*math.sin(t*3),t,walk=0.8)
        for k,n in enumerate(['r2','gov','farmer','kaiser','admiral','y2']): P(n,X-2.6+k*1.04,4.0-(k%2)*0.7,0,t+k*.13,2.2,tk=k%2==0,amp=0.4,f=2.2)
        crowd('yank',[(X+0.6+k*1.05,0.6-j*1.5) for j in range(2) for k in range(5)],t,0.35,2.2,1); crowd('redcoat',[(X-0.6-k*1.05,0.6-j*1.5) for j in range(2) for k in range(5)],t,0.35,2.2,1); FA.location=(X+3.6,-4,0); FB.location=(X-1.2,-4,0); fleet([(X-20+lt*2,-92,0.15),(X+18+lt*2,-105,0.1)],t)
S.cycles.samples=5; S.cycles.max_bounces=2; S.cycles.diffuse_bounces=2; S.cycles.glossy_bounces=1
exec(SP[SP.index('N=int(T[-1]*FPS)'):])
