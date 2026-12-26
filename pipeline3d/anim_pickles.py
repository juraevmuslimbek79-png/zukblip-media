# PICKLES THE DOG (London, March 1966): the Jules Rimet trophy was stolen from a Westminster stamp exhibition on 20 March 1966; a ransom of 15,000 pounds was demanded.
# A week later (27 March) Pickles, a black-and-white collie, found it wrapped in newspaper by the front wheel of a parked car on Beulah Hill while walking with owner David Corbett.
# England won the World Cup that summer and Pickles was invited to the celebration banquet. LOOK 5.6 (via anim_hotel -> look56.py).
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_pickles')
S1=open('/home/claude/bl/anim_hotel.py').read(); exec(S1[:S1.index("T=[0,4.977")])
from mathutils import Matrix,Vector
RO=random.Random(16)
# ---------------- materials
ASP16=tex('asp16','asphalt_02',0.3,(0.75,0.75,0.8)); PAV16=tex('pav16','concrete_floor_worn_001',0.35,(1.0,0.98,0.95)); GRS16=tex('grs16','aerial_grass_rock',0.2,(0.55,0.85,0.4))
BRK16=brick('brk16',(1.05,0.72,0.6)); ROOF16=tex('roof16','roof_tiles_14',0.3,(0.55,0.42,0.4)); FLR16=tex('flr16','wood_planks',0.45,(1.0,0.78,0.55)); PLS16=tex('pls16','plastered_wall_02',0.3,(1.05,0.98,0.86))
HEDG=flat('hedg16',(0.05,0.17,0.05),0.85); HEDG2=flat('hedg16b',(0.08,0.24,0.06),0.85); LEAF=flat('leaf16',(0.12,0.3,0.08),0.8); BARK=flat('bark16',(0.2,0.13,0.08),0.9)
WHT16=flat('wht16',(0.9,0.9,0.88),0.6); CHR16=flat('chr16',(0.85,0.85,0.88),0.15,1.0); TYRE=flat('tyre16',(0.03,0.03,0.03),0.75); GLS16=flat('gls16',(0.08,0.12,0.15),0.05)
HEADL=emis('hl16',(1,0.95,0.8),1.2); CARC=[flat('car16%d'%k,c,0.3,0.1) for k,c in enumerate(((0.45,0.65,0.8),(0.6,0.07,0.06),(0.85,0.82,0.7),(0.1,0.25,0.15)))]
DBLK=flat('dblk16',(0.025,0.022,0.022),0.55); DWHT=flat('dwht16',(0.92,0.9,0.86),0.6); PINK=flat('pink16',(0.9,0.35,0.42),0.4); COLL=flat('coll16',(0.75,0.08,0.06),0.4)
NEWS=flat('news16',(0.78,0.77,0.72),0.9); INK=flat('ink16',(0.12,0.12,0.12),0.9); GLD16=flat('gld16',(1.0,0.72,0.2),0.18,1.0); LAPIS=flat('lap16',(0.05,0.12,0.45),0.25)
VELV=flat('velv16',(0.45,0.03,0.05),0.9); GLASS16=bpy.data.materials.new('glass16'); GLASS16.use_nodes=True; _b=GLASS16.node_tree.nodes['Principled BSDF']; _b.inputs['Alpha'].default_value=0.12; _b.inputs['Roughness'].default_value=0.05; _b.inputs['Base Color'].default_value=(0.8,0.9,1,1)
CLOTH=flat('cloth16',(0.95,0.95,0.93),0.8); STARM=emis('star16',(1,0.85,0.35),6.0); PAPR=flat('papr16',(0.95,0.92,0.82),0.85)
CONF=[emis('conf16%d'%k,c,1.5) for k,c in enumerate(((1,0.1,0.1),(1,1,1),(0.1,0.3,1),(1,0.8,0.1)))]
# ---------------- STREET (Beulah Hill, south London): road along x (y 0..8), pavement y -3.4..0, hedges, brick houses both sides, trees, parked cars
box(200,8.0,0.1,(0,4.0,-0.05),ASP16); box(200,0.25,0.15,(0,-0.05,0.02),PAV16); box(200,3.4,0.12,(0,-1.7,0.0),PAV16); box(200,0.25,0.15,(0,8.05,0.02),PAV16); box(200,3.4,0.12,(0,9.7,0.0),PAV16)
mbox([(2.0,0.1,0.01,x,4.0,0.005) for x in range(-90,91,5)],WHT16)
box(400,60,0.1,(0,-33,-0.07),GRS16); box(400,60,0.1,(0,41,-0.07),GRS16)
HG=proto([ball((0.55,0.5,0.55),(k*0.7,RO.uniform(-0.1,0.1),0.75+RO.uniform(-0.1,0.1)),(HEDG,HEDG2)[k%2],2) for k in range(4)]+[box(2.8,0.8,0.9,(1.05,0,0.45),HEDG)],'hedge16')
for x in range(-60,61,3):
    if abs(x)>0: inst(HG,(x,-3.7,0),0,1.0); inst(HG,(x,11.6,0),0,1.0)
def hsp(c):
    L=[box(8,7,5.4,(0,0,2.7),BRK16),prism(8.6,7.6,2.6,(0,0,6.7),ROOF16,math.pi/2),box(0.8,0.8,1.6,(2.4,0.6,8.2),BRK16)]
    for x in (-2.3,2.3):
        for z in (1.5,4.0): L+= [box(1.4,0.1,1.2,(x,3.52,z),GLS16),box(1.6,0.2,0.12,(x,3.55,z-0.66),WHT16),box(1.6,0.2,0.12,(x,3.55,z+0.66),WHT16),box(0.1,0.2,1.3,(x-0.75,3.55,z),WHT16),box(0.1,0.2,1.3,(x+0.75,3.55,z),WHT16),box(0.06,0.15,1.2,(x,3.56,z),WHT16)]
    L+= [box(1.0,0.12,2.0,(0,3.52,1.0),c),box(1.3,0.2,0.15,(0,3.56,2.05),WHT16),box(1.6,0.8,0.1,(0,3.9,2.4),WHT16)]
    return proto(L,'hs16')
HSP=[hsp(c) for c in (DKG,DKR,DKB)]
for k,x in enumerate(range(-56,57,10)): inst(HSP[k%3],(x,-10.0,0),0); inst(HSP[(k+1)%3],(x+5,18.0,0),math.pi)
TRP=proto([cyl(0.18,3.2,(0,0,1.6),BARK,v=8),ball((1.6,1.6,1.5),(0,0,3.8),LEAF,2),ball((1.2,1.2,1.1),(0.7,0.4,4.6),LEAF,2),ball((1.1,1.1,1.0),(-0.6,-0.3,4.4),HEDG2,2)],'tree16')
for k,x in enumerate(range(-58,59,9)): inst(TRP,(x+RO.uniform(-1,1),-6.2+RO.uniform(-0.6,0.6),0),RO.uniform(0,6),RO.uniform(0.9,1.2)); inst(TRP,(x+4+RO.uniform(-1,1),14.2,0),RO.uniform(0,6),RO.uniform(0.9,1.2))
for k in range(40): inst(TRP,(RO.uniform(-80,80),RO.uniform(24,40),0),RO.uniform(0,6),RO.uniform(1.0,1.5)); inst(TRP,(RO.uniform(-80,80),RO.uniform(-28,-16),0),RO.uniform(0,6),RO.uniform(1.0,1.5))
for x in range(-60,61,15): mbox([(0.12,0.12,4.5,x+7,-0.6,2.25),(0.9,0.12,0.12,x+7.4,-0.6,4.45)],IRN); box(0.4,0.3,0.15,(x+7.8,-0.6,4.35),HEADL)
def carp(m):
    L=[box(4.0,1.62,0.62,(0,0,0.62),m,bev=0.12),box(2.0,1.42,0.55,(-0.25,0,1.18),m,bev=0.1),box(1.3,1.44,0.42,(-0.25,0,1.2),GLS16),box(2.06,1.2,0.4,(-0.25,0,1.2),GLS16),
       box(0.12,1.7,0.14,(2.02,0,0.42),CHR16),box(0.12,1.7,0.14,(-2.02,0,0.42),CHR16),box(0.05,0.8,0.25,(2.01,0,0.7),CHR16)]
    for s in (-1,1): L+= [cyl(0.13,0.06,(2.0,s*0.58,0.75),HEADL,(0,H,0),14),cyl(0.08,0.05,(-2.0,s*0.62,0.72),REDE,(0,H,0),10)]
    for x in (-1.25,1.25):
        for s in (-1,1): L+= [cyl(0.33,0.22,(x,s*0.72,0.33),TYRE,(H,0,0),20),cyl(0.2,0.24,(x,s*0.72,0.33),CHR16,(H,0,0),16)]
    return proto(L,'car16')
CARP=[carp(m) for m in CARC]
HCAR=(0.0,1.15); inst(CARP[0],(HCAR[0],HCAR[1],0),0)
for k,x in enumerate((-30,12.5,19,-40,34)): inst(CARP[1+k%3],(x,1.15 if k%2==0 else 6.9,0),0 if k%2==0 else math.pi)
endset('st16')
# ---------------- HALL (Methodist Central Hall, Westminster) at x=200: stamp exhibition, glass cabinet, desk, later the banquet
HX=200; WIN16=emis('win16',(1,0.88,0.66),3.0)
box(34,22,0.2,(HX,0,-0.1),FLR16); box(34,0.5,11,(HX,-8.5,5.5),PLS16); box(0.5,22,11,(HX-15,0,5.5),PLS16); box(0.5,22,11,(HX+15,0,5.5),PLS16); box(34,22,0.4,(HX,0,10.5),PLS16)
for x in range(-12,13,6):
    mbox([(0.9,0.6,10,HX+x+3,-8.0,5)],TRIM); box(2.2,0.1,4.2,(HX+x,-8.22,5.6),WIN16)
    mbox([(2.6,0.3,0.25,HX+x,-8.1,3.4),(2.6,0.3,0.4,HX+x,-8.1,7.8),(0.15,0.3,4.2,HX+x-1.2,-8.1,5.6),(0.15,0.3,4.2,HX+x+1.2,-8.1,5.6),(0.08,0.15,4.2,HX+x,-8.15,5.6)],TRIM)
mbox([(34,0.3,0.6,HX,-8.0,9.6),(34,0.3,0.4,HX,-8.0,0.2)],TRIM)
for k,x in enumerate((-9,-4.5,4.5,9)):  # stamp display boards
    mbox([(2.6,0.12,1.8,HX+x,-7.6,1.9)],DKG if k%2 else DKR); mbox([(2.8,0.16,0.1,HX+x,-7.58,2.85),(2.8,0.16,0.1,HX+x,-7.58,0.95)],GLD)
    mbox([(0.3,0.03,0.36,HX+x-1.0+i*0.5,-7.52,1.35+j*0.55) for i in range(5) for j in range(3)],(CREAM,PAPR)[k%2])
for x in (-2,2): cyl(0.05,1.0,(HX+x,-5.6,0.5),GLD,v=10); cyl(0.2,0.05,(HX+x,-5.6,0.03),GLD,v=14)
box(4.0,0.06,0.06,(HX,-5.6,0.9),VELV)
mbox([(0.06,0.06,1.4,HX+sx*0.64,-3.5+sy*0.64,1.6) for sx in (-1,1) for sy in (-1,1)],GLD)
# glass cabinet with velvet stand
mbox([(1.3,1.3,0.9,HX,-3.5,0.45)],TIMD); mbox([(0.6,0.6,0.25,HX,-3.5,1.02)],VELV)
for s in (-1,1): box(0.04,1.3,1.4,(HX+s*0.64,-3.5,1.6),GLASS16); box(1.3,0.04,1.4,(HX,-3.5+s*0.64,1.6),GLASS16)
box(1.34,1.34,0.06,(HX,-3.5,2.33),TIMD)
# police desk with phone, banquet table (long, cloth, plates, glasses, chairs), flags
mbox([(2.4,1.2,0.08,HX+7,-4,0.82)]+[(0.08,0.08,0.8,HX+7+sx*1.1,-4+sy*0.5,0.4) for sx in (-1,1) for sy in (-1,1)],TIMD); mbox([(0.3,0.22,0.1,HX+6.3,-4.2,0.91),(0.32,0.08,0.06,HX+6.3,-4.2,1.0)],BLK)
TBX=HX-7; mbox([(7.0,1.5,0.08,TBX,-3,0.82)]+[(0.1,0.1,0.8,TBX+sx*3.3,-3+sy*0.6,0.4) for sx in (-1,1) for sy in (-1,1)],TIMD); box(7.2,1.7,0.3,(TBX,-3,0.72),CLOTH)
for k in range(9): x=TBX-3.0+k*0.75; cyl(0.17,0.02,(x,-2.6,0.87),WHT16,v=16); cyl(0.17,0.02,(x,-3.4,0.87),WHT16,v=16); cyl(0.04,0.18,(x+0.25,-2.45,0.96),GLASS16,v=10); cyl(0.04,0.18,(x+0.25,-3.55,0.96),GLASS16,v=10)
CHP=proto([box(0.5,0.5,0.06,(0,0,0.45),TIMD),box(0.5,0.06,0.6,(0,-0.22,0.78),TIMD)]+[box(0.05,0.05,0.45,(sx*0.21,sy*0.21,0.22),TIMD) for sx in (-1,1) for sy in (-1,1)],'chair16')
for k in range(8): inst(CHP,(TBX-2.6+k*0.75,-4.1,0),0)
def flagp():
    return proto([box(1.6,0.03,1.0,(0.8,0,0),WHT16),box(1.6,0.035,0.22,(0.8,0,0),RED),box(0.3,0.035,1.0,(0.8,0,0),RED)],'flag16')
FLGP=flagp(); FLAGS=[]
for k,x in enumerate((-4.2,-0.2,3.8)): mbox([(0.06,0.06,3.0,TBX+x,-5.2,1.5)],GLD); f=inst(FLGP,(TBX+x,-5.2,2.5),0); FLAGS.append(f)
mbox([(0.35,0.02,0.3,TBX-4+k*0.5,-6.0,3.6+0.25*math.sin(k*0.6)) for k in range(17)],RED); mbox([(0.35,0.02,0.3,TBX-3.75+k*0.5,-6.0,3.6+0.25*math.sin(k*0.6+0.3)) for k in range(16)],WHT16)
for (x,y) in ((-8,-3),(8,-3),(-8,3),(8,3)):
    bpy.ops.object.light_add(type='AREA',location=(HX+x,y,9.6)); l=bpy.context.object; l.data.shape='RECTANGLE'; l.data.size=10; l.data.size_y=7; l.data.energy=2600; l.data.color=(1,0.9,0.75)
bpy.ops.object.light_add(type='AREA',location=(HX,7.5,4.5)); l=bpy.context.object; l.rotation_euler=(1.3,0,0); l.data.size=24; l.data.energy=1600; l.data.color=(1,0.85,0.65)
endset('hall16')
# ---------------- props: the dog, trophy, newspaper bundle, leash, ransom note, sparkles, confetti, signs
def mkdog():
    DG=empty((0,0,-90)); BD=empty((0,0,0)); BD.parent=DG
    [par(o,BD) for o in [ball((0.42,0.17,0.18),(0,0,0.5),DBLK,3),ball((0.17,0.16,0.18),(0.27,0,0.47),DWHT,3),ball((0.2,0.15,0.12),(0.05,0,0.36),DWHT,2),cyl(0.1,0.05,(0.37,0,0.6),COLL,(0,1.0,0),16)]]
    HD=empty((0.4,0,0.63)); HD.parent=BD
    [par(o,HD) for o in [ball((0.15,0.13,0.13),(0.06,0,0.06),DBLK,3),ball((0.08,0.06,0.11),(0.13,0,0.1),DWHT,2),ball((0.13,0.075,0.075),(0.19,0,-0.01),DWHT,3),ball((0.035,0.04,0.032),(0.315,0,0.015),BLK,2),
        ball((0.04,0.026,0.012),(0.25,0,-0.075),PINK,2)]+[ball((0.04,0.04,0.04),(0.155,s*0.065,0.1),WHT16,2) for s in (-1,1)]+[ball((0.022,0.022,0.022),(0.186,s*0.07,0.1),BLK,2) for s in (-1,1)]
        +[cyl(0.055,0.15,(0.0,s*0.075,0.19),DBLK,(s*-0.35,-0.25,0),8,0.0) for s in (-1,1)]]
    LEG=[]
    for (x,y) in ((0.27,0.09),(0.27,-0.09),(-0.27,0.09),(-0.27,-0.09)):
        L=empty((x,y,0.44)); L.parent=BD; par(cyl(0.045,0.42,(0,0,-0.21),DBLK,v=10),L); par(ball((0.06,0.045,0.035),(0.02,0,-0.42),DWHT,2),L); LEG.append(L)
    TL=empty((-0.4,0,0.58)); TL.parent=BD; par(ball((0.2,0.055,0.055),(-0.16,0,0.07),DBLK,2),TL); par(ball((0.08,0.05,0.05),(-0.33,0,0.13),DWHT,2),TL)
    return DG,BD,HD,LEG,TL
DG,DBD,DHD,DLEG,DTL=mkdog()
def dog(p,rz,t,walk=0.0,sniff=0.0,wag=1.0,look=0.0,sit=0.0,s=1.0):
    DG.location=(p[0],p[1],p[2]+walk*0.025*abs(math.sin(t*12))+sit*0.08); DG.rotation_euler=(0,0,rz); DG.scale=(s,)*3
    DBD.rotation_euler=(0,-0.45*sit,0)
    for k,L in enumerate(DLEG): L.rotation_euler=(0,(walk*0.55*math.sin(t*12+(0 if k in (0,3) else math.pi)))+(sit*(1.4 if k>1 else 0.45)),0)
    DHD.rotation_euler=(0,sniff*(0.6+0.1*math.sin(t*34))-0.25*sit-look*0.3,0.15*math.sin(t*1.7)*(1-sniff))
    DTL.rotation_euler=(0,-0.6,wag*0.7*math.sin(t*17))
def mouth(): return DHD.matrix_world@Vector((0.33,0,-0.05))
def mktrophy():
    e=empty((0,0,-90))
    [par(o,e) for o in [cyl(0.1,0.08,(0,0,0.04),LAPIS,v=8),cyl(0.085,0.03,(0,0,0.095),GLD16,v=8),cyl(0.05,0.14,(0,0,0.18),GLD16,v=12,r2=0.03),ball((0.04,0.035,0.06),(0,0,0.28),GLD16,2),
        cyl(0.03,0.07,(0,0,0.335),GLD16,v=10),cyl(0.05,0.08,(0,0,0.4),GLD16,v=8,r2=0.085),cyl(0.086,0.012,(0,0,0.44),GLD16,v=8)]]
    for s in (-1,1): o=ball((0.03,0.075,0.12),(-0.02,s*0.06,0.33),GLD16,2); o.rotation_euler=(s*0.6,0.2,0); par(o,e)
    return e
TRO=mktrophy(); TRO2=mktrophy()
BN=empty((0,0,-90)); BNL=empty((0,-0.0,0.0)); BNL.parent=BN; BNR=empty((0,0,0)); BNR.parent=BN
par(box(0.4,0.13,0.2,(0,-0.065,0.1),NEWS,bev=0.03),BNL); par(box(0.4,0.13,0.2,(0,0.065,0.1),NEWS,bev=0.03),BNR)
par(mbox([(0.3,0.01,0.02,0,-0.132,0.05+k*0.035) for k in range(4)],INK),BNL); par(mbox([(0.3,0.01,0.02,0,0.132,0.05+k*0.035) for k in range(4)],INK),BNR)
par(ball((0.09,0.07,0.06),(0.18,0.02,0.18),NEWS,1),BNR); par(ball((0.08,0.06,0.05),(-0.17,-0.03,0.19),NEWS,1),BNL)
def bundle(p,rz=0,opn=0.0,peek=0.3,s=1.0,tro=True):
    BN.location=p; BN.rotation_euler=(0,0,rz); BN.scale=(s,)*3; BNL.rotation_euler=(-1.5*opn,0,0); BNR.rotation_euler=(1.5*opn,0,0); BNL.location=(0,-0.065*opn,0); BNR.location=(0,0.065*opn,0)
    if tro: TRO.location=(p[0],p[1],p[2]-0.36*s*(1-peek)); TRO.rotation_euler=(0,0,rz+0.4); TRO.scale=(s,)*3
LSH=box(1,0.022,0.022,(0,0,-90),COLL)
NOTE=empty((0,0,-90)); par(box(0.9,0.02,1.2,(0,0,0),PAPR),NOTE); text('PAY',(0,-0.02,0.32),0.22,DKR,NOTE); text('15,000',(0,-0.02,0.0),0.2,DKR,NOTE); text('OR ELSE',(0,-0.02,-0.3),0.14,INK,NOTE)
STP=proto([box(0.5,0.02,0.06,(0,0,0),STARM),box(0.06,0.02,0.5,(0,0,0),STARM),box(0.25,0.02,0.25,(0,0,0),STARM,(0,math.pi/4,0))],'star16'); STARS=[inst(STP,(0,0,-90)) for k in range(10)]
CFP=[proto([box(0.08,0.01,0.12,(0,0,0),m)],'cf16%d'%k) for k,m in enumerate(CONF)]; CONFS=[inst(CFP[k%4],(0,0,-90)) for k in range(60)]
GLOW=None
bpy.ops.object.light_add(type='POINT',location=(0,0,-90)); GLOW=bpy.context.object; GLOW.data.energy=0; GLOW.data.color=(1,0.8,0.4); GLOW.data.shadow_soft_size=0.2
SCAR=big('UNDER A CAR?!',0.95,RED,8.6,CREAM,RED); S66=big('LONDON 1966',0.9,NAVY,8.0,CREAM,NAVY); SSTL=big('STOLEN!',1.3,RED,7.0,CREAM,RED); SRAN=big('RANSOM NOTE',0.95,RED,8.0,CREAM,RED)
SWK=big('1 WEEK LATER',0.9,NAVY,8.0,CREAM,NAVY); SPK=big('PICKLES',1.2,GRN,7.0,CREAM,LGRN); SNEW=big('NEWSPAPER?',1.0,NAVY,7.6,CREAM,NAVY); SWC=big('THE WORLD CUP!',0.9,GRN,8.8,CREAM,LGRN)
SVIP=big('VIP GUEST',1.05,GRN,7.6,CREAM,LGRN); SCH=big('CHAMPIONS!',1.05,RED,7.8,CREAM,RED)
SG16=[SCAR,S66,SSTL,SRAN,SWK,SPK,SNEW,SWC,SVIP,SCH]
endset('pk16')
for k,n in (('dave','dave'),('bob','bob'),('grd','grd'),('f1','fan'),('f2','fan2'),('f3','fan'),('f4','fan2'),('f5','fan')): WHO[k]=n; person(k,n,(0,0,-60),0,1.9)
endset('ppl16'); PEOPLE=list(BB)
GST=('prop','people','ppl16','st16','pk16'); GHL=('prop','people','ppl16','hall16','pk16')
ROAM+= [DG,TRO,TRO2,BN,LSH,NOTE,GLOW]+STARS+CONFS+SG16
MSG=Matrix(((-1,0,0),(0,0,1),(0,1,0)))
def sgn(o,lt,s=1.0,d=5,up=0.36,x=0.0):
    s=s*d/16
    Rc=C.rotation_euler.to_matrix(); q=cl_(lt/0.3); o.location=C.location+Rc@Vector((x,d*up,-d)); o.rotation_euler=(Rc@MSG).to_euler()
    o.scale=(max(0.001,s*q*(1+0.5*math.sin(q*math.pi))),)*3
def street(t):
    use(*GST); light('gold')
def hall(t):
    use(*GHL); SUN.data.energy=0.0; BGW.inputs['Strength'].default_value=0.15; S.view_settings.exposure=0.0
def hand(key,h=1.9,side=1):
    o=BB[key]; yaw=o.rotation_euler[2]; w=h*600/1100*0.4*side; z=o.location[2]-h/2+0.36*h
    return (o.location[0]+math.cos(yaw)*w,o.location[1]+math.sin(yaw)*w,z)
def stars(c,t,n=8,r=0.35,s=1.0):
    for k in range(min(n,len(STARS))):
        q=(t*0.9+k/n)%1; a=k*2.4+t*1.5; o=STARS[k]; o.location=(c[0]+r*math.cos(a)*(0.6+q),c[1]+r*math.sin(a)*(0.6+q),c[2]+0.5*q); o.scale=(s*0.35*math.sin(q*math.pi)+0.001,)*3
        o.rotation_euler=(0,t*3+k,math.atan2(C.location[1]-o.location[1],C.location[0]-o.location[0])+math.pi/2)
def confetti(c,t,n=60):
    for k in range(n):
        o=CONFS[k]; q=(t*0.35+k*0.618)%1; o.location=(c[0]+((k*37)%60)/60*8-4+0.3*math.sin(t*2+k),c[1]+((k*17)%30)/30*4-2,c[2]+4.0-4.2*q); o.rotation_euler=(t*4+k,t*3+k*2,k)
WX0=HCAR[0]+1.25; BNP=(WX0+0.33,0.28,0.0)   # bundle just in front of the near front wheel
DGP=(BNP[0]+0.72,0.22,0.0)
def hook(t,lt):  # dog's nose in the newspaper bundle by the front wheel, gold peeking out
    bundle(BNP,0.3,0.25,0.8,1.3); dog(DGP,math.pi+0.12,t,sniff=1.0,wag=1.3); stars((BNP[0],BNP[1],0.35),t,5,0.25,0.6)
CH0=((DGP[0]+0.25,-1.1,0.42),(BNP[0]+0.4,0.3,0.44))
T=[0,2.517,8.204,12.265,15.625,19.31,24.088,28.266,33.53]
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); light('gold'); C.data.dof.use_dof=True
    if i==0: # HOOK
        street(t); q=cl_(lt/2.5); cam(mix(CH0[0],(DGP[0]+0.1,-0.95,0.45),q),CH0[1],(BNP[0]+0.3,0.3,0.3),24,5)
        hook(t,lt); sgn(SCAR,lt+0.3,0.95,d=2.0,up=0.4)
    elif i==1: # 1966 stamp exhibition: trophy in glass case, then gone
        hall(t); cam(mix((HX+3.2,3.2,2.2),(HX+1.4,0.2,1.8),e),mix((HX,-3.5,1.5),(HX,-3.5,1.35),e),(HX,-3.5,1.4),28,8)
        gone=cl_((lt-2.3)/0.35)
        if gone<1: TRO2.location=(HX,-3.5,1.15); TRO2.scale=(2.2*(1-gone)+0.001,)*3; TRO2.rotation_euler=(0,0,t*0.6)
        if 0<gone:
            for k in range(5): q=cl_((lt-2.3)/1.2); o=SMO[k]; o.location=(HX+0.2*math.sin(k*2),-3.5+0.2*math.cos(k*2),1.3+0.6*q); o.scale=((0.25+0.3*q)*(1-q)**0.5+0.001,)*3
        if lt<2.6: GLOW.location=(HX,-2.8,2.0); GLOW.data.energy=60
        P('grd',HX-2.0,-2.4,0,t,1.9,s='_shock' if lt>2.6 else '',tk=lt<2.5,amp=0.04); P('bob',HX+2.1,-2.0,0,t+0.4,1.95,s='_shock' if lt>2.9 else '',amp=0.05 if lt<3 else 0.15,f=3)
        if lt<2.4: sgn(S66,lt,1.0)
        else: sgn(SSTL,lt-2.4,1.05)
    elif i==2: # ransom note at the police desk
        hall(t); cam(mix((HX+4.0,1.6,1.9),(HX+5.6,-1.2,1.7),e),(HX+7,-4.0,1.35),(HX+7,-4.0,1.35),26,8)
        q=cl_(lt/0.5); NOTE.location=(HX+7.0,-4.05,0.86+0.85*ease(q)+0.04*math.sin(t*3)); NOTE.rotation_euler=(-0.2*(1-q),0,0.2*math.sin(t*1.1)); NOTE.scale=(0.9*q+0.001,)*3
        P('bob',HX+8.3,-4.4,0,t,1.95,tk=True,amp=0.04); P('grd',HX+5.8,-4.7,0,t,1.9,s='_shock',amp=0.04)
        sgn(SRAN,lt-0.4,1.0)
    elif i==3: # a week later: walking the dog along Beulah Hill
        street(t); x=mix((-14.0,0,0),(-8.5,0,0),e)[0]
        cam((x+1.0,2.9,1.3),(x+0.7,-1.3,0.85),(x+0.6,-1.3,0.85),26,7)
        P('dave',x,-1.7,0.06,t,1.9,amp=0.08,f=2.2); dog((x+1.6,-1.0,0.06),0.0,t,walk=1.0,wag=1.0)
        link(LSH,hand('dave',1.9,1),DHD.matrix_world@Vector((-0.02,0,-0.02)))
        if lt<1.6: sgn(SWK,lt,1.0)
        else: sgn(SPK,lt-1.6,1.1)
    elif i==4: # the dog drags you to a parked car, sniffs the wheel, pulls out a newspaper bundle
        street(t); cam(mix((WX0+3.6,-2.2,1.2),(WX0+2.6,-1.6,0.9),e),(WX0+0.6,0.1,0.45),(BNP[0],0.25,0.3),24,6)
        q=ease(cl_(lt/1.4)); dp=mix((WX0+3.2,-1.2,0.06),DGP,q); rz=math.pi+0.12+(1-q)*0.6
        if lt<2.3: dog(dp,rz,t,walk=1.0-q*0.8,sniff=cl_((lt-1.0)/0.4),wag=1.0); bundle(BNP,0.3,0.0,0.0,tro=False)
        else:
            l2=lt-2.3; b=ease(cl_(l2/0.6)); dog(mix(DGP,(DGP[0]+0.5,DGP[1]-0.5,0),b),math.pi+0.12+0.5*b,t,walk=0.3*(b<1),sniff=0.6-0.4*b,wag=1.4)
            m=mouth(); bundle((m[0],m[1],m[2]-0.12),0.3+0.5*b,0,0,tro=False)
        P('dave',WX0+3.6,-1.9,0.06,t,1.9,tk=lt>2.4,amp=0.05)
        link(LSH,hand('dave',1.9,-1),DHD.matrix_world@Vector((-0.02,0,-0.02)))
        if lt>2.3: sgn(SNEW,lt-2.3,1.0)
    elif i==5: # you rip it open: shining gold, the World Cup
        street(t); BP=(WX0+1.3,-1.0,0.06)
        cam(mix((BP[0]+0.4,-2.6,0.75),(BP[0]+0.15,-2.05,0.62),e),(BP[0],BP[1],0.42),(BP[0],BP[1],0.42),24,5)
        op=ease(cl_((lt-0.3)/0.6)); rise=ease(cl_((lt-0.8)/1.2)); bundle(BP,0.0,op,0.0,tro=False)
        TRO.location=(BP[0],BP[1],BP[2]+0.08+0.25*rise+0.02*math.sin(t*3)); TRO.rotation_euler=(0,0,t*1.2); TRO.scale=(1+0.25*rise,)*3
        if lt>0.8: GLOW.location=(BP[0],BP[1]-0.4,0.8); GLOW.data.energy=25*rise; stars((BP[0],BP[1],0.3+0.25*rise),t,10,0.35,0.8)
        P('dave',BP[0]+0.95,0.6,0.06,t,1.9,s='_shock' if lt>1.0 else '',amp=0.05 if lt<2 else 0.2,f=2.6); dog((BP[0]-0.6,-0.6,0.06),-0.6,t,sit=1.0,wag=1.6,look=0.5)
        if lt>1.2: sgn(SWC,lt-1.2,0.95,d=1.2,up=0.47)
    elif i==6: # England wins; Pickles invited to the victory banquet
        hall(t); cam(mix((TBX+3.6,3.8,2.0),(TBX+2.0,2.4,1.6),e),(TBX-0.3,-3.0,1.2),(TBX-0.6,-2.0,1.0),26,8)
        TRO2.location=(TBX,-3.05,0.88); TRO2.scale=(1.6,)*3; TRO2.rotation_euler=(0,0,t*0.5); GLOW.location=(TBX,-2.2,1.8); GLOW.data.energy=30
        dog((TBX-0.9,-2.05,0.5),-0.3,t,sit=1.0,wag=1.8,look=0.4,s=1.0)
        for k,(n,x) in enumerate((('f1',-2.6),('f2',-1.4),('dave',0.4),('f3',1.5),('f4',2.6),('bob',-3.6),('f5',3.6))): P(n,TBX+x,-4.3,0,t+0.2*k,1.9,tk=k%2==0,amp=0.25,f=2.4+0.2*k)
        for k,f in enumerate(FLAGS): f.rotation_euler=(0,0,0.2*math.sin(t*2+k))
        confetti((TBX,-3,0.6),t)
        if lt<2.0: sgn(SCH,lt,1.0)
        else: sgn(SVIP,lt-2.0,1.0)
    else: # loop: back to the dog sniffing under the car
        street(t); q=ease(cl_(lt/(T[8]-T[7])))
        cam(mix((WX0+4.5,-2.6,1.4),CH0[0],q),mix((WX0+0.8,0.2,0.4),CH0[1],q),(BNP[0]+0.3,0.3,0.3),mix((22,0,0),(24,0,0),q)[0],5)
        hook(t,lt)
        if lt>4.0: sgn(SCAR,lt-4.0,0.95,d=2.0,up=0.4)
runloop()
