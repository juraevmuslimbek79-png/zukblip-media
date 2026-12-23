# THE TSAR TANK (Lebedenko, Russia 1915): tricycle tank, two ~9 m (30 ft) spoked front wheels, each driven by a 240 hp Maybach engine, ~60 t.
# Clockwork wooden model shown to Nicholas II rolled over stacks of books. Test near Moscow: small rear roller stuck in soft ground, engines could not pull it out;
# left in the forest, dismantled for scrap 1923. LOOK 5.6 (via anim_hotel -> look56.py).
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_tsar')
S1=open('/home/claude/bl/anim_hotel.py').read(); exec(S1[:S1.index("T=[0,4.977")])
from mathutils import Matrix,Vector
RT=random.Random(13)
# ---------------- materials
GRS=tex('grs13','aerial_grass_rock',0.22,(0.85,1.15,0.55),0.05); MUD13=tex('mud13','brown_mud_leaves_01',0.35,(0.8,0.7,0.6))
for nd in MUD13.node_tree.nodes:
    if nd.type=='BSDF_PRINCIPLED':
        for l in list(nd.inputs['Roughness'].links): MUD13.node_tree.links.remove(l)
        nd.inputs['Roughness'].default_value=0.3
PUD13=flat('pud13',(0.04,0.03,0.02),0.03)
FLR13=tex('flr13','wood_planks',0.45,(0.85,0.62,0.42)); WAL13=tex('wal13','plastered_wall_02',0.35,(1.0,0.93,0.72)); CRP=flat('crp13',(0.11,0.006,0.01),0.95); CRB=flat('crb13',(0.9,0.68,0.2),0.5,0.4)
TOYW=flat('toyw13',(0.62,0.4,0.2),0.6); BPR=flat('bpr13',(0.05,0.16,0.42),0.8); BWH=emis('bwh13',(0.85,0.92,1.0),1.2)
BOOKC=[flat('bk13_%d'%k,c,0.7) for k,c in enumerate(((0.45,0.08,0.06),(0.06,0.2,0.12),(0.1,0.12,0.35),(0.5,0.35,0.12)))]
PAGE=flat('page13',(0.92,0.88,0.75),0.9); FIRL=[flat('firl%d'%k,c,0.8) for k,c in enumerate(((0.05,0.2,0.08),(0.08,0.27,0.1)))]; BARK13=flat('bark13',(0.25,0.16,0.09),0.9)
SMK=flat('smk13',(0.35,0.34,0.33),1.0); COIN=flat('coin13',(0.95,0.7,0.15),0.25,1.0)
# tank paint that turns to rust: Mix shader between olive paint and the rusty_metal_02 texture, factor in node 'rustf'
TKM=tex('tkm13','rusty_metal_02',0.5,(0.95,0.8,0.7))
def _rustmix(m):
    nt=m.node_tree; N=nt.nodes; out=N['Material Output']; rb=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]
    pb=N.new('ShaderNodeBsdfPrincipled'); pb.inputs['Base Color'].default_value=(0.16,0.19,0.12,1); pb.inputs['Roughness'].default_value=0.5; pb.inputs['Metallic'].default_value=0.35
    nl=[l for l in nt.links if l.from_node.type=='NORMAL_MAP']
    if nl: nt.links.new(nl[0].from_node.outputs['Normal'],pb.inputs['Normal'])
    mx=N.new('ShaderNodeMixShader'); v=N.new('ShaderNodeValue'); v.name='rustf'; v.outputs[0].default_value=0.0
    nt.links.new(v.outputs[0],mx.inputs[0]); nt.links.new(pb.outputs[0],mx.inputs[1]); nt.links.new(rb.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs['Surface'])
_rustmix(TKM)
def rust(f): TKM.node_tree.nodes['rustf'].outputs[0].default_value=f
DKM=flat('dkm13',(0.04,0.045,0.04),0.45,0.6); BRS=flat('brs13',(0.75,0.55,0.2),0.3,0.9)
def ring(Ri,Ro,w,m,n=64):
    v=[];f=[]
    for k in range(n):
        a=k*2*math.pi/n; c,sn=math.cos(a),math.sin(a)
        for x,r in ((-w/2,Ri),(w/2,Ri),(w/2,Ro),(-w/2,Ro)): v.append((x,r*c,r*sn))
    for k in range(n):
        b=4*k; b2=4*((k+1)%n)
        for j in range(4): f.append((b+j,b+(j+1)%4,b2+(j+1)%4,b2+j))
    me=bpy.data.meshes.new('ring'); me.from_pydata(v,[],f); me.materials.append(m); o=bpy.data.objects.new('ring',me); col.objects.link(o); return o
# ---------------- the tank (origin at front axle hub; forward = +y)
def tank(M,DK):
    root=empty(); W=[]
    for s in (-1,1):
        w=empty((s*5.6,0,0)); w.parent=root; R_=4.45
        par(ring(R_-0.3,R_,0.8,M),w); par(ring(R_-0.55,R_-0.3,0.3,DK),w)
        for k in range(32):
            a=k*2*math.pi/32
            if k%2==0: c=box(0.82,0.16,0.12,(0,(R_+0.18)*math.cos(a),(R_+0.18)*math.sin(a)),DK); c.rotation_euler=(a+math.pi/2,0,0); par(c,w)  # grip cleats
        for k in range(12):
            a=k*math.pi/6; o=box(0.2,0.26,R_-0.5,(0,(R_/2)*math.cos(a),(R_/2)*math.sin(a)),DK); o.rotation_euler=(a-math.pi/2,0,0); par(o,w)
        par(cyl(0.7,1.1,(0,0,0),M,(0,H,0),20),w); par(cyl(0.35,1.4,(0,0,0),DK,(0,H,0),14),w); W.append(w)
    # axle hull between the wheels, riveted bands
    par(mbox([(9.6,2.2,2.0,0,0,0)],M),root); par(mbox([(9.7,2.3,0.12,0,0,z) for z in (-0.85,0.85)]+[(0.12,2.3,2.0,x,0,0) for x in (-3.6,-1.2,1.2,3.6)],DK),root)
    par(mbox([(0.09,0.05,0.09,x,1.13,z) for x in [-4.6+k*0.4 for k in range(24)] for z in (-0.6,0.6)],BRS),root)
    # upper cabin + turret with gun (at ~8 m)
    par(mbox([(3.0,3.0,2.0,0,0,2.0),(2.2,2.2,0.12,0,0,3.05)],M),root); par(cyl(1.1,1.0,(0,0,3.6),M,v=20),root); par(cyl(1.25,0.15,(0,0,4.15),DK,v=20),root)
    par(cyl(0.16,2.4,(0,1.9,3.6),DK,(H,0,0),12),root); par(mbox([(0.5,0.08,0.3,x,1.53,2.2) for x in (-0.8,0.8)],BRS),root)
    # side gun sponsons
    for s in (-1,1): par(mbox([(1.2,1.4,1.2,s*4.2,0.9,-1.4)],M),root); par(cyl(0.11,1.6,(s*4.2,2.2,-1.4),DK,(H,0,0),10),root)
    # engine boxes on the axle (one per wheel) with exhaust stacks
    EX=[]
    for s in (-1,1): par(mbox([(1.5,2.0,1.3,s*2.6,-1.4,1.55)],M),root); par(mbox([(1.55,0.08,0.9,s*2.6,-2.42,1.55)],DK),root); par(cyl(0.12,1.6,(s*2.6,-1.9,2.9),DK,v=10),root); EX.append((s*2.6,-1.9,3.7))
    # tail boom truss down to the small rear roller
    tl=empty((0,-13.5,-3.75)); tl.parent=root
    for s in (-1,1):
        o=cyl(0.2,14.1,(s*0.9,-6.75,-1.875),M,(0,0,0),10); o.rotation_euler=(math.atan2(13.5,-3.75),0,0); par(o,root)
    for k in range(1,6): y=-13.5*k/6; z=-3.75*k/6; par(mbox([(2.0,0.18,0.18,0,y,z)],DK),root); par(mbox([(0.12,0.12,1.2,0,y,z+0.6)],DK),root)
    par(mbox([(2.2,0.4,0.6,0,0,0.6)],M),tl); RR_=par(cyl(0.75,2.4,(0,0,0),DK,(0,H,0),18),tl); par(mbox([(0.15,1.0,1.0,s*1.3,0,0.4) for s in (-1,1)],M),tl)
    return root,W,tl,EX
TANK,TW,TTL,TEX=tank(TKM,DKM)
endset('tank')
TOY,TOYW_,TOYTL,_=tank(TOYW,flat('toyd13',(0.35,0.2,0.1),0.6)); TOY.scale=(0.045,)*3
endset('toy')
# ---------------- field + forest (set 'fld')
def fz(x,y):
    z=0.12*NZ.noise((x*0.06,y*0.06,1.3))+0.04*NZ.noise((x*0.4,y*0.4,4))
    if abs(x)<11 and -28<y<14: z-=0.16+0.05*NZ.noise((x*0.8,y*0.8,8))
    for c in (-5.6,0,5.6):
        d=abs(x-c); z-=0.1*math.exp(-(d/0.5)**2)*(1 if -28<y<14 else 0)
    return z
grid(rng(-120,-20,40)+rng(-20,20,150)+rng(20,120,40),rng(-140,-40,30)+rng(-40,30,220)+rng(30,120,30),fz,[GRS,MUD13],lambda h:1 if h<-0.12 else 0,'fld13')
mbox([(22,40,0.02,0,-7,-0.32)],PUD13)
def firp(i):
    o=[cyl(0.25,2.4,(0,0,1.2),BARK13,v=8)]
    for j in range(5): o.append(cyl(2.3-j*0.4,2.4,(0,0,2.6+j*1.35),FIRL[(i+j)%2],v=12,r2=0.08))
    return o
FIRP=[proto(firp(i),'fir13_%d'%i) for i in range(2)]
for k in range(900):
    x=RT.uniform(-150,150); y=RT.uniform(-160,60)
    if (abs(x)<34 and -50<y<40) : continue
    inst(RT.choice(FIRP),(x,y,fz(x,y)-0.2),RT.uniform(0,6),RT.uniform(0.9,1.8))
TFP=proto([cyl(0.03,0.5,(math.cos(a)*0.1,math.sin(a)*0.1,0.25),FIRL[k%2],(0.3*math.sin(a),0.3*math.cos(a),0),3) for k,a in enumerate([j*0.9 for j in range(7)])],'tf13')
for k in range(700):
    x=RT.uniform(-34,34); y=RT.uniform(-50,40)
    if abs(x)<11 and -28<y<14: continue
    inst(TFP,(x,y,fz(x,y)),RT.uniform(0,6),RT.uniform(0.45,0.8))
# a 3-storey brick building next to the tank for scale (hook)
B13=empty(); building(B13,0,1,'3 STORIES',9.3)
SMO13=[ball((0.6,0.6,0.6),(0,0,-90),SMK,2) for k in range(14)]
MUDS=[ball((0.25,0.25,0.18),(0,0,-90),MUD13,2) for k in range(16)]
ROPE13=flat('rope13',(0.8,0.7,0.5),0.9); RP=[box(0.08,1,0.08,(0,0,-90),ROPE13) for k in range(2)]
SCR=[box(RT.uniform(0.6,1.4),RT.uniform(0.6,1.4),0.15,(0,0,-90),TKM) for k in range(14)]  # scrap plates
endset('fld')
# ---------------- Moscow street with a blueprint board (set 'str')
mudstreet(); SH13=empty((0,-4,0)); shops(SH13,('TEA HOUSE','BAKERY','BOOKS'))
BP=empty(); par(mbox([(4.4,0.1,3.0,0,0,2.6)],BPR),BP); par(mbox([(0.12,0.12,2.6,s*1.9,0.1,1.1) for s in (-1,1)],TIMD),BP); par(mbox([(4.6,0.14,0.14,0,0.02,z) for z in (1.05,4.15)],TIMD),BP)
BPW=empty((-0.8,0.08,2.8)); BPW.parent=BP
for k in range(24): a=k*math.pi/12; o=box(0.04,0.22,0.03,(0,1.05*math.cos(a),1.05*math.sin(a)),BWH); o.rotation_euler=(a+math.pi/2,0,0); par(o,BPW)
for k in range(8): a=k*math.pi/4; o=box(0.03,0.02,1.0,(0,0.5*math.cos(a),0.5*math.sin(a)),BWH); o.rotation_euler=(a-math.pi/2,0,0); par(o,BPW)
BPW.rotation_euler=(0,0,H); par(mbox([(2.3,0.02,0.05,0.55,0.09,2.35),(0.05,0.02,0.9,1.0,0.09,2.75),(1.5,0.02,0.05,0.25,0.09,3.2)],BWH),BP); par(cyl(0.18,0.03,(1.65,0.09,2.25),BWH,(H,0,0),12),BP)
endset('str')
# ---------------- palace room (set 'pal')
RM=empty()
par(mbox([(16,14,0.1,0,0,-0.05)],FLR13),RM); par(mbox([(16.4,14.4,0.2,0,0,7.1)],WAL13),RM); par(mbox([(16,0.4,7,0,-7,3.5),(0.4,14,7,-8,0,3.5),(0.4,14,7,8,0,3.5)],WAL13),RM)
par(mbox([(16,0.5,0.35,0,-6.8,6.9),(16,0.45,0.3,0,-6.8,0.15),(0.45,14,0.3,-7.8,0,0.15),(0.45,14,0.3,7.8,0,0.15),(0.5,14,0.35,-7.8,0,6.9),(0.5,14,0.35,7.8,0,6.9)],CRB),RM)
for x in (-4.5,0,4.5): par(mbox([(2.0,0.1,4.0,x,-6.78,3.6)],emis('win13',(1.0,0.95,0.85),2.5)),RM); par(mbox([(2.3,0.2,0.2,x,-6.72,z) for z in (1.55,5.65)]+[(0.2,0.2,4.3,x+s*1.1,-6.72,3.6) for s in (-1,1)]+[(0.08,0.15,4.0,x,-6.7,3.6),(2.0,0.15,0.08,x,-6.7,3.6)],CRB),RM)
for x in (-6.4,-2.25,2.25,6.4): par(mbox([(0.6,0.5,6.6,x,-6.6,3.3)],CRP if False else WAL13),RM); par(mbox([(0.7,0.6,0.3,x,-6.6,0.15),(0.7,0.6,0.3,x,-6.6,6.6)],CRB),RM)
for y in (-3,2): par(mbox([(0.15,1.8,2.2,-7.7,y,3.8)],CRB),RM); par(mbox([(0.1,1.5,1.9,-7.62,y,3.8)],BOOKC[1 if y<0 else 2]),RM)
par(mbox([(6,9,0.03,0,0.5,0.015)],CRP),RM); par(mbox([(6.2,0.2,0.035,0,s*4.6+0.5,0.018) for s in (-1,1)]+[(0.2,9.2,0.035,s*3.1,0.5,0.018) for s in (-1,1)],CRB),RM)
STK=[]
for k,(y,n) in enumerate(((1.2,2),(-0.4,3),(-2.0,2))):
    for j in range(n): c=BOOKC[(k+j)%4]; STK.append(par(mbox([(0.9,0.62,0.11,0,y,0.06+j*0.115)],c),RM)); par(mbox([(0.86,0.58,0.09,0.03,y,0.06+j*0.115)],PAGE),RM)
par(mbox([(2.4,1.2,0.12,4.6,-3.8,1.4)]+[(0.12,0.12,1.35,4.6+a,-3.8+b,0.68) for a in (-1.1,1.1) for b in (-0.5,0.5)],TIMD),RM); par(mbox([(0.5,0.4,0.03,4.2,-3.7,1.48),(0.4,0.3,0.03,4.9,-3.9,1.48)],PAGE),RM)
CH13=empty((0,0,6.2)); par(mbox([(0.05,0.05,1.2,0,0,0.6)],CRB),CH13); par(cyl(0.9,0.1,(0,0,0),CRB,v=24),CH13); [par(ball((0.1,0.1,0.16),(0.85*math.cos(k*0.785),0.85*math.sin(k*0.785),0.15),emis('cnd13',(1,0.8,0.4),6),1),CH13) for k in range(8)]; CH13.parent=RM
for (x,y) in ((-3,0),(3,1)): bpy.ops.object.light_add(type='POINT',location=(x,y,5)); bpy.context.object.data.energy=1600; bpy.context.object.data.color=(1,0.85,0.6)
COINS=[cyl(0.22,0.05,(0,0,-90),COIN,(H,0,0),16) for k in range(12)]
endset('pal')
# ---------------- people
for key,img_,h in (('tz','tsar',2.0),('lb','inv',2.0),('s1','rsol',2.0),('s2','rsol',2.0),('s3','rsol',2.0),('gn','general',2.0)): WHO[key]=img_; person(key,img_,(0,0,-60),0,h)
endset('ppl13'); PEOPLE=list(BB)
# ---------------- signs
SG13=[big('30 FEET!',1.3,YE),big('1915',1.8,YE),big('RUSSIA',1.0,BLK,5.4,CREAM,RED),big('LEBEDENKO',0.7,BLK,5.6,PINE,WOOD),big('BUILD IT!',0.9,GRN,5.4,CREAM,LGRN),
      big('240 HP',1.3,YE),big('x 2',1.3,YE),big('60 TONS',1.4,YE),big('TEST DAY',0.85,BLK,5.4,CREAM,NAVY),big('STUCK!',1.3,RED,5.0,CREAM,RED),big('8 YEARS',1.4,YE),big('1923',1.8,YE),big('SCRAPPED',0.8,RED,5.6,CREAM,RED),big('TSAR TANK',0.85,BLK,5.6,PINE,WOOD)]
(S30,S1915,SRUS,SLEB,SBLD,S240,SX2,S60,STEST,SSTK,S8Y,S1923,SSCR,STT)=SG13
for e_ in SG13:
    for o_ in e_.children_recursive: o_.visible_shadow=False
endset('sg13')
ROAM+=[TANK,TOY,B13,BP]+SG13+SMO13+MUDS+RP+SCR+COINS
G13=('people','ppl13','sg13')
MSG=Matrix(((-1,0,0),(0,0,1),(0,1,0)))
def sgn(o,lt,s=1.0,d=16,up=0.36,x=0.0):  # sign floats in front of the camera, upper third, facing it
    Rc=C.rotation_euler.to_matrix(); q=cl_(lt/0.3); o.location=C.location+Rc@Vector((x,d*up,-d)); o.rotation_euler=(Rc@MSG).to_euler()
    o.scale=(max(0.001,s*q*(1+0.5*math.sin(q*math.pi))),)*3
def tk(x,y,z=4.45,dist=0.0,pitch=0.0,rz=0.0,rear=0.0,shake=0.0,t=0.0):
    TANK.location=(x,y,z+shake*0.04*math.sin(t*29)); TANK.rotation_euler=(pitch,shake*0.006*math.sin(t*21),rz); TANK.scale=(1,1,1)
    for w in TW: w.rotation_euler=(-dist/4.45,0,0)
    bpy.context.view_layer.update()
def toy(x,y,z,dist):
    TOY.location=(x,y,z); TOY.scale=(0.045,)*3
    for w in TOYW_: w.rotation_euler=(-dist/(4.45*0.045),0,0)
def smoke13(pts,t,k0=0,n=7,up=3.0,s=1.0):
    for k in range(n):
        q=(t*0.7+k/n)%1; p=pts[k%len(pts)]; o=SMO13[k0+k]
        w=TANK.matrix_world@Vector(p); o.location=(w[0]+1.5*q,w[1]-1.0*q,w[2]+up*q); o.scale=(s*(0.4+1.6*q)*(1-0.5*q)+0.001,)*3
def splash(x,y,z,t,n=16,s=1.0):
    for k in range(n):
        q=(t*1.4+k/n)%1; a=k*2.4; o=MUDS[k]; o.location=(x+math.cos(a)*1.2*q*s,y+math.sin(a)*1.2*q*s,z+2.2*s*q*(1-q)); o.scale=((1-q)*s+0.001,)*3
def soldiers(xy,t,talk=(),sh=(),h=2.0,amp=0.07):
    for k,(n,x,y) in enumerate(xy): P(n,x,y,fz(x,y),t+0.2*k,h,tk=n in talk,s='_shock' if n in sh else '',amp=amp,f=2.4)
T=[0,4.65,9.644,14.766,18.571,25.296,29.63,34.019,39.13,48.2]
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); light('gold'); rust(0.0); C.data.dof.use_dof=True
    if i==0: # hook: giant wheels roll past a 3-storey building
        use('fld','tank',*G13); y=-14+2.2*lt; tk(0,y,dist=y,shake=0.5,t=t); B13.location=(-9,-17,0); B13.rotation_euler=(0,0,-H)
        smoke13(TEX,t)
        cam(mix((24,y+4,1.2),(19,y+2,1.8),e),mix((0,y-4,6.0),(-2,y-5,6.8),e),(5,y,4.5),20,14)
        sgn(S30,lt-0.6,1.5)
        P('s1',9.5,y+5,fz(8.5,y+9),t,2.0,s='_shock',amp=0.1,f=3)
    elif i==1: # Moscow 1915, inventor with his blueprint
        use('str','people','ppl13','sg13'); BP.location=(1.6,4.2,0.02); BPW.rotation_euler=(t*0.9,0,H)
        cam(mix((-5.5,16,2.2),(-3.2,12.5,2.6),e),mix((0.5,3.5,2.6),(1.0,3.8,2.8),e),(0,4.6,2),22,9)
        P('lb',-1.6,5.2,0.05,t,2.0,tk=True,amp=0.06)
        sgn(S1915,lt-0.2,1.6) if lt<1.7 else (sgn(SRUS,lt-1.7,1.2) if lt<3.0 else sgn(SLEB,lt-3.0,1.2))
    elif i==2: # palace: wooden clockwork model climbs over stacks of books
        use('pal','toy',*G13); RM.location=(0,0,0)
        yy=3.6-6.4*cl_(lt/4.8); z=0.0
        for yc,n in ((1.2,2),(-0.4,3),(-2.0,2)):
            d=abs(yy-yc); hgt=n*0.115+0.005
            if d<0.7: z=max(z,hgt*ease(cl_((0.7-d)/0.3)))
        toy(0,yy,0.2+z,yy*-1)
        cam(mix((1.7,yy+1.8,0.65),(1.4,yy+1.4,0.55),e),(0,yy-3.0,0.55),(0,yy,0.3),24,4)
        P('tz',-1.5,-4.4,0,t,2.0,s='_shock' if lt>2.5 else '',amp=0.05); P('lb',1.5,-4.8,0,t,2.0,tk=lt<2.5,amp=0.06)
    elif i==3: # the tsar loves it: coins fly, BUILD IT!
        use('pal','toy',*G13); toy(0,-2.8,0.2,0)
        cam(mix((0.5,7.5,1.6),(0.3,5.8,1.4),e),(0,-1,1.15),(0,0,1.2),26,6)
        P('tz',-1.0,0.0,0,t,2.0,tk=True,amp=0.08,f=3); P('lb',1.2,0.2,0,t,2.0,amp=0.12,f=3)
        for k,o in enumerate(COINS): q=cl_((lt-0.4-0.12*k)/1.2); o.location=(1.2+(k%4-1.5)*0.35*q,0.2+0.3*q,1.0+3.0*q*(1-q)*2+0.0); o.rotation_euler=(H,0,lt*6+k); o.scale=(1,1,1) if 0<q<1 else (0.001,)*3
        sgn(SBLD,lt-0.6,1.2)
    elif i==4: # the machine: two 30-ft wheels, one 240 hp engine each
        use('fld','tank',*G13); y=-6+0.9*lt; tk(0,y,dist=y,shake=0.5,t=t); smoke13(TEX,t)
        a=1.45-0.6*e; cam((0+17*math.sin(a),y+17*math.cos(a),1.0+2.5*e),(0,y,5.5),(0,y,4.5),18,14)
        sgn(STT,lt-0.3,1.2) if lt<2.6 else (sgn(S240,lt-2.6,1.4) if lt<4.6 else sgn(SX2,lt-4.6,1.4))
        P('s2',6.5,y+5.5,fz(6.5,y+5.5),t,2.0,amp=0.08)
    elif i==5: # 60 tons rolls onto the test field
        use('fld','tank',*G13); y=-12+2.0*lt; tk(0,y,dist=y,shake=0.6,t=t); smoke13(TEX,t)
        cam(mix((32,y+12,6),(27,y+16,4.5),e),(0,y-2,4),(0,y,4),20,14)
        sgn(S60,lt-0.3,1.4) if lt<2.3 else sgn(STEST,lt-2.3,1.2)
        soldiers((('s1',14,y+5),('s2',16,y+7),('gn',13,y+9)),t,talk=('gn',))
    elif i==6: # the small rear roller sinks, the tail drops into the mud
        use('fld','tank',*G13); q=ease(cl_((lt-0.5)/2.0)); y=-4+1.2*cl_(lt/0.6); tk(0,y,4.45-0.35*q,dist=y,pitch=-0.09*q,shake=1.0,t=t); smoke13(TEX,t)
        rp=TTL.matrix_world.translation; splash(rp[0],rp[1],0.0,t,s=1.0 if q>0.05 else 0.001)
        cam(mix((10,-26,1.5),(8,-23,1.0),e),mix((0,-17,1.5),(0,-17.5,0.8),e),(0,-17.5,0.8),20,8)
        sgn(SSTK,lt-1.8,1.4) if lt>1.8 else None
        P('s3',-4.5,-21,fz(-4.5,-21),t,2.0,s='_shock',amp=0.12,f=3)
    elif i==7: # engines roar, wheels spin, rope crew pulls, then they give up and walk off
        use('fld','tank',*G13); tk(0,-4,4.1,dist=-4+lt*3.0,pitch=-0.09,shake=1.5,t=t); smoke13(TEX,t,n=10,up=4.0,s=1.4)
        splash(5.6,1.0,0.0,t,s=0.8)
        cam(mix((-22,16,3),(-18,22,6),e),(0,-4,4),(0,-4,4),20,14)
        give=cl_((lt-2.8)/2.0)
        for k,(n,x) in enumerate((('s1',-2.2),('s2',0),('s3',2.2))):
            yy=12+1.5*k*0+0.3*math.sin(t*6+k) if give<=0 else 12+9*give
            P(n,x,yy,fz(x,yy),t+0.2*k,2.0,s='_shock' if give<=0 else '',amp=0.1,f=3)
        for k,o in enumerate(RP): o.location=(-1.1+2.2*k,7.5,1.3) if give<=0 else (0,0,-90); o.scale=(1,8,1); o.rotation_euler=(0.28,0,0)
        P('gn',-6,11,fz(-6,11),t,2.0,tk=True,amp=0.07)
    else: # eight years of rust in the forest, then scrapped in 1923
        use('fld','tank',*G13); light('sunset') if lt>4.0 else None; rq=cl_(lt/3.5); rust(rq); tk(0,-4,4.1,dist=-4,pitch=-0.09)
        sc=ease(cl_((lt-5.2)/2.2))
        cam(mix((25,4,5),(20,8,8),e),(0,-5,4.0),(0,-4,4),20,14)
        if sc>0:
            TANK.location=(0,-4,4.1-4.6*sc); TANK.scale=(1,1,max(0.05,1-0.9*sc))
            for k,o in enumerate(SCR): q=cl_(sc*2-k*0.08); o.location=(-6+(k%7)*2,-6+(k//7)*3.5+2*q,0.1); o.rotation_euler=(0,0,k*0.7); o.scale=(q+0.001,q+0.001,1)
        sgn(S8Y,lt-0.4,1.4) if lt<3.0 else (sgn(S1923,lt-3.0,1.6) if lt<5.2 else sgn(SSCR,lt-5.2,1.2))
        if lt>6.9: P('gn',11,2,fz(11,2),t,2.0,tk=True,amp=0.07); P('s1',12,4.5,fz(12,4.5),t,2.0,amp=0.1)
runloop()
