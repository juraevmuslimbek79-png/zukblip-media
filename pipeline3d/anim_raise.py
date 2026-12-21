# RAISING CHICAGO (1850s-60s): Pullman lifts a whole Lake Street block on 6,000 jackscrews — reuses anim_hibbing.py props (houses, ox cart, people) + mud street, swamp/lake, brick block BLKE on jackscrews, day/night cycle.
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_raise')
SRC=open('/home/claude/bl/anim_hibbing.py').read()
exec(SRC[:SRC.index("G=('prop','people','hib')")])
# ---------------- new props
MUDM=flat('mudm',(0.1,0.06,0.03),0.35); WATM=flat('watm',(0.04,0.16,0.26),0.04); REEDM=flat('reed',(0.32,0.5,0.15),0.7); BRK=flat('brk',(0.55,0.2,0.13),0.85); BRK2=flat('brk2',(0.72,0.55,0.38),0.85); BRK3=flat('brk3',(0.45,0.42,0.4),0.85)
IRON=flat('iron',(0.08,0.08,0.09),0.35,0.8); STONE=flat('stone',(0.6,0.58,0.54),0.9); AWN=flat('awn',(0.15,0.4,0.3),0.7); AWN2=flat('awn2',(0.6,0.12,0.1),0.7)
MUD=mbox([(80,9,0.6,0,0,-0.24)],MUDM); WAT=mbox([(500,500,0.2,0,0,-0.1)],WATM); ISL=mbox([(34,14,0.6,0,-4,-0.05)],MUDM)
RDP=proto([cyl(0.04,1.4,(0,0,0.7),REEDM,v=6),cyl(0.035,1.1,(0.12,0.05,0.55),REEDM,v=6),cyl(0.08,0.35,(0,0,1.45),flat('cat',(0.3,0.18,0.08),0.8),v=8)],'reedp'); REEDS=[inst(RDP,(0,0,-60)) for k in range(40)]
# brick block: three joined 3-storey shops, origin at front-bottom-centre, front face toward +y
BLKE=empty()
for j,(m,aw,sg) in enumerate(((BRK,AWN,'DRY GOODS'),(BRK2,AWN2,'HOTEL'),(BRK3,AWN,'HARDWARE'))):
    x=(1-j)*6.0
    par(mbox([(6.0,5.0,7.2,x,-2.5,4.0)],m),BLKE); par(mbox([(6.2,5.2,0.4,x,-2.5,7.8),(6.0,0.3,0.6,x,0.05,7.3)],CREAM),BLKE)
    par(mbox([(0.9,0.08,1.2,x-2.0+k*1.33,0.02,z) for k in range(4) for z in (4.3,6.2)],GLASS),BLKE); par(mbox([(1.1,0.12,0.14,x-2.0+k*1.33,0.05,z-0.66) for k in range(4) for z in (4.3,6.2)],CREAM),BLKE)
    par(mbox([(1.9,0.08,1.6,x-1.7,0.02,2.0),(1.9,0.08,1.6,x+1.7,0.02,2.0)],GLASS),BLKE); par(mbox([(1.0,0.08,2.0,x,0.02,1.4)],WOOD),BLKE)
    par(mbox([(5.8,1.2,0.12,x,0.6,3.0)],aw),BLKE); text(sg,(x,0.36,3.45),0.42,WHITE,BLKE)
par(mbox([(18.2,5.2,0.4,0,-2.5,0.2)],STONE),BLKE); par(mbox([(0.25,0.25,0.6,-9+k*0.6,0.0,0.0) for k in range(31)],WOOD),BLKE)
BWIN=[par(mbox([(0.9,0.06,1.2,(1-j)*6.0-2.0+k*1.33,0.07,z) for k in range(4) for z in (4.3,6.2)],WIN),BLKE) for j in range(3)]
OPN=par(mbox([(0.9,0.06,0.4,0,0.1,2.6)],emis('opn',(0.2,1,0.3),1.5)),BLKE); text('OPEN',(0,0.14,2.6),0.28,BLK,BLKE)
# jackscrews: base, screw (unit height, scaled), cap, handle
JBP=proto([cyl(0.24,0.5,(0,0,0.25),IRON,v=14,r2=0.13)],'jb'); JSP=proto([cyl(0.075,1.0,(0,0,0.5),STEEL,v=10)],'js'); JCP=proto([box(0.5,0.5,0.12,(0,0,0),WOOD)],'jc'); JHP=proto([cyl(0.035,1.3,(0,0,0),IRON,(0,H,0),6)],'jh')
NJ=38; JB=[inst(JBP,(0,0,-60)) for k in range(NJ)]; JS=[inst(JSP,(0,0,-60)) for k in range(NJ)]; JC=[inst(JCP,(0,0,-60)) for k in range(NJ)]; JH=[inst(JHP,(0,0,-60)) for k in range(NJ)]
CRIB=[box(1.4,0.5,0.25,(0,0,0),WOOD) for k in range(12)]
STR=empty(); STP=[par(box(1.2,0.5,0.25,(0,0,0),WOOD),STR) for k in range(14)]
N1850=big('1850s',1.6,YE); CHI=big('CHICAGO',0.95,BLK,5.6,PINE,WOOD); LAKE=big('LAKE MICHIGAN',0.6,BLK,6.4,CREAM,NAVY); N1854=big('1854',1.6,YE); ONE20=big('1 IN 20',1.1,RED,5.0,CREAM,RED)
LIFT=big('LIFT THE CITY!',0.62,BLK,6.6,CREAM,NAVY); PUL=big('GEORGE PULLMAN',0.6,BLK,6.6,PINE,WOOD); LST=big('LAKE STREET',0.7,BLK,5.6,CREAM,RED); J6=big('6,000',1.7,YE); M600=big('600 MEN',1.1,YE)
NOT=big('1 NOTCH',1.0,RED,4.8,CREAM,RED); D4=big('4 DAYS',1.4,YE); F14=big('14 FEET',1.4,YE); ARR=[big('^',1.6,GRN) for k in range(4)]
NEWS=[MUD,WAT,ISL,BLKE,STR,N1850,CHI,LAKE,N1854,ONE20,LIFT,PUL,LST,J6,M600,NOT,D4,F14]+ARR+REEDS+JB+JS+JC+JH+CRIB
endset('rz')
# ---------------- people & helpers
MID=MID.replace("WHO={'post':'postman','bk':'boss','drv':'driver','gov':'gov','cl':'clerk','f1':'farmer','kid':'kid','lady':'clerk2','w1':'artist','o1':'old1'}","WHO={'bk':'boss','drv':'driver','f1':'farmer','kid':'kid','lady':'clerk2','o1':'old1','wk':'worker','wk2':'worker2'}")
MID=MID.replace("+[e for e,_ in OX]","+[e for e,_ in OX]+HS+[HTE,CRE,TRE,DIN,FIR,BSE]+NS+PLK+CBL+NEWS")
exec(MID)
G=('prop','people','hib','rz'); TW=('sav','town','flag')+G
def block(x,y,L,t=0,glow=False):
    BLKE.location=(x,y,L); [setattr(o,'location',(0,0,0 if glow else -50)) for o in BWIN]
    for k in range(NJ):
        r=k//19; jx=x-8.6+(k%19)*0.955; jy=y-0.5-r*2.0; h=max(0.05,L-0.62)
        JB[k].location=(jx,jy,0); JS[k].location=(jx,jy,0.45); JS[k].scale=(1,1,h); JC[k].location=(jx,jy,L-0.06); JH[k].location=(jx,jy,0.42); JH[k].rotation_euler=(0,0,t)
    for k in range(6):
        for r in range(2): o=CRIB[k*2+r]; o.location=(x-7.5+k*3.0,y-1.6,0.13+0.26*r); o.rotation_euler=(0,0,H*r)
def jpop(k,q): # jack k pops in
    s=max(0.001,cl_(q)*(1+0.4*math.sin(cl_(q)*math.pi)))
    for o in (JB[k],JC[k],JH[k]): o.scale=(s,)*3
    JS[k].scale=(s,s,JS[k].scale[2])
def stairs(x,y,L):
    STR.location=(x,y,0); n=max(1,int(L/0.25))
    for k,o in enumerate(STP): o.location=(0,0.5*(n-k),0.125+0.25*k) if k<n else (0,0,-50)
def reeds(cx,cy,w,d,t):
    for k,o in enumerate(REEDS): o.location=(cx+w*math.sin(k*2.39),cy+d*math.cos(k*1.7)+(0 if k%2 else d*1.2),0); o.rotation_euler=(0.08*math.sin(t*2+k),0.06*math.cos(t*1.7+k),k)
def sink(e,z): e.location=(e.location[0],e.location[1],e.location[2]+z)
T=[0,5.936,11.176,16.956,22.422,27.259,33.415,39.887,44.926,51.47]
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); mode('day'); C.data.dof.use_dof=True; BGW.inputs['Strength'].default_value=0.9; FLP.rotation_euler=(0,0.05*math.sin(t*3),0.3*math.sin(t*2.3))
    if i==0: # muddy street, everything sinking
        use(*TW,'cart'); MUD.location=(0,0,0.05+0.02*math.sin(t*2)); cam(mix((7,10,2.6),(2.5,8.0,3.0),e),mix((1,-2,1.4),(0,-3,1.9),e),(0,-1,1.2),24,9)
        for k,(x,y) in enumerate(((5.6,-4.2),(-5.6,-4.2),(16,-4.2),(-16,-4.2))): house(k,x,y,z=-0.25-0.5*e-0.1*k,tilt=0.04*(k%2*2-1)*e)
        cart(1.0+0.15*math.sin(t*3),-0.4,t); sink(CRT,-0.35-0.25*e); [sink(o,-0.45-0.2*e) for o,_ in OX]
        P('lady',-2.2,3.2,-0.5-0.2*e,t,2.2,s='_shock',amp=0.12,f=3); P('o1',-0.2,3.6,-0.4,t,2.2,s='_shock',amp=0.1,f=2.5); P('kid',2.8,3.6,-0.6,t,1.6,s='_shock',amp=0.2,f=3)
        popin(CHI,(0,-3,6.3),(lt-0.3)/0.3,0.95,0.03*math.sin(t*4)); popin(N1850,(0,-3,4.3),(lt-1.1)/0.3,1.0)
    elif i==1: # built on a swamp barely above the lake
        use(*G); WAT.location=(0,0,0); ISL.location=(0,0,0.02+0.02*math.sin(t*1.5)); reeds(0,0.5,13,1.2,t)
        for k,(x,y) in enumerate(((4.5,-5.5),(-4.5,-5.5),(12,-6),(-12,-6),(0,-9),(8,-10))): house(k,x,y,z=-0.05,rz=0.1*math.sin(k*2))
        cam(mix((6,16,0.5),(-2,12,4.0),e),mix((1,-4,0.8),(0,-5,1.8),e),(0,-5,1),22,11); popin(LAKE,(0,-5,5.2),(lt-1.0)/0.3,1.7,0.03*math.sin(t*4))
        P('f1',2.0,1.2,0.25,t,2.2,s='_shock' if lt>2.5 else '',amp=0.1); P('kid',-1.5,1.6,0.25,t,1.6,amp=0.22,f=3)
    elif i==2: # wagons stuck, 1854 cholera
        use(*TW,'cart'); MUD.location=(0,0,0.06); x=0.4+0.12*math.sin(t*6); cart(x,-0.6,t); sink(CRT,-0.55); [sink(o,-0.45) for o,_ in OX]
        cam(mix((-6,7,2.0),(-3,8.5,3.0),e),(2.0,-0.6,1.3),(1.5,-0.6,1),24,10); P('drv',-3.3,-0.6,-0.3,t,2.2,tk=True,amp=0.15,f=4); P('f1',-2.0,1.4,-0.35,t,2.2,s='_shock',amp=0.12,f=3)
        for k,(x_,y_) in enumerate(((5.6,-4.2),(-5.6,-4.2),(-16,-4.2))): house(k,x_,y_,z=-0.55)
        popin(N1854,(0.5,-3,5.0),(lt-1.2)/0.3,1.0,0.03*math.sin(t*4)) if lt<3.0 else popin(ONE20,(0.5,-3,5.0),(lt-3.0)/0.3,1.0,0.03*math.sin(t*4))
    elif i==3: # crazy decision: lift the entire city
        use(*TW); L=0.1+2.2*ease(cl_((lt-0.8)/3.5)); cam(mix((1.5,11,1.8),(-1,13,4.2),e),mix((0,-3,2.4),(0,-4,3.6),e),(0,-3,2),24,11)
        for k,(x,y) in enumerate(((5.0,-4.5),(-5.0,-4.5),(14,-4.5),(-14,-4.5))): house(k,x,y,z=L+0.05*math.sin(t*3+k))
        for k in range(4): popin(ARR[k],((5,-5,14,-14)[k],-2.0,1.0+L*0.5+0.3*math.sin(t*5+k)),(lt-1.0-0.2*k)/0.3,0.8)
        popin(LIFT,(0,-4,7.4),(lt-0.2)/0.3,0.85,0.03*math.sin(t*4)); P('bk',1.2,1.6,0,t,2.4,tk=True,amp=0.15,f=3); P('f1',-1.4,1.8,0,t,2.3,s='_shock',amp=0.25,f=3.4)
    elif i==4: # George Pullman takes on a Lake Street block
        use(*TW); block(0,-3.0,0.55+0.02*math.sin(t*3),0); cam(mix((-2,9,1.8),(1.5,6.5,2.2),e),mix((0,-2,2.8),(0.6,0,2.4),e),(0.8,1.4,2),24,8)
        P('bk',0.8,1.4,0,t,2.5,tk=True,amp=0.12,f=2.6); popin(PUL,(0.2,-0.5,5.1),(lt-0.3)/0.3,0.6,0.02*math.sin(t*4)) if lt<2.4 else popin(LST,(0,-0.6,9.0),(lt-2.4)/0.3,0.9,0.02*math.sin(t*4))
    elif i==5: # 6,000 jackscrews, 600 men, ten jacks each
        use(*TW); block(0,-3.0,0.95,0.3*math.sin(t)); [jpop(k,(lt-0.2-0.07*(k%19)-0.3*(k//19))/0.25) for k in range(NJ)]
        cam(mix((10,4.5,0.7),(-5,6.5,1.6),e),mix((4,-3,0.8),(-2,-3.5,1.4),e),(0,-3,1),24,9)
        popin(J6,((4-6*e),-1.0,3.3),(lt-0.6)/0.3,0.8,0.03*math.sin(t*4)) if lt<3.4 else popin(M600,((4-6*e),-1.0,3.3),(lt-3.4)/0.3,0.7,0.03*math.sin(t*4))
        for k,n in enumerate(('wk','wk2','f1','drv','o1')): q=cl_((lt-3.0-0.2*k)/0.4); P(n,6-k*3.0,0.7+0.4*(k%2),-2*(1-ease(q)) if q<1 else 0,t+0.3*k,2.0,amp=0.15,f=3)
    elif i==6: # on a signal: one notch, the block rises a fraction of an inch
        use(*TW); n=int(max(0,lt-0.9)/0.9); f=cl_(((lt-0.9)%0.9)/0.35) if lt>0.9 else 0; L=1.0+0.12*(n+ease(f)); block(0,-3.0,L,(n+ease(f))*H)
        if lt<2.0: cam(mix((-3.0,7.0,2.4),(-2.2,6.0,2.4),cl_(lt/2)),(-1.4,1.0,2.4),(-1.4,1.0,2.2),26,8); P('bk',-1.4,1.0,0,t,2.5,tk=True,amp=0.12,f=3); popin(NOT,(-1.4,-0.6,5.0),(lt-0.5)/0.3,0.6,0.02*math.sin(t*4))
        else: cam(mix((3.5,3.6,0.6),(1.0,4.2,0.9),cl_((lt-2)/4)),(0,-3.2,max(0.8,L*0.7)),(0,-3.4,0.6),22,6); popin(NOT,(0,-1.2,L+1.6),1,0.45,0.02*math.sin(t*4))
        for k,nm in enumerate(('wk','wk2','f1','drv')): P(nm,3.0-k*2.0,0.4,0,t+0.2*k,2.0,s='_talk' if f<1 and f>0 else '',amp=0.2 if 0<f<1 else 0.04,f=5)
    elif i==7: # four days, the shops stayed open
        ph=int(lt/1.1)%4; md=('day','sunset','night','day')[ph]; mode(md); BGW.inputs['Strength'].default_value=(0.9,0.55,0.1,0.9)[ph]
        use(*TW); L=1.4+1.8*e; block(0,-3.0,L,t*2,glow=md=='night'); stairs(0,-2.9,L)
        cam(mix((-8,11,2.0),(6,10,3.6),e),(0,-2,L+1.2),(0,-1,2),24,11); popin(D4,(0,-1.5,L+7.2),(lt-0.2)/0.3,1.0,0.02*math.sin(t*4))
        st=min(int(L/0.25),14); q=cl_(lt/3.5); kk=q*st; P('lady',0.0,-2.9+0.5*(st-kk),0.25*kk,t,2.0,amp=0.1,f=3); P('wk',4.0,1.2,0,t,2.0,amp=0.15,f=4); P('o1',-4.0,1.5,0,t,2.1,tk=True,amp=0.1,f=3)
    else: # finale: up to 14 feet, cheering
        use(*TW); L=3.2+0.04*math.sin(t*2); block(0,-3.0,L,t); stairs(0,-2.9,L); cam(mix((1.5,7.5,1.6),(-0.5,14,3.8),e),mix((0,-1,2.6),(0,-3,4.6),e),(0,0,2),24,11)
        popin(F14,(0,-1.0,L+6.6),(lt-0.2)/0.3,1.0,0.03*math.sin(t*4))
        for k,(nm,x,y) in enumerate((('bk',0,2.2),('f1',-1.8,1.8),('drv',1.8,1.8),('lady',-3.4,1.2),('wk',3.4,1.2),('kid',0.9,3.0),('wk2',-5,0.8),('o1',5,0.8))): P(nm,x,y,0,t+0.17*k,1.6 if nm=='kid' else 2.3,tk=k%2==0,amp=0.35,f=2.4)
        hearts(0,0.0,4.5,t,6)
_clr=clr
def clr():
    _clr()
    for k in range(len(HS)): HS[k].rotation_euler=(0,0,0); HS[k].scale=(1,1,1)
    for k,o in enumerate(PLK): o.location=(0,0,-90)
    for o in CBL: o.location=(0,0,-90)
    for k,l in enumerate(HL):
        for j,o in enumerate(l): o.location=(-1.5+1.5*j,0,-0.24); o.scale=(0.001,)*3
    for o in SMO: o.location=(0,0,-90)
    for o in COI: o.scale=(1,1,1)
    for L_ in (JB,JS,JC,JH):
        for o in L_: o.scale=(1,1,1)
exec(SP[SP.index('S.cycles.samples=5;'):])
