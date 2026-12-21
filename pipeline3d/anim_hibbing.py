# THE TOWN THAT MOVED (Hibbing, Minnesota 1919-21) — reuses anim_bricks.py western main street; movable houses on rolling logs house(), hotel that collapses, steam crawler crawler(), tractor, steel cables, terraced iron-ore pit ('pit'), dinner cutaway house, firewood + fire, 1914 bus.
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_hibbing')
SRC=open('/home/claude/bl/anim_bricks.py').read().replace("os.environ.setdefault('OUT','/home/claude/bl/anim_bricks'); ","")
HEAD=SRC[:SRC.index("BB.clear(); WHO=")]; MID=SRC[SRC.index("BB.clear(); WHO="):SRC.index("G=('prop','people')")]
exec(HEAD)
# ---------------- new props
WLA=[flat('hw%d'%k,c,0.85) for k,c in enumerate(((0.86,0.78,0.6),(0.55,0.66,0.72),(0.75,0.45,0.35),(0.62,0.7,0.5),(0.9,0.88,0.82)))]; RF=[flat('rf%d'%k,c,0.8) for k,c in enumerate(((0.35,0.2,0.16),(0.22,0.25,0.3),(0.4,0.3,0.22)))]
LOGM=flat('logm',(0.45,0.3,0.17),0.9); ORE=flat('ore',(0.55,0.2,0.08),0.95); ORE2=flat('ore2',(0.42,0.15,0.07),0.95); CABM=flat('cab',(0.15,0.15,0.17),0.4,0.8)
GRN2=flat('trg',(0.15,0.45,0.18),0.5); BUSM=flat('bus',(0.2,0.35,0.6),0.45); WIN=emis('winl',(1,0.78,0.4),0.9); SKYW=emis('skyw',(0.55,0.8,1.0),1.2)
def logs(e,n,span,z=-0.24,r=0.24,L=4.2):
    out=[]
    for k in range(n): o=cyl(r,L,(0,0,0),LOGM,(H,0,0),12); o.location=(-span/2+span*k/(n-1),0,z); o.parent=e; out.append(o)
    return out
def mkhouse(c,rf):
    e=empty(); m=WLA[c]
    par(mbox([(4.2,3.6,2.8,0,0,1.4)],m),e); par(prism(4.6,4.0,1.7,(0,0,2.8+0.85),RF[rf]),e)
    par(mbox([(0.9,0.08,1.9,-1.0,1.82,0.95)],WOOD),e); par(mbox([(0.8,0.08,0.8,1.0,1.82,1.6)],GLASS),e); par(mbox([(1.0,0.1,0.12,1.0,1.85,1.15),(0.1,0.1,0.95,1.0,1.85,1.6),(1.0,0.1,0.1,1.0,1.85,2.05)],CREAM),e)
    par(mbox([(0.8,0.08,0.7,0,1.98,3.25)],GLASS),e); par(mbox([(0.5,0.5,1.3,1.2,-0.8,3.9)],BRD),e); par(mbox([(4.4,3.8,0.2,0,0,0.1)],CREAM),e)
    return e,logs(e,3,3.0)
HS=[]; HL=[]
for k in range(14): e,l=mkhouse(k%5,k%3); HS.append(e); HL.append(l)
def house(k,x,y,z=0,rz=0,roll=False,s=1.0,tilt=0,shake=0,t=0):
    e=HS[k]; zz=0.48 if roll else 0; e.location=(x,y,z+zz+shake*0.03*abs(math.sin(t*17+k))); e.rotation_euler=(0,tilt+shake*0.01*math.sin(t*13+k),rz); e.scale=(s,)*3
    for j,o in enumerate(HL[k]): o.scale=(1,1,1) if roll else (0.001,)*3; o.rotation_euler=(H,-x/0.24,0)
# hotel (two storey, big sign)
HTE=empty(); par(mbox([(8,5,6,0,0,3)],flat('htw',(0.78,0.6,0.42),0.85)),HTE); par(mbox([(8.4,5.4,0.4,0,0,6.2),(8.6,0.4,1.4,0,2.55,6.6)],CREAM),HTE)
par(mbox([(1.0,0.08,1.1,-3+k*2,2.52,z) for k in range(4) for z in (1.6,4.4)],GLASS),HTE); par(mbox([(1.3,0.1,0.15,-3+k*2,2.56,z-0.62) for k in range(4) for z in (1.6,4.4)],CREAM),HTE)
text('HOTEL',(0,2.78,6.6),1.05,RED,HTE); HTL=logs(HTE,4,6.6,-0.24,0.26,5.6)
def hotel(x,y,roll=True,tilt=0,t=0,s=1.0):
    HTE.location=(x,y,0.5 if roll else 0); HTE.rotation_euler=(tilt,0,0); HTE.scale=(s,)*3
    for o in HTL: o.rotation_euler=(H,-x/0.26,0); o.scale=(1,1,1) if roll else (0.001,)*3
# steam crawler (nose -x)
CRE=empty(); [par(o,CRE) for o in [mbox([(5.4,0.9,1.0,0,s*1.15,0.55) for s in (-1,1)],BLK),mbox([(5.0,0.95,0.12,0,s*1.15,0.08+0.12*k) for s in (-1,1) for k in range(0)],BLK),cyl(0.8,4.0,(-0.3,0,2.0),CABM,(0,H,0),20),cyl(0.85,0.2,(-2.35,0,2.0),GOLD,(0,H,0),20),cyl(0.26,1.8,(-1.9,0,3.5),BLK,v=14),cyl(0.36,0.3,(-1.9,0,4.4),BLK,v=14),
  mbox([(1.8,2.6,0.15,1.85,0,3.7),(0.12,0.12,2.4,1.05,1.2,2.5),(0.12,0.12,2.4,1.05,-1.2,2.5),(0.12,0.12,2.4,2.65,1.2,2.5),(0.12,0.12,2.4,2.65,-1.2,2.5),(1.8,2.4,0.9,1.85,0,1.4)],RED),mbox([(5.2,1.9,0.5,0,0,1.15)],DARK)]]
CRW=[par(cyl(0.48,0.3,(x,s*1.62,0.55),STEEL,(H,0,0),12),CRE) for x in (-2.2,-0.75,0.75,2.2) for s in (-1,1)]
def crawler(x,y,t,s=1.0):
    CRE.location=(x,y,0.03*abs(math.sin(t*9))); CRE.rotation_euler=(0.01*math.sin(t*7),0,0); CRE.scale=(s,)*3; [setattr(w,'rotation_euler',(H,-x/0.48,0)) for w in CRW]
def smoke(x,y,z,t,n=12,drift=2.5):
    for k in range(n): q=(t*0.8+k/n)%1; SMO[k].location=(x+drift*q,y+0.4*math.sin(k*2.1),z+3.2*q); SMO[k].scale=((0.35+1.05*q)*(1-0.4*q),)*3
# tractor (nose -x)
TRE=empty(); [par(o,TRE) for o in [mbox([(2.4,0.9,0.8,-0.3,0,1.1),(0.5,0.9,1.1,1.0,0,1.3)],GRN2),cyl(0.12,0.9,(-1.0,0,1.9),BLK,v=10),mbox([(0.6,0.6,0.15,1.0,0,2.0)],BLK)]]
TRR=[r for x,r in ((1.0,0.75),(-1.2,0.42)) for s in (-1,1)]; TRW=[par(cyl(r,0.35,(x,s*0.75,r),BLK,(H,0,0),16),TRE) for x,r in ((1.0,0.75),(-1.2,0.42)) for s in (-1,1)]
def tractor(x,y,t,s=1.0):
    TRE.location=(x,y,0.03*abs(math.sin(t*11))); TRE.scale=(s,)*3; [setattr(w,'rotation_euler',(H,-x/r,0)) for w,r in zip(TRW,TRR)]
CBL=[box(1,0.07,0.07,(0,0,0),CABM) for k in range(2)]
def cable(k,a,b):
    a=Vector(a); b=Vector(b); d=b-a; o=CBL[k]; o.location=(a+b)/2; o.scale=(max(0.01,d.length),1,1); o.rotation_euler=(0,-math.atan2(d.z,math.hypot(d.x,d.y)),math.atan2(d.y,d.x))
# dinner cutaway house
DIN=empty(); [par(o,DIN) for o in [mbox([(4.6,4.0,0.2,0,0,0.1)],CREAM),mbox([(4.6,0.15,3.0,0,-1.95,1.6),(0.15,4.0,3.0,-2.25,0,1.6),(0.15,4.0,3.0,2.25,0,1.6)],WLP),prism(5.0,4.4,1.7,(0,0,3.1+0.85),RF[0]),
  mbox([(1.2,0.08,1.0,0.9,-1.86,2.0)],SKYW),mbox([(2.4,1.2,0.1,0,-0.3,1.05),(1.4,0.1,0.08,0,0.3,1.08)],WOOD),mbox([(0.1,0.1,0.9,x,y,0.55) for x in (-1.1,1.1) for y in (-0.8,0.2)],WOOD),mbox([(0.16,0.25,0.03,-1.0+k*0.7,-0.3,1.11) for k in range(4)],WHITE),
  ball((0.2,0.2,0.2),(0,-0.4,1.25),flat('pot',(0.7,0.35,0.1),0.4),2),mbox([(4.6,0.12,0.25,0,1.95,0.25)],WOOD)]]
DLAMP=par(ball((0.25,0.25,0.25),(0,-0.3,2.9),WIN,2),DIN); DCUP=[par(cyl(0.1,0.22,(-0.65+k*1.3,-0.1,1.2),WHITE,v=10),DIN) for k in range(2)]; DLG=logs(DIN,3,3.4,-0.24,0.24,4.4)
def dinner(x,y,t):
    DIN.location=(x,y,0.48+0.025*abs(math.sin(t*15))); DIN.rotation_euler=(0,0.008*math.sin(t*11),0); [setattr(o,'rotation_euler',(H,-x/0.24,0)) for o in DLG]
    for k,c in enumerate(DCUP): c.location=(-0.65+k*1.3,-0.1+0.03*math.sin(t*19+k),1.2+0.04*abs(math.sin(t*15+k)))
# planks + fire
PLM=proto([box(1.7,0.28,0.14,(0,0,0),WOOD)],'plank'); PLM2=proto([box(1.4,0.24,0.14,(0,0,0),PINE)],'plank2'); PLK=[inst((PLM,PLM2)[k%2],(0,0,-60)) for k in range(36)]
FIR=empty(); FLM=[par(cyl(0.35-0.08*k,1.2-0.2*k,(0.15*math.sin(k*2),0.15*math.cos(k*2),0.6),emis('fl%d'%k,(1,0.25+0.15*k,0.02),1.4),v=10,r2=0.02),FIR) for k in range(3)]
# bus (nose -x)
BSE=empty(); [par(o,BSE) for o in [mbox([(6.2,2.0,1.5,0,0,1.55)],BUSM),mbox([(6.3,2.1,0.15,0,0,3.0),(1.2,2.0,0.9,-3.0,0,1.15)],CREAM),mbox([(0.85,0.06,0.65,-2.2+k*1.05,1.02,2.45) for k in range(5)],GLASS),mbox([(6.2,0.06,0.14,0,1.03,1.55)],GOLD)]]
text('HIBBING - ALICE',(0.2,1.06,1.15),0.38,WHITE,BSE); BSW=[par(cyl(0.5,0.3,(x,s*1.0,0.5),BLK,(H,0,0),16),BSE) for x in (-2.3,2.0) for s in (-1,1)]
def bus(x,y,t):
    BSE.location=(x,y,0.04*abs(math.sin(t*10))); [setattr(w,'rotation_euler',(H,-x/0.5,0)) for w in BSW]
N1919=big('1919',1.7,YE); HIBS=big('HIBBING, MINNESOTA',0.6,BLK,7.2,PINE,WOOD); IRO=big('IRON ORE',1.1,RED,5.6,CREAM,RED); MOV=big('WE MOVE YOUR TOWN!',0.55,BLK,6.6,CREAM,NAVY); M2=big('2 MILES',1.2,YE); N188=big('188',2.0,YE); Y2=big('1919 - 1921',0.75,BLK,5.4,CREAM,LGRN); NEW=big('NEW DOWNTOWN',0.62,BLK,6.0,CREAM,LGRN); FW=big('FIREWOOD',0.8,RED,5.0,CREAM,RED); BUSS=big('1914',1.6,YE)
NS=[N1919,HIBS,IRO,MOV,M2,N188,Y2,NEW,FW,BUSS]
endset('hib')
# iron-ore pit: terraces around (0,-20)
PC=-20; RR=[15-2.2*k for k in range(6)]; HH=1.3
def ring(ri,ro,zt,m,th=9):
    return mbox([(2*ro,ro-ri,th,0,PC+s*(ri+ro)/2,zt-th/2) for s in (-1,1)]+[(ro-ri,2*ri,th,s*(ri+ro)/2,PC,zt-th/2) for s in (-1,1)],m)
ring(RR[0],90,0,DRY,1); ground(0,12,40,10,40)
for k in range(1,6): ring(RR[k],RR[k-1],-k*HH,(ORE,ORE2)[k%2])
mbox([(2*RR[5],2*RR[5],1,0,PC,-6*HH-0.5)],ORE2)
endset('pit')
# ---------------- people & helpers from bricks
MID=MID.replace("WHO={'post':'postman','bk':'boss','drv':'driver','gov':'gov','cl':'clerk','f1':'farmer','kid':'kid','lady':'clerk2','w1':'artist','o1':'old1'}","WHO={'bk':'boss','drv':'driver','f1':'farmer','kid':'kid','lady':'clerk2','o1':'old1','wk':'worker','wk2':'worker2'}")
MID=MID.replace("+[e for e,_ in OX]","+[e for e,_ in OX]+HS+[HTE,CRE,TRE,DIN,FIR,BSE]+NS+PLK+CBL")
exec(MID)
G=('prop','people','hib'); TW=('sav','town','flag')+G
T=[0,4.3,7.3,11.3,15.2,17.5,21.8,24.0,27.0,28.3,34.4,36.6,38.3,40.8,44.6,46.7,50.8,54.86]
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); mode('day'); C.data.dof.use_dof=True; BGW.inputs['Strength'].default_value=0.9; FLP.rotation_euler=(0,0.05*math.sin(t*3),0.3*math.sin(t*2.3))
    if i==0: # your house rolls down the street, you wake up inside
        use(*TW); x=6-lt*1.6; house(0,x,-2.5,roll=True,shake=1,t=t); crawler(x-7.2,-2.5,t); smoke(x-7.2-1.9,-2.5,4.4,t); cable(0,(x-4.6,-2.1,1.0),(x-2.1,-2.1,0.9)); cable(1,(x-4.6,-2.9,1.0),(x-2.1,-2.9,0.9))
        cam(mix((x+5.5,8.5,1.6),(x+2.5,9.5,2.6),e),(x-0.5,-2.5,2.2),(x,-2.5,2),24,11); P('lady',x+1.0,-0.45,0.68,t,1.9,s='_shock',amp=0.12,f=4); P('kid',x+3.6,1.8,0,t,1.6,s='_shock',amp=0.2,f=3); P('o1',x+5.0,0.4,0,t,2.2,s='_shock',amp=0.1)
        for k in range(1,4): house(k,14+k*6-lt*0.0,-3.0,roll=False)
    elif i==1: # Hibbing, Minnesota 1919
        use(*TW); cam(mix((-8,15,7.5),(4,13,4.0),e),mix((-2,-6,2.5),(1,-5,3.2),e),(0,-3,2),24,11)
        for k,(x,y) in enumerate(((5.6,-3.5),(-5.6,-3.5),(16,-3.5),(-16,-3.5),(10.8,3.6),(-10.8,3.6))): house(k,x,y,rz=math.pi if y>0 else 0)
        popin(HIBS,(0,-2.5,6.6),(lt-0.2)/0.3,0.95,0.03*math.sin(t*4)); popin(N1919,(0,-2.5,4.4),(lt-1.6)/0.3,1.1); P('f1',-1.5+lt*0.5,1.0,0,t,2.3,amp=0.12,f=2.6); P('lady',1.8-lt*0.4,0.5,0,t,2.2,amp=0.12,f=2.6); P('kid',0.2,1.8,0,t,1.6,amp=0.25,f=3)
    elif i==2: # the town sits on a fortune in iron ore: pit behind the houses
        use('pit',*G); cam(mix((2,9,3.0),(0,12,13),e),mix((0,-2,2.5),(0,-14,-2),e),(0,-8,0),22,11)
        for k in range(6): house(k,-11+k*4.4,-1.0,rz=0.05*math.sin(k*3))
        popin(IRO,(0,-12,1.5+1.0*e),(lt-1.4)/0.3,1.3,0.04*math.sin(t*4)); P('f1',-1.8,3.2,0,t,2.3,s='_shock' if lt>1.6 else '',amp=0.12); P('kid',1.6,3.6,0,t,1.6,amp=0.25)
        for k in range(8): popin(COI[k],(-6+k*1.7,PC+5+1.2*math.sin(k),-4*HH+0.6+0.3*abs(math.sin(t*3+k))),(lt-1.6-0.08*k)/0.3,1.6,t*2+k)
    elif i==3: # the mining company wants the ore
        use('pit',*G); cam(mix((-2.0,6.6,2.0),(0.8,5.4,2.6),e),(0,-1,2.6),(0,-0.6,2),24,11); P('bk',0,-0.6,0,t,2.7,tk=True,amp=0.1)
        coins(2.6,-1.2,10,0,cl_((lt-0.4)/1.2)); coins(-2.6,-1.2,8,10,cl_((lt-0.9)/1.2))
        for k in range(3): house(k,-7+k*7,-5.0)
    elif i==4: # crazy offer: we'll move your entire town
        use(*TW); cam(mix((1.5,9.5,2.2),(-0.5,11.5,3.6),e),mix((0,-2,3.0),(0,-3,3.6),e),(0,-1,2),24,11); P('bk',1.6,0.6,0,t,2.6,tk=True,amp=0.2,f=3); P('f1',-1.7,0.8,0,t,2.4,s='_shock',amp=0.25,f=3.4)
        for k in range(4): q=cl_((lt-0.3-0.15*k)/0.4); house(k,(-9,-3,3,9)[k],-5.5,z=1.2*abs(math.sin(t*5+k))*q,rz=0.15*math.sin(t*4+k)*q)
        popin(MOV,(0,-1.5,5.6),(lt-0.1)/0.3,0.85,0.04*math.sin(t*5))
    elif i==5: # workers slide giant logs under the house
        use(*TW); cam(mix((5.5,6.5,1.2),(3.0,7.5,2.0),e),(0,-2.5,1.2),(0,-2.5,1),24,11); lift=cl_(lt/0.5); house(0,0,-2.5,z=-0.48*(1-lift),roll=True)
        for j,o in enumerate(HL[0]): q=cl_((lt-0.4-0.9*j)/0.8); o.location=(-1.5+1.5*j,6*(1-ease(q)),-0.24); o.rotation_euler=(H,-6*(1-q)/0.24,0)
        j=min(2,int(max(0,lt-0.4)/0.9)); P('wk',-1.5+1.5*j+0.3,1.8+4*(1-ease(cl_((lt-0.4-0.9*j)/0.8))),0,t,2.2,amp=0.12,f=3); P('wk2',3.4,0.6,0,t,2.2,tk=True,amp=0.1)
        house(1,-8,-3.5,roll=True); house(2,8.5,-3.5)
    elif i==6: # chain them with steel cables
        use(*TW); house(0,0,-2.5,roll=True); crawler(-7.4,-2.5,t); smoke(-9.3,-2.5,4.4,t); g=ease(cl_(lt/1.0))
        cable(0,(-4.8,-2.1,1.0),(-4.8+2.7*g,-2.1,1.0-0.1*g)); cable(1,(-4.8,-2.9,1.0),(-4.8+2.7*g,-2.9,1.0-0.1*g))
        cam(mix((-1.5,6.0,1.6),(-3.5,7.5,2.6),e),(-3.4,-2.5,1.4),(-3.4,-2.5,1),24,11); P('wk',-3.4,-0.6,0,t,2.2,tk=True,amp=0.25,f=4); P('drv',-5.2,-2.5,2.0,t,1.7,amp=0.05)
    elif i==7: # tractors and a huge steam crawler drag them
        use(*TW); x=8-lt*1.4; crawler(x-7.4,-2.5,t); smoke(x-9.3,-2.5,4.4,t); house(0,x,-2.5,roll=True,shake=1,t=t); cable(0,(x-4.8,-2.1,1.0),(x-2.1,-2.1,0.9)); cable(1,(x-4.8,-2.9,1.0),(x-2.1,-2.9,0.9))
        tractor(x-4+0.2*math.sin(t),2.5,t); house(1,x+6.5,2.5,roll=True,shake=1,t=t,rz=0); cam(mix((x-11,9.5,1.4),(x-3,11,3.0),e),(x-3.5,-0.5,2.0),(x-3,0,1.5),24,11); P('drv',x-6.0,-2.5,2.0,t,1.7,amp=0.05,f=4); P('wk',x-1,1.0,0,t,2.2,amp=0.15,f=3)
    elif i==8: # two miles south
        use(*TW); cam(mix((-6,18,10),(4,16,7),e),(0,-3,1.5),(0,-3,2),24,11)
        for k in range(4): x=-6+k*7.6-lt*1.3; house(k,x,-3.0,roll=True,shake=1,t=t)
        crawler(-13-lt*1.3,-3.0,t); smoke(-14.9-lt*1.3,-3.0,4.4,t); cable(0,(-10.4-lt*1.3,-3.0,1.0),(-8.1-lt*1.3,-3.0,0.9)); popin(M2,(1,-3,6.5),(lt-0.1)/0.3,1.3,0.05*math.sin(t*4))
    elif i==9: # families eat dinner while the house rolls
        use(*TW); x=4-lt*0.9; dinner(x,-2.5,t); cam(mix((x+1.8,5.6,2.3),(x-1.2,4.8,2.7),e),(x,-2.8,1.9),(x,-2.5,1.8),24,9)
        P('lady',x-1.25,-0.9,0.65,t,1.7,tk=lt>2.7,amp=0.05,f=6); P('f1',x+1.25,-0.9,0.65,t,1.8,amp=0.05,f=6); P('kid',x,-1.25,0.65,t,1.35,s='_talk' if int(t*3)%2 else '',amp=0.06,f=6)
        DLAMP.location=(0.1*math.sin(t*3),-0.3,2.9); house(1,x+9,-4.0,roll=False); house(2,x-9,-4.0)
    elif i==10: # the hotel goes too
        use(*TW); x=6-lt*0.9; hotel(x,-3.5,t=t); crawler(x-9.5,-3.5,t); smoke(x-11.4,-3.5,4.4,t); cable(0,(x-6.9,-3.1,1.0),(x-4.0,-3.1,1.0)); cable(1,(x-6.9,-3.9,1.0),(x-4.0,-3.9,1.0))
        cam(mix((x+4,12,2.0),(x-1,14,4.5),e),(x-2,-3.5,3.4),(x,-3.5,3),24,11); P('o1',x+2.8,2.2,0,t,2.3,amp=0.1); P('wk',x-1.0,1.4,0,t,2.2,amp=0.15,f=3)
    elif i==11: # slips off the rollers and collapses
        use(*TW); x=4.0; f=cl_((lt-0.35)/0.7); cam(mix((6.5,7.5,2.0),(4.5,9.5,3.6),e),(x,-3.5,2.4),(x,-3.5,2),24,11); dust(x,-1.8,lt-0.9,2.6,12)
        if lt<1.05: hotel(x-lt*0.5,-3.5-1.5*f*f,tilt=-1.3*f*f,t=t)
        for k in range(36):
            if lt>=1.05: q=lt-1.05; vx=6*math.sin(k*2.4); vy=3*math.sin(k*1.3)+2; vz=4+3*math.sin(k*1.7); PLK[k].location=(x+vx*q*1.1,-4+vy*q*1.1,max(0.1,1+vz*q-6*q*q)); PLK[k].rotation_euler=(k+q*6,q*4,k)
        popin(EXC,(x,-1,5.6),(lt-1.0)/0.25,1.4,0.1*math.sin(t*12)); P('o1',x+3.5,2.4,0,t,2.3,s='_shock' if lt>0.9 else '',amp=0.2,f=3); P('wk',x-3.2,2.0,0,t,2.2,s='_shock' if lt>0.6 else '',amp=0.2,f=3)
    elif i==12: # became firewood for the winter
        use(*TW); mode('sunset'); cam(mix((2,8,2.0),(-1,7,2.6),e),(0,-1.5,1.6),(0,-1.5,1.4),24,10)
        for k in range(30): r=k//8; j=k%8; PLK[k].location=(-2.6+(j-3.5)*0.32+0.1*r,-1.8,0.08+r*0.15); PLK[k].rotation_euler=(0,0,H+0.2*math.sin(k*3))
        FIR.location=(1.3,-1.4,0); [setattr(o,'scale',(1+0.15*math.sin(t*19+k),1+0.15*math.cos(t*17+k),1+0.3*math.sin(t*23+k*2))) for k,o in enumerate(FLM)]
        popin(FW,(0,-2.5,4.7),(lt-0.3)/0.3,0.85,0.03*math.sin(t*4)); P('kid',2.6,0,0,t,1.6,tk=True,amp=0.15); P('o1',0.0,0.6,0,t,2.2,amp=0.08)
        PLK[34].location=(-1.1+0.4*math.sin(t*2),0.8,1.3); PLK[34].rotation_euler=(0,0,0.3); P('wk2',-1.2+0.4*math.sin(t*2),0.6,0,t,2.2,amp=0.18,f=3)
    elif i==13: # 188 buildings in about two years
        use(*TW); cam(mix((10,20,13),(-4,18,9),e),(0,-3,1),(0,-3,1),24,11)
        for k in range(12): row=k%2; x=-22+(k//2)*7.5-lt*1.6+row*3.5; house(k,x,(-4.5,1.5)[row],roll=True,shake=1,t=t)
        popin(N188,(0,-3,7.0),(lt-1.3)/0.3,1.4,0.04*math.sin(t*4)); popin(Y2,(0,-3,4.8),(lt-0.1)/0.3,1.0)
    elif i==14: # brand new downtown
        use(*TW); cam(mix((-6,13,2.4),(5,12,4.2),e),(0,-3,2.6),(0,-3,2),24,11)
        for k,(x,y) in enumerate(((5.6,-3.5),(-5.6,-3.5),(16,-3.5),(-16,-3.5))): q=cl_((lt-0.2*k)/0.5); house(k,x+4*(1-ease(q)),y,z=0.8*math.sin(q*math.pi),roll=q<1)
        popin(NEW,(0,-2.5,6.4),(lt-0.4)/0.3,1.0); P('lady',-1.2,1.4,0,t,2.2,tk=True,amp=0.25,f=3); P('kid',0.6,1.8,0,t,1.6,amp=0.3,f=3); P('f1',2.2,1.2,0,t,2.3,amp=0.25,f=3); hearts(0,-2,5.2,t,5) if lt>1 else None
    elif i==15: # the bus line
        use(*TW); x=7-lt*2.4; bus(x,-1.5,t); cam(mix((x-6,9,1.8),(x-2,8.5,2.6),e),(x,-1.5,1.8),(x,-1.5,1.5),24,11); trail(x+3.5,-1.5,t,-1); popin(BUSS,(x+0.3,-1.5,4.7),(lt-0.3)/0.3,0.9)
        P('drv',x-2.6,-1.2,1.0,t,1.7,amp=0.04,f=5); P('lady',x-0.5,-1.3,1.05,t,1.5,amp=0.05,f=5); P('kid',x+1.2,-1.3,1.05,t,1.2,amp=0.08,f=5)
        for k in range(2): house(k,(5.6,-5.6)[k],-6.0)
    else: # finale
        use(*TW); cam(mix((1.4,9.5,2.2),(-0.6,12.5,3.4),e),mix((0,0,2.5),(0,-3,3.6),e),(0,0,2),24,11)
        for k,(x,y) in enumerate(((5.6,-4.5),(-5.6,-4.5),(12,-4.5),(-12,-4.5))): house(k,x,y)
        for k,(n,x,y) in enumerate((('bk',0,0.9),('f1',-1.7,0.4),('drv',1.7,0.4),('lady',-3.2,-0.6),('wk',3.2,-0.6),('kid',0.9,1.6))): P(n,x,y,0,t+0.17*k,1.6 if n=='kid' else 2.4,tk=k%2==0,amp=0.35,f=2.4)
        hearts(0,-2.5,5.2,t,6)
_clr=clr
def clr():
    _clr()
    for k in range(len(HS)): HS[k].rotation_euler=(0,0,0); HS[k].scale=(1,1,1)
    for k,o in enumerate(PLK): o.location=(0,0,-90)
    for o in CBL: o.location=(0,0,-90)
    for k,l in enumerate(HL):
        for j,o in enumerate(l): o.location=(-1.5+1.5*j,0,-0.24); o.scale=(1,1,1)
    for o in SMO: o.location=(0,0,-90)
    for o in COI: o.scale=(1,1,1)
exec(SP[SP.index('S.cycles.samples=5;'):])
