# ISLAND SHIP 1942 — tropical sea template: grey minesweeper SHIP, jungle camouflage pop-in (camo(g)), rock hull panels (rock(g)), palms, islands, planes, rowboat, map, museum dock
import os
SP=open('/home/claude/bl/anim_spin.py').read(); PW=open('/home/claude/bl/anim_pigwar.py').read(); os.environ.setdefault('OUT','/home/claude/bl/anim_island')
def sec(a,b,S_=SP): return S_[S_.index(a):S_.index(b)]
exec(SP[:SP.index('# ---- city prototypes')].replace("/home/claude/bl/anim_spin'","/home/claude/bl/anim_island'"))
exec(sec('def text(',"for i in (0,5,10,15)")); exec(sec('def par(o,p)','SEA,SMAP=',PW))
def ease_(u): u=max(0,min(1,u)); return u*u*(3-2*u)
SEA,SMAP=seam('seam',(0.005,0.24,0.33),0.35,0.45); SAND.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.85,0.72,0.46,1)
me=bpy.data.meshes.new('sea'); me.from_pydata([(-2500,-2500,0),(2500,-2500,0),(2500,900,0),(-2500,900,0)],[],[(0,1,2,3)]); me.materials.append(SEA); o=bpy.data.objects.new('sea',me); col.objects.link(o); endset('sea')
# ---- foliage (isl = islands, shp = ship, separate materials so ship leaves can wither)
PG=flat('pg',(0.13,0.36,0.05),0.6); PGS=flat('pgs',(0.13,0.36,0.05),0.6); LS=[m.copy() for m in LEAF]; BARK=flat('bark',(0.34,0.23,0.13),0.9)
def palm(i,mat):
    r=random.Random(i); P=[]; H=6; bx=lambda h:0.9*(h/H)**2
    for k in range(6): P.append(beam((bx(k),0,k),(bx(k+1),0,k+1.05),0.34-0.03*k,BARK))
    v=[];f=[]
    for j in range(10):
        a=j*0.628+r.uniform(-.15,.15); ca,sa=math.cos(a),math.sin(a); up=r.uniform(0.5,1.1); Lg=r.uniform(2.5,3.2)
        pt=lambda u:(0.9+ca*Lg*u,sa*Lg*u,H+up*math.sin(u*2.0)-1.7*u*u)
        for q in range(9):
            u=q/9; a0,a1=pt(u),pt(min(1,u+0.13)); w=0.62*(1-0.65*u)
            for s in (-1,1):
                b=len(v); v+=[a0,a1,(a1[0]-sa*s*w+ca*0.25,a1[1]+ca*s*w+sa*0.25,a1[2]-0.28)]; f.append((b,b+1,b+2))
    me=bpy.data.meshes.new('fr'); me.from_pydata(v,[],f); me.materials.append(mat); o=bpy.data.objects.new('fr',me); col.objects.link(o); P.append(o)
    for k in range(3): P.append(ball((0.16,)*3,(0.9+0.2*math.cos(k*2),0.2*math.sin(k*2),H-0.15),WOOD,2))
    return P
def bush(i,L_):
    r=random.Random(i+50); P=[]
    for j in range(6): a=r.uniform(0,6.28); k=r.uniform(0.5,0.85); o=ball((k,k,k*0.8),(0.6*math.cos(a),0.6*math.sin(a),0.45+r.uniform(0,0.5)),L_[j%3]); md=o.modifiers.new('d','DISPLACE'); md.texture=tx; md.strength=0.4; P.append(o)
    return P
def swap(me,A_,B_):
    m=me.copy(); m.use_fake_user=True
    for k,x in enumerate(m.materials):
        if x in A_: m.materials[k]=B_[A_.index(x)]
    return m
PALM=[proto(palm(i,PG),'palm%d'%i) for i in range(2)]; PALMS=[swap(m,[PG],[PGS]) for m in PALM]; BUSH=[proto(bush(i,LEAF),'bush%d'%i) for i in range(3)]; BUSHS=[swap(m,LEAF,LS) for m in BUSH]; TREES=[swap(m,LEAF,LS) for m in TREE]
_seen|=set(o.name for o in bpy.data.objects)
rl=random.Random(7)
def island(cx,cy,R,Hh,sd,n):
    def rad(a): return R*(1+0.14*math.sin(a*2+sd)+0.08*math.sin(a*5+sd*2))
    def z(x,y):
        d=math.hypot(x,(y)*1.25); q=rad(math.atan2(y,x))-d; return -1.6+2.6*cl_(q/9+0.25)+(Hh*ease_((q-8)/(R*0.9))*(1+0.25*math.sin(x*0.25+sd)*math.sin(y*0.3)) if q>8 else 0)
    o=grid(rng(-R*1.5,R*1.5,70),rng(-R*1.3,R*1.3,70),z,[GRS,SAND],lambda h:1 if h<1.3 else 0,'isl'); o.location=(cx,cy,0)
    k=0
    while k<n:
        x=rl.uniform(-R,R); y=rl.uniform(-R*0.7,R*0.8); h=z(x,y)
        if h<0.7: continue
        k+=1
        if h<2.2: inst(rl.choice(PALM),(cx+x,cy+y,h-0.1),rl.uniform(0,6),rl.uniform(0.9,1.5))
        else: inst(rl.choice(TREE+PALM+BUSH[:1]),(cx+x,cy+y,h-0.1),rl.uniform(0,6),rl.uniform(1.0,1.8))
    return z
cl_=lambda u:max(0,min(1,u))
Z1=island(0,-62,34,15,1,120); island(-95,-150,42,24,2.4,60); island(95,-170,46,20,4,60); island(190,-260,60,34,5,40); island(-210,-280,70,36,3,40); endset('isles')
ZI=lambda x,y:Z1(x,y+62)
# ---- grey ship, bow +x, 44 long
GRY=flat('gry',(0.36,0.41,0.46),0.45,0.2); GRD=flat('grd',(0.20,0.24,0.28),0.5,0.2); RDH=flat('rdh',(0.4,0.06,0.04),0.7); DKW=flat('dkw',(0.45,0.31,0.18),0.8); BLK=flat('blk',(0.02,0.02,0.02),0.3)
hw=lambda x:3.7*max(0.0,1-abs(x/22)**(5 if x<0 else 2.3))**0.7+0.03
dk=lambda x:2.4+1.3*ease_((x-7)/1.6)+0.5*max(0,(x-8)/14)**2
RX=lambda x,z:x+(x/22)*0.35*max(0,z) if x>0 else x
def greyship():
    X=rng(-22,22,56); pr_=[(0.72,-1.2),(0.9,0.0),(0.95,0.45),(1,None)]; v=[];f=[];mi=[]
    for x in X:
        row=[]
        for a,z in pr_: zz=dk(x) if z is None else z; row.append((RX(x,zz),a*hw(x),zz))
        v+=row+[(p[0],-p[1],p[2]) for p in row[::-1]]
    for i in range(len(X)-1):
        for j in range(7): f.append((i*8+j,(i+1)*8+j,(i+1)*8+j+1,i*8+j+1)); mi.append({0:1,6:1,1:2,5:2,3:3}.get(j,0))
    me=bpy.data.meshes.new('hull'); me.from_pydata(v,[],f); [me.materials.append(m) for m in (GRY,RDH,GRD,DKW)]
    for p,m in zip(me.polygons,mi): p.material_index=m
    h=bpy.data.objects.new('hull',me); col.objects.link(h); P=[h]
    P+=[mbox([(8.5,4.6,2.6,2.5,0,3.7),(5,4.0,2.3,3.6,0,6.1),(4,3,1.9,-9,0,3.3),(3.4,3.2,0.25,4.2,0,8.5)],GRY),mbox([(0.2,3.4,0.8,6.12,0,6.5)]+[(0.7,4.08,0.8,2+k*1.05,0,6.5) for k in range(4)]+[(0.5,4.68,0.5,-0.6+k*1.6,0,4.0) for k in range(5)],BLK)]
    P+=[cyl(1.05,4.6,(-3.8,0,5.2),GRY,(0,-0.12,0),24),cyl(1.1,0.7,(-4.05,0,7.2),BLK,(0,-0.12,0),24),cyl(0.16,11,(1.2,0,10.5),GRD,v=10,r2=0.08),beam((1.2,-2,12.5),(1.2,2,12.5),0.14,GRD),beam((-13,0,2.4),(-13,0,8),0.3,GRD),beam((-13,0,4),(-18.5,0,8.2),0.22,GRD)]
    for a,b in (((1.2,0,15.6),(21,0,4.4)),((1.2,0,15.6),(-20,0,2.6)),((-13,0,8),(-18.5,0,8.2))): P.append(beam(a,b,0.05,BLK))
    rl_=[]
    for k in range(30):
        x=-20.5+k*1.38
        for s in (-1,1): rl_.append((0.06,0.06,0.9,RX(x,3),s*(hw(x)-0.12),dk(x)+0.45))
    P.append(mbox(rl_,GRD))
    for s in (-1,1):
        for k in range(30-1): x0,x1=-20.5+k*1.38,-20.5+(k+1)*1.38; P.append(beam((RX(x0,3),s*(hw(x0)-0.12),dk(x0)+0.9),(RX(x1,3),s*(hw(x1)-0.12),dk(x1)+0.9),0.06,GRD))
    for s in (-1,1): o=ball((1.7,0.5,0.45),(-7,s*2.9,4.3),WHITE,3); P+=[o,beam((-8,s*2.9,2.4),(-8,s*2.9,4.2),0.12,GRD),beam((-6,s*2.9,2.4),(-6,s*2.9,4.2),0.12,GRD)]
    return P
GS=proto(greyship(),'greyship'); SHIP=empty(); inst(GS,(0,0,0),0,1,SHIP); GUN=empty((17,0,dk(17))); GUN.parent=SHIP
for o in (cyl(0.7,0.9,(0,0,0.45),GRD,v=16),mbox([(0.25,1.9,1.5,0.3,0,1.3)],GRY)): par(o,GUN)
BAR=empty((0.3,0,1.35)); BAR.parent=GUN; par(cyl(0.11,3.0,(1.5,0,0),GRD,(0,math.pi/2,0),14),BAR); endset('ship')
SIS=[inst(GS,(0,0,-90)) for k in range(3)]; endset('sis')
# ---- camouflage
rc=random.Random(5); CAM=[]
def stage(x,y): return 8.2<x<15.6 and y>-0.4
def addc(me,x,y,z,s): o=inst(me,(x,y,z),rc.uniform(0,6.28),0.001,SHIP); CAM.append((o,s*1.0,x+rc.uniform(-3,3)))
for k in range(64):  # edge bushes
    x=-21+k*0.67; s=1 if k%2 else -1; addc(rc.choice(BUSHS),RX(x,3),s*(hw(x)-0.1),dk(x)-(1.15 if stage(x,s) else 0.75),rc.uniform(0.9,1.25)*(0.75 if stage(x,s) else 1))
for k in range(46):
    x=rc.uniform(-20,20); y=rc.uniform(-0.8,0.8)*hw(x)
    if stage(x,y): continue
    z=dk(x); 
    if -1.8<x<6.8 and abs(y)<2.4: z=7.1 if 1<x<6.2 else 4.9
    elif abs(x+3.8)<1.4 and abs(y)<1.3: continue
    addc(rc.choice(TREES+PALMS[:1]+BUSHS[:1]),x,y,z-0.1,rc.uniform(0.55,0.85))
for x,y,z in [(-17,1.2,2.3),(-11.5,-1,2.3),(-6.5,1.8,2.3),(-1,2.6,2.4),(3,1,8.5),(5.4,-1.2,8.5),(8,-2,3.6),(19.2,0.4,4.2),(12.5,-2.4,3.8),(-14.5,-1.6,2.3)]: addc(rc.choice(PALMS),x,y,z,rc.uniform(0.95,1.25))
for x in (-0.5,1.5,3.5,5.5): # hide bridge sides
    for s in (-1,1): addc(rc.choice(BUSHS),x,s*2.5,3.8+rc.uniform(0,2.2),1.2)
CAM.sort(key=lambda c:-c[2]); endset('camo')
def camo(g,fall=0):
    n=len(CAM)
    for k,(o,s,_) in enumerate(CAM):
        u=cl_((g*(n+10)-k)/10); q=u*(1+0.9*math.sin(u*math.pi)*(1-u)) if u<1 else 1; o.scale=(max(0.001,s*q),)*3
def wither(w):
    for m,c in zip(LS,[(0.10,0.30,0.05),(0.17,0.36,0.06),(0.07,0.24,0.06)]):
        c2=mix(c,(0.30,0.17,0.05),w); r=[x for x in m.node_tree.nodes if x.type=='VALTORGB'][0].color_ramp; r.elements[0].color=(*[x*0.45 for x in c2],1); r.elements[1].color=(*[min(1,x*1.5) for x in c2],1)
    PGS.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*mix((0.13,0.36,0.05),(0.42,0.25,0.07),w),1)
RK,_m=seam('rk',(0.36,0.31,0.25),1.3,1.0); RK.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.95; RK2,_m=seam('rk2',(0.24,0.23,0.21),1.6,1.0); RK2.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.95
from mathutils import noise as NZ
ROCK=[]
for s in (1,-1):
    for k in range(22):
        x0=-22+k*2; xs=rng(x0,x0+2,7); zs=rng(0,1,8); v=[];f=[]
        for w in zs:
            for x in xs: z=-0.5+w*(dk(x)+0.55); n_=0.28+0.42*NZ.noise((x*0.55,z*0.8,s*3)); v.append((RX(x,z),s*(hw(x)*(0.93+0.07*w)+max(0.05,n_)*(1-0.3*w)*min(1,(22-abs(x))/2)),z))
        for j in range(7):
            for i in range(6): q=(j*7+i,j*7+i+1,(j+1)*7+i+1,(j+1)*7+i); f.append(q if s<0 else q[::-1])
        me=bpy.data.meshes.new('rock'); me.from_pydata(v,[],f); me.materials.append(RK); me.materials.append(RK2); o=bpy.data.objects.new('rock',me); col.objects.link(o); o.parent=SHIP; ROCK.append((o,x0,s))
        for p in me.polygons: p.use_smooth=True; c=p.center; p.material_index=1 if NZ.noise((c[0]*0.35,c[2]*0.9,7))>0.08 else 0
endset('rock')
def rock(x1): # panels with x<x1 visible (bow -> stern if reversed)
    for o,x0,s in ROCK: o.location=(0,0,0) if x0<x1 else (0,0,-70)
WK=flat('wk',(0.85,0.95,0.95),0.7); FOAM=[(par(ball((1.1,0.5,0.14),(20-k*2.2,s*(hw(20-k*2.2)+0.5+0.10*k),0.02),WK,2),SHIP)) for k in range(19) for s in (-1,1)]+[par(ball((1.5,1.2,0.12),(-24-k*2.2,(k%3-1)*1.3,0.02),WK,2),SHIP) for k in range(9)]; F0_=[tuple(o.scale) for o in FOAM]; endset('wake')
def wake(t,a=1):
    for k,o in enumerate(FOAM): q=a*(0.7+0.45*math.sin(t*9+k*2.1)); o.scale=tuple(x*max(0.01,q) for x in F0_[k])
def ship(x,y,r,t,amp=1,s=1,z=0): SHIP.location=(x,y,z+0.16*amp*math.sin(t*1.7)); SHIP.rotation_euler=(0.025*amp*math.sin(t*1.3),0.012*amp*math.sin(t*1.9),r); SHIP.scale=(s,)*3
def S2W(x,y,z): return (SHIP.matrix_basis@Vector((x,y,z)))
# ---- planes (single engine, nose +x)
SKN=flat('skn',(0.42,0.45,0.38),0.45,0.2)
def pln(): 
    H=math.pi/2
    return [ball((3.4,0.62,0.68),(0,0,0),SKN,3),cyl(0.66,1.2,(2.5,0,0),BLK,(0,H,0),20,0.6),ball((1.1,0.4,0.5),(0.5,0,0.55),GLASS,3),box(1.7,10.5,0.16,(0.6,0,-0.15),SKN,bev=0.07),box(0.9,3.6,0.1,(-3.0,0,0.12),SKN,bev=0.04),box(0.95,0.1,1.35,(-3.1,0,0.65),SKN,bev=0.04),ball((0.35,0.25,0.25),(3.2,0,0),RED,2)]
PLM=proto(pln(),'plane1'); PRM=proto([box(0.06,0.2,3.0,(0,0,0),DARK)],'prop1'); PLN=[]
for k in range(5): e=empty(); inst(PLM,(0,0,0),0,1,e); q=inst(PRM,(3.35,0,0),0,1,e); PLN.append((e,q))
endset('planes')
def fly(k,p,r,t,s=1,bank=0,pitch=0): e,q=PLN[k]; e.location=p; e.rotation_mode='ZYX'; e.rotation_euler=(bank+0.06*math.sin(t*2+k),pitch,r); e.scale=(s,)*3; q.rotation_euler=(t*29+k,0,0)
# ---- flag, props
bpy.ops.mesh.primitive_grid_add(x_subdivisions=16,y_subdivisions=6,size=1); o=bpy.context.object; m=flat('Fnl',(1,1,1),0.8); tt=m.node_tree.nodes.new('ShaderNodeTexImage'); tt.image=bpy.data.images.load(CH+'nlflag.png'); m.node_tree.links.new(tt.outputs['Color'],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); o.data.materials.append(m); FNL=o.data; bpy.data.objects.remove(o); FNL.use_fake_user=True; FV=[v.co.copy() for v in FNL.vertices]
def flagon(h=6,w=3.4): e=empty(); par(cyl(0.08,h,(0,0,h/2),WOOD,v=10),e); o=inst(FNL,(-w/2-0.06,0,h-w*0.27-0.1),0,1,e); o.rotation_euler=(math.pi/2,0,math.pi); o.scale=(w,w*0.526,1); return e
def wave(t):
    for v,c in zip(FNL.vertices,FV): v.co.z=0.16*math.sin(c.x*9-t*8)*(c.x+0.5)
    FNL.update()
FL1=flagon()
BOAT=empty(); bm=[]; 
def bh():
    X=rng(-2.6,2.6,15); v=[];f=[]
    for x in X:
        w=1.0*max(0,1-abs(x/2.6)**2.4)**0.6+0.02
        for a,z in ((1,0.75),(0.75,0.1),(0,-0.15),(-0.75,0.1),(-1,0.75)): v.append((x,a*w,z+0.12*(x/2.6)**2))
    for i in range(14):
        for j in range(4): f.append((i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1))
    me=bpy.data.meshes.new('bt'); me.from_pydata(v,[],f); me.materials.append(WHITE); o=bpy.data.objects.new('bt',me); col.objects.link(o); return o
par(bh(),BOAT); par(mbox([(0.4,1.7,0.1,x,0,0.45) for x in (-1.2,0,1.2)],WOOD),BOAT); OAR=[]
for x in (-0.6,0.9):
    for s in (-1,1): e=empty((x,s*0.95,0.8)); e.parent=BOAT; par(beam((0,-s*0.5,0.15),(0,s*2.1,-0.65),0.09,WOOD),e); par(box(0.35,0.7,0.06,(0,s*2.2,-0.68),WOOD),e); OAR.append((e,s))
AXE=empty(); par(mbox([(0.09,0.09,1.3,0,0,0.65)],WOOD),AXE); par(mbox([(0.5,0.08,0.36,0.22,0,1.2)],STEEL),AXE)
BRU=[]
for k in range(3): e=empty(); par(mbox([(0.08,0.08,1.1,0,0,-0.3)],WOOD),e); par(mbox([(0.36,0.16,0.3,0,0,0.36)],RK),e); BRU.append(e)
BKT=[empty() for k in range(3)]; [(par(cyl(0.28,0.45,(0,0,0.22),STEEL,v=18),e),par(cyl(0.25,0.03,(0,0,0.45),RK,v=18),e)) for e in BKT]
TP=inst(PALM[0],(0,0,-60)); CH_=[ball((0.12,0.12,0.06),(0,0,-60),WOOD,1) for k in range(10)]
LF=[inst(BUSHS[k%3],(0,0,-60)) for k in range(14)]
PLK=empty(); par(mbox([(9,0.9,0.12,0,0,0)],WOOD),PLK); par(mbox([(0.05,0.05,5,s*4,0,2.5) for s in (-1,1)],SAND),PLK)
PUF=[ball((0.3,)*3,(0,0,-60),WK,3) for k in range(6)]; GULL=empty()
for o in (ball((0.26,0.15,0.15),(0,0,0.28),WHITE,3),ball((0.11,0.11,0.11),(0.24,0,0.46),WHITE,3),cyl(0.04,0.16,(0.38,0,0.45),YEL,(0,math.pi/2,0),8,0.005),ball((0.025,)*3,(0.3,-0.09,0.49),BLK,1),ball((0.025,)*3,(0.3,0.09,0.49),BLK,1),mbox([(0.02,0.02,0.16,0,y,0.08) for y in (-0.06,0.06)],YEL)): par(o,GULL)
endset('prop'); MOON=ball((26,)*3,(90,-900,330),emis('moon',(1,0.95,0.8),5),3); endset('moon'); PROPS=[FL1,BOAT,AXE,TP,PLK,GULL]+BRU+BKT+LF+PUF+CH_
# ---- dock / museum
mbox([(90,16,1.6,0,12.5,0.5)],CONC); mbox([(90,0.5,0.25,0,4.8,1.4)],YEL); [cyl(0.3,0.8,(x,5.6,1.7),DARK,v=14) for x in range(-30,31,10)]
SGN=empty((6.8,7.2,1.3)); par(mbox([(6.4,0.2,1.7,0,0,3.4)],RED),SGN); par(mbox([(0.2,0.2,3.4,s*2.7,0,1.7) for s in (-1,1)],DARK),SGN); text('MUSEUM',(0,0.14,3.15),1.25,WHITE,SGN); endset('dock')
# ---- map : screen up = -y, screen right = -x
MY=2000; MP=empty((0,MY,0)); SEA2,SMAP2=seam('seam2',(0.02,0.26,0.42),0.5,0.4); par(mbox([(400,300,0.2,0,0,-0.1)],SEA2),MP); pk=lambda z:1 if z<0.35 else 0
def blob(x,y,cx,cy,rx,ry,sd): a=math.atan2(y-cy,x-cx); d=math.hypot((x-cx)/rx,(y-cy)/ry)/(1+0.12*math.sin(a*3+sd)+0.06*math.sin(a*7+sd)); return max(-1,0.95*(1-d**3)+(0.35*abs(math.sin(x*1.3+sd)*math.sin(y*1.1)) if d<0.75 else 0))
for cx,cy,rx,ry,sd in [(3.6,-8,5.6,1.7,1),(-3.6,-7.4,1.0,0.8,2),(-6.4,-7.2,1.2,0.8,4),(-9.5,-7.4,1.6,0.8,5),(-9.5,10.5,10.5,8,2.5),(4,-17,6,4.5,1.5)]: par(grid(rng(cx-rx*1.4,cx+rx*1.4,220),rng(cy-ry*1.4,cy+ry*1.4,200),lambda x,y:blob(x,y,cx,cy,rx,ry,sd),[GRS,SAND],pk),MP)
text('JAVA',(3.6,-7.6,1.9),1.9,WHITE,MP,(0.5,0,math.pi)); text('AUSTRALIA',(-4.6,11.5,1.9),1.0,WHITE,MP,(0.5,0,math.pi))
RT=[(0.5,-5.9),(-2.5,-5.6),(-5,-5.2),(-5.3,-3),(-3.5,0),(-0.5,3),(1.6,6.2),(1.4,8.6)]
def route(u): u=cl_(u)*(len(RT)-1); i=min(int(u),len(RT)-2); w=u-i; a,b=RT[i],RT[i+1]; return a[0]+(b[0]-a[0])*w,a[1]+(b[1]-a[1])*w
DOT=[par(ball((0.16,0.16,0.08),(*route(k/27),0.1),RED,2),MP) for k in range(28)]; endset('map')
# ---- people
BB.clear()
WHO={'cap':'cap','v1':'farmer','v2':'boss','v3':'kid','v4':'gov'}
for k in range(1,9): WHO['s%d'%k]='sailor' if k%2 else 'navy'
for k,n in WHO.items(): person(k,n,(0,0,-60),0,1.9)
endset('people')
exec(FTS[FTS.index("# ---------- animation helpers"):FTS.index("def spin(ps,t)")])
PEOPLE=list(BB); VIS=set()
def P(key,x,y,z,t,h=2.2,tk=False,amp=0.07,f=2.2,s='',on=False):
    n=WHO[key]; n+=s if s else ('_talk' if tk and int(t*6)%2==0 else ''); face(key,n); o=BB[key]; VIS.add(key)
    if on: x,y,z=S2W(x,y,z)
    o.scale=(h*600/1100,h,1); o.location=(x,y,z+h/2+abs(math.sin(t*f*math.pi))*amp); o.rotation_euler=(math.pi/2,0.05*math.sin(t*f*math.pi),math.atan2(C.location[1]-y,C.location[0]-x)+math.pi/2)
def clr():
    VIS.clear()
    for e in PROPS: e.location=(0,0,-60)
    for e,q in PLN: e.location=(0,0,-90)
    for o in SIS: o.location=(0,0,-90)
BGW=S.world.node_tree.nodes['Background']
T=[0,2.0,5.6,8.95,10.1,12.2,13.45,15.95,17.45,18.6,22.65,26.75,28.95,31.1,34.1,36.15,37.6,40.4,43.0,45.2,46.6,48.45,50.2,54.4]
B=('sea','prop','people'); D0=3.75 # foredeck height near x=12
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); wave(t); mode('day'); C.data.dof.use_dof=True; SMAP.inputs['Location'].default_value=SMAP2.inputs['Location'].default_value=(t*0.4,t*0.25,t*0.12); wither(0); camo(1); rock(99); wake(t,0); BAR.rotation_euler=(0,-0.25,0); GUN.rotation_euler=(0,0,0)
    if i==0: # hook: island sails past
        use(*B,'isles','ship','camo','rock','wake'); ship(-6+lt*4.5,-4,0.7,t); wake(t); cam(mix((17,40,10),(15,34,7.5),e),mix((-1,0,5),(2,0,4.8),e),None,24,11)
        P('s1',10.5,2.2,D0,t,2.6,amp=0.3,f=3,on=True); P('s2',13.4,1.8,D0,t+.3,2.6,amp=0.3,f=3,on=True)
    elif i==1: # captain's order, ship grows a jungle
        use(*B,'isles','ship','camo','rock'); ship(0,0,0,t,0.4); g=seg(t,3.3,5.3); camo(g); rock(-22+46*g if g>0 else -99); cam(mix((14.5,14.5,5.4),(31,27,11),ease(seg(t,3.0,5.0))),mix((11.6,0,5.1),(1.5,0,4.6),ease(seg(t,3.0,5.0))),None,24,11)
        P('cap',10.4,2.0,D0,t,2.7,tk=True,amp=0.2,f=2.6,on=True); P('s1',13.1,1.9,D0,t,2.45,s='_shock' if lt>0.9 else '',amp=0.08,on=True); P('s2',14.9,1.1,D0+0.1,t+.3,2.45,s='_shock' if lt>0.9 else '',amp=0.08,on=True)
    elif i==2: # trapped minesweeper
        use(*B,'isles','ship','wake'); ship(-6+lt*2.6,-3,0.55,t); wake(t,0.8); cam(mix((2,44,16),(20,34,7),e),mix((-3,0,3),(1,0,4),e),None,24,11)
        P('cap',9.5,2.0,D0,t,2.3,on=True); P('s1',11.7,2.0,D0,t+.3,2.3,on=True); P('s2',14,1.6,D0,t+.5,2.3,on=True); P('s3',-11,2.2,2.4,t,2.3,on=True)
    elif i==3: # map
        use('map','ship','planes','wake'); wake(t,0.6); a=0.3; ship(-0.6,MY-5.2,math.pi,t,0.5,0.1); cam(mix((0.5,MY+12,18),(0.2,MY+3.5,12),e),(0,MY-6.0,0),None,24,11)
        for k in range(4): q=t*1.6+k*1.57; fly(k,(-0.6+3.6*math.cos(q),MY-4.6+2.9*math.sin(q),2.6),q+math.pi/2,t,0.30,-0.35)
    elif i==4: # planes over deck
        use(*B,'ship','planes','isles'); ship(0,0,0,t,0.6); cam(mix((12.6,11.5,4.4),(11.8,10.2,4.5),e),mix((12,0,7.5),(12,0,7.0),e),(12,2,5),22,11)
        for k in range(5): fly(k,(40-lt*38+k*7.5,-13-(k%3)*7,15.5+(k%2)*3+k*0.8),math.pi-0.1,t,1.25)
        for k,x in enumerate((10.2,12.1,14.0)): P('s%d'%(k+1),x,2.0,D0,t+k*.3,2.5,s='_shock',amp=0.25,f=3.4,on=True)
    elif i==5: # too slow
        use(*B,'isles','ship','planes','wake'); ship(-4+lt*1.6,-2,0.5,t); wake(t,0.7); cam(mix((6,42,6),(10,40,7),e),mix((0,0,8),(2,0,8),e),None,24,11)
        for k in range(3): fly(k,(-42+lt*52-k*8,-3-k*6,14.5+k*3.2),0.05,t,1.35)
        P('s1',11.5,2.0,D0,t,2.4,s='_shock',amp=0.1,on=True)
    elif i==6: # tiny gun
        use(*B,'ship','isles','planes'); ship(0,0,0,t,0.6); GUN.rotation_euler=(0,0,0.45); b=lt-1.0; kk=0.3*math.exp(-b*8) if b>0 else 0; BAR.rotation_euler=(0,-0.5-0.12*math.sin(t*3)+kk*0.5,0); cam(mix((15.0,11.5,5.6),(17.6,10.2,5.4),e),(17.0,0,5.7),(16.5,1,5),24,8)
        P('s2',15.3,1.3,D0+0.25,t,2.5,amp=0.1,s='_shock' if b>0.5 else '',on=True); P('cap',13.4,1.4,D0,t,2.5,s='_shock' if b>0.5 else '',amp=0.05,on=True)
        if b>0:
            tip=GUN.matrix_basis@(BAR.matrix_basis@Vector((3.1,0,0)))
            for k in range(6): q=b; PUF[k].location=(tip[0]+q*0.8+0.2*math.cos(k*2),tip[1]+0.2*math.sin(k*2)+q*0.3,tip[2]+0.15*k*q+q*0.4); PUF[k].scale=(max(0.001,0.18+0.35*q-0.4*max(0,q-0.5)),)*3
    elif i==7: # rowing ashore
        use(*B,'isles','ship'); ship(34,-12,0.5,t,0.5); y=-12-lt*5.5; cam(mix((-5.5,-3.5,2.5),(-4,-10.5,2.4),e),(0.3,y-2.0,1.7),(0,y,1),24,11); BOAT.location=(0,y,0.15+0.1*math.sin(t*4)); BOAT.rotation_euler=(0.04*math.sin(t*5),0.05*math.sin(t*4),-math.pi/2)
        for e_,s in OAR: e_.rotation_euler=(s*0.25*math.cos(t*8),0,0.55*math.sin(t*8))
        for k,(dx,dy) in enumerate(((0.1,1.6),(-0.25,0.3),(0.2,-1.1))): P('s%d'%(k+1),dx,y+dy,0.0+0.1*math.sin(t*4),t+k*.2,2.0,amp=0.14,f=2.6,tk=k==1)
    elif i==8: # chop
        use(*B,'isles'); X0=2.0; Y0=next(y/4 for y in range(-80,-200,-1) if min(ZI(X0+d,y/4) for d in (0,-1.5,-3.4))>0.75); z=ZI(X0,Y0); cam(mix((2.6,Y0+12.5,z+2.0),(0.6,Y0+11,z+2.2),e),(X0-1.2,Y0,z+2.9),(X0,Y0,z+2),24,8); sw=math.sin(t*15); fa=ease(seg(lt,0.55,1.1))**2*1.35
        TP.location=(X0,Y0,z-0.1); TP.scale=(0.95,)*3; TP.rotation_euler=(0,fa,0); P('s1',X0-1.5,Y0+0.8,ZI(X0-1.5,Y0+0.8),t,2.4,amp=0.12,f=4); P('s2',X0-3.4,Y0-0.5,ZI(X0-3.4,Y0-0.5),t,2.3,tk=True,amp=0.2,f=3)
        AXE.location=(X0-0.95,Y0+0.95,ZI(X0-1.5,Y0+0.8)+0.85); AXE.rotation_euler=(0,0.55+0.65*sw if fa<0.3 else 0.3,0)
        for k in range(10): q=(lt*2.2+k*0.1)%1; CH_[k].location=(X0+0.3*math.cos(k)+q*1.2*math.cos(k*2.4),Y0+0.4+q*0.9*abs(math.sin(k*2.4)),z+0.9+2.0*q-2.8*q*q); CH_[k].rotation_euler=(t*9,k,0)
    elif i==9: # cover ship
        use(*B,'isles','ship','camo'); ship(0,0,0,t,0.5); camo(0.02+1.0*cl(lt/3.6)); a=mix((0.35,0,0),(1.15,0,0),e)[0]; R=38-2*e; cam((2+R*math.cos(a),R*math.sin(a),9.5-3*e),(1.5,0,5.2),None,24,11)
        P('cap',11.8,2.2,D0,t,2.4,tk=True,amp=0.2,on=True)
        for k in range(4): w=(lt*0.5+k*0.25)%1; x=-19+w*24; P('s%d'%(k+1),x,3.2,2.5,t+k*.2,2.3,amp=0.25,f=3.4,on=True); q=S2W(x,3.3,4.9); LF[k].location=q; LF[k].scale=(0.55,)*3
    elif i==10: # paint hull
        use(*B,'isles','ship','camo','rock'); ship(0,0,0,t,0.25); x=mix((-6,0,0),(6.5,0,0),u)[0]; rock(x+0.6); cam(mix((-5,13.5,2.6),(6,12.5,3.0),e),mix((-3.2,0,2.9),(5.2,0,3.1),e),(x,3.8,2),24,11); PLK.location=(x-0.2,4.75,0.55)
        for k,dx in enumerate((-2.6,-0.4,1.7)): P('s%d'%(k+1),x+dx,4.75,0.6,t+k*.3,2.2,amp=0.06,tk=k==1); BRU[k].location=(x+dx+0.75,4.6,2.15+0.45*math.sin(t*9+k*2)); BRU[k].rotation_euler=(0,0.45+0.2*math.sin(t*9+k),0); BKT[k].location=(x+dx+0.95,4.95,0.62)
    elif i==11: # captain: one big problem
        use(*B,'isles','ship','camo','rock'); ship(0,0,0,t,0.5); cam(mix((13.2,11.5,5.2),(11.9,9.0,5.3),e),mix((12,0,5.3),(11.8,0,5.4),e),(11.8,2,5),24,8); P('cap',11.8,2.4,D0,t,2.7,tk=True,amp=0.1,f=2.4,on=True); BB['cap'].rotation_euler[1]+=0.09*math.sin(t*7)
        P('s1',9.9,1.0,D0,t,2.3,on=True,s='_shock' if lt>1.2 else ''); P('s2',13.9,0.9,D0,t+.3,2.3,on=True,s='_shock' if lt>1.2 else '')
    elif i==12: # islands don't move
        use(*B,'isles','ship','camo','rock','wake'); ship(22-lt*12,-4,math.pi-0.06,t); wake(t,1.2); cam(mix((3,47,5.2),(-2,45,5.6),e),mix((2,0,5),(-2,0,5),e),None,24,11)
        BOAT.location=(-1.0,34,0.12+0.1*math.sin(t*4)); BOAT.rotation_euler=(0.05*math.sin(t*3),0,0.15); P('v1',-1.2,34.0,0.1,t,2.1,s='_shock',amp=0.3,f=4); P('v3',0.4,34.0,0.1,t+.3,1.7,s='_shock',amp=0.3,f=4)
    elif i==13: # frozen by day
        use(*B,'isles','ship','camo','rock','planes'); ship(0,-14,0,t,0.12); s_=ease(seg(lt,1.2,2.8)); cam(mix((19,6,5.0),(12.6,-2.2,5.2),s_),mix((6,-14,8),(12,-14,5.4),s_),None,24,11); q=lt/3.0; fly(0,(38-74*q,-24,16-2*math.sin(q*3)),math.pi,t,1.3,0.2); fly(1,(50-74*q,-34,20),math.pi,t,1.3,0.2)
        for k,x in enumerate((10.2,12.1,14.0)): P(('s1','cap','s2')[k],x,2.0,D0,0,2.45,amp=0,on=True,s='_shock' if k!=1 and lt>1.6 else '')
        GULL.location=S2W(12.1,2.05,D0+2.45); GULL.scale=(1.5,)*3; GULL.rotation_euler=(0,0.1*math.sin(t*8),1.2+0.6*math.sin(t*2.5))
    elif i==14: # night
        use(*B,'isles','ship','camo','rock','wake','moon'); mode('night'); SUN.data.energy=2.2; BGW.inputs['Strength'].default_value=0.2; SUN.rotation_euler=(math.radians(60),0,math.radians(205)); ship(-11+lt*7,-2,0.6,t); wake(t,1.1);  cam(mix((10,40,6),(16,35,6),e),mix((-2,0,7.5),(3,0,7),e),None,24,11)
        P('cap',10.6,2.1,D0,t,2.5,amp=0.1,on=True); P('s1',13.2,1.9,D0,t+.3,2.5,amp=0.1,on=True)
    elif i==15: # wither
        use(*B,'isles','ship','camo','rock'); ship(0,-8,0,t,0.2); wither(ease(lt/1.0)); cam(mix((14.5,10.5,6.2),(12.6,5.5,5.9),e),mix((11,-8,6.2),(11.6,-8,5.8),e),None,24,11); P('s1',10.6,2.1,D0,t,2.5,s='_shock' if lt>0.5 else '',amp=0.1,on=True); P('cap',13.2,1.9,D0,t+.3,2.5,s='_shock' if lt>0.5 else '',amp=0.1,on=True)
        for k in range(14): q=(lt*0.6+k/14)%1; LF[k].location=S2W(8+k*0.6+math.sin(t*3+k)*0.4,3.3+(k%3)*0.4,9.5-7*q); LF[k].scale=(0.10,0.10,0.04); LF[k].rotation_euler=(t*3+k,t*2,k)
    elif i==16: # fresh again
        use(*B,'isles','ship','camo','rock'); ship(0,-8,0,t,0.2); g=lt/2.0; wither(1 if g<0.28 else 0); camo(1-cl(lt/0.5) if g<0.28 else cl((lt-0.58)/1.5)); cam(mix((22,24,9),(30,16,10),e),mix((1,-8,4.8),(2.5,-8,4.6),e),None,24,11)
        for k in range(4): w=(lt*0.55+k*0.25)%1; x=-14+w*28; P('s%d'%(k+1),x,(3.2 if x<8 else 2.2),dk(x),t+k*.2,2.4,amp=0.25,f=3.4,on=True); LF[k].location=S2W(x,3.3 if x<8 else 2.3,dk(x)+2.5); LF[k].scale=(0.55,)*3
    elif i==17: # three others lost
        use(*B,'sis','isles'); mode('sunset'); BGW.inputs['Strength'].default_value=0.5; cam(mix((7,40,9),(-3,37,11),e),(0,-4,2.5),None,24,11)
        for k,o in enumerate(SIS): q=ease(seg(lt,0.3+k*0.3,2.9+k*0.3)); o.location=((-8,1,10)[k],(8,-3,-14)[k],-7.5*q*(1+0.15*k)+0.15*math.sin(t*2+k)); o.rotation_euler=(0.35*q,(0.26,-0.24,0.2)[k]*q,0.7)
        for k in range(6): q=(lt*0.9+k/6)%1; s=SIS[k%3]; PUF[k].location=(s.location[0]+(k-2.5)*2.6,s.location[1]+5.2,0.1+0.4*q); PUF[k].scale=(0.2+1.0*q,0.2+0.8*q,0.1*(1-q)+0.01)
    elif i==18: # island made it
        use(*B,'isles','ship','camo','rock','wake'); mode('sunset'); BGW.inputs['Strength'].default_value=0.85; SUN.rotation_euler=(math.radians(68),0,math.radians(160)); ship(-10+lt*7,0,0.45,t); wake(t,1.3); FL1.location=S2W(15.4,1.9,D0); FL1.scale=(0.8,)*3; cam(mix((20,23,2.0),(21,19,3.4),e),mix((2,1,5.5),(8,4,5.8),e),None,24,11)
        for k,x in enumerate((9.4,11.2,13.0)): P(('s1','cap','s2')[k],x,2.1,D0,t+k*.3,2.5,tk=True,amp=0.4,f=2.8,on=True)
    elif i==19: # map to Australia
        use('map','ship','camo','rock','wake'); wake(t,1); q=0.12+0.88*ease(u*1.02); x,y=route(q); x2,y2=route(min(1,q+0.04)); x1,y1=route(q-0.04); ship(x,MY+y,math.atan2(y2-y1,x2-x1),t,0.4,0.11); cam(mix((-1,MY+9,17),(-2.2,MY+20,14),e),mix((-1,MY-4,0),(-1.8,MY+6,0),e),None,24,11)
        for k,o in enumerate(DOT): o.scale=(0.16,0.16,0.08) if k/27<q else (0.001,)*3
    elif i==20: # cheering crew
        use(*B,'isles','ship','camo','rock','wake'); ship(-3+lt*2,0,0.05,t); wake(t,0.7); cam(mix((16,15,5.6),(11,13,6.2),e),mix((11.5,0,6.0),(10.5,0,6.0),e),None,24,11)
        for k,(x,y) in enumerate(((9.2,2.3),(11.0,2.4),(12.8,2.2),(14.5,1.6),(10.1,0.6),(12.0,0.5))): P(('s1','cap','s2','s3','s4','s5')[k],x,y,D0,t+k*.17,2.4,tk=True,amp=0.55,f=2.6,on=True)
        FL1.location=S2W(15.5,0.6,D0); FL1.scale=(1.0,)*3
    elif i==21: # museum today
        use(*B,'isles','ship','dock'); ship(-2,0,0,t,0.3); cam(mix((11,25,3.4),(5,22,4.4),e),mix((4,3,5.0),(3,3,4.9),e),None,24,11); FL1.location=(-0.6,8.2,1.3); FL1.scale=(1.0,)*3
        for k,(x,y) in enumerate(((1.0,12.0),(2.8,11.2),(4.5,12.2),(6.6,11.4))): P('v%d'%(k+1),x+lt*0.35,y,1.3,t+k*.23,1.7 if k==2 else 2.3,tk=k%2==0,amp=0.12)
    else: # finale
        use(*B,'isles','ship','camo','rock','wake'); e=ease(min(1,lt/3.6)); ship(-4+lt*1.2,0,0.3,t); wake(t,0.9); cam(mix((14,16,6.6),(24,31,10),e),mix((7.5,3,6.2),(2,0,5.2),e),None,24,11); FL1.location=S2W(15.6,0.8,D0); FL1.scale=(1.0,)*3
        for k,(x,y) in enumerate(((9.2,2.3),(11.0,2.4),(12.8,2.2),(14.5,1.6),(10.1,0.6),(12.0,0.5),(13.7,0.3))): P(('s1','cap','s2','s3','s4','s5','s6')[k],x,y,D0,t+k*.17,2.4,tk=k%2==1,amp=0.5,f=2.2,on=True)
exec(SP[SP.index('S.cycles.samples=5;'):])
