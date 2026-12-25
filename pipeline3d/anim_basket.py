# THE PEACH BASKET (Springfield, Mass., Dec 1891): Naismith nailed two peach baskets to the gym balcony rail, ~10 ft up. The baskets had bottoms,
# so someone climbed a ladder to get the ball out after every score. First game ended 1-0. Later the bottoms were cut out. LOOK 5.6 (via anim_hotel -> look56.py).
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_basket')
S1=open('/home/claude/bl/anim_hotel.py').read(); exec(S1[:S1.index("T=[0,4.977")])
from mathutils import Matrix,Vector
RO=random.Random(15)
# ---------------- materials
FLR=tex('flr15','wood_planks',0.45,(1.05,0.82,0.6)); WALL15=brick('wall15',(0.85,0.62,0.52)); PLAS=tex('plas15','plastered_wall_02',0.3,(1.05,1.0,0.9))
OAK=flat('oak15',(0.42,0.24,0.11),0.6); OAKD=flat('oakd15',(0.22,0.12,0.06),0.7); WEAVE=flat('weave15',(0.78,0.58,0.32),0.85); WEAVD=flat('weavd15',(0.5,0.34,0.16),0.85)
LTH=flat('lth15',(0.45,0.22,0.08),0.45); SEAMM=flat('seam15',(0.12,0.06,0.03),0.6); CHALKB=flat('chb15',(0.06,0.16,0.1),0.85); CHALK=flat('chalk15',(0.95,0.95,0.92),0.9)
WIN15=emis('win15',(1,0.86,0.62),3.0); REDL=emis('redl15',(1,0.15,0.1),3.0); SKIN=flat('skin15',(0.93,0.93,0.9),0.6)
CRC=[flat('cr15%d'%k,c,0.8) for k,c in enumerate(((0.45,0.3,0.18),(0.15,0.15,0.18),(0.6,0.6,0.58),(0.25,0.12,0.08),(0.1,0.15,0.3),(0.5,0.1,0.08)))]
# ---------------- 1891 gym at origin: floor x +-16, y +-9; balcony 3.2 m up around all walls (inner edge x=+-12.5, y=+-6)
box(32,18,0.2,(0,0,-0.1),FLR); box(0.08,17.8,0.01,(0,0,0.005),OAKD)
box(0.6,19,10,(16.3,0,5),WALL15); box(0.6,19,10,(-16.3,0,5),WALL15); box(33,0.6,10,(0,9.3,5),WALL15); box(33,0.6,10,(0,-9.3,5),WALL15)
box(32.4,0.3,0.6,(0,-8.95,0.3),OAKD); box(0.3,18,0.6,(-15.95,0,0.3),OAKD); box(0.3,18,0.6,(15.95,0,0.3),OAKD)
for x in range(-14,15,4):  # tall windows on the back wall, recessed, upper + lower
    for z0,z1 in (((0.9,2.7),(4.6,8.0)) if x!=-2 else ((4.6,8.0),)):
        box(1.5,0.05,z1-z0,(x,-8.98,(z0+z1)/2),WIN15); mbox([(1.8,0.3,0.12,x,-8.85,z0-0.06),(1.8,0.3,0.18,x,-8.85,z1+0.09),(0.12,0.3,z1-z0,x-0.84,-8.85,(z0+z1)/2),(0.12,0.3,z1-z0,x+0.84,-8.85,(z0+z1)/2),(0.06,0.12,z1-z0,x,-8.9,(z0+z1)/2),(1.6,0.12,0.06,x,-8.9,(z0+z1)/2)],TRIM)
for y in (-4.5,0,4.5):
    for z0,z1 in ((4.6,8.0),):
        for s in (-1,1): box(0.05,1.5,z1-z0,(s*15.98,y,(z0+z1)/2),WIN15); mbox([(0.3,1.8,0.18,s*15.85,y,z1+0.09),(0.3,1.8,0.12,s*15.85,y,z0-0.06)],TRIM)
box(32.6,18.6,0.3,(0,0,9.2),OAKD)
mbox([(0.35,18,0.5,x,0,8.8) for x in range(-14,15,4)],OAK)
# balcony slabs, fascia, railing, columns
BZ=3.2
mbox([(32,3,0.3,0,s*7.5,BZ+0.15) for s in (-1,1)]+[(3.5,12,0.3,s*14.25,0,BZ+0.15) for s in (-1,1)],OAK)
mbox([(25.2,0.1,0.55,0,s*6.0,BZ+0.05) for s in (-1,1)]+[(0.1,12.2,0.55,s*12.45,0,BZ+0.05) for s in (-1,1)],OAKD)
mbox([(25.2,0.12,0.1,0,s*6.0,BZ+1.3) for s in (-1,1)]+[(0.12,12.2,0.1,s*12.45,0,BZ+1.3) for s in (-1,1)],OAKD)
mbox([(0.05,0.05,1.0,-12.4+k*0.4,s*6.0,BZ+0.8) for k in range(63) for s in (-1,1)]+[(0.05,0.05,1.0,s*12.45,-5.9+k*0.4,BZ+0.8) for k in range(30) for s in (-1,1)],OAK)
for x in range(-12,13,4):
    for s in (-1,1): cyl(0.1,BZ,(x,s*6.05,BZ/2),IRN,v=12)
for s in (-1,1):
    for y in (-6,-2,2,6): cyl(0.1,BZ,(s*12.5,y if abs(y)<6 else y*0.99,BZ/2),IRN,v=12)
# spectators along the balcony rails (rows on empties so they can bob)
CRP=[proto([cyl(0.2,0.6,(0,0,0.3),c,v=10),ball((0.16,0.16,0.17),(0,0,0.78),SKIN,2)],'crp15%d'%k) for k,c in enumerate(CRC)]
ROWS=[]
for s in (-1,1):
    e=empty((0,s*6.55,BZ+0.3)); ROWS.append(e)
    for k in range(40): x=-11.8+k*0.6+RO.uniform(-0.1,0.1); inst(RO.choice(CRP),(x,RO.uniform(-0.1,0.25)*s,0),RO.uniform(-0.3,0.3),RO.uniform(0.9,1.1),e)
    e=empty((s*13.0,0,BZ+0.3)); ROWS.append(e)
    for k in range(14): y=-5.2+k*0.8+RO.uniform(-0.1,0.1); y=y if abs(y)>0.9 else y+1.8*(1 if y>0 else -1); inst(RO.choice(CRP),(0,y,0),RO.uniform(-0.3,0.3),RO.uniform(0.9,1.1),e)
# chalkboard under the back balcony + benches + Indian clubs rack
CB=empty((-2,-8.93,0)); par(mbox([(3.4,0.06,1.7,0,0,1.85)],CHALKB),CB); par(mbox([(3.6,0.1,0.1,0,0.03,0.95),(3.6,0.1,0.1,0,0.03,2.75),(0.1,0.1,1.9,-1.75,0.03,1.85),(0.1,0.1,1.9,1.75,0.03,1.85)],OAK),CB)
par(mbox([(3.4,0.12,0.04,0,0.07,1.0)],OAKD),CB)
mbox([(4,0.4,0.08,x,-8.4,0.45) for x in (6,10)]+[(0.08,0.35,0.45,x+s*1.8,-8.4,0.22) for x in (6,10) for s in (-1,1)],OAK)
for k in range(8): cyl(0.05,0.5,(-9+k*0.25,-8.6,0.45),flat('club%d'%(k%2),((0.85,0.8,0.7),(0.3,0.15,0.08))[k%2],0.5),v=10,r2=0.09)
for (x,y) in ((-8,-3),(8,-3),(-8,3),(8,3)):
    bpy.ops.object.light_add(type='AREA',location=(x,y,8.6)); l=bpy.context.object; l.data.shape='RECTANGLE'; l.data.size=10; l.data.size_y=7; l.data.energy=2600; l.data.color=(1,0.9,0.75)
bpy.ops.object.light_add(type='AREA',location=(0,-7.5,4.5)); l=bpy.context.object; l.rotation_euler=(-1.3,0,0); l.data.size=24; l.data.energy=1500; l.data.color=(1,0.8,0.55)
endset('gym15')
# ---------------- peach baskets (open top, separate bottom that can drop), ball, ladder, props
def basketp():
    e=empty((0,0,-90))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.3,depth=0.36,vertices=28,end_fill_type='NOTHING',location=(0,0,-0.18)); o=bpy.context.object
    for v in o.data.vertices:
        if v.co.z<0: v.co.x*=0.78; v.co.y*=0.78
    m=o.modifiers.new('s','SOLIDIFY'); m.thickness=0.02; o.data.materials.append(WEAVE); par(o,e)
    for k in range(5): z=-0.03-k*0.075; r=0.3-0.066*(k*0.075+0.03)/0.36*1.0; bpy.ops.mesh.primitive_torus_add(major_radius=r+0.012,minor_radius=0.012,location=(0,0,z),major_segments=28,minor_segments=4); t=bpy.context.object; t.data.materials.append(WEAVD); par(t,e)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.305,minor_radius=0.02,location=(0,0,0),major_segments=28,minor_segments=5); t=bpy.context.object; t.data.materials.append(OAK); par(t,e)
    par(box(0.14,0.04,0.42,(-0.31,0,-0.1),OAKD),e)
    bt=empty((0,0,-90)); par(cyl(0.236,0.025,(0,0,0),WEAVD,v=28),bt)
    return e,bt
BL,BLB=basketp(); BR,BRB=basketp()
BX=-12.0; BZT=3.05; BCEN=(BX,0,BZT-0.22)
def baskets(q=1.0,bottom=1.0,drop=0.0):
    for e,b,s in ((BL,BLB,-1),(BR,BRB,1)):
        x=s*abs(BX); e.location=(x,0,BZT); e.rotation_euler=(0,0,0 if s<0 else math.pi); sc=1.3*max(0.001,q*(1+0.4*math.sin(cl_(q)*math.pi))); e.scale=(sc,)*3
        if bottom: b.location=(x,0,BZT-0.462-drop*drop*3.0); b.rotation_euler=(drop*1.2,drop*0.5,0); b.scale=(sc,)*3
BALL=empty((0,0,-90)); par(ball((0.14,0.14,0.14),(0,0,0),LTH,3),BALL)
for a in (0,H): bpy.ops.mesh.primitive_torus_add(major_radius=0.141,minor_radius=0.006,location=(0,0,0),rotation=(a,0,0),major_segments=32,minor_segments=4); t=bpy.context.object; t.data.materials.append(SEAMM); par(t,BALL)
BALL2=empty((0,0,-90)); par(ball((0.14,0.14,0.14),(0,0,0),LTH,3),BALL2)
LAD=empty((0,0,-90)); LL=3.6
par(mbox([(0.07,0.07,LL,s*0.24,0,LL/2) for s in (-1,1)],TIM),LAD); par(mbox([(0.48,0.05,0.05,0,0,0.3+k*0.3) for k in range(11)],TIM),LAD)
def ladder(base,ang,rz=0): LAD.location=base; LAD.rotation_euler=(0,ang,rz)
def ladpt(base,ang,d): return (base[0]+math.sin(ang)*d,base[1],base[2]+math.cos(ang)*d)
DIM=empty((0,0,-90)); par(box(0.06,0.06,1.0,(0,0,0.5),REDL),DIM); par(cyl(0.0,0.2,(0,0,1.0),REDL,v=12,r2=0.12),DIM)
HAM=empty((0,0,-90)); par(box(0.04,0.04,0.38,(0,0,0.19),TIMD),HAM); par(box(0.14,0.06,0.06,(0,0,0.38),IRN),HAM)
SLAD=big('LADDER?!',1.2,RED,7.6,CREAM,RED); S91=big('1891',1.3,NAVY,6.0,CREAM,NAVY); S10=big('10 FEET UP',1.0,RED,7.6,CREAM,RED); SFB=big('FIRST BASKET!',0.95,GRN,8.4,CREAM,LGRN)
SBT=big('IT HAS A BOTTOM',0.85,RED,8.8,CREAM,RED); SEV=big('EVERY SCORE!',1.0,RED,8.0,CREAM,RED); SNB=big('NO BOTTOM!',1.1,GRN,7.6,CREAM,LGRN); SPB=big('PEACH BASKETS',0.85,NAVY,8.8,CREAM,NAVY)
SG15=[SLAD,S91,S10,SFB,SBT,SEV,SNB,SPB]
CH1=empty((0,0,-90)); text('1 - 0',(0,0,0),0.62,CHALK,CH1); CH2=empty((0,0,-90)); text('1 BASKET',(0,0,0),0.34,CHALK,CH2); CH3=empty((0,0,-90)); text('1 CLIMB',(0,0,0),0.34,CHALK,CH3)
endset('bk15')
for k,n in (('nai','nai'),('jan','jan'),('p1','ply'),('p2','ply2'),('p3','ply'),('p4','ply2'),('p5','ply'),('p6','ply2')): WHO[k]=n; person(k,n,(0,0,-60),0,1.9)
endset('ppl15'); PEOPLE=list(BB)
G15=('prop','people','ppl15','gym15','bk15')
ROAM+= [BL,BLB,BR,BRB,BALL,BALL2,LAD,DIM,HAM,CH1,CH2,CH3]+SG15
MSG=Matrix(((-1,0,0),(0,0,1),(0,1,0)))
def sgn(o,lt,s=1.0,d=5,up=0.36,x=0.0):
    s=s*d/16  # sign floats in front of the camera, upper third, facing it
    Rc=C.rotation_euler.to_matrix(); q=cl_(lt/0.3); o.location=C.location+Rc@Vector((x,d*up,-d)); o.rotation_euler=(Rc@MSG).to_euler()
    o.scale=(max(0.001,s*q*(1+0.5*math.sin(q*math.pi))),)*3
def chalk(o,p,lt,s=1.0):
    q=cl_(lt/0.25); o.location=p; o.rotation_euler=(0,0,0); o.scale=(max(0.001,s*q*(1+0.3*math.sin(q*math.pi))),)*3
def gym(t,cheer=0.0):
    use(*G15); SUN.data.energy=0.0; BGW.inputs['Strength'].default_value=0.15; S.view_settings.exposure=0.0
    for k,e in enumerate(ROWS): e.location[2]=BZ+0.3+cheer*0.15*abs(math.sin(t*7+k*1.3))
def arc(p0,p1,u,h): return (p0[0]+(p1[0]-p0[0])*u,p0[1]+(p1[1]-p0[1])*u,p0[2]+(p1[2]-p0[2])*u+h*4*u*(1-u))
LB=(-10.75,-0.55,0); LA=-math.atan(1.55/3.25)   # ladder base + lean so its top rests on the fascia next to the basket
def onlad(d):  # point on the ladder, nudged toward the camera so the janitor stands in front of it
    f=ladpt(LB,LA,d); v=Vector((C.location[0]-f[0],C.location[1]-f[1],0)).normalized()*0.3; return (f[0]+v[0],f[1]+v[1],f[2])
def hookpose(t,lt):  # janitor up the ladder, arm in the basket, ball coming out
    ladder(LB,LA); f=onlad(1.6); P('jan',f[0],f[1],f[2],t,1.9,tk=True,amp=0.03,f=3)
    q=0.5+0.5*math.sin(lt*5.5); BALL.location=(BX+0.25,0.05,3.12+0.3*q); BALL.rotation_euler=(lt*3,lt*2,0)
    P('p1',-12.3,1.7,0,t,1.9,s='_shock',amp=0.04,f=3); P('p2',-12.8,-2.4,0,t,1.9,s='_shock',amp=0.04,f=3.3); P('p3',-12.4,-4.2,0,t+0.3,1.9,amp=0.05)
CH0=((-8.7,2.6,2.0),(-11.6,-0.2,2.45))
T=[0,2.08,7.66,11.84,15.72,22.32,27.22,36.03]
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); light('gold'); C.data.dof.use_dof=True; baskets()
    if i==0: # HOOK: a man up a ladder digging the ball out of a peach basket
        gym(t,0.5); q=cl_(lt/2.08)
        cam(mix(CH0[0],(-9.0,2.3,2.05),q),CH0[1],(-11.6,-0.2,2.5),27,9)
        hookpose(t,lt); sgn(SLAD,lt+0.3,0.95,up=0.42)
    elif i==1: # 1891 gym: teacher nails the two peach baskets to the balcony, 10 feet up
        gym(t,0.2)
        cam(mix((-6.6,3.0,2.5),(-9.0,1.9,2.8),e),mix((-12.4,0.2,4.1),(-12.4,0.2,4.0),e),(-12.4,0.2,3.3),26,10)
        qb=cl_((lt-2.0)/0.35); baskets(qb if qb>0 else 0.001)
        if lt<2.5: HAM.location=(BX-0.3,0.55,3.7); HAM.rotation_euler=(0,2.4+0.7*abs(math.sin(lt*9)),0)
        P('nai',-13.1,0.75,BZ+0.3,t,1.95,tk=True,amp=0.05)
        for k,(n,x,y) in enumerate((('p1',-9,-2.5),('p2',-10.5,1.5),('p3',-8,-0.5),('p4',-11.5,-3.6),('p5',-12.2,2.6))): P(n,x+0.4*math.sin(t*1.3+k),y,0,t+0.3*k,1.9,amp=0.12,f=2.6)
        if lt<2.2: sgn(S91,lt,1.1)
        elif lt<4.4: sgn(SPB,lt-2.2,1.05)
        else:
            sgn(S10,lt-4.4,1.05); q=cl_((lt-4.4)/0.6); DIM.location=(BX+0.6,0.8,0); DIM.scale=(1,1,max(0.001,q*(BZT-0.2)))
    elif i==2: # you shoot: ball arcs from mid-court into the basket, first basket ever
        gym(t,0.3+0.7*cl_((lt-2.5)*2))
        p0=(-7.2,0.6,2.05); qa=cl_((lt-0.7)/1.2)
        P('p1',-7.45,0.9,0,t,1.95,tk=lt<0.8,amp=0.05 if lt<2.4 else 0.35,f=2.4)
        if qa<1: b=arc(p0,(BX+0.05,0,BZT+0.05),qa,1.6); BALL.location=b; BALL.rotation_euler=(lt*8,0,0)
        else: BALL.location=(BX+0.05,0,2.76)
        lk=mix((-8.0,0.5,2.3),(-11.6,0,2.9),ease(cl_((lt-0.4)/1.6)))
        cam(mix((-4.6,3.4,1.8),(-7.0,2.9,2.2),e),lk,(BX,0,2.8),25,10)
        for k,(n,x,y) in enumerate((('p2',-10.0,-1.8),('p3',-9.0,1.9),('p4',-11.2,1.8),('nai',-6.0,-2.2))): P(n,x,y,0,t+0.2*k,1.9,tk=(n=='nai'),amp=0.05 if lt<2.4 else 0.3,f=2.5,s='_shock' if (lt>1.8 and lt<2.5 and n!='nai') else '')
        if lt>2.4: sgn(SFB,lt-2.4,1.0); hearts(BX+1.0,0,3.6,t,5)
    elif i==3: # it has a bottom: look over the rim at the ball stuck inside, then from below
        gym(t,0.1); BALL.location=(BX+0.04+0.03*math.sin(t*3),0.02,2.76); BALL.rotation_euler=(0.2*math.sin(t*3),0,0)
        if lt<2.1:
            cam(mix((-11.0,1.35,4.15),(-11.25,1.05,3.95),e*1.8),(BX,0,2.82),(BX,0,2.76),24,4)
            sgn(SBT,lt-0.3,0.95,d=1.6,up=0.36)
            P('p1',-10.0,-1.6,0,t,1.9,s='_shock',amp=0.04)
        else:
            l2=lt-2.1; cam(mix((-9.6,2.2,1.1),(-10.0,1.8,1.2),ease(l2/1.8)),(BX+0.5,0,2.3),(BX,0,2.8),22,9)
            P('p1',-11.0,-0.9,0,t,1.9,s='_shock',amp=0.04,f=3); P('p2',-10.4,-2.2,0,t,1.9,s='_shock',amp=0.04,f=3.2); P('p3',-11.9,-2.8,0,t,1.9,amp=0.05); P('nai',-9.2,-1.2,0,t,1.95,tk=True,amp=0.04)
    elif i==4: # somebody drags a ladder over, climbs up, fishes the ball out, every single score
        gym(t,0.2)
        cam(mix((-6.8,4.2,2.0),(-8.0,3.2,2.2),e),(-11.2,-0.2,1.95),(-11.2,-0.2,1.9),20,10)
        if lt<1.8:   # dragging: ladder tilted, sliding in from the right
            q=ease(lt/1.8); bx=mix((-5.0,0.42,0),LB,q); ladder(bx,LA*0.3-0.9*(1-q)*0.3,0); P('jan',bx[0]+0.7,0.2,0,t,1.9,tk=True,amp=0.14,f=3)
        elif lt<2.4: q=ease((lt-1.8)/0.6); ladder(LB,LA*(0.3+0.7*q)); P('jan',LB[0]+0.6,0.2,0,t,1.9,amp=0.06)
        else:
            ladder(LB,LA); q=ease(cl_((lt-2.4)/1.5)); f=onlad(1.6*q); P('jan',f[0],f[1],f[2],t,1.9,amp=0.12*(q<1),f=4)
        if lt<4.0: BALL.location=(BX+0.04,0.02,2.76)
        elif lt<4.6: q=ease((lt-4.0)/0.6); BALL.location=(BX+0.04+0.1*q,-0.12,2.76+0.5*q)
        else:
            q=cl_((lt-4.6)/0.9); BALL.location=arc((BX+0.14,0.05,3.36),(-9.6,1.8,1.4),q,0.9) if q<1 else (-9.7,1.9,1.25)
        P('p1',-9.8,2.0,0,t,1.9,amp=0.05 if lt<5.4 else 0.3,f=2.4); P('p2',-9.6,-1.8,0,t,1.9,amp=0.05); P('p4',-7.6,-0.6,0,t+0.4,1.9,amp=0.05)
        if lt>4.2: sgn(SEV,lt-4.2,1.0)
    elif i==5: # first game ends 1-0: chalkboard score, one basket, one climb
        gym(t,0.15)
        cam(mix((-0.6,-4.6,2.0),(-1.5,-5.6,1.9),e),(-2.0,-8.9,1.8),(-2.0,-8.9,1.8),22,8)
        chalk(CH1,(-2.0,-8.84,2.25),lt-1.1,1.0); chalk(CH2,(-2.0,-8.84,1.6),lt-2.6,1.0); chalk(CH3,(-2.0,-8.84,1.22),lt-3.5,1.0)
        P('nai',-4.4,-7.7,0,t,1.95,tk=True,amp=0.05); P('p1',0.6,-7.5,0,t,1.9,amp=0.25 if lt>1.2 else 0.05,f=2.4); P('p2',1.3,-6.9,0,t+0.3,1.9,amp=0.05)
    else: # years later the bottom is cut out, ball drops through; then back to the guy on the ladder (loop)
        gym(t,0.4)
        if lt<3.2:
            cam(mix((-9.3,2.7,1.6),(-9.9,2.2,1.9),ease(lt/3.2)),(BX+0.2,0,2.55),(BX,0,2.75),22,8)
            d=cl_((lt-1.6)/0.7); baskets(1.0,1,d)
            qa=cl_((lt-2.2)/0.9); BALL.location=arc((-7.5,1.2,2.0),(BX+0.04,0,2.9),qa,1.6) if qa<1 else (BX+0.04,0,2.9-min(2.75,(lt-3.1)*(lt-3.1)*20+ (lt-3.1)*3))
            if lt>1.8: sgn(SNB,lt-1.8,1.0)
            P('p2',-9.5,-1.5,0,t,1.9,amp=0.05 if lt<3 else 0.3,f=2.4); P('nai',-8.4,-0.3,0,t,1.95,amp=0.05)
            if lt<1.7: HAM.location=(BX+0.3,0.4,2.35); HAM.rotation_euler=(0.3,2.6+0.4*math.sin(lt*14),0)
        else:
            l2=lt-3.2; q=ease(cl_(l2/5.3)); cam(mix((-4.6,6.0,2.4),CH0[0],q),mix((-10.6,0.2,2.2),CH0[1],q),(-11.6,-0.2,2.5),20+7*q,9)
            hookpose(t,l2+0.0)
            if l2>4.9: sgn(SLAD,l2-4.9,0.95,up=0.42)
runloop()
