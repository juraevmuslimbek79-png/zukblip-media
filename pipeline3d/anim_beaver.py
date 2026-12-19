# BEAVER DROP 1948 — mountain valley template: snowy mountains, fir forest, stream, beavers beav(), parachute boxes rig(), twin-tail plane, horse, lake house, dam/lodge
import os
SP=open('/home/claude/bl/anim_spin.py').read(); PW=open('/home/claude/bl/anim_pigwar.py').read(); IS=open('/home/claude/bl/anim_island.py').read(); os.environ.setdefault('OUT','/home/claude/bl/anim_beaver')
def sec(a,b,S_=SP): return S_[S_.index(a):S_.index(b)]
exec(SP[:SP.index('# ---- city prototypes')].replace("/home/claude/bl/anim_spin'","/home/claude/bl/anim_beaver'"))
exec(sec('def text(',"for i in (0,5,10,15)")); exec(sec('def par(o,p)','SEA,SMAP=',PW))
from mathutils import noise as NZ
def ease_(u): u=max(0,min(1,u)); return u*u*(3-2*u)
cl_=lambda u:max(0,min(1,u)); H=math.pi/2
BLK=flat('blk',(0.02,0.02,0.02),0.3); SNOW=flat('snow',(0.92,0.94,0.98),0.8); ROCK,_m=seam('rock',(0.30,0.28,0.29),0.12,1.0); ROCK.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.95
WAT,WMAP=seam('wat',(0.02,0.24,0.36),0.6,0.35); BARK=flat('bark',(0.30,0.18,0.09),0.9); CUT=flat('cut',(0.85,0.65,0.38),0.8); PINE=flat('pine',(0.72,0.50,0.27),0.75); PINE2=flat('pine2',(0.58,0.38,0.19),0.75); ROPE=flat('rope',(0.85,0.78,0.6),0.9)
exec(sec('def fir(i):','for k in range(95)',PW)); exec(sec('GB=[flat(','for cx in (0,61)',PW))
rl=random.Random(4)
def ground(cx,cy,wx,wy,n,z=0,avoid=lambda x,y:False):
    for k in range(n):
        x=cx+rl.uniform(-wx,wx); y=cy+rl.uniform(-wy,wy)
        if avoid(x,y): continue
        inst(rl.choice(TF) if rl.random()<0.8 else rl.choice(FL),(x,y,z),rl.uniform(0,6),rl.uniform(0.7,1.4))
_seen|=set(o.name for o in bpy.data.objects)
# ---- mountain valley
sy=lambda x:-10+2.0*math.sin(x*0.07)
def mz(x,y):
    d=abs(y-sy(x)); z=-1.5*(1-ease_((d-2.2)/2.2))
    r=ease_((-42-y)/170)+0.6*ease_((abs(x)-95)/160); n=NZ.noise((x*0.011+3,y*0.011,0.3)); n2=NZ.noise((x*0.035,y*0.035,5)); n3=NZ.noise((x*0.1,y*0.1,9))
    return z+min(1.2,r)*(105*(1-abs(n)*1.9)*0.9+20*n2+6*n3) if r>0 else z
xs=rng(-420,420,170); grid(sorted(set([x for x in xs if abs(x)>75]+rng(-75,75,90))),sorted(set(rng(-560,-45,105)+rng(-45,16,62)+rng(16,160,20))),mz,[GRASS,ROCK,SNOW],lambda h:0 if h<34 else 1 if h<60 else 2,'mtn')
mbox([(300,14,0.1,0,-10,-0.6)],WAT)
for k in range(1500):
    x=rl.uniform(-190,190); y=rl.uniform(-260,-19)
    if y>-34 and abs(x)<26 and rl.random()<0.75: continue
    z=mz(x,y)
    if z>40: continue
    inst(FIR[0] if rl.random()<0.85 else rl.choice(TREE),(x,y,z-0.3),rl.uniform(0,6),rl.uniform(1.1,2.2))
for x,y in [(-19,-3),(18,-4),(-24,3),(25,2),(-30,-2),(33,-5)]: inst(FIR[0],(x,y,0),0,1.6)
ground(0,2,26,13,900,0,lambda x,y:abs(y-sy(x))<4.6); endset('mtn')
# ---- road end (x=0 in front of camera) + sign
RDM=mbox([(5,40,0.12,0,24,0.02)],DIRT); SGN=empty((2.6,4.2,0)); par(mbox([(4.6,0.2,1.9,0,0,2.9)],YEL),SGN); par(mbox([(0.2,0.2,2.6,s*1.5,-0.05,1.3) for s in (-1,1)],WOOD),SGN); text('ROAD',(0,0.14,3.3),0.95,BLK,SGN); text('ENDS',(0,0.14,2.4),0.95,BLK,SGN); CARR=inst(CAR[1],(-0.9,4.2,0.08),-0.5,1.15); endset('road')
# ---- lake house
def lh(x,y):
    z=-3*ease_((-22-y)/9)
    if x>20: z=min(z,-1.5*(1-ease_((abs(y+6)-1.3)/1.1))*ease_((x-20)/3))
    return z
grid(rng(-90,110,200),rng(-30,50,110),lh,[GRASS,SAND],lambda z:1 if -2.8<z<-0.12 else 0,'lk'); mbox([(700,300,0.1,0,-172,-0.55),(90,4.6,0.1,66,-6,-0.6)],WAT)
grid(rng(-420,420,120),rng(-420,-120,50),lambda x,y:-3+ease_((-135-y)/120)*(52*(1-1.6*abs(NZ.noise((x*0.013,y*0.013,2))))+12*NZ.noise((x*0.05,y*0.05,4))),[GRASS,ROCK,SNOW],lambda h:0 if h<26 else 1 if h<40 else 2,'far')
for k in range(260): x=rl.uniform(-190,190); y=rl.uniform(-200,-138); inst(FIR[0],(x,y,-1.5+12*ease_((-138-y)/60)),0,rl.uniform(1.6,2.6))
inst(HOUSE[2],(-4,-13,0),0,1.25); mbox([(1.7,16,0.06,-4,1.5,0.02)],SIDE)
for x,y,s in [(-16,-14,1.4),(-19,-6,1.2),(-13,-19,1.3),(16,-15,1.5),(19,-10,1.2),(50,-17,1.5),(30,-16,1.3),(42,-18,1.4),(25,-18,1.2),(58,-14,1.4)]: inst(FIR[0] if s<1.45 else TREE[1],(x,y,0),0,s)
mbox([(0.14,0.14,1.1,-16+i*2.0,-3.6,0.55) for i in range(5)]+[(8.3,0.07,0.14,-12,-3.6,z) for z in (0.45,0.85)],WHITE)
ground(0,0,17,12,420,0,lambda x,y:abs(x+4)<1.2 or (abs(x+4)<5 and y<-8)); ground(40,1,17,12,360,0,lambda x,y:abs(y+6)<2.6); endset('lake')
LITW=mbox([(1.6,0.05,1.35,-4+s*2.75,-8.2,2.2) for s in (-1,1)],LIT); endset('litw')
# ---- yard (workshop in valley, shares 'lake' ground): table + crates
TBL=empty(); par(mbox([(4.2,1.8,0.16,0,0,1.1)]+[(0.16,0.16,1.05,a*1.9,b*0.75,0.52) for a in (-1,1) for b in (-1,1)],WOOD),TBL)
CRT=empty(); par(mbox([(2.2,1.6,1.5,0,0,0.75)],OLIVE),CRT); par(mbox([(2.3,0.06,0.14,0,0.82,z) for z in (0.15,1.35)],PINE2),CRT); text('SURPLUS',(0,0.84,0.95),0.47,WHITE,CRT); text('1945',(0,0.84,0.5),0.4,WHITE,CRT)
HAM=empty(); par(mbox([(0.09,0.09,1.0,0,0,0.5)],WOOD),HAM); par(mbox([(0.5,0.2,0.22,0,0,1.0)],STEEL),HAM)
# ---- bulb, hearts, sweat, chips
BULB=empty(); par(ball((0.42,0.42,0.5),(0,0,0.5),emis('bulb',(1,0.82,0.3),5),3),BULB); par(cyl(0.22,0.34,(0,0,-0.05),STEEL),BULB); par(mbox([(0.07,0.07,0.4,0.95*math.cos(a),0,0.5+0.95*math.sin(a)) for a in [k*math.pi/4 for k in range(-1,6)]],emis('ray',(1,0.85,0.3),3)),BULB)
HM=proto([ball((0.2,0.12,0.2),(-0.15,0,0.12),RED,3),ball((0.2,0.12,0.2),(0.15,0,0.12),RED,3),cyl(0.31,0.46,(0,0,-0.17),RED,(math.pi,0,0),20,0.01)],'heart'); HRT=[inst(HM,(0,0,-60)) for k in range(8)]
SWM=proto([ball((0.07,0.07,0.1),(0,0,0),flat('sweat',(0.3,0.65,0.95),0.1),2)],'sweat'); SWT=[inst(SWM,(0,0,-60)) for k in range(12)]
CHM=proto([box(0.16,0.1,0.06,(0,0,0),CUT)],'chip'); CHP=[inst(CHM,(0,0,-60)) for k in range(14)]
DSM=proto([ball((0.5,0.5,0.35),(0,0,0),flat('dust',(0.75,0.68,0.5),1),2)],'dust'); DST=[inst(DSM,(0,0,-60)) for k in range(10)]
CNT=empty(); YE=emis('ye',(1,0.42,0.0),1.4); TX75=text('75 / 76',(0,0,0),2.1,YE,CNT); TX75.data.extrude=0.15
NPL=empty(); par(mbox([(4.6,0.16,1.0,0,0,0.5)],PINE),NPL); text('GERONIMO',(0,0.11,0.5),0.78,BLK,NPL)
# ---- beavers (face +x)
FUR=flat('fur',(0.30,0.15,0.06),0.85); FUR2=flat('fur2',(0.56,0.34,0.17),0.85); TAILM=flat('tailm',(0.11,0.075,0.06),0.6); PINK=flat('pink',(0.95,0.25,0.5),0.5)
BDY=proto([ball((0.44,0.43,0.56),(0,0,0.6),FUR,4),ball((0.34,0.34,0.44),(0.14,0,0.56),FUR2,4)]+[x for s in (-1,1) for x in (ball((0.24,0.13,0.08),(0.25,s*0.24,0.07),TAILM,3),ball((0.26,0.17,0.26),(0.05,s*0.3,0.3),FUR,3))],'bbody')
HDM=proto([ball((0.37,0.37,0.34),(0,0,0),FUR,4),ball((0.2,0.25,0.17),(0.25,0,-0.09),FUR2,3),ball((0.08,0.11,0.075),(0.44,0,0.0),BLK,3),box(0.05,0.085,0.17,(0.415,0.047,-0.24),WHITE),box(0.05,0.085,0.17,(0.415,-0.047,-0.24),WHITE)]+[x for s in (-1,1) for x in (ball((0.1,0.1,0.11),(0.26,s*0.165,0.13),WHITE,3),ball((0.045,0.055,0.062),(0.335,s*0.175,0.135),BLK,3),ball((0.05,0.1,0.1),(-0.04,s*0.29,0.26),FUR,3))],'bhead')
TLM=proto([ball((0.48,0.25,0.06),(-0.45,0,0),TAILM,3)]+[box(0.012,0.4-abs(k-3)*0.05,0.02,(-0.2-k*0.09,0,0.055),FUR) for k in range(6)],'btail'); ARM=proto([ball((0.09,0.1,0.24),(0,0,-0.18),FUR,3),ball((0.08,0.08,0.08),(0.02,0,-0.4),TAILM,2)],'barm')
GOG=proto([x for s in (-1,1) for x in (cyl(0.15,0.12,(0.30,s*0.165,0.36),BLK,(0,H-0.35,0),18),cyl(0.12,0.14,(0.31,s*0.165,0.365),flat('lens%d'%s,(0.45,0.75,0.95),0.1,0.2),(0,H-0.35,0),18))]+[cyl(0.385,0.09,(0,0,0.2),WOOD,(0,-0.35,0),24)],'gog')
SCF=proto([cyl(0.36,0.16,(0,0,0.98),RED,v=20),box(0.1,0.18,0.5,(0.36,0.16,0.74),RED)],'scarf'); BOW=proto([ball((0.06,0.2,0.14),(0.02,0.16,0.42),PINK,3),ball((0.06,0.2,0.14),(0.02,-0.16,0.42),PINK,3),ball((0.08,0.07,0.07),(0.03,0,0.42),PINK,2)],'bow')
BV=[]
for k in range(16):
    e=empty(); inst(BDY,(0,0,0),0,1,e); h=empty((0.04,0,1.28)); h.parent=e; inst(HDM,(0,0,0),0,1,h); tl=inst(TLM,(-0.32,0,0.12),0,1,e); a1=inst(ARM,(0.16,0.4,0.92),0,1,e); a2=inst(ARM,(0.16,-0.4,0.92),0,1,e); g=inst(GOG,(0,0,0),0,1,h); sc=inst(SCF,(0,0,0),0,1,e); bw=inst(BOW,(0,0,0),0,1,h); BV.append((e,h,tl,a1,a2,g,sc,bw))
endset('prop')
def beav(k,x,y,z,t,rz=None,s=1.25,amp=0.1,f=2.4,arm='down',pitch=0,var='',off=0,nod=0.12):
    e,h,tl,a1,a2,g,sc,bw=BV[k]; ph=k*0.37; b=abs(math.sin((t*f+ph)*math.pi)); r=(math.atan2(C.location[1]-y,C.location[0]-x) if rz is None else rz)+off
    e.location=(x,y,z+b*amp*s); e.scale=(s,s,s*(1-0.06*(1-b)*(amp>0))); e.rotation_mode='ZYX'; e.rotation_euler=(0.05*math.sin((t*f+ph)*math.pi),pitch,r); h.rotation_euler=(0,nod*math.sin(t*7+k),0.15*math.sin(t*2.3+k))
    tl.rotation_euler=(0,0.15+0.35*math.sin(t*9+k),0.2*math.sin(t*5+k)); w=math.sin(t*11+k)
    if arm=='wave': a1.rotation_euler=(2.5+0.35*w,0,0); a2.rotation_euler=(-2.5-0.35*w,0,0)
    elif arm=='one': a1.rotation_euler=(2.5+0.4*w,0,0); a2.rotation_euler=(-0.25,-0.4,0)
    elif arm=='chew': a1.rotation_euler=(0,-1.3+0.2*w,0); a2.rotation_euler=(0,-1.3-0.2*w,0)
    else: a1.rotation_euler=(0.25,-0.3+0.15*w,0); a2.rotation_euler=(-0.25,-0.3-0.15*w,0)
    g.scale=sc.scale=(1,)*3 if var=='g' else (0.001,)*3; bw.scale=(1,)*3 if var=='f' else (0.001,)*3
# ---- parachute box
def canopy(m1,m2):
    R=2.7; n=12; v=[];f=[];mi=[]
    for j in range(n):
        for i in range(7):
            a=(j+i/6)*2*math.pi/n; sc=1-0.09*math.sin(i/6*math.pi)*0
            for q in range(9): p=q/8*H*1.02; bl=1+0.05*math.sin(i/6*math.pi)*math.sin(p); r=R*math.sin(p)*bl; v.append((r*math.cos(a),r*math.sin(a),4.3+R*0.78*math.cos(p)*bl+(0.28*math.sin(i/6*math.pi) if q==8 else 0)))
        for i in range(6):
            for q in range(8): b=j*63+i*9+q; f.append((b,b+9,b+10,b+1)); mi.append(j%2)
    me=bpy.data.meshes.new('can'); me.from_pydata(v,[],f); me.materials.append(m1); me.materials.append(m2)
    for p,m in zip(me.polygons,mi): p.material_index=m; p.use_smooth=True
    o=bpy.data.objects.new('can',me); col.objects.link(o); return [o]+[beam((0.35*math.cos(a),0.3*math.sin(a),0),(R*math.cos(a),R*math.sin(a),4.3),0.045,ROPE) for a in [j*2*math.pi/n for j in range(n)]]
CW=flat('cw',(0.93,0.92,0.86),0.9); COR=flat('cor',(0.95,0.33,0.05),0.9); CANM=[proto(canopy(CW,c),'canopy%d'%i) for i,c in enumerate((COR,CW))]
def half(s): # box half, inner edge at x=0, w .85 d 1.2 h 1.45
    P=[mbox([(0.85,0.07,0.33,s*0.425,-0.57,0.2+i*0.36) for i in range(4)]+[(0.07,1.14,0.33,s*0.815,0,0.2+i*0.36) for i in range(4)]+[(0.40,0.07,0.33,s*0.65,0.57,0.2+i*0.36) for i in range(4)]+[(0.46,0.07,0.33,s*0.23,0.57,0.2),(0.46,0.07,0.2,s*0.23,0.57,1.36),(0.85,1.14,0.07,s*0.425,0,0.04),(0.85,1.14,0.07,s*0.425,0,1.45)],PINE)]
    P.append(mbox([(0.1,0.06,1.46,s*0.80,0.62,0.74),(0.1,0.06,1.46,s*0.80,-0.62,0.74),(0.85,0.05,0.1,s*0.425,0.63,0.22),(0.85,0.05,0.1,s*0.425,0.63,1.38)],PINE2)); P.append(mbox([(0.76,0.04,1.3,s*0.42,-0.4,0.74)],BLK)); return P
HM_=[proto(half(s),'half%d'%s) for s in (-1,1)]; RG=[]
for k in range(14):
    e=empty(); ca=empty((0,0,1.48)); ca.parent=e; inst(CANM[k%3==2],(0,0,0),0,1,ca); A_,B_=inst(HM_[0],(0,0,0),0,1,e),inst(HM_[1],(0,0,0),0,1,e); hd=inst(HDM,(0,0.42,0.82),H,1.0,e); gg=inst(GOG,(0,0.42,0.82),H,1.0,e); RG.append((e,ca,A_,B_,hd,gg))
endset('rig')
def rig(k,p,t,op=1,opn=0,s=1,sw=0.12,rz=None,face_=1,gog=0,fall=0,can=1):
    e,ca,A_,B_,hd,gg=RG[k]; e.location=p; e.scale=(s,)*3; r=math.atan2(C.location[1]-p[1],C.location[0]-p[0])-H if rz is None else rz; e.rotation_mode='ZYX'; e.rotation_euler=(sw*0.6*math.sin(t*2.1+k*1.7),sw*math.sin(t*2.6+k),r)
    ca.scale=(max(0.02,op)*can+0.001,max(0.02,op)*can+0.001,(0.55+0.45*op)*(1-0.9*fall)*can+0.001); ca.rotation_euler=(-1.35*fall,0.1*math.sin(t*3+k)*(1-fall),0); ca.location=(0,-0.9*fall,1.48-1.2*fall)
    A_.rotation_euler=(0,-1.5*opn,0); B_.rotation_euler=(0,1.5*opn,0); A_.location=(-0.85*(1-math.cos(1.5*opn)),0,0.85*math.sin(1.5*opn)); B_.location=(-A_.location[0],0,A_.location[2]); hd.scale=(face_*(1-min(1,opn*8))+0.001,)*3; hd.rotation_euler=(0,0.12*math.sin(t*9+k),H+0.25*math.sin(t*3+k)); gg.scale=(gog*(1-min(1,opn*8))+0.001,)*3; gg.rotation_euler=hd.rotation_euler
# ---- plane (nose +x, twin tail)
SIL=flat('sil',(0.75,0.77,0.80),0.28,0.6)
def pln():
    P=[ball((5.2,0.95,1.05),(0,0,0),SIL,4),ball((0.9,0.72,0.5),(2.6,0,0.72),GLASS,3),box(2.3,16,0.2,(0.5,0,-0.45),SIL,bev=0.09),box(1.4,6,0.14,(-4.6,0,0.35),SIL,bev=0.05),box(5.5,1.93,0.16,(-0.2,0,-0.02),RED)]
    for s in (-1,1):
        P+=[cyl(0.62,2.4,(1.5,s*2.7,-0.35),SIL,(0,H,0),24),ball((0.45,0.5,0.5),(2.7,s*2.7,-0.35),BLK,3),cyl(0.64,0.5,(2.35,s*2.7,-0.35),YEL,(0,H,0),24),box(1.3,0.12,1.9,(-4.7,s*2.9,0.6),RED,bev=0.05),cyl(0.36,0.25,(1.2,s*2.7,-1.45),BLK,(H,0,0),18),box(0.14,0.14,0.9,(1.2,s*2.55,-1.0),DARK),box(1.5,0.1,1.25,(-1.9,s*0.86,-0.02),BLK)]+[box(0.5,0.1,0.42,(0.1+i*0.8,s*0.95,0.4),GLASS) for i in range(3)]+[cyl(1.0,0.02,(0.5,s*6,-0.33),WHITE,v=24)]
    return P
PLM=proto(pln(),'beech'); PRM=proto([box(0.06,0.22,2.5,(0,0,0),DARK),box(0.06,2.5,0.22,(0,0,0),DARK)],'prop1'); PLN=[]
for k in range(2): e=empty(); inst(PLM,(0,0,0),0,1,e); PLN.append((e,[inst(PRM,(3.15,s*2.7,-0.35),0,1,e) for s in (-1,1)]))
endset('planes')
def fly(k,p,r,t,s=1,bank=0,pitch=0):
    e,q=PLN[k]; e.location=p; e.rotation_mode='ZYX'; e.rotation_euler=(bank+0.04*math.sin(t*2+k),pitch,r); e.scale=(s,)*3
    for j,o in enumerate(q): o.rotation_euler=(t*29+j,0,0)
def door(k=0,y=1): bpy.context.view_layer.update(); return PLN[k][0].matrix_basis@Vector((-1.9,y*1.0,-0.6))
# ---- horse (face +x)
HRS=empty(); HBD=empty((-0.95,0,0)); HBD.parent=HRS; HF=flat('hf',(0.48,0.24,0.10),0.7); MN=flat('mn',(0.10,0.06,0.04),0.9)
for o in [ball((1.35,0.56,0.62),(0.95,0,1.95),HF,4),beam((1.9,0,2.1),(2.65,0,3.1),0.62,HF,0.45),ball((0.55,0.27,0.28),(2.95,0,3.2),HF,3),ball((0.24,0.22,0.21),(3.38,0,3.08),flat('muz',(0.7,0.5,0.35),0.8),3),beam((1.75,0,2.55),(2.5,0,3.5),0.3,MN,0.16),beam((-0.35,0,2.2),(-0.95,0,1.2),0.24,MN),mbox([(1.0,1.2,0.12,0.85,0,2.56)],RED)]+[x for s in (-1,1) for x in (ball((0.11,0.08,0.13),(3.0,s*0.23,3.34),WHITE,3),ball((0.06,0.05,0.08),(3.05,s*0.285,3.34),BLK,2),cyl(0.1,0.32,(2.62,s*0.14,3.55),HF,v=8,r2=0.01),mbox([(1.15,0.08,0.26,0.85,s*0.95,1.5+i*0.3) for i in range(3)]+[(0.08,0.5,0.9,0.85+q*0.55,s*0.75,1.8) for q in (-1,1)],PINE),mbox([(1.0,0.04,0.85,0.85,s*0.7,1.8)],BLK))]: par(o,HBD)
HHD=inst(HDM,(0.85,0.85,2.45),H,1.15,HBD); HLG=[]
for x in (0.05,1.8):
    for s in (-1,1): e=empty((x,s*0.3,1.6)); e.parent=HBD; par(cyl(0.17,1.6,(0,0,-0.8),HF,v=12,r2=0.17),e); par(cyl(0.2,0.2,(0,0,-1.5),MN,v=12),e); HLG.append(e)
endset('horse')
def horse(x,y,r,t,walk=1,rear=0,s=1.15):
    HRS.location=(x,y,0.05*abs(math.sin(t*9))*walk); HRS.scale=(s,)*3; HRS.rotation_euler=(0,0,r); HBD.rotation_euler=(0,-rear,0)
    for k,e in enumerate(HLG): e.rotation_euler=(0,walk*0.45*math.sin(t*9+(k in(1,2))*math.pi)+(rear if k<2 else -0.9*rear+0.5*rear*math.sin(t*16+k)),0)
    HHD.rotation_euler=(0,0.15*math.sin(t*8),H+0.3*math.sin(t*4))
# ---- chewable tree, dam sticks, lodge
FT=empty(); inst(FIR[0],(0,0,0.5),0,1.5,FT); par(cyl(0.02,0.45,(0,0,0.45),CUT,v=14,r2=0.34),FT); STP=empty(); par(cyl(0.36,0.5,(0,0,0.25),BARK,v=14),STP); par(cyl(0.34,0.3,(0,0,0.64),CUT,v=14,r2=0.03),STP); endset('ftree')
rs=random.Random(9)
def bundle(i):
    P=[]
    for k in range(9): a=rs.uniform(-0.7,0.7)+(H if rs.random()<0.35 else 0); l=rs.uniform(0.8,1.5); p=(rs.uniform(-0.4,0.4),rs.uniform(-0.5,0.5),rs.uniform(0,0.5)); d=(math.cos(a)*l,math.sin(a)*l,rs.uniform(-0.35,0.35)); P.append(beam([p[j]-d[j] for j in range(3)],[p[j]+d[j] for j in range(3)],rs.uniform(0.1,0.19),rs.choice((BARK,PINE2,WOOD,CUT))))
    return P
BDL=[proto(bundle(i),'bd%d'%i) for i in range(4)]; DAM=[]
for k in range(34): DAM.append(inst(BDL[k%4],(0,0,-60),rs.uniform(0,6),1))
LDG=empty(); 
for k in range(60): a=rs.uniform(0,6.28); u=rs.uniform(0,1)**0.6; r=3.0*u; o=inst(BDL[k%4],(r*math.cos(a),r*math.sin(a),2.4*(1-u*u)),a,0.8,LDG); o.rotation_euler=(0,0.7*u,a)
par(ball((2.9,2.9,2.3),(0,0,0.1),WOOD,3),LDG); par(ball((0.75,0.5,0.75),(0,2.65,0.45),BLK,3),LDG); endset('dam')
def dam(x0,y0,ln,g,axis=1,h=1): # sticks pop in with g 0..1
    for k,o in enumerate(DAM):
        u=cl_(g*(len(DAM)+6)/6-k/6); q=u*(1+0.8*math.sin(u*math.pi)*(1-u)); lay=k//12; w=((k%12)/11-0.5)*ln*(1-lay*0.18); o.location=(x0+(0.3*math.sin(k*3)),y0+w,-0.9+lay*0.62*h) if axis else (x0+w,y0+0.3*math.sin(k*3),-0.9+lay*0.62*h); o.scale=(max(0.001,q),)*3
PUD=par(ball((1,1,0.03),(0,0,0),WAT,4),empty()); endset('pud')
# ---- people
BB.clear(); WHO={'w':'warden','w2':'pilot','own':'clerk','wife':'clerk2','kid':'kid','boss':'boss','far':'farmer'}
for k,n in WHO.items(): person(k,n,(0,0,-60),0,1.9)
endset('people')
exec(FTS[FTS.index("# ---------- animation helpers"):FTS.index("def spin(ps,t)")]); exec(sec('PEOPLE=list(BB)','def clr():',IS))
ALL=[TBL,CRT,HAM,BULB,CNT,NPL,HRS,FT,STP,LDG,PUD]+HRT+SWT+CHP+DST+DAM
def clr():
    VIS.clear()
    for e in ALL: e.location=(0,0,-90)
    for L_ in (BV,RG,PLN):
        for q in L_: q[0].location=(0,0,-90)
BGW=S.world.node_tree.nodes['Background']
T=[0,2.1,4.35,6.65,9.2,11.7,13.6,16.6,18.9,21.15,23.6,26.05,28.95,30.85,32.2,34.9,38.0,40.4,44.3,47.6,49.45,51.85,53.6,56.75,59.8,64.0]
ZF=88
def land(k,x,y,u,t,t0,s=1,z0=9,gog=0): # falls, lands at u=1 then opens
    if u<1: rig(k,(x,y,z0*(1-u)),t,s=s,gog=gog); return 0
    q=t-t0; o=cl_(q/0.16); o=o*(1+0.15*math.sin(min(1,q/0.5)*math.pi*3)*(1-min(1,q/0.5))); rig(k,(x,y,0),t,opn=o,sw=0,fall=ease(q/0.7),s=s); return q
def dust(x,y,q,r=1.0):
    if 0<q<0.8:
        for k,o in enumerate(DST): a=k*0.63; o.location=(x+math.cos(a)*(0.8+2.6*q)*r,y+math.sin(a)*(0.6+1.8*q)*r,0.2+0.6*q); o.scale=(max(0.001,(0.5+q)*(1-q/0.8)),)*3
def hearts(x,y,z,t,n=5):
    for k in range(n): q=(t*0.55+k/n)%1; HRT[k].location=(x+1.5*math.sin(k*2.6)+0.25*math.sin(t*4+k),y,z+2.0*q); HRT[k].scale=(1.1*math.sin(q*math.pi)+0.001,)*3; HRT[k].rotation_euler=(0,0.2*math.sin(t*5+k),0)
def swarm(t,lt,n,cx,cy,cz,seed=1,v=1.6,s=1):
    r=random.Random(seed)
    for k in range(n): x=cx+((k%4)-1.5)*6.2+r.uniform(-1.4,1.4); y=cy-(k//4)*11+r.uniform(-3,3); z=cz+(k%3)*6.5-(k//4)*1.5+r.uniform(-2,2); rig(k,(x+lt*0.6,y,z-lt*v),t,s=s,gog=0)
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); mode('day'); C.data.dof.use_dof=True; WMAP.inputs['Location'].default_value=(t*0.5,t*0.2,t*0.1)
    if i==0: # plane over the mountains, boxes popping out
        use('mtn','planes','rig','prop'); x=13-lt*8.5; fly(0,(x,0,ZF),math.pi,t,1.15,0.12); cam(mix((-3,19,ZF+4.5),(-4,17,ZF+1.5),e),mix((x*0.4+1,0,ZF-1.5),(x*0.5+2,0,ZF-3),1),(x,0,ZF),24,11)
        for k in range(5):
            q=lt-0.1-k*0.42
            if q>0: dx=13-(0.1+k*0.42)*8.5+2; rig(k,(dx-2.0*q,1.2+0.6*q,ZF-1.5-3.6*min(q,0.5)-4.0*max(0,q-0.5)),t,op=ease(q/0.5),s=0.85,sw=0.3)
    elif i==1: # close: boxes thrown from the door
        use('mtn','planes','rig','prop'); fly(0,(0,0,ZF),math.pi,t,1.5,0.05); cam(mix((5.0,12.5,ZF+0.6),(2.0,13.5,ZF-1.5),e),mix((2.8,0,ZF-0.6),(3.2,0,ZF-3),e),(3,2,ZF-1),24,11)
        for k in range(3):
            q=lt-k*0.75
            if q>0: rig(k,(2.9+1.6*q,1.9+1.7*q,ZF-1.9+1.2*q-2.6*q*q),t,op=ease((q-0.35)/0.4),s=1.1,sw=0.5)
    elif i==2: # sky full of beavers
        use('mtn','rig','prop','planes'); cam(mix((0,16,ZF+1),(0,13,ZF-2),e),mix((0,0,ZF),(0,0,ZF-2.5),e),(0,4,ZF-2),24,11); swarm(t,lt,13,0,-9,ZF+3,3); rig(13,(-0.2,5.5,ZF-3.2-lt*1.2),t,s=1.15); fly(0,(16-lt*10,-30,ZF+17),math.pi,t,1.2)
    elif i==3: # dream house
        use('lake','people','prop'); cam(mix((5,12,4.6),(0,6.4,2.6),e),mix((-2.5,-8,3),(-2.0,-4,2.2),e),(-2,-2,1.5),24,11); P('own',-3.6,-0.8,0,t,2.5,tk=True,amp=0.2); P('wife',-1.6,-1.4,0,t+.3,2.4,amp=0.2); P('kid',0.0,-0.2,0,t+.5,1.8,amp=0.4,f=3)
    elif i==4: # night chewing
        use('lake','people','prop','ftree','litw'); mode('night'); SUN.data.energy=2.6; BGW.inputs['Strength'].default_value=0.28; fa=ease(seg(lt,1.35,2.3))**2*1.45; FT.location=(4.2,-3.2,0.45); FT.rotation_euler=(0,fa,0); STP.location=(4.2,-3.2,0); cam(mix((3.0,8.8,2.2),(3.2,10.8,3.4),e),mix((3.6,-3,2.0),(3.8,-3,2.9),e),(4.2,-3,1),24,11)
        beav(0,3.1,-2.9,0,t,rz=-0.35,s=1.45,arm='chew',amp=0.05,f=5,nod=0.3,pitch=0.1); beav(1,5.3,-2.6,0,t,rz=math.pi+0.5,s=1.45,arm='chew',amp=0.05,f=5,nod=0.3,pitch=0.1); beav(2,6.3,-0.6,0,t,s=1.2,arm='wave',amp=0.25)
        for k,o in enumerate(CHP): q=(t*2.2+k/14)%1; o.location=(4.2+math.cos(k*2.4)*1.6*q,-2.7+abs(math.sin(k*2.4))*1.4*q,0.75+2.2*q-2.9*q*q); o.rotation_euler=(t*9+k,k,0); o.scale=((1 if lt<1.5 else 0.001),)*3
        P('own',0.6,-3.6,0,t,2.5,s='_shock',amp=0.3,f=3.5)
    elif i==5: # clogged ditch
        use('lake','people','prop','dam','pud'); cam(mix((40,6.5,5.6),(37.5,4.8,4.6),e),mix((36.5,-6,0.6),(36.5,-5.5,1.0),e),(36,-5,1),24,11); dam(36,-6,5.2,0.35+0.75*u,1,1.0); PUD.location=(40.5,-3.4,0.02); q=ease(u)*3.6+0.3; PUD.scale=(q*1.2,q*0.8,1)
        beav(0,36.1,-6.0,0.95,t,s=1.35,arm='wave',amp=0.35,f=2.8); beav(1,34.5,-3.0,0,t,s=1.25,arm='one',amp=0.2); beav(2,38.3,-2.6,0,t,rz=math.pi+0.3,s=1.2,arm='chew',amp=0.2); P('own',33.2,-9.6,0,t,2.5,s='_shock',amp=0.35,f=3.2); P('wife',39.0,-10,0,t+.2,2.4,s='_shock',amp=0.25,f=3)
    elif i==6: # officials
        use('mtn','people','prop'); cam(mix((2.6,10.5,2.4),(-1.2,10.8,3.2),e),mix((0.2,0,2.7),(0,0,4.2),e),(0,1,1.5),24,11); P('w',1.4,1.4,0,t,2.7,tk=True,amp=0.12); P('boss',-1.5,0.9,0,t+.4,2.6,tk=lt>1.6,amp=0.08); beav(0,0.1,3.0,0,t,s=1.15,arm='one' if lt>1 else 'down',amp=0.12); beav(1,3.2,3.2,0,t,s=1.0,amp=0.12)
    elif i==7: # road ends
        use('mtn','people','prop','road'); cam(mix((2.2,17,3.6),(0.5,21,12),ease(seg(lt,0.3,2.3))),mix((0.9,2,2.2),(0,-12,6.5),ease(seg(lt,0.3,2.3))),(1,4,2),24,11); P('boss',-2.6,9.2,0.08,t,2.4,s='_shock',amp=0.25,f=3); P('w',-0.4,9.8,0.08,t,2.5,s='_shock' if lt>0.9 else '',amp=0.1); beav(0,4.7,6.6,0,t,s=1.1,arm='one',amp=0.15)
    elif i==8: # horse in heat
        use('mtn','people','prop','horse'); SUN.data.energy=6; SUN.data.color=(1,0.75,0.45); x=-4.0+lt*2.4; horse(x,0,0,t,1,0); cam(mix((x+1.5,10.5,3.0),(x+1.0,8.0,3.1),e),(x+0.7,0,2.3),None,24,11); P('w',x+4.3,1.2,0,t,2.5,amp=0.18,f=3)
        for k in range(9): q=(t*1.3+k/9)%1; SWT[k].location=(x+0.0+math.cos(k*2.1)*(0.4+1.0*q),1.5+0.3*q,3.1+0.9*q-1.6*q*q+0.2*math.sin(k)); SWT[k].scale=(1.5,)*3
    elif i==9: # spooked
        use('mtn','people','prop','horse'); r=0.85*ease(lt/0.45)+0.08*math.sin(t*12); horse(0.4,0,0.15,t,0,r*(1 if lt<2 else 1)); cam(mix((2.0,12.5,3.0),(0.6,11.5,3.4),e),(0.7,0,2.9),None,24,11); P('w',3.6,2.2,0,t,2.5,s='_shock',amp=0.6,f=3.2); q=lt/1.3
        beav(0,-0.6-1.0*min(q,1),1.8+1.6*min(q,1),max(0,2.6+4.2*q-7.0*q*q),t,s=1.2,arm='wave',pitch=(-6.28*min(q,1)),amp=0 if q<1 else 0.2); dust(1,0.8,lt*0.4,1.2)
    elif i==10: # idea
        use('lake','people','prop'); cam(mix((-13.0,8.5,2.7),(-12.6,6.4,2.8),e),mix((-12,-1,2.6),(-12,-1,2.9),e),(-12,0,2),24,11); P('w',-12,0,0,t,3.0,tk=True,amp=0.14); q=seg(lt,1.0,1.3); BULB.location=(-12,0,3.75+0.1*math.sin(t*5)); BULB.scale=(max(0.001,1.15*q*(1+0.4*math.sin(q*math.pi))),)*3; BULB.rotation_euler=(0,0.12*math.sin(t*6),0); beav(0,-13.9,1.2,0,t,s=1.2,amp=0.12); beav(1,-10.2,1.3,0,t,s=1.15,amp=0.12,arm='one' if lt>1.2 else 'down')
    elif i==11: # surplus parachutes
        use('lake','people','prop','rig'); cam(mix((-11,10.5,3.0),(-12.5,12.5,4.6),e),mix((-12,-1,2.2),(-12,-1,4.4),e),(-12,0,2),24,11); CRT.location=(-12.2,0.6,0); CRT.scale=(1.1,)*3; o=ease(seg(lt,0.9,1.7)); rig(0,(-12.2,0.2,0.4),t,op=max(0.05,o*(1+0.15*math.sin(lt*9)*(1-o))),sw=0.1,face_=0); A=RG[0]; A[1].scale=(A[1].scale[0],A[1].scale[1],0.15+0.85*o)
        for h_ in (A[2],A[3]): h_.rotation_euler=(0,0,0)
        P('w',-9.7,1.6,0,t,2.6,tk=True,amp=0.2); P('w2',-14.8,1.5,0,t+.3,2.5,s='_shock' if lt>1.2 else '',amp=0.2); RG[0][0].location=(-12.2,-0.3,0.15)
    elif i==12: # build the box
        use('lake','people','prop','rig'); cam(mix((-10,8.2,3.4),(-12.8,7.2,3.2),e),(-12,0,2.4),None,24,11); TBL.location=(-12,0,0); rig(0,(-12,0,1.2),t,can=0,opn=0.55*(1-ease(seg(lt,0.3,1.0))),sw=0,s=1.15,rz=0); beav(0,-12,0.0,1.28,t,s=0.95,amp=0,arm='down') if lt<0.85 else None; P('w',-9.9,-0.4,0,t,2.7,amp=0.1,tk=True); w_=abs(math.sin(t*11)); HAM.location=(-10.5,0.7,2.2); HAM.rotation_euler=(0,-0.5-0.9*w_,0); P('w2',-14.3,-0.5,0,t,2.5,amp=0.1)
    elif i==13: # shut in the air
        use('mtn','rig','prop'); z=ZF-lt*2.0; rig(0,(0,0,z),t,s=1.3,sw=0.22); cam(mix((2.5,9.5,z+2.2),(-1.5,8.0,z+1.4),e),(0,0,z+2.9),(0,0,z+1),24,11); [rig(k,((-1)**k*(7+k),-14-4*k,z+3*math.sin(k*2)),t) for k in range(1,5)]
    elif i==14: # lands, pops open
        use('mtn','rig','prop','people'); ti=0.85; q=land(0,0,0,min(1,(lt/ti)),t,T[i]+ti,1.3,8.5); cam(mix((2.8,11.5,2.6),(0.8,8.6,2.4),e),mix((0,0,2.9),(0,0,1.7),e),(0,0,1),24,11); dust(0,0,q,1.3)
        if q>0: j=cl_(q/0.5); beav(0,0.0,1.9*j,1.6*math.sin(j*math.pi),t,s=1.45,arm='wave',amp=0.25*(j>=1))
        P('w',-4.0,-3.0,0,t,2.5,tk=True,amp=0.4 if q>0 else 0.1); P('w2',4.0,-3.2,0,t+.3,2.5,tk=q>0,amp=0.4 if q>0 else 0.1)
    elif i==15: # Geronimo
        use('mtn','people','prop','planes'); e=ease(u*1.2); cam(mix((2.4,7.5,1.7),(-0.8,5.4,1.9),e),mix((0,0.5,2.2),(0,0.5,1.95),e),(0,1.5,1.5),24,11); beav(0,0,1.2,0.62,t,s=1.55,var='g',arm='one',amp=0.05); NPL.location=(0,2.1,-0.02); NPL.scale=(0.56,)*3; CRT.location=(0,1.0,-0.9); P('w',2.9,-1.2,0,t,2.6,tk=True,amp=0.1); P('w2',-2.9,-1.5,0,t+.3,2.6,amp=0.1); fly(0,(26-lt*11,-45,20),math.pi,t,1.2,0.1)
    elif i==16: # again x3
        use('mtn','rig','prop','people'); b=[0,0.95,1.7,2.4]; j=max(k for k in range(3) if b[k]<=lt); d=b[j+1]-b[j]; w=(lt-b[j])/d; x=(0,-0.6,0.6)[j]; q=land(j,x,0,min(1,0.35+w/0.5*0.65),t,T[i]+b[j]+d*0.5,1.3,9,1); c=[((2.8,11,2.4),(0,0,2.6)),((-3.5,10.0,3.4),(-0.5,0,2.4)),((1.0,8.8,1.8),(0.6,0,2.4))][j]; cam(mix(c[0],(c[0][0]*0.7,c[0][1]-0.8,c[0][2]),w),c[1],(0,0,1),24,11); dust(x,0,q*1.4,1.3)
        if q>0: beav(0,x,0.3+min(1.2,q*5),0.9*math.sin(cl_(q/0.3)*math.pi),t,s=1.45,var='g',arm='wave',amp=0.1)
        P('w',-3.6,-2.6,0,t,2.5,tk=True,amp=0.2)
    elif i==17: # crawls back in
        use('mtn','rig','prop','people'); s1=seg(lt,0.9,1.5); s2=seg(lt,1.7,2.75); sh=ease(seg(lt,2.85,3.15)); x=-1.5+1.7*ease(s2)+0.0; y=2.4-2.4*ease(s2); cam(mix((-1.5,9.5,2.2),(1.2,8.0,2.4),e),mix((-0.8,0,1.8),(0.3,0,1.8),e),(0,1,1),24,11)
        rig(0,(0.2,0,0),t,opn=1-sh,sw=0.0 if sh<1 else 0.05,s=1.3,can=0,gog=1)
        if sh<0.9: beav(0,x,y,0.08+0.5*math.sin(s2*math.pi),t,rz=(0.5 if s2<=0 else -0.95 if s2<1 else H),s=1.45 if s2<1 else 1.2,var='g',amp=0.05 if s2==0 else 0.15,f=3,nod=0.35 if 0<s1<1 else 0.1,off=(1.0*s1 if s2<=0 else 0))
        P('w',4.4-1.7*ease(seg(lt,0,1.6)),-1.0,0,t,2.7,tk=lt<1.6,s='_shock' if lt>2.4 else '',amp=0.2 if lt<1.6 else 0.06,f=3)
    elif i==18: # reward: first flight
        use('mtn','planes','prop','people'); fly(0,(-0.6,-7.0,2.75),H+0.22,t,1.3); cam(mix((5.5,14,2.8),(2.0,11,2.6),e),mix((0,-2,2.6),(0.5,-1,2.2),e),(1,0,1.5),24,11); x=4.0-3.4*ease(seg(lt,0.2,2.6)); beav(0,x,2.6,0,t,s=1.45,var='g',arm='one',amp=0.3,f=3,off=-0.4); P('w2',-2.2,3.0,0,t,2.6,tk=True,amp=0.15); P('w',-3.9,2.0,0,t+.4,2.6,amp=0.2)
    elif i==19: # three young females
        use('mtn','planes','prop'); fly(0,(0.3,-7.5,2.75),H-0.1,t,1.3); cam(mix((1.8,11.5,2.1),(-1.0,10.0,2.1),e),(0,0,2.0),(0,2,1.2),24,11); beav(0,0.75,2.6,0,t,s=1.4,var='g',arm='one',amp=0.12)
        for k,(x,y) in enumerate(((2.5,1.6),(-0.95,2.0),(-2.5,1.4))): beav(k+1,x,y,0,t,s=1.25,var='f',amp=0.25,f=2.2,arm='down')
        hearts(0.1,1.6,2.1,t,7)
    elif i==20: # 76 jump
        use('mtn','planes','rig','prop'); x=9-lt*7; fly(0,(x,-6,ZF+9),math.pi,t,1.2,0.1); cam(mix((-5,17,ZF+8),(3,16,ZF+2),e),mix((0,-4,ZF+4),(0,-4,ZF-1),e),(0,-4,ZF),24,11); swarm(t,lt,13,0,-3,ZF-1,8,2.4)
    elif i==21: # 75 made it
        use('mtn','prop','rig','people'); cam(mix((1.5,14,3.0),(-1.0,12,3.4),e),mix((0,0,3.2),(0,0,3.5),e),(0,2,1.5),24,11); q=seg(lt,0,0.25); CNT.location=(0,-0.5,5.9); CNT.scale=(max(0.001,q*(1+0.5*math.sin(q*math.pi))),)*3
        for k in range(9): beav(k,(k%5-2)*1.75+(0.85 if k>4 else 0),2.6-(k//5)*2.6,0,t,s=1.2,arm='wave',amp=0.5,f=2.3,var='g' if k==2 else 'f' if k in(1,3) else '')
        rig(0,(-5.5,-16,13.5-lt*2),t); rig(1,(5.5,-18,15.5-lt*2),t)
    elif i==22: # dam + lodge
        use('mtn','prop','dam'); dam(0.5,sy(0)+0.2,9.5,0.1+1.05*u,1,1.15); g=ease(seg(lt,0.3,1.4)); LDG.location=(-5.4,-13.5,-0.6); LDG.scale=(0.15+1.0*g,)*3; cam(mix((7.5,8,6.5),(2.5,5.5,5.2),e),mix((-1,-10.5,0.5),(-1.8,-11,1.0),e),(0,-9,1),24,11)
        beav(0,-1.4,-5.0,0,t,s=1.45,arm='chew',rz=0.5,amp=0.2,f=3,var='g'); beav(1,0.4,-8.8,1.15,t,s=1.35,arm='wave',amp=0.4,f=3,var='f'); beav(2,3.9-lt*0.5,-4.4,0,t,rz=math.pi,s=1.35,amp=0.2,arm='chew',f=3); beav(3,-3.4,-3.6,0,t,s=1.3,arm='one',amp=0.2,var='f')
    elif i==23: # families today
        use('mtn','prop','dam','people'); mode('sunset'); BGW.inputs['Strength'].default_value=0.85; SUN.rotation_euler=(math.radians(66),0,math.radians(160)); dam(0.5,sy(0)+0.2,9.5,2,1,1.15); LDG.location=(-5.4,-13.5,-0.6); LDG.scale=(1.15,)*3; cam(mix((-3.5,8.5,3.6),(1.5,7.5,3.2),e),mix((-1.0,-6,1.5),(-0.6,-6,1.6),e),(0,-3,1),24,11)
        for k,(x,y,s,v) in enumerate(((0.9,-2.6,1.5,'g'),(-1.0,-2.6,1.4,'f'),(-2.6,-1.4,0.75,''),(-0.1,-0.9,0.7,''),(2.2,-1.2,0.75,'f'),(1.1,0.2,0.65,''))): beav(k,x,y,0,t,s=s,var=v,arm='one' if k<2 else 'wave',amp=0.12 if k<2 else 0.5,f=2.2)
    else: # finale
        use('mtn','prop','rig','planes','people'); e=ease(min(1,lt/3.5)); cam(mix((1.2,11.0,2.6),(-0.6,13.5,3.6),e),mix((0,0,2.8),(0,0,3.8),e),(0,2,1.5),24,11); fly(0,(22-lt*9,-30,17),math.pi,t,1.2,0.12); [rig(k,((4.5,-4.6,0.4,7,-7.5)[k],(-9,-11,-15,-20,-22)[k],(10,13,15,17,19)[k]-lt*1.5),t,s=0.95) for k in range(5)]
        beav(0,0.1,3.4,0,t,s=1.6,var='g',arm='wave',amp=0.3); P('w',3.0,0.2,0,t,2.6,tk=True,amp=0.35)
        for k,(x,y) in enumerate(((-2.0,2.4),(2.0,2.4),(-3.4,0.6),(0.0,0.6),(-1.6,-0.8),(1.5,-0.6))): beav(k+1,x,y,0,t,s=1.25,var='f' if k%2==0 else '',arm='wave',amp=0.5,f=2.2)
exec(SP[SP.index('S.cycles.samples=5;'):])
