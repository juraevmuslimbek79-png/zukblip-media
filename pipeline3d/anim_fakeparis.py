# FAKE PARIS (1918): France builds a decoy Paris of wood, canvas and lights 15 miles north to fool night bombers (Jacopozzi). LOOK 5.6.
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_fakeparis')
S0=open('/home/claude/bl/anim_raise.py').read(); exec(S0[:S0.rindex("exec(SP[SP.index(")])
exec(open('/home/claude/bl/look56.py').read())
RR=random.Random(11)
# ---------------- materials
FGR=tex('fgr','aerial_grass_rock',0.16,(0.85,1.25,0.5),0.05); COB=tex('cob5','cobblestone_floor_08',0.35,(0.9,0.88,0.85)); DIRT=tex('dirt5','forest_ground_04',0.3,(1.1,0.95,0.8))
PLAS=tex('plas5','plastered_wall_02',0.3,(1.0,0.95,0.85)); ROOFT=tex('rooft5','roof_tiles_14',0.35,(0.75,0.8,0.9))
CANV=flat('canv5',(0.78,0.72,0.58),0.95); PLN_M=flat('plnm',(0.32,0.34,0.24),0.6); PLN_D=flat('plnd',(0.12,0.12,0.1),0.5); LEAF5=[flat('lf5%d'%k,c,0.85) for k,c in enumerate(((0.06,0.2,0.05),(0.1,0.27,0.06),(0.05,0.15,0.06)))]
WP=[emis('wp%d'%k,(1,0.62,0.28),2.4) for k in range(3)]; WF=emis('wf5',(1,0.62,0.28),2.4); FROOF=emis('froof',(1,0.78,0.42),1.6); BON_M=emis('bon',(1,0.9,0.55),6); BRED=emis('bred',(1,0.1,0.05),6)
MOON=emis('moon5',(0.85,0.9,1.0),4)
def setE(m,s): [nd.inputs['Strength'].__setattr__('default_value',s) for nd in m.node_tree.nodes if nd.type=='EMISSION']
# ---------------- countryside (all exteriors)
def fz(x,y):
    r=math.hypot(x,y+10); return 0.15*NZ.noise((x*0.08,y*0.08,1))+ease_((r-60)/120)*(14*max(0,0.4+NZ.noise((x*0.012,y*0.012,3))))
grid(rng(-260,260,130),rng(-320,120,120),fz,[FGR],None,'fr5')
TRP=[proto([cyl(0.22,3.0,(0,0,1.5),TIMD,v=8)]+[ball((1.1+0.3*j%2,1.1,2.2-0.3*j),(0.25*math.sin(j*2.1+i),0.25*math.cos(j*1.7+i),3.4+1.0*j),LEAF5[(i+j)%3],2) for j in range(3)],'tr5%d'%i) for i in range(3)]
for k in range(140):
    x=RR.uniform(-160,160); y=RR.uniform(-260,60)
    if abs(x)<45 and -40<y<25: continue
    inst(TRP[k%3],(x,y,fz(x,y)-0.1),RR.uniform(0,6),RR.uniform(0.9,1.6))
for k in range(26): x=-60+k*4.6; inst(TRP[k%3],(x,-46,fz(x,-46)),k,1.3)  # poplar line behind the towns
mbox([(1,1,1,0,0,-80)],TIMD); MOONO=ball((5,5,5),(-120,-300,140),MOON,3)
endset('fr')
# ---------------- real Paris: cobbled street, two rows of lit shops, lamps, the tower
grid(rng(-45,45,70),rng(-30,20,40),lambda x,y:0.03*NZ.noise((x*0.5,y*0.5,4)),[COB],None,'cob5')
NAMES=(('CAFE','BOULANGERIE','TABAC','LIBRAIRIE','HOTEL','FLEURS'),('PHARMACIE','BISTRO','MODES','EPICERIE','CHAPEAUX','VINS'))
RP=empty((0,-4,0))
for k,s in enumerate(NAMES[0]): WARM=WP[k%3]; building(RP,(2.5-k)*6.0,k,s,9.3+0.6*(k%2))
RP2=empty((0,-24,0))
for k,s in enumerate(NAMES[1]): WARM=WP[(k+1)%3]; building(RP2,(2.5-k)*6.6,k+1,s,12.5+1.2*(k%3))
LMP=[]
for k in range(6): x=-15+k*6; mbox([(0.14,0.14,4.2,x,2.2,2.1),(0.5,0.5,0.1,x,2.2,4.25)],IRN); LMP.append(ball((0.26,0.26,0.32),(x,2.2,4.5),WP[k%3],2))
def tower(e,h=44):
    ad=lambda L_: par(mbox(L_,IRN),e)
    for sx in (-1,1):
        for sy in (-1,1):
            for k in range(12):
                z=k*h*0.055; w=lambda z_: 7.5*(1-z_/(h*0.75))**1.6+0.5; a=w(z); b=w(z+h*0.055)
                ad([(0.35,0.35,h*0.056,sx*(a+b)/2,sy*(a+b)/2,z+h*0.028)])
    for z,w_ in ((h*0.13,6.5),(h*0.35,3.4),(h*0.62,1.6)): ad([(w_*2+1,w_*2+1,0.45,0,0,z)]+[(w_*2,0.12,0.12,0,s*w_,z-0.6) for s in (-1,1)]+[(0.12,w_*2,0.12,s*w_,0,z-0.6) for s in (-1,1)])
    ad([(0.9,0.9,h*0.3,0,0,h*0.62+h*0.15),(0.25,0.25,4,0,0,h*0.92+2)])
    par(ball((0.4,0.4,0.4),(0,0,h*0.92+4.2),WP[2],2),e)
TWR=empty((16,-80,0)); tower(TWR)
endset('paris')
# ---------------- decoy Paris: lit shop rows, glowing factories, fake station facade, light-train track
FK=empty((0,-30,0))
for k,s in enumerate(('HOTEL','CAFE','BANQUE','MODES','TABAC','VINS','BISTRO')): WARM=WF; building(FK,(3-k)*6.6,k,s,10.5+1.5*(k%3))
FACT=[]
def factory(x,y,n=5,w=16):
    e=empty((x,y,0)); d=n*3.2
    par(mbox([(w,d,4.2,0,-d/2,2.1)],CANV),e); par(mbox([(0.3,0.3,4.6,s*w/2,-q,2.3) for s in (-1,1) for q in [i*d/4 for i in range(5)]]+[(w,0.3,0.3,0,-q,4.3) for q in (0,d)],TIMD),e)
    for i in range(n):
        o=par(box(w,3.4,0.08,(0,0,0),FROOF),e); o.location=(0,-i*3.2-1.6,5.3); o.rotation_euler=(-0.6,0,0)
        par(mbox([(w,0.15,2.0,0,-i*3.2-0.05,5.2)],CANV),e); par(mbox([(0.12,3.6,0.12,-w/2+j*w/6,-i*3.2-1.6,5.32) for j in range(7)],TIMD),e)
    par(cyl(0.7,14,(w/2-2,-d+2,7),flat('chim',(0.35,0.2,0.14),0.8),v=14),e); FACT.append(e); return e
factory(-24,-6); factory(22,-8,6)
ST=empty((-2,-8,0))   # station: flat painted facade, propped up from behind
par(mbox([(16,0.3,10,0,0,5),(3.2,0.32,13,-6.4,0.01,6.5),(3.2,0.32,13,6.4,0.01,6.5)],PLAS),ST); par(mbox([(16.4,0.6,0.5,0,0.2,10.2),(3.6,0.6,0.4,-6.4,0.2,13.1),(3.6,0.6,0.4,6.4,0.2,13.1)],TRIM),ST)
o=par(cyl(3.8,0.12,(0,0.18,5.4),WF,(H,0,0),40),ST); par(mbox([(0.14,0.1,7.6,0,0.26,5.4),(7.6,0.1,0.14,0,0.26,5.4)],IRN),ST)
for a in (0.785,-0.785): ob=par(box(7.6,0.1,0.14,(0,0,0),IRN),ST); ob.location=(0,0.26,5.4); ob.rotation_euler=(0,a,0)
par(mbox([(1.2,0.1,2.6,s*6.4,0.18,z) for s in (-1,1) for z in (3.0,7.5)],WF),ST); par(mbox([(3.0,0.1,2.8,q,0.18,1.4) for q in (-2.6,2.6)],TIMD),ST)
par(cyl(0.8,0.12,(0,0.2,11.4),CRM5,(H,0,0),24),ST); par(mbox([(0.06,0.06,0.6,0,0.28,11.6),(0.45,0.06,0.06,0.2,0.28,11.4)],IRN),ST); par(mbox([(16,0.1,1.0,0,0.2,9.35)],DKB),ST); text("GARE DE L'EST",(0,0.27,9.3),0.62,GLD,ST)
for s in (-6,-2,2,6):
    ob=par(box(0.3,6.2,0.3,(0,0,0),TIMD),ST); ob.location=(s,-2.9,4.2); ob.rotation_euler=(-0.95,0,0); par(mbox([(0.3,0.3,9,s,-0.3,4.5),(0.4,0.4,0.3,s,-5.4,0.15)],TIMD),ST)
TY5=6.0
mbox([(140,2.6,0.12,0,TY5,0.05)],STN); mbox([(0.25,2.4,0.12,-60+k*0.9,TY5,0.13) for k in range(134)],TIMD); mbox([(140,0.1,0.12,0,TY5+s*0.7,0.24) for s in (-1,1)],STL)
NBU=70; BOFF=proto([ball((0.16,0.16,0.16),(0,0,0),flat('boff',(0.18,0.16,0.1),0.3),2),cyl(0.03,0.7,(0,0,-0.35),IRN,v=6)],'boff'); BONP=proto([ball((0.2,0.2,0.2),(0,0,0),BON_M,2)],'bonp'); BRP=proto([ball((0.2,0.2,0.2),(0,0,0),BRED,2)],'brp')
BX=[-35+k*1.0 for k in range(NBU)]; [inst(BOFF,(x,TY5,0.95)) for x in BX]; BU=[inst(BONP,(x,TY5,0.95)) for x in BX]; BR5=[inst(BRP,(x,TY5,0.95)) for x in BX]
mbox([(80,24,0.04,0,-14,0.02)],DIRT)
endset('fake')
# ---------------- construction frames (day scenes): skeleton house + canvas panels that rise / fall
FR5=empty((-1,1,0)); par(mbox([(0.3,0.3,6,x,y,3) for x in (-4,0,4) for y in (0,-5)]+[(8.3,0.3,0.3,0,y,6) for y in (0,-5)]+[(0.3,5.3,0.3,x,-2.5,6) for x in (-4,0,4)]+[(8.3,0.3,0.3,0,0,3.0)],TIMD),FR5)
PAN=[]
for k in range(2): e=empty((-2+4*k,0.2,0)); e.parent=FR5; par(box(3.9,0.08,5.8,(0,0,2.9),CANV),e); par(mbox([(3.9,0.12,0.15,0,0.05,z) for z in (0.2,2.9,5.6)]+[(0.15,0.12,5.8,s*1.9,0.05,2.9) for s in (-1,1)],TIM),e); PAN.append(e)
PLK5=[box(4.2,0.25,0.12,(0,0,-60),TIM) for k in range(3)]; LAD=empty(); par(mbox([(0.1,0.1,5,s*0.3,0,2.5) for s in (-1,1)]+[(0.6,0.08,0.08,0,0,0.4+k*0.5) for k in range(9)],TIM),LAD)
endset('frames')
# ---------------- biplane (nose +x), propeller
PLANE=empty(); ad=lambda L_,m: par(mbox(L_,m),PLANE)
ad([(5.6,0.9,0.95,0,0,0),(1.6,1.0,0.12,1.2,0,0.5)],PLN_M); ad([(1.6,10,0.12,0.6,0,1.35),(1.5,9,0.12,0.7,0,-0.5),(1.2,3.4,0.08,-2.7,0,0.15),(1.0,0.08,1.2,-2.8,0,0.7)],PLN_M)
ad([(0.08,0.08,1.85,x,y,0.42) for x in (0.2,1.0) for y in (-3.6,-1.2,1.2,3.6)]+[(0.06,0.06,1.0,1.0,s*0.6,-0.95) for s in (-1,1)],PLN_D)
ad([(0.5,1.1,0.1,2.85,0,0)],PLN_D); [par(cyl(0.35,0.15,(1.0,s*0.75,-1.45),PLN_D,(H,0,0),16),PLANE) for s in (-1,1)]; par(ball((0.5,0.5,0.4),(0.55,0,0.62),PLN_D,2),PLANE)
PROP=empty((3.0,0,0)); PROP.parent=PLANE; par(mbox([(0.08,0.25,2.6,0,0,0)],TIMD),PROP)
EXH=[par(ball((0.09,0.09,0.09),(2.4,s*0.48,0.25),emis('exh',(1,0.4,0.1),8),2),PLANE) for s in (-1,1)]
def plane(x,y,z,t,rz=0,bank=0,s=1): PLANE.location=(x,y,z+0.12*math.sin(t*3)); PLANE.rotation_euler=(bank,0.04*math.sin(t*2),rz); PLANE.scale=(s,)*3; PROP.rotation_euler=(t*60,0,0)
endset('plane')
# ---------------- signs
S1918=big('1918',1.6,YE); SPAR=big('WHERE IS PARIS?',0.62,BLK,6.6,CREAM,NAVY); SOFF=big('LIGHTS OFF!',0.85,RED,5.8,CREAM,RED); S15=big('15 MILES NORTH',0.6,BLK,6.4,CREAM,NAVY); SP2=big('PARIS #2',1.2,YE)
SJAC=big('FERNAND JACOPOZZI',0.5,BLK,6.6,PINE,WOOD); SWC=big('WOOD + CANVAS',0.62,BLK,6.0,CREAM,RED); SFS=big('FAKE STATION',0.7,RED,6.0,CREAM,RED); SFF=big('FAKE FACTORIES',0.62,RED,6.4,CREAM,RED)
STR5=big('TRAIN = LIGHTS',0.66,BLK,6.4,CREAM,NAVY); SDIM=big('DIM IN A RAID',0.66,BLK,6.2,CREAM,NAVY); SNOV=big('NOV 1918',1.1,YE); SNEV=big('NEVER USED',0.8,RED,5.6,CREAM,RED); STD=big('TORN DOWN',0.9,RED,5.4,CREAM,RED)
SIGNS=[S1918,SPAR,SOFF,S15,SP2,SJAC,SWC,SFS,SFF,STR5,SDIM,SNOV,SNEV,STD]
endset('fp')
for k,n in (('pil','pilot'),('jac','engineer'),('wk3','worker'),('wk4','worker2')): WHO[k]=n; person(k,n,(0,0,-60),0,1.9)
endset('ppl5'); PEOPLE=list(BB)
# ---------------- helpers
def bulbs(t,v=7.0,L=12,red=False):
    for k,x in enumerate(BX):
        q=(x+35-v*t)%24; on=q<L; BU[k].scale=(1.0 if on and not (red and q<1.2) else 0.001,)*3; BR5[k].scale=(1.0 if on and red and q<1.2 else 0.001,)*3
def lights(p=1.0,f=1.0): setE(WF,2.4*p); setE(FROOF,1.6*f)
def carry(k,x,y,t): PLK5[k].location=(x,y+0.35,1.45+abs(math.sin(t*2.2*math.pi))*0.07); PLK5[k].rotation_euler=(0,0,0)
T=[0,5.019,9.501,15.036,20.208,25.86,31.347,35.84,40.119,46.703]
_clr5=clr
def clr():
    _clr5()
    for o in SIGNS+PLK5+[PLANE,LAD]: o.location=(0,0,-90)
    for m in WP: setE(m,2.4)
    lights(); [setattr(p,'rotation_euler',(0,0,0)) for p in PAN]; FR5.location=(-1,1,0); FR5.rotation_euler=(0,0,0)
    for k in range(NBU): BU[k].scale=(0.001,)*3; BR5[k].scale=(0.001,)*3
def sky(n=0.12):
    for w in bpy.data.worlds:
        if w.node_tree and 'Background' in w.node_tree.nodes: w.node_tree.nodes['Background'].inputs['Strength'].default_value=n*0.35
    SUN.data.energy=0.45; SUN.data.color=(0.5,0.62,1.0); S.view_settings.exposure=0.2
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); VIS.clear(); C.data.dof.use_dof=True; sw=lambda a,b,q: popin(a,*q[0]) if lt<q[1] else popin(b,*q[2])
    if i==0: # night flight, hunting for Paris
        light('night'); sky(0.14); use('fr','plane','fp','people','ppl5'); x=24-9*lt; plane(x,0,14,t,math.pi,0.12*math.sin(t*1.3))
        cam(mix((x+9,14,13.0),(x-4,12.5,13.4),e),(x-0.5,0,15.2),(x,0,14),24,9); P('pil',x-0.55,0,13.2+0.06*math.sin(t*3),t,1.25,tk=lt>0.4,amp=0.02)
        popin(S1918,(x-1.0,-2.5,18.6),(lt-0.3)/0.3,0.9,0.03*math.sin(t*4)); popin(SPAR,(x-1.0,-2.5,17.0),(lt-1.8)/0.3,0.55,0.02*math.sin(t*4))
    elif i==1: # real Paris switches its lights off, building by building
        light('night'); sky(0.1); use('fr','paris','fp','people','ppl5')
        for k,m in enumerate(WP): setE(m,2.4*(1-cl_((lt-0.8-0.7*k)/0.35)))
        cam(mix((-7,13,2.2),(3,11.5,4.2),e),mix((-2,-4,4.5),(1,-6,6.5),e),(0,-4,3),24,9)
        P('lady',-2.0,3.6,0,t,2.3,s='_shock' if lt>1.2 else '',amp=0.08,f=2); P('o1',1.6,4.0,0,t+0.4,2.3,tk=lt<1.0,amp=0.06); popin(SOFF,(0,-1,12.4),(lt-1.0)/0.3,0.9,0.03*math.sin(t*4))
    elif i==2: # 15 miles north: a second Paris glowing in the fields
        light('night'); sky(0.12); use('fr','fake','fp','plane','people','ppl5'); bulbs(t); y=60-11*lt; plane(0.5,y,26-1.2*lt,t,-H,0.1*math.sin(t))
        cam(mix((4,y+24,32),(2.5,y+18,29.5),e),mix((0,-10,4),(0,-18,2),e),(0,y,25),24,8)
        popin(S15,(0,-6,23.0),(lt-0.4)/0.3,1.3,0.02*math.sin(t*4)) if lt<2.8 else popin(SP2,(0,-6,23.5),(lt-2.8)/0.3,1.6,0.03*math.sin(t*4))
    elif i==3: # Jacopozzi designs it out of wood and canvas (day, building site)
        light('gold'); use('fr','fake','frames','fp','people','ppl5'); PAN[0].rotation_euler=(-H*(1-ease(cl_((lt-1.0)/1.6))),0,0); PAN[1].rotation_euler=(-H*(1-ease(cl_((lt-2.6)/1.6))),0,0)
        cam(mix((-9,15,2.6),(7,13.5,3.4),e),mix((-1,-1,3.0),(0,-2,3.4),e),(0,3,2),24,9); P('jac',-2.4,4.2,0,t,2.5,tk=True,amp=0.08,f=2.5)
        for k,(n,x0) in enumerate((('wk3',8),('wk4',10.5))): x=x0-2.4*lt; P(n,x,5.6+0.9*k,0,t+0.3*k,2.3,amp=0.12,f=2.6); carry(k,x,5.6+0.9*k,t+0.3*k)
        LAD.location=(3.4,1.4,0); LAD.rotation_euler=(-0.2,0,0); P('wk',3.4,1.8,1.2+0.6*math.sin(t*2),t,2.2,amp=0.05)
        sw(SJAC,SWC,(((0,-3,8.3),(lt-0.3)/0.3,0.8,0.02*math.sin(t*4)),2.6,((0,-3,8.3),(lt-2.6)/0.3,0.85,0.02*math.sin(t*4))))
    elif i==4: # fake station (it is only a front) and glowing factory roofs
        light('night'); sky(0.12); use('fr','fake','fp','people','ppl5'); bulbs(t,5)
        if lt<2.9: a=-0.3+2.8*ease(lt/2.9); cam((-2+20*math.sin(a),-8+20*math.cos(a),3.5+2*ease(lt/2.9)),(-2,-8,5.5),(-2,-8,5),24,9); popin(SFS,(-2+1.5*math.sin(a),-8+1.5*math.cos(a),15.4),(lt-0.2)/0.3,0.9,-a)
        else: q=ease((lt-2.9)/2.8); cam(mix((40,12,7),(34,4,13),q),(22,-14,4),(22,-14,4),24,9); popin(SFF,(22,-12,13.0),(lt-3.0)/0.3,1.0,-0.6)
    elif i==5: # the light-train rolls down the tracks
        light('night'); sky(0.12); use('fr','fake','fp','people','ppl5'); bulbs(t,7.5,12,True); 
        cam(mix((10,15,2.2),(-6,13.5,2.0),e),mix((3,TY5,1.6),(-3,TY5,1.8),e),(0,TY5,1),24,9); popin(STR5,(0,TY5-3,7.0),(lt-0.4)/0.3,0.85,0.02*math.sin(t*4))
        P('wk3',-3.2,TY5+3.0,0,t,2.3,s='_shock',amp=0.1,f=2.6); P('jac',2.2,TY5+3.2,0,t,2.4,tk=True,amp=0.07)
    elif i==6: # bomber overhead: the factory lights dim like a real city
        light('night'); sky(0.12); use('fr','fake','fp','plane','people','ppl5'); d=cl_((lt-0.8)/1.2); lights(1-0.75*d,1-0.75*d); bulbs(t,5)
        x=30-14*lt; plane(x,-6,22,t,math.pi,0.08); cam(mix((-12,26,3.0),(-6,22,4.5),e),mix((2,-8,8),(0,-8,13),e),(0,-8,6),22,9)
        popin(SDIM,(0,-6,12.0),(lt-1.0)/0.3,1.0,0.02*math.sin(t*4)); P('pil',x-0.55,-6,21.2,t,1.25,s='_shock' if lt>1.5 else '',amp=0.02)
    elif i==7: # war over before it was finished
        light('gold'); use('fr','fake','frames','fp','people','ppl5'); PAN[0].rotation_euler=(0,0,0); PAN[1].rotation_euler=(-H*0.85,0,0)
        cam(mix((5,14,2.0),(-2,12,3.4),e),mix((0,0,2.8),(-1,-2,4.0),e),(0,4,2),24,9); sw(SNOV,SNEV,(((-1,-2,9.4),(lt-0.2)/0.3,0.9,0.03*math.sin(t*4)),2.2,((-1,-2,9.0),(lt-2.2)/0.3,0.9,0.03*math.sin(t*4))))
        for k,(n,x) in enumerate((('wk3',-3.6),('jac',-1.2),('wk4',1.2),('wk',3.6))): P(n,x,4.4+0.4*(k%2),0,t+0.2*k,2.3,tk=k==1,amp=0.3,f=2.4)
    else: # quietly torn down -> subscribe
        light('gold'); use('fr','fake','frames','fp','people','ppl5'); q=ease(cl_((lt-0.3)/1.2)); PAN[0].rotation_euler=(-H*q,0,0); PAN[1].rotation_euler=(-H*ease(cl_((lt-0.9)/1.2)),0,0)
        FR5.location=(-1,1,-4.0*ease(cl_((lt-1.8)/1.8))); cam(mix((-6,14,2.4),(1,17,4.6),e),mix((-1,-1,3.0),(0,-4,4.6),e),(0,4,2),24,10); popin(STD,(0,-3,9.5),(lt-0.4)/0.3,0.95,0.03*math.sin(t*4))
        for k,(n,x,y) in enumerate((('jac',0,5.2),('wk3',-2.4,4.6),('wk4',2.4,4.6),('wk',-4.6,4.0),('pil',4.6,4.0))): P(n,x,y,0,t+0.17*k,2.3,tk=(k%2==0 and lt>2.5),amp=0.22 if lt>2.5 else 0.06,f=2.4)
        if lt>3.0: hearts(0,4.0,4.2,t,6)
runloop()
