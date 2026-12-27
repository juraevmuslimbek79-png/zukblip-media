# WHY UMPIRES RUB MUD ON EVERY NEW BASEBALL: new balls are slick and glossy; players once used dirt, spit, tobacco juice, shoe polish (damaged the leather).
# 1938: AL umpire Harry Geisel complained; A's coach Lena Blackburne found fine mud near his south New Jersey home (location kept secret, "smooth as pudding").
# Today umpires/clubhouse staff rub dozens of balls with it before every MLB game. LOOK 5.6 (via anim_hotel -> look56.py).
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_mud')
S1=open('/home/claude/bl/anim_hotel.py').read(); exec(S1[:S1.index("T=[0,4.977")])
from mathutils import Matrix,Vector
RO=random.Random(17)
# ---------------- materials
GRA=tex('gra17','aerial_grass_rock',0.12,(0.42,0.95,0.32)); GRB=tex('grb17','aerial_grass_rock',0.12,(0.33,0.78,0.26))
DIRT=tex('dirt17','coast_sand_01',0.3,(0.95,0.58,0.36)); CONC=tex('conc17','concrete_floor_worn_001',0.3,(0.85,0.86,0.9))
FLR17=tex('flr17','wood_planks',0.45,(1.0,0.8,0.58)); PLS17=tex('pls17','plastered_wall_02',0.3,(1.02,0.97,0.86)); FOR17=tex('for17','forest_ground_04',0.25,(0.9,0.85,0.75))
BMUD=tex('bmud17','brown_mud_leaves_01',0.3,(0.7,0.5,0.35))
WALLG=flat('wallg17',(0.03,0.18,0.08),0.6); WHT17=flat('wht17',(0.92,0.92,0.9),0.5); LEATH=flat('leath17',(0.93,0.92,0.87),0.12); STCH=flat('stch17',(0.75,0.05,0.04),0.5)
SEAT=[flat('seat17%d'%k,c,0.5) for k,c in enumerate(((0.05,0.15,0.45),(0.6,0.06,0.05)))]
SHIRT=[flat('sh17%d'%k,c,0.8) for k,c in enumerate(((0.8,0.1,0.1),(0.9,0.9,0.88),(0.1,0.2,0.6),(0.95,0.75,0.15),(0.15,0.15,0.18),(0.2,0.55,0.3)))]
SKIN=flat('skin17',(0.85,0.62,0.45),0.6); NET=flat('net17',(0.1,0.1,0.1),0.5,0.6); POLE=flat('pole17',(0.55,0.56,0.6),0.35,0.8); LAMP=emis('lamp17',(1,0.97,0.9),8.0)
SCB=flat('scb17',(0.05,0.07,0.06),0.6); SCL=emis('scl17',(1.0,0.75,0.2),4.0)
WATER=flat('wat17',(0.04,0.12,0.1),0.04); LEAF=flat('leaf17',(0.12,0.32,0.08),0.8); LEAF2=flat('leaf17b',(0.08,0.24,0.06),0.8); BARK=flat('bark17',(0.22,0.14,0.08),0.9); REED=flat('reed17',(0.35,0.45,0.12),0.8)
MUDW=flat('mudw17',(0.24,0.12,0.05),0.3); TIN=flat('tin17',(0.6,0.62,0.66),0.3,0.9); WOOD=flat('wood17',(0.42,0.26,0.12),0.7)
BRS=flat('brs17',(0.85,0.6,0.22),0.25,1.0); POUCH=flat('pouch17',(0.45,0.28,0.12),0.8); POLB=flat('polb17',(0.03,0.03,0.035),0.25); LBL=flat('lbl17',(0.95,0.85,0.4),0.6)
CLOTH=flat('cloth17',(0.15,0.25,0.5),0.85); LOCK=flat('lock17',(0.2,0.32,0.28),0.45,0.4); STARM=emis('star17',(1,0.95,0.7),6.0); XM=emis('xm17',(1,0.08,0.05),3.0)
def mudmat(name,col,rough,scale,cov):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; Lk=nt.links
    out=N['Material Output']; bs=N['Principled BSDF']; bs.inputs['Base Color'].default_value=col+(1,); bs.inputs['Roughness'].default_value=rough
    tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale; nz.inputs['Detail'].default_value=6
    tc=N.new('ShaderNodeTexCoord'); Lk.new(tc.outputs['Object'],nz.inputs['Vector']); v=N.new('ShaderNodeValue'); v.outputs[0].default_value=cov
    a=N.new('ShaderNodeMath'); a.operation='ADD'; Lk.new(nz.outputs['Fac'],a.inputs[0]); Lk.new(v.outputs[0],a.inputs[1])
    b=N.new('ShaderNodeMath'); b.operation='SUBTRACT'; Lk.new(a.outputs[0],b.inputs[0]); b.inputs[1].default_value=1.0
    c=N.new('ShaderNodeMath'); c.operation='MULTIPLY'; c.use_clamp=True; Lk.new(b.outputs[0],c.inputs[0]); c.inputs[1].default_value=7
    Lk.new(c.outputs[0],mx.inputs[0]); Lk.new(tr.outputs[0],mx.inputs[1]); Lk.new(bs.outputs[0],mx.inputs[2]); Lk.new(mx.outputs[0],out.inputs['Surface'])
    return m,v.outputs[0]
MUDM,MUDV=mudmat('mud17',(0.16,0.09,0.04),0.3,5.0,0.0)      # wet dark mud on the hero ball
SMRM,SMRV=mudmat('smr17',(0.03,0.025,0.02),0.4,3.0,0.0)     # tobacco/polish smears
TANM,_tv=mudmat('tan17',(0.62,0.47,0.3),0.85,7.0,0.92)      # rubbed game balls
# ---------------- baseball builders
def seam(R,n=64):
    P=[]
    for k in range(n):
        t=2*math.pi*k/n; a,b=0.75,0.25; v=Vector((a*math.cos(t)+b*math.cos(3*t),a*math.sin(t)-b*math.sin(3*t),2*math.sqrt(a*b)*math.sin(2*t))).normalized()*R*1.01; P.append(v)
    return P
def ballparts(R): return [ball((R,R,R),(0,0,0),LEATH,3)]+[box(R*0.09,R*0.09,R*0.09,tuple(p),STCH) for p in seam(R)]
def mkball(R):
    e=empty((0,0,-90)); B=join(ballparts(R),'hb'); par(B,e)
    M=ball((R*1.02,)*3,(0,0,0),MUDM,3); par(M,e); Sm=ball((R*1.025,)*3,(0,0,0),SMRM,3); par(Sm,e); return e
BALLP=proto(ballparts(0.075),'gb17'); TANP=proto([ball((0.078,)*3,(0,0,0),TANM,2)],'tb17')
# ---------------- BALLPARK at origin: home plate (0,0), field toward -y, stands all around
box(400,400,0.1,(0,0,-0.05),GRA)
mbox([(400,6,0.01,0,-200+k*12+3,0.003) for k in range(34)],GRB)
box(34,34,0.02,(0,-19.4,0.01),DIRT,(0,0,math.pi/4)); box(25,25,0.02,(0,-19.4,0.025),GRA,(0,0,math.pi/4))
cyl(9,0.03,(0,1.5,0.026),DIRT,v=40)
cyl(2.8,0.35,(0,-18.4,0.17),DIRT,v=32,r2=1.2); box(0.6,0.15,0.04,(0,-18.4,0.36),WHT17)
box(0.43,0.43,0.04,(0,0,0.035),WHT17,(0,0,math.pi/4))
for (x,y) in ((19.4,-19.4),(0,-38.8),(-19.4,-19.4)): box(0.4,0.4,0.1,(x,y,0.06),WHT17)
for s in (-1,1): box(0.1,140,0.012,(s*49.5,-49.5,0.032),WHT17,(0,0,s*math.pi/4)); mbox([(0.06,1.8,0.012,s*0.9,0,0.03),(0.06,1.8,0.012,s*2.1,0,0.03),(1.2,0.06,0.012,s*1.5,0.9,0.03),(1.2,0.06,0.012,s*1.5,-0.9,0.03)],WHT17)
def section(rows=10,base=0.0):
    L=[]
    for r in range(rows):
        h=base+(r+1)*0.5; L.append(box(8.4,1.0,h,(0,r*1.0+0.5,h/2),CONC))
        for i in range(11):
            x=-4.0+i*0.8+RO.uniform(-0.08,0.08)
            if RO.random()<0.88:
                L.append(box(0.34,0.24,0.5,(x,r+0.55,h+0.25),SHIRT[RO.randrange(6)])); L.append(ball((0.12,0.12,0.13),(x,r+0.55,h+0.62),SKIN,1))
            else: L.append(box(0.4,0.4,0.15,(x,r+0.5,h+0.08),SEAT[r%2]))
    return proto(L,'sec17')
SEC=section(); SECH=section(12,0.5)
WALP=proto([box(8.5,0.5,3.2,(0,0,1.6),WALLG),box(8.5,0.55,0.15,(0,0,3.25),flat('wy17',(0.95,0.75,0.1),0.5))],'wal17')
for k in range(-14,15):
    a=-math.pi/2+k*0.085; d=(math.cos(a),math.sin(a))
    inst(WALP,(d[0]*96,d[1]*96,0),a-math.pi/2); inst(SEC,(d[0]*97,d[1]*97,2.0),a-math.pi/2)
for k in range(-11,12):
    a=math.pi/2+k*0.2; d=(math.cos(a),math.sin(a)); inst(SECH,(d[0]*24,d[1]*24,0.0),a-math.pi/2)
mbox([(0.06,0.06,8,x,18.5,4) for x in range(-12,13,3)]+[(24,0.03,0.06,0,18.5,z) for z in (1,2.5,4,5.5,7,8)],NET)
box(26,0.5,1.2,(0,19.0,0.6),WALLG)
for (x,y) in ((-70,-70),(70,-70),(-55,40),(55,40)):
    mbox([(0.8,0.8,42,x,y,21)],POLE); mbox([(7,0.6,3,x,y,42)],POLE); box(6.6,0.2,2.6,(x*0.995,y*0.995,42),LAMP)
mbox([(26,1.0,12,0,-112,16)],SCB)
box(22,0.3,2.6,(0,-111.4,19),SCL); box(20,0.31,1.8,(0,-111.4,19),SCB)
SCE=empty((0,-111.0,19)); text('BALL GAME',(0,0,0),1.4,SCL,SCE)
endset('fld17')
# ---------------- CLUBHOUSE at x=200
HX=200
box(20,16,0.2,(HX,0,-0.1),FLR17); box(20,0.4,6,(HX,-6,3),PLS17); box(0.4,16,6,(HX-9,0,3),PLS17); box(0.4,16,6,(HX+9,0,3),PLS17); box(20,16,0.3,(HX,0,6.1),PLS17)
LKP=proto([box(0.9,0.6,2.2,(0,0,1.1),LOCK)]+[box(0.5,0.02,0.03,(0,0.31,1.7+0.06*k),BLK) for k in range(4)]+[box(0.05,0.03,0.2,(0.35,0.31,1.1),GLD)],'lk17')
for k in range(-8,9): inst(LKP,(HX+k*0.95,-5.5,0),0)
mbox([(16,0.4,0.08,HX,-4.6,0.5)]+[(0.08,0.3,0.5,HX+x,-4.6,0.25) for x in (-7,-3,1,5)],WOOD)
mbox([(2.4,0.1,1.6,HX+x,-5.75,4.0) for x in (-6,6)],TRIM)
TBX=HX; mbox([(6.0,1.6,0.08,TBX,-1.6,0.9)]+[(0.1,0.1,0.88,TBX+sx*2.8,-1.6+sy*0.65,0.44) for sx in (-1,1) for sy in (-1,1)],WOOD); box(6.1,1.7,0.04,(TBX,-1.6,0.95),CLOTH)
GB=[]; GT=[]
for i in range(12):
    for j in range(4):
        p=(TBX-2.6+i*0.47,-2.1+j*0.33,1.05); GB.append(inst(BALLP,p,RO.uniform(0,6))); GT.append(inst(TANP,(p[0],p[1],-90)))
SPT=empty((0,0,-90)); par(cyl(0.16,0.22,(0,0,0.11),BRS,v=20,r2=0.11),SPT); par(cyl(0.18,0.03,(0,0,0.23),BRS,v=20),SPT)
POU=empty((0,0,-90)); par(ball((0.2,0.12,0.14),(0,0,0.12),POUCH,2),POU); par(box(0.2,0.01,0.08,(0,0.12,0.14),LBL),POU)
POL=empty((0,0,-90)); par(cyl(0.16,0.08,(0,0,0.04),POLB,v=24),POL); par(cyl(0.165,0.03,(0,0,0.09),LBL,v=24),POL)
for (x,y) in ((-5,-3),(5,-3),(0,3)):
    bpy.ops.object.light_add(type='AREA',location=(HX+x,y,5.7)); l=bpy.context.object; l.data.shape='RECTANGLE'; l.data.size=7; l.data.size_y=5; l.data.energy=2200; l.data.color=(1,0.92,0.78)
bpy.ops.object.light_add(type='AREA',location=(HX,6.5,3.0)); l=bpy.context.object; l.rotation_euler=(1.3,0,0); l.data.size=16; l.data.energy=1400; l.data.color=(1,0.86,0.68)
endset('club17')
# ---------------- CREEK at x=400 (south New Jersey): stream along x at y=-3, muddy banks, trees, reeds
CX=400
box(200,200,0.1,(CX,0,-0.05),FOR17); box(200,5,0.1,(CX,-3.2,-0.12),WATER); box(200,2.2,0.12,(CX,-0.6,-0.04),BMUD,(0.12,0,0)); box(200,2.2,0.12,(CX,-5.8,-0.04),BMUD,(-0.12,0,0))
box(200,5.2,0.2,(CX,-3.2,-0.3),MUDW)
TRP=proto([cyl(0.2,4.0,(0,0,2.0),BARK,v=8),ball((1.8,1.8,1.7),(0,0,4.6),LEAF,2),ball((1.3,1.3,1.2),(0.8,0.4,5.4),LEAF2,2),ball((1.2,1.2,1.1),(-0.7,-0.3,5.2),LEAF,2)],'tree17')
for k in range(60): inst(TRP,(CX+RO.uniform(-60,60),RO.choice((RO.uniform(4,30),RO.uniform(-40,-9))),0),RO.uniform(0,6),RO.uniform(0.8,1.4))
RDP=proto([cyl(0.015,0.9+0.3*(k%3),(0.08*math.cos(k*2.1),0.08*math.sin(k*2.1),0.45),REED,(0.12*math.sin(k),0.12*math.cos(k),0),5) for k in range(7)],'reed17')
for k in range(120): inst(RDP,(CX+RO.uniform(-30,30),RO.choice((RO.uniform(0.6,1.6),RO.uniform(-7.6,-6.6))),0),RO.uniform(0,6),RO.uniform(0.8,1.3))
BKT=empty((0,0,-90)); par(cyl(0.22,0.38,(0,0,0.19),TIN,v=24,r2=0.26),BKT); par(cyl(0.255,0.02,(0,0,0.37),TIN,v=24),BKT)
BMD=empty((0,0,-90)); par(cyl(0.24,0.02,(0,0,0),MUDW,v=24),BMD)
SHV=empty((0,0,-90)); par(cyl(0.025,1.3,(0,0,0.65),WOOD,v=8),SHV); par(box(0.26,0.04,0.3,(0,0,-0.05),TIN),SHV); par(ball((0.13,0.06,0.08),(0,0.03,0.02),MUDW,2),SHV)
BLOBS=[empty((0,0,-90)) for k in range(4)]
for o in BLOBS: par(ball((0.1,0.08,0.07),(0,0,0),MUDW,2),o)
endset('crk17')
# ---------------- shared props / signs
HB=mkball(0.2)        # hero ball (exaggerated size)
MUDHAND=[empty((0,0,-90)) for k in range(2)]
for o in MUDHAND: par(ball((0.09,0.05,0.13),(0,0,0),MUDW,2),o)
CAN=empty((0,0,-90)); par(cyl(0.2,0.28,(0,0,0.14),TIN,v=24),CAN); par(cyl(0.19,0.02,(0,0,0.285),MUDW,v=24),CAN); par(box(0.26,0.01,0.12,(0,0.2,0.15),LBL),CAN)
text('MUD',(0,0.215,0.15),0.09,DKR,CAN)
STOOL=empty((0,0,-90)); par(mbox([(0.5,0.5,0.06,0,0,0.6)]+[(0.05,0.05,0.6,sx*0.2,sy*0.2,0.3) for sx in (-1,1) for sy in (-1,1)],WOOD),STOOL)
XX=empty((0,0,-90)); par(box(0.7,0.02,0.1,(0,0,0),XM,(0,0.785,0)),XX); par(box(0.7,0.02,0.1,(0,0,0),XM,(0,-0.785,0)),XX)
STP=proto([box(0.5,0.02,0.06,(0,0,0),STARM),box(0.06,0.02,0.5,(0,0,0),STARM),box(0.25,0.02,0.25,(0,0,0),STARM,(0,math.pi/4,0))],'star17'); STARS=[inst(STP,(0,0,-90)) for k in range(10)]
bpy.ops.object.light_add(type='POINT',location=(0,0,-90)); GLOW=bpy.context.object; GLOW.data.energy=0; GLOW.data.color=(1,0.95,0.85); GLOW.data.shadow_soft_size=0.2
SHK=big('MUD ON A BALL?!',0.85,RED,9.6,CREAM,RED); SSLK=big('TOO SLICK!',1.15,NAVY,7.8,CREAM,NAVY); SSPT=big('SPIT? POLISH?',0.9,NAVY,9.2,CREAM,NAVY); SRUI=big('RUINED!',1.25,RED,7.0,CREAM,RED)
S38=big('1938',1.4,NAVY,6.0,CREAM,NAVY); SLEN=big('LENA BLACKBURNE',0.72,GRN,9.6,CREAM,LGRN); SSEC=big('SECRET SPOT',0.95,RED,8.6,CREAM,RED); SPUD=big('LIKE PUDDING!',0.85,GRN,8.8,CREAM,LGRN)
SEVR=big('EVERY GAME',1.0,NAVY,8.4,CREAM,NAVY); SDOZ=big('DOZENS OF BALLS',0.75,GRN,9.6,CREAM,LGRN); STOP=big('STILL SECRET',0.9,RED,8.8,CREAM,RED)
SG17=[SHK,SSLK,SSPT,SRUI,S38,SLEN,SSEC,SPUD,SEVR,SDOZ,STOP]
endset('mud17')
for k,n in (('ump','ump'),('lena','lena'),('pit','pit')): WHO[k]=n; person(k,n,(0,0,-60),0,1.9)
endset('ppl17')
GF=('prop','people','ppl17','fld17','mud17'); GC=('prop','people','ppl17','club17','mud17'); GK=('prop','people','ppl17','crk17','mud17')
GBP=[tuple(g.location) for g in GB]
ROAM+= [HB,SPT,POU,POL,BKT,BMD,SHV,CAN,STOOL,XX,GLOW]+BLOBS+MUDHAND+STARS+SG17+GT
MSG=Matrix(((-1,0,0),(0,0,1),(0,1,0)))
def sgn(o,lt,s=1.0,d=5,up=0.36,x=0.0):
    s=s*d/16
    Rc=C.rotation_euler.to_matrix(); q=cl_(lt/0.3); o.location=C.location+Rc@Vector((x,d*up,-d)); o.rotation_euler=(Rc@MSG).to_euler()
    o.scale=(max(0.001,s*q*(1+0.5*math.sin(q*math.pi))),)*3
def field(t): use(*GF); light('gold')
def club(t): use(*GC); SUN.data.energy=0.0; BGW.inputs['Strength'].default_value=0.15; S.view_settings.exposure=0.0
def creek(t): use(*GK); light('gold')
def stars(c,t,n=8,r=0.35,s=1.0):
    for k in range(min(n,len(STARS))):
        q=(t*0.9+k/n)%1; a=k*2.4+t*1.5; o=STARS[k]; o.location=(c[0]+r*math.cos(a)*(0.6+q),c[1]+r*math.sin(a)*(0.6+q),c[2]+0.5*q); o.scale=(s*0.35*math.sin(q*math.pi)+0.001,)*3
        o.rotation_euler=(0,t*3+k,math.atan2(C.location[1]-o.location[1],C.location[0]-o.location[0])+math.pi/2)
def hball(p,t,spin=1.0,mud=0.0,smr=0.0,s=1.0):
    HB.location=p; HB.rotation_euler=(t*1.3*spin,t*0.9*spin,t*0.5*spin); HB.scale=(s,)*3; MUDV.default_value=mud; SMRV.default_value=smr
def rubbing(p,t,amp=1.0):  # two mud-covered palms rubbing around the ball
    for k,o in enumerate(MUDHAND):
        s=1 if k==0 else -1; a=t*7+k*math.pi
        o.location=(p[0]+s*0.2+0.04*math.cos(a)*amp,p[1]+0.03*math.sin(a),p[2]+0.07*math.sin(a)*amp); o.rotation_euler=(0,s*0.3,0.2*math.sin(a))
UP=(0.0,0.55,0.95)     # hero ball spot in front of the umpire at home plate
CH0=((0.18,1.75,1.12),(0.0,0.3,1.08))
def hook(t,lt):
    P('ump',0,-0.15,0,t,1.9,tk=int(t*3)%3==0,amp=0.03,f=1.6)
    hball(UP,t,1.6,min(1.0,0.45+lt*0.25),0); rubbing(UP,t)
    STOOL.location=(0.47,0.9,0); CAN.location=(0.47,0.9,0.63)
    GLOW.location=(0.3,1.2,1.4); GLOW.data.energy=8
T=[0,3.218,7.273,12.463,18.775,23.287,28.05,34.62]
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); light('gold'); C.data.dof.use_dof=True
    for k,g in enumerate(GB): g.location=GBP[k] if i==5 else (0,0,-90)
    if i==0: # HOOK: muddy hands rubbing a brand-new ball, frame 0
        field(t); q=cl_(lt/3.2); cam(mix(CH0[0],(0.05,1.5,1.05),q),CH0[1],UP,24,4)
        hook(t,lt); sgn(SHK,lt+0.3,0.95,d=2.0,up=0.42)
    elif i==1: # pitcher on the mound: shiny ball squirts out of his hand
        field(t); M=(0,-18.4,0.35)
        cam(mix((2.6,-15.2,1.6),(1.8,-16.0,1.4),e),(0.2,-18.4,1.3),(0.3,-18.2,1.2),26,6)
        P('pit',0,-18.4,0.35,t,1.9,s='_shock' if lt>1.6 else '',amp=0.04 if lt<1.6 else 0.15,f=3)
        if lt<1.3: bp=(0.35,-18.0,1.35+0.05*math.sin(t*4)); sp=0.4
        else:
            l2=lt-1.3; bp=(0.35+1.6*l2,-18.0+1.2*l2,max(0.42,1.35+3.2*l2-4.9*l2*l2)); sp=4.0
        hball(bp,t,sp,0,0,0.55); stars((bp[0],bp[1],bp[2]),t,8,0.3,0.6); GLOW.location=(bp[0]+0.5,bp[1]+0.8,bp[2]+0.4); GLOW.data.energy=15
        if lt>1.0: sgn(SSLK,lt-1.0,1.0)
    elif i==2: # spit, tobacco juice, shoe polish: the ball gets wrecked
        club(t); BP=(TBX,-1.4,1.25)
        cam(mix((TBX+0.55,0.6,1.55),(TBX+0.3,0.15,1.45),e),(TBX,-1.4,1.2),BP,26,4)
        sm=0.25*cl_((lt-0.7)/0.4)+0.3*cl_((lt-1.6)/0.4)+0.3*cl_((lt-2.8)/0.4)
        hball(BP,t,0.8,0,sm,1.0)
        for o,t0,x in ((SPT,0.6,-0.75),(POU,1.5,0.0),(POL,2.7,0.75)):
            q=cl_((lt-t0)/0.3); o.location=(TBX+x,-1.0,0.97); o.scale=(max(0.001,q*(1+0.3*math.sin(q*math.pi))),)*3
        HB.location=(BP[0],BP[1]+0.0,BP[2]+0.08*math.sin(t*2))
        P('pit',TBX-0.3,-2.9,0,t,1.9,tk=lt<3.5,s='_shock' if lt>3.8 else '',amp=0.05)
        if lt>3.9: x=cl_((lt-3.9)/0.25); XX.location=(BP[0],BP[1]+0.32,BP[2]); XX.scale=(x,)*3; XX.rotation_euler=(0,0,0); HB.location=(BP[0]+0.03*math.sin(t*40),BP[1],BP[2])
        if lt<3.8: sgn(SSPT,lt-0.4,1.0,d=3.5)
        else: sgn(SRUI,lt-3.8,1.0,d=3.5)
    elif i==3: # 1938: an umpire complains to coach Lena Blackburne, who heads off to find better mud
        field(t); cam(mix((-0.4,-4.4,1.6),(0.3,-3.6,1.5),e),(0.0,0.5,1.2),(0,0.4,1.2),26,7)
        P('ump',-0.9,0.4,0,t,1.9,tk=lt<3.0,s='_shock' if lt<0.3 else '',amp=0.08 if lt<3 else 0.03,f=3.0)
        hball((-0.45,-0.2,0.95+0.06*math.sin(t*5)),t,1.0,0,0.85,0.6)
        wx=0.9 if lt<3.6 else 0.9+2.6*ease((lt-3.6)/2.5)
        P('lena',wx,0.4-0.6*cl_((lt-3.6)/2.5),0,t,1.9,tk=2.8<lt<3.8,amp=0.04 if lt<3.6 else 0.09,f=2.2)
        if lt>3.4: SHV.location=(wx+0.35,0.1-0.6*cl_((lt-3.6)/2.5),0.15); SHV.rotation_euler=(0,0.3,0); BKT.location=(wx-0.4,0.0-0.6*cl_((lt-3.6)/2.5),0.15+0.05*math.sin(t*9))
        if lt<2.6: sgn(S38,lt,1.0)
        else: sgn(SLEN,lt-2.6,1.0)
    elif i==4: # the secret creek in New Jersey: mud smooth as chocolate pudding
        creek(t); BP=(CX+0.6,-1.1,0.0)
        if lt<2.6:
            cam(mix((CX+3.2,2.4,1.7),(CX+2.5,1.4,1.4),e),(CX+0.3,-1.3,0.8),(CX+0.3,-1.2,0.8),24,6)
            P('lena',CX-0.4,-0.9,0.05,t,1.9,amp=0.03,s='_talk' if int(t*5)%2 else '')
            dg=math.sin(lt*5); SHV.location=(CX-0.05,-1.25,0.25+0.15*dg); SHV.rotation_euler=(0.5+0.3*dg,0.25,0)
            BKT.location=BP; BMD.location=(BP[0],BP[1],0.08+0.31*cl_(lt/2.4)); BMD.scale=(0.9+0.15*cl_(lt/2.4),)*3
            for k,o in enumerate(BLOBS):
                q=((lt*1.4)+k*0.25)%1; o.location=(mix((CX-0.05,-1.4,0.3),BP,q)[0],mix((CX-0.05,-1.4,0.3),BP,q)[1],0.3+0.6*math.sin(q*math.pi)); o.scale=(0.8,)*3
            sgn(SSEC,lt,1.0)
        else:
            l2=lt-2.6; cam(mix((BP[0]+0.5,BP[1]+1.3,1.25),(BP[0]+0.3,BP[1]+1.0,1.05),ease(l2/1.9)),(BP[0],BP[1],0.33),(BP[0],BP[1],0.35),24,3)
            BKT.location=BP; BMD.location=(BP[0],BP[1],0.39); BMD.rotation_euler=(0,0,t*2.0); BMD.scale=(1.05,1.05,1)
            SHV.location=(BP[0]+0.08*math.cos(t*4),BP[1]+0.08*math.sin(t*4),0.36); SHV.rotation_euler=(0.35,0.0,t*4); SHV.scale=(0.45,)*3
            P('lena',BP[0]-1.1,BP[1]-0.9,0.05,t,1.9,amp=0.05)
            sgn(SPUD,l2,0.9,d=2.2,up=0.42)
    elif i==5: # today: dozens of balls rubbed before every game
        club(t); x0=TBX-2.2+3.6*e
        cam((x0+0.6,1.3,1.75),(x0,-1.7,1.05),(x0,-1.7,1.05),24,6)
        wave=TBX-2.8+lt*1.5
        for k,(g,tb) in enumerate(zip(GB,GT)):
            if g.location[0]<wave: tb.location=g.location; tb.rotation_euler=g.rotation_euler
        P('ump',min(wave,TBX+2.5)+0.2,-3.0,0,t,1.9,tk=True,amp=0.04)
        hp=(min(wave,TBX+2.5)+0.2,-2.55,1.25); hball(hp,t,2.0,0,0,0.45); TANM.node_tree.nodes['Value'].outputs[0].default_value=0.92; rubbing(hp,t,0.6)
        for o in MUDHAND: o.scale=(0.5,)*3
        if lt<2.2: sgn(SEVR,lt,1.0,d=3.5)
        else: sgn(SDOZ,lt-2.2,1.0,d=3.5)
    else: # loop: wide ballpark, push into the hook framing
        field(t); q=ease(cl_(lt/(T[7]-T[6])))
        cam(mix((3.5,9.0,4.0),CH0[0],q),mix((0,-6,1.5),CH0[1],q),UP,mix((20,0,0),(24,0,0),q)[0],4)
        hook(t,lt+3.0)
        if lt<3.2: sgn(STOP,lt,1.0,d=3.0)
        elif lt>4.4: sgn(SHK,lt-4.4,0.95,d=2.0,up=0.42)
runloop()
