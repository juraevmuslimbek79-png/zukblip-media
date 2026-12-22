# THE HOTEL THAT RODE A TRAIN (Brighton Beach Hotel, Brooklyn, April 1888): 174-room hotel jacked up onto 112 flat cars on 24 tracks and pulled 600 ft inland by six locomotives. LOOK 5.6.
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_hotel')
S0=open('/home/claude/bl/anim_raise.py').read(); exec(S0[:S0.rindex("exec(SP[SP.index(")])
exec(open('/home/claude/bl/look56.py').read())
RR=random.Random(7)
# ---------------- materials
SAND=tex('sand6','coast_sand_01',0.25,(1.05,1.0,0.92)); WALL=tex('wall6','plastered_wall_02',0.3,(1.12,1.08,1.0)); ROOF6=tex('roof6','roof_tiles_14',0.3,(0.62,0.6,0.66)); DECK=tex('deck6','wood_planks',0.4,(0.9,0.8,0.7))
TRM6=flat('trm6',(0.86,0.84,0.78),0.6); GRN6=flat('grn6',(0.06,0.2,0.14),0.5); SEAM=flat('sea6',(0.015,0.07,0.1),0.12); FOAM=flat('foam6',(0.9,0.93,0.95),0.8); WETS=flat('wets6',(0.32,0.27,0.19),0.25)
LOCB=flat('locb',(0.03,0.03,0.035),0.35,0.6); LOCR=flat('locr',(0.45,0.05,0.04),0.45); BRASS=flat('brass',(0.85,0.6,0.2),0.3,0.9); RAILM=flat('rail6',(0.45,0.45,0.48),0.3,0.9); SLM=flat('sl6',(0.25,0.16,0.09),0.9)
CARM=flat('car6',(0.42,0.26,0.13),0.8); PILM=flat('pil6',(0.3,0.22,0.14),0.9); CAB=[flat('cab%d'%k,c,0.7) for k,c in enumerate(((0.75,0.12,0.1),(0.1,0.3,0.6),(0.9,0.75,0.2),(0.1,0.45,0.25)))]
# ---------------- beach, sea, foam, distant shore
def sz(x,y):
    z=0.05*NZ.noise((x*0.15,y*0.15,3))+0.03*NZ.noise((x*0.8,y*0.8,7))
    if y<-22: z-=(-22-y)*0.1
    return z
grid(rng(-160,-50,40)+rng(-50,50,200)+rng(50,160,40),rng(-60,-30,30)+rng(-30,30,160)+rng(30,120,50),sz,[SAND,WETS],lambda h:1 if h<-0.3 else 0,'sand6')
mbox([(500,400,0.02,0,250,-0.6)],SAND)
SEA=mbox([(3000,2000,0.1,0,-1025,-0.05)],SEAM)
FO=[box(160,0.7,0.05,(0,0,-60),FOAM) for k in range(7)]
for k in range(16): x=40+k*4.2+(k//8)*20; s=-1 if k%2 else 1; c=CAB[k%4]; mbox([(2.4,2.4,2.6,s*x,-20,1.3)],c); prism(2.8,2.8,1.0,(s*x,-20,3.1),TRM6)
for k in range(12): s=1 if k<6 else -1; x=s*(48+(k%6)*9); y=18+(k%3)*8; mbox([(6,5,4,x,y,2)],WALL); prism(6.6,5.6,2.2,(x,y,5.1),ROOF6); mbox([(1,0.1,1.3,x-1.3,y+2.55,2.4),(1,0.1,1.3,x+1.3,y+2.55,2.4)],GL)
endset('beach6')
# ---------------- the hotel (origin front-bottom-centre, front face toward +y, 64 m long, 3 storeys, towers)
HOT=empty(); L6=64; D6=12; H6=10.6
ad=lambda L_,m: par(mbox(L_,m),HOT)
ad([(L6,D6,H6,0,-D6/2-0.4,H6/2)],WALL)
ZF6=((0.9,2.7),(4.3,6.1),(7.7,9.5)); WX6=[-L6/2+1.6+k*2.45 for k in range(26)]
for z0,z1 in ZF6:
    ad([(0.95,0.04,z1-z0,w,-0.38,(z0+z1)/2) for w in WX6],GL)
    ad([(1.25,0.3,0.14,w,-0.25,z0-0.07) for w in WX6]+[(1.25,0.3,0.24,w,-0.25,z1+0.12) for w in WX6]+[(0.12,0.2,z1-z0,w+s*0.55,-0.3,(z0+z1)/2) for w in WX6 for s in (-1,1)],TRM6)
    ad([(0.3,0.05,z1-z0-0.1,w+s*0.62,-0.22,(z0+z1)/2) for w in WX6 for s in (-1,1)],GRN6)
    ad([(0.95,0.04,z1-z0,w,-D6-0.42,(z0+z1)/2) for w in WX6]+[(0.95,0.04,z1-z0,s*(L6/2+0.02),-1.6-q*2.4,(z0+z1)/2) for s in (-1,1) for q in range(5)],GL)
    ad([(1.25,0.3,0.14,w,-D6-0.55,z0-0.07) for w in WX6]+[(1.25,0.3,0.24,w,-D6-0.55,z1+0.12) for w in WX6]+[(0.3,0.05,z1-z0-0.1,w+s*0.62,-D6-0.45,(z0+z1)/2) for w in WX6 for s in (-1,1)],TRM6)
ad([(L6+0.6,0.7,0.35,0,-0.2,H6+0.1),(L6+0.4,0.5,0.25,0,-0.15,H6-0.25)]+[(0.18,0.45,0.4,-L6/2+0.5+k*1.0,-0.1,H6-0.55) for k in range(64)],TRM6)
o=prism(D6+0.8,L6+0.6,3.4,(0,-D6/2-0.4,H6+0.3+1.7),ROOF6); o.rotation_euler=(0,0,H); par(o,HOT)
for w in WX6[1::3]: ad([(1.4,1.2,1.5,w,-1.4,H6+1.1)],WALL); ad([(0.8,0.05,0.9,w,-0.78,H6+1.1)],GL); par(prism(1.7,1.6,0.8,(w,-1.4,H6+2.25),ROOF6),HOT)
# two-level veranda
ad([(L6,3.2,0.25,0,1.2,0.12),(L6,3.2,0.25,0,1.2,3.6),(L6+0.4,3.6,0.18,0,1.25,7.0)],DECK)
ad([(0.22,0.22,7.0,-L6/2+0.3+k*3.2,2.65,3.5) for k in range(21)],TRM6)
ad([(L6,0.08,0.08,0,2.7,z) for z in (0.95,1.0+3.5)]+[(0.05,0.05,0.75,-L6/2+0.2+k*0.4,2.7,z) for k in range(160) for z in (0.6,4.1)],TRM6)
for k in range(21): o=par(box(3.2,0.08,0.4,(-L6/2+1.9+k*3.2,2.66,6.7),(TRM6,GRN6)[k%2]),HOT)
ad([(1.6,0.1,2.2,0,-0.36,1.35),(1.4,0.1,2.0,-12,-0.36,1.25),(1.4,0.1,2.0,12,-0.36,1.25)],WOOD)
# three towers with pyramid roofs and pennants
FLG6=[]
for tx,th in ((-22,17),(0,19.5),(22,17)):
    ad([(5.2,5.2,th-H6,tx,-2.6,H6+(th-H6)/2)],WALL); ad([(5.6,5.6,0.35,tx,-2.6,th)],TRM6)
    ad([(0.9,0.05,1.6,tx+s*1.3,0.02,H6+2.6) for s in (-1,1)]+[(0.9,0.05,1.6,tx+s*1.3,0.02,th-2.2) for s in (-1,1)],GL)
    o=cyl(4.3,4.2,(tx,-2.6,th+2.2),ROOF6,(0,0,math.pi/4),4,0.05); par(o,HOT); ad([(0.08,0.08,2.4,tx,-2.6,th+5.4)],IRN)
    f=empty((tx,-2.6,th+6.2)); f.parent=HOT; par(box(1.6,0.04,0.7,(0.8,0,0),LOCR),f); FLG6.append(f)
ad([(13,0.25,1.6,0,0.05,H6+0.55)],CRM5); text('BRIGHTON BEACH HOTEL',(0,0.22,H6+0.55),0.95,DKR,HOT)
PIL=empty(); par(mbox([(0.35,0.35,1.2,-L6/2+0.5+i*3.15,-0.3-j*3.0,0.3) for i in range(21) for j in range(5)],PILM),PIL)
# ---------------- tracks, flat cars, jacks, locomotives, cables
TX=[-L6/2+0.4+k*2.73 for k in range(24)]
TRK=[]
for x in TX: e=empty(); par(mbox([(0.08,70,0.12,x+s*0.36,12,0.18) for s in (-1,1)],RAILM),e); par(mbox([(1.2,0.22,0.12,x,-22+q*1.1,0.06) for q in range(62)],SLM),e); TRK.append(e)
CARP=proto([box(1.85,2.25,0.2,(0,0,0.75),CARM),box(1.9,0.12,0.12,(0,1.1,0.62),IRN),box(1.9,0.12,0.12,(0,-1.1,0.62),IRN)]+[cyl(0.3,0.1,(s*0.36,q*0.7,0.42),IRN,(0,H,0),12) for s in (-1,1) for q in (-1,1)],'car6')
CARS=[inst(CARP,(0,0,-60)) for k in range(24*5)]
def car(k,j,y): CARS[k*5+j].location=(TX[k],y,0)
WHP=proto([cyl(0.55,0.12,(0,0,0),LOCR,(0,H,0),16),cyl(0.15,0.16,(0,0,0),BRASS,(0,H,0),10),box(0.13,1.0,0.08,(0,0,0),LOCR)],'wh6')
def mkloco():
    e=empty()
    [par(o,e) for o in [cyl(0.78,4.2,(0,0.6,1.75),LOCB,(H,0,0),20),cyl(0.8,0.18,(0,1.1,1.75),BRASS,(H,0,0),20),cyl(0.8,0.12,(0,2.72,1.75),IRN,(H,0,0),20),
     cyl(0.24,1.0,(0,2.2,2.9),LOCB,v=12),cyl(0.5,0.45,(0,2.2,3.55),LOCB,v=12,r2=0.26),cyl(0.28,0.5,(0,0.6,2.75),BRASS,v=12),ball((0.32,0.32,0.28),(0,1.3,2.6),BRASS,2),
     box(2.0,1.9,2.2,(0,-2.2,2.0),LOCR),box(2.2,2.2,0.15,(0,-2.2,3.15),LOCB),box(0.6,0.05,0.6,(0.7,-1.24,2.4),GL),box(0.6,0.05,0.6,(-0.7,-1.24,2.4),GL),
     box(1.9,6.6,0.3,(0,0,0.8),LOCB),box(1.9,0.5,0.6,(0,3.25,0.65),LOCR),cyl(0.32,0.4,(0,2.9,2.3),flat('lamp6',(1,0.85,0.5),0.3),(H,0,0),12)]]
    W=[inst(WHP,(s*0.95,q,0.57),0,1,e) for s in (-1,1) for q in (-1.6,-0.4,0.8)]
    return e,W
LOCS=[mkloco() for k in range(6)]; LK=(1,5,9,14,18,22)
CBL6=[box(1,0.08,0.08,(0,0,-60),IRN) for k in range(6)]
def link(o,a,b):
    a=Vector(a); b=Vector(b); d=b-a; o.location=(a+b)/2; o.scale=(max(0.01,d.length),1,1); o.rotation_euler=(0,-math.atan2(d.z,math.hypot(d.x,d.y)),math.atan2(d.y,d.x))
SZ6=[box(5,2.6,1.2,(0,0,-60),SAND) for k in range(4)]
JK6=[inst(JP5,(0,0,-60)) for k in range(24)]
# signs
S174=big('174 ROOMS',1.1,YE); S6T=big('6 TRAINS',1.1,YE); S88=big('1888',1.7,YE); SBK=big('BROOKLYN',0.8,BLK,5.4,CREAM,NAVY); SDG=big('DANGER!',1.0,RED,5.0,CREAM,RED)
S500=big('500 FEET',1.4,YE); S24=big('24 TRACKS',1.1,YE); S112=big('112 CARS',1.2,YE); S6E=big('6 ENGINES',1.1,YE); S600=big('600 FEET',1.4,YE); S35=big('35 MORE YEARS',0.95,GRN,7.4,CREAM,LGRN)
SG6=[S174,S6T,S88,SBK,SDG,S500,S24,S112,S6E,S600,S35]
ARRW=empty(); par(mbox([(50,0.15,0.25,0,0,0)],REDE),ARRW); [par(cyl(0.9,1.6,(s*25.4,0,0),REDE,(0,s*H,0),3,0.0),ARRW) for s in (-1,1)]
MK=empty(); par(mbox([(0.2,0.2,2.4,0,0,1.2)],TIMD),MK); par(mbox([(2.2,0.1,0.9,0,0.12,2.2)],CRM5),MK); text('OLD SPOT',(0,0.2,2.2),0.32,DKR,MK)
endset('hot6')
G6=('prop','people','beach6','hot6','hib')
ROAM=[HOT,PIL,ARRW,MK]+SG6+FO+CBL6+SZ6+CARS+JK6+TRK+[e for e,_ in LOCS]
_clr6=clr
def clr():
    _clr6()
    for o in ROAM: o.location=(0,0,-90); o.scale=(1,1,1); o.rotation_euler=(0,0,0)
def hotel6(y,z=0.9,t=0,shake=0):
    HOT.location=(0,y,z+shake*0.03*math.sin(t*23)); HOT.rotation_euler=(shake*0.004*math.sin(t*17),0,0)
    for k,f in enumerate(FLG6): f.rotation_euler=(0,0,0.25*math.sin(t*3+k))
def tracks(q=1,t=0):
    for k,e in enumerate(TRK):
        s=cl_(q*26-k); e.location=(0,0,0 if s>0 else -90); e.scale=(1,max(0.001,ease(s)),1)
def cars(y,slide=1.0):
    for k in range(24):
        for j in range(5):
            q=cl_(slide*1.8-0.03*k-0.12*j); car(k,j,y-1.4-j*2.35+(1-ease(q))*(14+2*j))
def locos(y,t,v=1.0,puff=1.0):
    for n,(e,W) in enumerate(LOCS):
        yy=y+8.5; e.location=(TX[LK[n]],yy,0.02*abs(math.sin(t*14+n))*v); e.scale=(1,1,1)
        for w in W: w.rotation_euler=(-yy/0.55,0,0)
        link(CBL6[n],(TX[LK[n]],yy-3.4,1.1),(TX[LK[n]],y+2.7,1.15))
        for j in range(3): q=(t*(0.9 if v else 0.5)+j/3+n*0.13)%1; o=SMO[n*3+j]; o.location=(TX[LK[n]]+0.4*math.sin(j*3+n),yy+2.2-v*3*q,3.9+3.2*q); o.scale=((0.4+1.3*q)*puff*(1-q)**0.3+0.001,)*3
def waves(t,shore=-26,amp=1.0):
    SEA.location=(0,0,0.06*math.sin(t*1.3)*amp)
    for k,o in enumerate(FO): q=(t*0.22+k/7)%1; o.location=(0,shore-28*(1-q),0.06+0.03*math.sin(q*3)); o.scale=(1,0.4+1.6*q*amp,1)
def town(t):
    for k,(x,y) in enumerate(((-44,24),(-56,20),(-70,28),(76,24),(90,20),(104,28))): house(k,x,y,s=1.6)
def pole(o,p,lt,d=0.3,s=1.0): popin(o,p,lt/d,s,0.03*math.sin(lt*4))
T=[0,4.977,10.693,14.203,18.417,22.814,26.481,31.338,35.89,43.12]
Y0=-6.0
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); light('gold'); use(*G6); C.data.dof.use_dof=True; town(t)
    if i==0: # hook: hotel rolling on flat cars, six engines puffing
        y=6+0.6*lt; hotel6(y,0.9,t); tracks(); cars(y); locos(y,t); waves(t); PIL.location=(0,Y0,0)
        cam(mix((30,44,9),(20,38,5.5),e),mix((4,y-2,7),(0,y-1,8),e),(0,y,4),24,14)
        pole(S174,(8,y+6,14.5),lt-0.3,s=1.6) if lt<2.6 else pole(S6T,(8,y+6,14.5),lt-2.6,s=1.6)
        P('wk',TX[11]+1.5,y+15,0,t,2.2,amp=0.2,f=3); P('bk',TX[6]-1.2,y+16,0,t,2.4,tk=True,amp=0.12,f=3)
    elif i==1: # 1888 Brooklyn: grand hotel on the beach
        hotel6(Y0,0.9,t); PIL.location=(0,Y0,0); waves(t)
        cam(mix((-26,26,3.0),(-8,30,6.5),e),mix((-6,Y0,7),(2,Y0,8.5),e),(0,Y0,5),22,14)
        pole(S88,(-11,Y0+6,15.5),lt-0.3,s=1.5); pole(SBK,(-11,Y0+6,12.8),lt-1.4,s=1.0) if lt>1.4 else None
        P('lady',-6+0.5*lt,Y0+8,0,t,2.2,amp=0.08); P('o1',-3.5+0.4*lt,Y0+9,0,t,2.3,amp=0.06); P('kid',-1+0.9*lt,Y0+7.5,0,t,1.6,amp=0.25,f=3); P('bk',2.5,Y0+4.3,0.9+0.25,t,2.4,amp=0.06)
    elif i==2: # waves eat the sand under the back wall
        hotel6(Y0,0.9,t,shake=1); PIL.location=(0,Y0,0); waves(t,-21.0,1.6); SEA.location=(0,0,0.08+0.1*math.sin(t*2.2)); [setattr(o,'location',(0,o.location[1],SEA.location[2]+0.07)) for o in FO]
        for k,o in enumerate(SZ6): q=cl_((lt-0.4-0.6*k)/0.8); o.location=(26-k*6,-21.2+0.5*q,0.0-1.6*ease(q)); o.rotation_euler=(0.5*q,0,0.1*k)
        cam(mix((46,-38,2.4),(40,-33,3.6),e),(16,-15,3.5),(24,-20,1),24,14)
        pole(SDG,(24,-21,8.0),lt-0.8,s=1.3); SDG.rotation_euler=(0,0,math.pi+0.03*math.sin(t*4)); P('f1',33,-24,0,t,2.3,s='_shock',amp=0.15,f=3)
    elif i==3: # 500 feet long
        hotel6(Y0,0.9,t); PIL.location=(0,Y0,0); waves(t)
        x=mix((26,0,0),(-26,0,0),e)[0]; cam((x,26,4.2),(x*0.6,Y0,7.5),(x*0.6,Y0,6),20,14)
        ARRW.location=(0,Y0+3.5,17.5); ARRW.scale=(max(0.001,ease(cl_(lt/1.2))),1,1); pole(S500,(x*0.6,Y0+3,20.0),lt-0.6,s=1.3)
        P('o1',x*0.6+2,Y0+9,0,t,2.3,s='_shock',amp=0.1,f=2.5)
    elif i==4: # jacks lift it, 24 tracks laid
        z=0.9+0.25*ease(cl_(lt/2.5)); hotel6(Y0,z,t); PIL.location=(0,Y0,0); waves(t); tracks(cl_((lt-0.6)/3.0),t)
        for k in range(24): JK6[k].location=(TX[k]+1.36,Y0+2.6,0); JK6[k].scale=(0.8,0.8,0.8*cl_((lt*6-k*0.15)))
        cam(mix((-22,22,2.0),(-12,17,3.2),e),mix((-8,Y0+2,1.6),(-2,Y0+1,2.6),e),(-6,Y0+2,1.5),24,10)
        pole(S24,(-4,Y0+4,9.5),lt-1.2,s=1.2)
        for k,n in enumerate(('wk','wk2','f1','drv')): P(n,-12+k*3.2,Y0+4.2,0,t+0.3*k,2.1,amp=0.18,f=3.5)
    elif i==5: # 112 flat cars slide under
        hotel6(Y0,1.15-0.25*ease(cl_((lt-2.2)/0.8)),t); waves(t); tracks(); cars(Y0,cl_(lt/2.4)); PIL.location=(0,Y0,-0.6*ease(cl_((lt-2.2)/0.8)))
        cam(mix((14,16,1.2),(6,13,1.8),e),mix((2,Y0-1,1.0),(-4,Y0-2,1.6),e),(0,Y0,1),22,9)
        pole(S112,(-2,Y0+3.6,8.0),lt-0.8,s=1.1); P('wk',6,Y0+6.5,0,t,2.1,tk=True,amp=0.15,f=3)
    elif i==6: # six locomotives pull together
        y=Y0+1.6*ease(cl_((lt-1.6)/3.2)); hotel6(y,0.9,t); tracks(); cars(y); locos(y,t,1.0 if lt>1.2 else 0.3,1.0 if lt>1.2 else 0.5); waves(t); PIL.location=(0,Y0,-0.6)
        cam(mix((40,40,12),(26,34,8),e),mix((6,Y0+6,3),(2,Y0+4,5),e),(4,Y0+8,3),24,14)
        pole(S6E,(6,Y0+10,14.5),lt-0.6,s=1.3); P('bk',-6,Y0+22,0,t,2.4,tk=True,amp=0.15,f=3)
    elif i==7: # inch by inch, 600 feet inland
        y=Y0+1.6+9.0*e; hotel6(y,0.9,t); tracks(); cars(y); locos(y,t); waves(t); PIL.location=(0,Y0,-0.6); MK.location=(36,Y0+4,0)
        cam(mix((58,y+6,5),(52,y+14,9),e),(10,y-3,6),(20,y,4),22,14)
        pole(S600,(30,y+3,12.0),lt-0.5,s=1.4)
        for k,(n,dx) in enumerate((('lady',0),('o1',2.2),('kid',4.0),('f1',6.0))): P(n,34-dx,y+8+k*0.6,0,t+0.2*k,1.6 if n=='kid' else 2.3,amp=0.25,f=2.8)
    else: # 35 more years: sunset, cheering
        light('sunset') if lt>1.0 else None; Yn=Y0+10.6; hotel6(Yn,0.9,t); tracks(); waves(t)
        cam(mix((-6,32,3.0),(-3,42,6.5),e),mix((0,Yn,7),(0,Yn-4,9),e),(0,Yn+12,3),24,16)
        pole(S35,(0,Yn+5,17.5),lt-0.8,s=1.6)
        for k,(n,x) in enumerate((('bk',0),('lady',-2.2),('wk',2.2),('kid',-4.2),('o1',4.2),('wk2',-6.4),('f1',6.4),('drv',8.4))): P(n,x,Yn+12+0.8*(k%2),0,t+0.17*k,1.6 if n=='kid' else 2.3,tk=k%2==0,amp=0.35,f=2.4)
        hearts(0,Yn+12,4.5,t,6)
runloop()
