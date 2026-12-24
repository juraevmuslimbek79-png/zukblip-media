# THE OCTOPUS ON THE ICE (Detroit, April 15 1952): brothers Pete & Jerry Cusimano, storeowners in Eastern Market, threw an octopus onto the ice at Olympia Stadium:
# 8 arms = 8 playoff wins needed for the Stanley Cup. Red Wings swept 8-0. Fans still throw them (a 38-lb one in 1995); ice crew twirled them over their heads. LOOK 5.6 (via anim_hotel -> look56.py).
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_octopus')
S1=open('/home/claude/bl/anim_hotel.py').read(); exec(S1[:S1.index("T=[0,4.977")])
from mathutils import Matrix,Vector
RO=random.Random(14)
# ---------------- materials
ICE=flat('ice14',(0.62,0.68,0.76),0.1); LRED=flat('lred14',(0.7,0.04,0.05),0.4); LBLU=flat('lblu14',(0.04,0.12,0.6),0.4); BRD=flat('brd14',(0.93,0.93,0.9),0.5); KICK=flat('kick14',(0.95,0.75,0.08),0.5)
SEAT=flat('seat14',(0.32,0.06,0.06),0.7); STEP=tex('step14','concrete_floor_worn_001',0.3,(0.5,0.46,0.44)); ROOFM=flat('roof14',(0.05,0.05,0.06),0.8); WALL14=brick('wall14',(0.7,0.5,0.45))
OCM=flat('oc14',(0.45,0.03,0.16),0.3); OCM2=flat('oc14b',(0.55,0.08,0.06),0.3); EYEW=flat('eyew14',(0.97,0.97,0.95),0.2); PUP=flat('pup14',(0.02,0.02,0.03),0.1)
SILV=flat('silv14',(0.9,0.9,0.93),0.12,1.0); NET=flat('net14',(0.95,0.95,0.95),0.9); FISH=flat('fish14',(0.6,0.65,0.7),0.2,0.6); TRAY=flat('tray14',(0.92,0.95,0.98),0.15)
CRC=[flat('cr%d'%k,c,0.8) for k,c in enumerate(((0.6,0.05,0.05),(0.08,0.1,0.25),(0.15,0.15,0.16),(0.45,0.32,0.2),(0.8,0.78,0.72),(0.1,0.25,0.12),(0.55,0.45,0.1)))]
SKIN=flat('skin14',(0.93,0.93,0.9),0.6)
# ---------------- arena at origin: rink x +-30, y +-13, corner radius 8
mbox([(64,30,0.2,0,0,-0.1)],ICE)
mbox([(0.35,26,0.02,0,0,0.0)],LRED); mbox([(0.35,26,0.02,s*7.6,0,0.0) for s in (-1,1)],LBLU); mbox([(0.07,24,0.02,s*26.6,0,0.0) for s in (-1,1)],LRED)
def ring(r,loc,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=0.08,location=loc,major_segments=64,minor_segments=6); o=bpy.context.object; o.scale=(1,1,0.12); o.data.materials.append(m); return o
ring(4.5,(0,0,0.0),LBLU); [ring(4.5,(sx*20,sy*7,0.0),LRED) for sx in (-1,1) for sy in (-1,1)]
def bseg(p0,p1):
    dx,dy=p1[0]-p0[0],p1[1]-p0[1]; L_=math.hypot(dx,dy); a=math.atan2(dy,dx); m=((p0[0]+p1[0])/2,(p0[1]+p1[1])/2)
    for (w,h,z,mt) in ((0.2,1.1,0.55,BRD),(0.24,0.25,0.125,KICK),(0.3,0.07,1.13,LRED)): o=box(L_+0.04,w,h,(m[0],m[1],z),mt); o.rotation_euler=(0,0,a)
PTS=[]
for c,(cx,cy,a0) in enumerate(((22,5,0),(-22,5,90),(-22,-5,180),(22,-5,270))):
    for k in range(9): a=math.radians(a0+k*90/8); PTS.append((cx+8*math.cos(a),cy+8*math.sin(a)))
for k in range(len(PTS)): bseg(PTS[k],PTS[(k+1)%len(PTS)])
# goals
for s in (-1,1):
    x=s*26.6; [cyl(0.05,1.22,(x,q,0.61),LRED,v=8) for q in (-0.9,0.9)]; cyl(0.05,1.8,(x,0,1.22),LRED,(H,0,0),8)
    o=box(0.05,1.8,1.3,(x+s*0.45,0,0.6),NET); o.rotation_euler=(0,s*0.45,0); box(0.9,0.05,1.2,(x+s*0.4,0.92,0.6),NET); box(0.9,0.05,1.2,(x+s*0.4,-0.92,0.6),NET)
# stands with seated crowd (rows parented to empties so they can bob)
CRP=[proto([cyl(0.2,0.55,(0,0,0.28),c,v=10),ball((0.16,0.16,0.17),(0,0,0.72),SKIN,2)],'crp%d'%k) for k,c in enumerate(CRC)]
ROWS=[]
for side in (-1,1):
    for r in range(12):
        y=side*(15.0+r*1.0); zt=0.7+r*0.62; box(70,1.02,zt,(0,y,zt/2),STEP); box(70,0.45,0.25,(0,y-side*0.2,zt+0.12),SEAT)
        e=empty((0,y,zt)); ROWS.append(e)
        for k in range(78): x=-34.5+k*0.9+RO.uniform(-0.12,0.12); inst(RO.choice(CRP),(x,0,0.02),RO.uniform(-0.3,0.3)+(0 if side<0 else math.pi),RO.uniform(0.9,1.1),e)
for side in (-1,1):
    for r in range(12):
        x=side*(32.5+r*1.0); zt=0.7+r*0.62; box(1.02,30,zt,(x,0,zt/2),STEP); box(0.45,30,0.25,(x-side*0.2,0,zt+0.12),SEAT)
        e=empty((x,0,zt)); ROWS.append(e)
        for k in range(30): y=-13.5+k*0.93; inst(RO.choice(CRP),(0,y,0.02),RO.uniform(-0.3,0.3)+side*H+math.pi,RO.uniform(0.9,1.1),e)
for (sx,sy) in ((1,1),(1,-1),(-1,1),(-1,-1)): box(16,16,8.2,(sx*36,sy*21,4.1),STEP)
box(110,2,26,(0,28,13),WALL14); box(110,2,26,(0,-28,13),WALL14); box(2,60,26,(46,0,13),WALL14); box(2,60,26,(-46,0,13),WALL14)
box(110,60,0.6,(0,0,19),ROOFM)
for x in range(-40,41,10): box(0.5,58,0.9,(x,0,18.3),STL)
# hanging scoreboard + banner
SB=empty((0,0,14.5)); par(box(3,3,2.0,(0,0,0),flat('sbk14',(0.06,0.06,0.07),0.5)),SB)
par(box(3.1,3.1,0.2,(0,0,-1.1),emis('sbl14',(1,0.9,0.7),1.2)),SB)
BAN=empty((0,-26.9,13.5)); text('OLYMPIA STADIUM',(0,0,0),1.6,YE,BAN); BAN.location=(0,0,-90)
BAN2=empty((0,26.9,13.5)); text('DETROIT RED WINGS',(0,0,0),1.6,REDE,BAN2); BAN2.rotation_euler=(H,0,math.pi)
for (x,y) in ((-18,-6),(0,-6),(18,-6),(-18,6),(0,6),(18,6)):
    bpy.ops.object.light_add(type='AREA',location=(x,y,16)); l=bpy.context.object; l.data.shape='RECTANGLE'; l.data.size=14; l.data.size_y=8; l.data.energy=3200; l.data.color=(1,0.95,0.86)
SB.location=(0,0,-90)
endset('arena14')
# ---------------- Eastern Market (x=300): shop row, cobbles, fish stall
MX=300.0
COB=tex('cob14','cobblestone_floor_08',0.35,(0.75,0.7,0.65)); box(140,90,0.2,(MX,0,-0.1),COB)
SH=empty((MX,-4.5,0)); shops(SH,['FISH MARKET','POULTRY','PRODUCE'])
SH2=empty((MX+24,-6.5,0)); shops(SH2,['BAKERY','MEATS'],(2,0)); SH3=empty((MX-24,-6.5,0)); shops(SH3,['GROCER','CHEESE'],(1,2))
STALL=empty((MX,0,0)); par(mbox([(3.6,1.3,0.9,0,0,0.45)],TIMD),STALL); par(mbox([(3.4,1.1,0.12,0,0,0.96)],TRAY),STALL)
FSH=proto([ball((0.32,0.09,0.07),(0,0,0),FISH,2),cyl(0.07,0.05,(0.34,0,0),FISH,(0,H,0),3)],'fish14')
for k in range(9): inst(FSH,(MX-1.5+(k%5)*0.34,-0.2+(k//5)*0.25,1.06),RO.uniform(-0.4,0.4),1,None)
for k in range(5): o=ball((0.18,0.18,0.06),(MX+0.6+k*0.22,0.35-0.12*k,1.04),flat('crushed%d'%k,(0.9,0.93,0.96),0.3),2)
for x in (-1.7,1.7): par(cyl(0.05,2.6,(x,-0.5,1.3),TIMD,v=8),STALL)
par(mbox([(3.8,1.6,0.06,0,-0.1,2.62)],STRP[1]),STALL)
LAMPK=[]; endset('mkt14')
# ---------------- octopus rig: head + eyes + 8 NURBS arms (posed per frame)
def mkocto(s,m=OCM):
    e=empty((0,0,-90)); b=par(ball((0.42*s,0.38*s,0.52*s),(0,-0.1*s,0.58*s),m,3),e); b.rotation_euler=(-0.35,0,0)
    for sx in (-1,1): par(ball((0.12*s,)*3,(sx*0.17*s,0.24*s,0.44*s),EYEW,2),e); par(ball((0.065*s,)*3,(sx*0.17*s,0.33*s,0.45*s),PUP,2),e)
    arms=[]
    for k in range(8):
        cu=bpy.data.curves.new('arm','CURVE'); cu.dimensions='3D'; cu.bevel_depth=0.085*s; cu.bevel_resolution=3; cu.use_fill_caps=True; cu.resolution_u=8
        sp=cu.splines.new('NURBS'); sp.points.add(5); sp.order_u=4; sp.use_endpoint_u=True
        for j,p in enumerate(sp.points): p.radius=1.0-0.88*j/5; p.co=(0.2*j,0,0,1)
        o=bpy.data.objects.new('arm',cu); col.objects.link(o); cu.materials.append(m); par(o,e); arms.append(o)
    return {'e':e,'a':arms,'s':s}
def pose(O,t,spread=1.0,wig=1.0,curl=0.0,trail=0.0):
    s=O['s']
    for k,o in enumerate(O['a']):
        a=k*math.pi/4+math.pi/8
        for j,p in enumerate(o.data.splines[0].points):
            r=0.2+0.27*j*spread*(1-0.35*trail); w=math.sin(t*6+j*0.9+k*1.7)*0.07*j*wig; z=0.2-0.03*j+curl*0.04*j*j-trail*0.13*j
            if trail==0: z=max(0.06,z)
            p.co=((math.cos(a)*r-math.sin(a)*w)*s,(math.sin(a)*r+math.cos(a)*w)*s,z*s,1)
def put(O,loc,rz=None,tilt=(0,0)):
    O['e'].location=loc
    if rz is None: rz=math.atan2(C.location[1]-loc[1],C.location[0]-loc[0])-H
    O['e'].rotation_euler=(tilt[0],tilt[1],rz)
OH=mkocto(1.0); OG=mkocto(2.3,OCM2); OT=mkocto(0.8); OS=[mkocto(RO.uniform(0.6,0.95),(OCM,OCM2)[k%2]) for k in range(22)]
OCTS=[OH,OG,OT]+OS
# ---------------- props: cup, bulb, signs, numbers
CUP=empty((0,0,-90))
for r,d,z in ((0.4,0.24,0.12),(0.35,0.24,0.36),(0.3,0.24,0.6),(0.25,0.24,0.84)): par(cyl(r,d,(0,0,z),SILV,v=32),CUP)
par(cyl(0.11,0.4,(0,0,1.15),SILV,v=24),CUP); par(cyl(0.12,0.24,(0,0,1.45),SILV,v=32,r2=0.32),CUP); par(cyl(0.32,0.04,(0,0,1.58),SILV,v=32),CUP)
for r in (0.405,0.355,0.305): par(cyl(r,0.03,(0,0,{0.405:0.24,0.355:0.48,0.305:0.72}[r]),GLD,v=32),CUP)
BULB=empty((0,0,-90)); par(ball((0.24,0.24,0.3),(0,0,0.12),emis('bulb14',(1,0.88,0.35),7),3),BULB); par(cyl(0.11,0.2,(0,0,-0.22),STL,v=12),BULB)
SOCT=big('OCTOPUS?!',1.15,RED,8.6,CREAM,RED); S52=big('DETROIT 1952',0.9,NAVY,8.6,CREAM,NAVY); S8W=big('8 WINS = CUP',0.85,RED,8.6,CREAM,RED); SEM=big('EASTERN MARKET',0.72,BLK,8.2,CREAM,NAVY)
S8A=big('8 ARMS',1.3,RED,6.4,CREAM,RED); SW8=big('8 WINS',1.3,GRN,6.4,CREAM,LGRN); SL0=big('0 LOSSES',1.1,RED,7.0,CREAM,RED); SDZ=big('DOZENS!',1.2,RED,6.8,CREAM,RED); S38=big('38 POUNDS!',1.05,RED,7.6,CREAM,RED); SSW=big('SWING IT!',1.05,NAVY,7.4,CREAM,NAVY)
SG14=[SOCT,S52,S8W,SEM,S8A,SW8,SL0,SDZ,S38,SSW]
NUMS=[big(str(k+1),0.42,RED,0.75,CREAM,RED) for k in range(8)]
WINS=[big('W',0.6,GRN) for k in range(8)]
endset('oc14')
for k,n in (('h1','hock'),('h2','hock'),('h3','hockw'),('h4','hockw'),('h5','hock'),('pete','pete'),('jerry','jerry'),('crew','crew')): WHO[k]=n; person(k,n,(0,0,-60),0,1.9)
endset('ppl14'); PEOPLE=list(BB)
G14=('prop','people','ppl14','arena14','oc14'); GM=('prop','people','ppl14','mkt14','oc14')
ROAM+= [CUP,BULB]+SG14+NUMS+WINS+[O['e'] for O in OCTS]
MSG=Matrix(((-1,0,0),(0,0,1),(0,1,0)))
def sgn(o,lt,s=1.0,d=16,up=0.36,x=0.0):  # sign floats in front of the camera, upper third, facing it
    Rc=C.rotation_euler.to_matrix(); q=cl_(lt/0.3); o.location=C.location+Rc@Vector((x,d*up,-d)); o.rotation_euler=(Rc@MSG).to_euler()
    o.scale=(max(0.001,s*q*(1+0.5*math.sin(q*math.pi))),)*3
def facecam(o,p,s,lt):
    Rc=C.rotation_euler.to_matrix(); o.location=p; o.rotation_euler=(Rc@MSG).to_euler(); q=cl_(lt/0.25); o.scale=(max(0.001,s*q*(1+0.5*math.sin(q*math.pi))),)*3
def arena(t,cheer=0.0,dark=False):
    use(*G14); SUN.data.energy=0.0; BGW.inputs['Strength'].default_value=0.1; S.view_settings.exposure=0.1
    for k,e in enumerate(ROWS): e.location[2]=(0.7+(k%12)*0.62)+cheer*0.18*abs(math.sin(t*7+k*1.3))
def arc(p0,p1,u,h):  # ballistic arc
    return (p0[0]+(p1[0]-p0[0])*u,p0[1]+(p1[1]-p0[1])*u,p0[2]+(p1[2]-p0[2])*u+h*4*u*(1-u))
def skaters(t,v=1.0):
    for k,(n,y0,ph) in enumerate((('h1',-4,0),('h3',3,2.1),('h2',7,4.0),('h4',-8,5.5),('h5',1,1.0))):
        x=-24+((t*5.5*v+ph*9)%48); P(n,x,y0+1.2*math.sin(t*1.3+ph),0,t,2.1,amp=0.06,f=1.6)
T=[0,3.0,8.65,13.0,16.85,17.6,21.7,28.2,33.45]
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); light('gold'); C.data.dof.use_dof=True
    if i==0: # HOOK: octopus sliding + spinning across the ice toward camera, players in shock
        arena(t,0.4); y=-0.6+1.1*lt
        cam((0.9-0.3*e,y+3.0-0.2*e,0.85+0.15*e),(0,y-0.6,0.55),(0,y,0.5),26,9)
        put(OH,(0.15*math.sin(lt*2),y,0),rz=lt*2.2-0.6); pose(OH,t,1.15,1.4)
        sgn(SOCT,lt+0.3,0.95,d=12,up=0.42)
        P('h1',-2.4,y-3.2,0,t,2.2,s='_shock',amp=0.05,f=3); P('h3',2.2,y-4.4,0,t,2.2,s='_shock',amp=0.05,f=3.4); P('h5',-0.4,y-9,0,t,2.1,s='_shock',amp=0.04)
    elif i==1: # Detroit 1952: the rink, the Cup rises at centre ice, 8 wins needed
        arena(t,0.25); skaters(t)
        cam(mix((-14,-10,8),(-7,-5.5,2.6),e),mix((0,2,1.5),(0,0,1.6),e),(0,0,1),20,12)
        q=ease(cl_((lt-1.8)/1.2)); CUP.location=(0,0,-1.6+1.6*q); CUP.scale=(1.6,)*3; CUP.rotation_euler=(0,0,t*0.8)
        sgn(S52,lt-0.1,1.1) if lt<2.6 else sgn(S8W,lt-2.6,1.1)
        for k in range(8): facecam(WINS[k],(-2.6+k*0.75,0.6,3.6),1.0,lt-3.2-0.18*k) if lt>3.2 else None
    elif i==2: # Eastern Market store: two brothers at the fish stall, idea bulb
        use(*GM); light('gold')
        cam(mix((MX+2.6,7.2,2.2),(MX+1.1,4.9,1.85),e),(MX,-0.6,1.7),(MX,-0.8,1.3),22,8)
        put(OH,(MX+0.9,0.05,1.02),rz=0.3); pose(OH,t,0.9,0.5)
        P('pete',MX-0.9,-1.0,0,t,2.2,tk=lt<2.2,amp=0.06); P('jerry',MX+0.9,-1.2,0,t,2.2,tk=lt>2.2,amp=0.06)
        if lt>2.7: popin(BULB,(MX+0.9,-1.2,2.75+0.05*math.sin(t*6)),(lt-2.7)/0.3,1.0)
        sgn(SEM,lt-0.2,1.0,up=0.4) if lt<2.6 else None
        P('kid',MX+4.0,1.8,0,t,1.5,amp=0.2,f=3); P('lady',MX-4.2,1.2,0,t,2.0,amp=0.05)
    elif i==3: # 8 arms: top view, arms spread and numbered
        use(*GM); light('gold')
        p=(MX+0.2,0.05,1.02); cam(mix((MX+0.3,2.3,2.45),(MX+0.25,1.9,2.35),e),(p[0],p[1]-0.3,p[2]+0.2),p,20,6)
        put(OH,p,rz=0.0); pose(OH,t,1.25,0.6+0.8*cl_((lt-0.6)/0.5))
        if lt<0.9: sgn(S8A,lt,0.38,d=5,up=0.42)
        for k in range(8):
            a=k*math.pi/4+math.pi/8; ql=lt-0.9-0.27*k
            if ql>0: facecam(NUMS[k],(p[0]+math.cos(a)*0.95,p[1]+math.sin(a)*0.55,p[2]+0.45),0.3,ql)
        P('jerry',MX+0.9,-1.25,0,t,2.2,tk=True,amp=0.05)
    elif i==4: # so you throw it: from the stands across onto the ice
        arena(t,0.9)
        cam(mix((2.2,10.0,1.3),(1.8,9.0,1.5),e),mix((0,15,2.6),(-0.6,11,1.8),e),(0,14.8,2),20,10)
        P('pete',0.2,15.0,0.7,t,2.0,tk=True,amp=0.15,f=4); P('jerry',-1.4,15.1,0.7,t,2.0,s='_shock',amp=0.1,f=4)
        q=cl_(lt/0.75); put(OH,arc((0.5,14.6,2.9),(-1.5,6.5,0.0),q,2.6),rz=lt*9,tilt=(lt*6,0)); pose(OH,t,1.1,1.6,0,0.8 if q<0.95 else 0)
    elif i==5: # wins all 8, no losses: celebration with the Cup
        arena(t,1.0); p=(-1.5,6.5,0)
        cam(mix((5,12.5,1.6),(2.5,11,2.2),e),(-0.5,4.5,2.2),(-0.5,4.5,1.5),20,10)
        put(OH,p); pose(OH,t,1.15,1.0)
        P('h1',-3.2,3.6,0,t,2.2,tk=True,amp=0.4,f=2.4); P('h2',1.8,3.4,0,t+0.2,2.2,tk=True,amp=0.4,f=2.2); P('h5',0.6,1.6,0,t+0.4,2.2,amp=0.35,f=2.6)
        CUP.location=(-3.2,3.55,2.55+0.25*abs(math.sin(t*2.4*math.pi))); CUP.scale=(0.75,)*3; CUP.rotation_euler=(0,0.15*math.sin(t*5),0)
        sgn(SW8,lt-0.3,1.1) if lt<2.4 else sgn(SL0,lt-2.4,1.1)
        hearts(-0.5,3.5,3.2,t,6)
    elif i==6: # now: dozens rain down, a 38-pound giant, the ice crew swings one overhead
        arena(t,1.0)
        if lt<1.95:
            cam(mix((10,-9,3.0),(7,-6,2.4),e*3.3),(0,2,1.8),(0,2,1),20,12)
            for k,O in enumerate(OS):
                q=cl_((lt-0.08*k)/0.9); a0=(-7+k*0.65,14.5 if k%2 else -14.5,3.5); a1=(-6+(k%11)*1.2,(k%5-2)*2.2+1.5,0.0)
                if q>0: put(O,arc(a0,a1,q,4.0),rz=k+lt*4,tilt=((1-q)*lt*5,0)); pose(O,t+k,1.0,1.2,0,0.7 if q<1 else 0)
            sgn(SDZ,lt-0.3,1.1)
        elif lt<3.6:
            l2=lt-1.95; cam(mix((7,8,1.3),(5,6.4,1.8),ease(l2/1.65)),(0,0,1.6),(0,0,1.2),20,10)
            q=cl_(l2/0.5); put(OG,(0,0,4.0*(1-q*q)),tilt=(0,0)); pose(OG,t,1.1+0.15*(q>=1)*math.sin(l2*10)*cl_(1-(l2-0.5)),1.0,0,0.6 if q<1 else 0)
            for k,O in enumerate(OS[:10]): put(O,(-9+(k%11)*1.8,(k%5-2)*2.2+1.5,0)); pose(O,t+k,1.0,0.8)
            P('h1',-3.5,-1.0,0,t,2.2,s='_shock',amp=0.05); P('h4',3.2,-1.5,0,t,2.2,s='_shock',amp=0.05)
            sgn(S38,l2-0.5,1.0) if l2>0.5 else None
        else:
            l3=lt-3.6; px,py=1.0,2.0
            cam(mix((6.5,9.5,1.6),(4.2,7.6,2.0),ease(l3/2.9)),(px,py,2.2),(px,py,1.6),20,9)
            P('crew',px,py,0,t,2.2,tk=True,amp=0.12,f=3); w=l3*9.5; r=0.75
            put(OT,(px+r*math.cos(w),py+r*math.sin(w)*0.6,2.9+0.25*math.sin(w)),rz=w+H,tilt=(0.5,0)); pose(OT,t,1.2,0.6,0,1.0)
            for k,O in enumerate(OS[:8]): put(O,(-6+(k%8)*1.9,-3+(k%3)*1.3,0)); pose(O,t+k,1.0,0.8)
            sgn(SSW,l3-0.6,1.0) if l3>0.6 else None
            P('h2',-2.6,-0.5,0,t,2.1,tk=True,amp=0.3,f=2.4)
    else: # loop: something slimy flies past you in the stands -> lands on the ice -> back to the hook
        arena(t,0.7)
        if lt<2.4:
            q=cl_(lt/2.4); cam(mix((-1,12.3,1.9),(-0.9,11.9,2.0),q),mix((0.2,6,1.4),(0.3,4,0.9),q),(0.3,6,1),20,10)
            put(OH,arc((-2.5,20,4.2),(0.3,4.6,0.0),cl_(lt/2.6),1.8),rz=lt*5,tilt=(lt*3,0)); pose(OH,t,1.0,1.5,0,0.8)
            for k,(n,x) in enumerate((('pete',-3.0),('lady',2.2),('kid',-5.0),('o1',3.6))): P(n,x,15.0+0.1*k,0.7,t+0.2*k,1.6 if n=='kid' else 2.0,s='_shock' if n in('pete','kid') else '',amp=0.25,f=3)
        else:
            l2=lt-2.4; q=ease(cl_(l2/2.6))
            cam(mix((2.5,10.5,2.6),(0.9,2.4,0.85),q),mix((0,1,0.6),(0,-1.2,0.55),q),(0,-0.6,0.5),20+6*q,9)
            qa=(2.4+l2)/3.0
            if qa<1: put(OH,arc((-2.5,20,4.2),(0,-3,0.0),qa,1.8),rz=lt*5,tilt=(lt*3,0)); pose(OH,t,1.0,1.5,0,0.8)
            else: sl=l2-0.6; put(OH,(0.15*math.sin(-(2.25-sl)*2),-3+1.1*sl,0),rz=-0.6-2.2*(2.25-sl)); pose(OH,t,1.15,1.4)
            y=-0.6
            P('h1',-2.4,y-3.2,0,t,2.2,s='_shock',amp=0.05,f=3); P('h3',2.2,y-4.4,0,t,2.2,s='_shock',amp=0.05,f=3.4); P('h5',-0.4,y-9,0,t,2.1,s='_shock',amp=0.04)
            if l2>2.2: sgn(SOCT,l2-2.2,0.95,d=12,up=0.42)
runloop()
