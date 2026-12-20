# THE BANK THAT CAME BY MAIL (Vernal, Utah 1916) — western main street shop(), post office (outside + inside), brick bank that builds itself bank(q), mail truck mtruck(), hill road, Washington steps, crates/bricks/stamps. Reuses anim_baboon.py train/station/ox cart.
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_bricks'); BA=open('/home/claude/bl/anim_baboon.py').read()
def bsec(a,b): return BA[BA.index(a):BA.index(b,BA.index(a))]
A_=BA[:BA.index('# ---- lever frame')].replace("'UITENHAGE',(0,0.1,0),0.95","'SALT LAKE CITY',(0,0.1,0),0.72").replace('(1.75,1.35,0.6)','(2.3,1.25,0.62)').replace('k,rl.uniform(0.9,1.7))','k,rl.uniform(0.3,0.62))')
CR_='''
PAP=flat('pap',(0.62,0.42,0.22),0.85); BRD=flat('brd',(0.62,0.13,0.07),0.75); BRD2=flat('brd2',(0.75,0.22,0.11),0.75); STP=flat('stp',(0.08,0.35,0.75),0.6)
CRM=proto([box(1.16,0.76,0.52,(0,0,0.31),BRD)]+[mbox([(1.25,0.06,0.15,0,s*0.41,z) for s in (-1,1) for z in (0.09,0.31,0.53)]+[(0.06,0.85,0.15,s*0.6,0,z) for s in (-1,1) for z in (0.09,0.31,0.53)],PINE),mbox([(0.09,0.9,0.62,s*0.58,0,0.31) for s in (-1,1)],PINE2),box(0.62,0.03,0.4,(0.05,0.45,0.31),WHITE),box(0.17,0.04,0.21,(-0.13,0.455,0.36),STP),mbox([(0.22,0.04,0.035,0.17,0.455,z) for z in (0.25,0.33,0.41)],BLK)],'mcrate')
'''
A_=A_.replace("exec(sec('def stack('",CR_+"exec(sec('def stack('",1); exec(A_); exec(bsec('OXM=flat(','# ---- cottage room')); exec(sec('def popin(','def war(',WO))
LB=flat('lb',(0.04,0.22,0.75),0.4); LG=flat('lg',(0.04,0.5,0.12),0.4); YE=emis('ye',(1,0.16,0.0),1.1); GRN=emis('grn',(0.03,0.62,0.09),1.2); REDE=emis('rede',(1,0.04,0.02),1.2)
exec(bsec('def big(','SA=big('))
# ---- western main street: false-front shops, post office, flag
def shop(x,y,w,h,m,trim,sign,sz):
    mbox([(w,8,h,x,y-4,h/2)],m); mbox([(w+0.2,0.3,h+1.5,x,y,(h+1.5)/2)],m); mbox([(w+0.6,0.6,0.3,x,y+0.05,h+1.55)]+[(0.3,0.4,h+1.4,x+s*(w/2),y+0.05,h/2+0.7) for s in (-1,1)],trim)
    mbox([(1.3,0.12,2.5,x,y+0.18,1.25)],WOOD); mbox([(1.9,0.12,1.6,x+s*w*0.31,y+0.18,1.7) for s in (-1,1)],trim); mbox([(1.6,0.16,1.3,x+s*w*0.31,y+0.18,1.7) for s in (-1,1)],GLASS)
    box(w,2.2,0.12,(x,y+1.2,3.05),IRON,(-0.1,0,0)); mbox([(0.14,0.14,3.0,x+s*(w/2-0.2),y+2.1,1.5) for s in (-1,1)],WOOD); mbox([(w,2.6,0.25,x,y+1.3,0.1)],PINE)
    e=empty((x,y+0.22,h+0.55)); par(mbox([(w*0.86,0.08,1.25,0,0,0)],trim),e); text(sign,(0,0.08,0),sz,BLK,e)
mbox([(160,11,0.06,0,-2,0.0)],PATH); SHW=[flat('sh%d'%k,c,0.85) for k,c in enumerate(((0.85,0.72,0.45),(0.42,0.6,0.62),(0.72,0.36,0.26),(0.6,0.66,0.42)))]
for x,w,h,c,s,z in ((11.4,8,3.6,0,'SALOON',0.95),(20.6,8.5,4.0,3,'HOTEL',1.0),(-11.4,8,3.8,1,'BAKERY',0.9),(-20.6,8.5,3.5,2,'STABLE',0.95)): shop(x,-10,w,h,SHW[c],CREAM,s,z)
ground(0,7,26,3,60); endset('town')
shop(0,-10,10.5,4.2,flat('pow',(0.86,0.85,0.78),0.8),NAVY,'',1); e=empty((0,-9.65,4.75)); text('POST OFFICE',(0,0.06,0),1.12,WHITE,e); endset('po')
FLG=empty((6.3,-8.4,0)); par(cyl(0.09,9.5,(0,0,4.75),WHITE,v=10),FLG); FLP=empty((0,0,8.3)); FLP.parent=FLG
par(mbox([(3.4,0.05,0.16,-1.75,0,-1.0+k*0.32) for k in range(7)],RED),FLP); par(mbox([(3.4,0.045,0.16,-1.75,0,-0.84+k*0.32) for k in range(6)],WHITE),FLP); par(mbox([(1.4,0.07,1.1,-0.75,0,0.42)],NAVY),FLP); par(mbox([(0.09,0.1,0.09,-0.25-0.25*i,0,0.05+0.25*j) for i in range(5) for j in range(4)],WHITE),FLP); endset('flag')
# ---- the brick bank (16 courses that drop in)
BW,NC=12.0,16; CH_=0.44; BKE=empty(); OP=[(-1.2,1.2,0,3.0),(2.4,4.6,0.9,3.0),(-4.6,-2.4,0.9,3.0),(-4.6,-2.4,4.4,6.1),(-1.1,1.1,4.4,6.1),(2.4,4.6,4.4,6.1)]; CRS=[]; BRB=tex('brickb','red_brick_03',0.5,(1.5,0.85,0.72))
for k in range(NC):
    z=(k+0.5)*CH_; cut=sorted((a,b) for a,b,lo,hi in OP if lo-0.1<z<hi); xs=[-BW/2]+[v for ab in cut for v in ab]+[BW/2]; L_=[(b-a,0.5,CH_,(a+b)/2,0,z) for a,b in zip(xs[::2],xs[1::2])]+[(0.5,8,CH_,s*(BW/2-0.25),-4,z) for s in (-1,1)]
    CRS.append(par(mbox(L_,BRB),BKE))
par(mbox([(BW-1.1,0.2,6.9,0,-0.5,3.45)],flat('inn',(0.10,0.13,0.2),0.15,0.3)),BKE); par(mbox([(0.2,0.3,7.0,-5.6+k*1.4,-0.75,3.5) for k in range(9)]+[(11.4,0.3,0.2,0,-0.75,z) for z in (2.3,4.6,7.0)],PINE),BKE)
TRM=empty(); TRM.parent=BKE; [par(o,TRM) for o in (mbox([(BW+0.7,1.0,0.45,0,-0.1,7.25),(BW+0.3,0.8,0.3,0,-0.1,7.6),(BW+0.2,0.6,0.85,0,0.02,3.65)]+[(b-a+0.4,0.6,0.18,(a+b)/2,0.05,lo-0.05) for a,b,lo,hi in OP[1:]]+[(0.09,0.12,hi-lo,(a+b)/2,0,(hi+lo)/2) for a,b,lo,hi in OP[1:]],CREAM),mbox([(2.1,0.2,2.9,0,-0.1,1.45)],WOOD),mbox([(0.5,0.6,3.1,s*1.45,0.35,1.55) for s in (-1,1)]+[(4.0,1.6,0.25,0,0.8,0.1)],CREAM),mbox([(0.12,0.1,0.5,s*0.2,0.05,1.4) for s in (-1,1)],GOLD))]
text('BANK OF VERNAL',(0,0.36,3.65),0.72,BLK,TRM); BNK_=[BKE,TRM]+CRS; endset('bank')
def bank(x,y,q,s=1,t=0):
    BKE.location=(x,y,0); BKE.scale=(s,)*3
    for k,c in enumerate(CRS): u=cl_(q*NC-k); c.location=(0,0,3.2*(1-u)**2 if u>0 else 0); c.scale=(1,1,1) if u>0.02 else (0.001,)*3
    u=cl_((q-1)/0.12); TRM.scale=(max(0.001,u*(1+0.25*math.sin(u*math.pi))),)*3
# ---- post office interior
box(16,10,0.1,(0,0,-0.05),tex('flr','forest_ground_04',0.6,(1.6,1.0,0.6))); mbox([(0.03,10,0.02,-8+k*0.7,0,0.005) for k in range(24)],DARK); WLP=flat('wlp',(0.30,0.5,0.42),0.9); mbox([(16,0.2,14,0,-3.8,7),(0.2,7,14,-6,-1,7),(0.2,7,14,6,-1,7)],WLP); mbox([(16,0.12,0.5,0,-3.66,0.25)],CREAM)
mbox([(0.1,0.7,3.2,-5.6+k*0.8,-3.4,2.5) for k in range(6)]+[(4.1,0.7,0.1,-3.6,-3.4,0.95+k*0.62) for k in range(6)],WOOD); mbox([(0.5,0.4,0.28,-5.2+0.8*(k%5),-3.35,1.15+0.62*(k//5)) for k in range(25) if k%4!=1],CREAM); mbox([(0.5,0.42,0.25,-5.2+0.8*(k%5),-3.33,1.15+0.62*(k//5)) for k in range(25) if k%4==1],PAP)
box(2.2,0.1,2.0,(3.4,-3.65,2.9),CREAM); box(1.9,0.12,1.7,(3.4,-3.63,2.9),emis('sky',(0.55,0.8,1.0),1.3)); mbox([(0.1,0.16,1.7,3.4,-3.62,2.9),(1.9,0.16,0.1,3.4,-3.62,2.9)],CREAM); endset('pin')
mbox([(7.5,1.1,1.1,0,0,0.55)],WOOD); mbox([(7.8,1.4,0.12,0,0,1.15)],PINE); mbox([(0.9,0.06,0.7,-3+k*1.2,0.56,0.55) for k in range(6)],PINE2); endset('ctr')
# ---- Washington: columned building
STM=flat('stm',(0.9,0.89,0.85),0.6); mbox([(30-k*0.6,12-k*0.9,0.28,0,-14-k*0.1,0.14+k*0.28) for k in range(6)],STM); mbox([(24,6,8,0,-18,5.7)],STM); mbox([(25,8.5,1.1,0,-14.8,9.6)],STM)
for k in range(8): cyl(0.55,7.4,(-10.5+k*3,-11.6,5.3),STM,v=20); box(1.4,1.4,0.35,(-10.5+k*3,-11.6,1.8),STM); box(1.4,1.4,0.35,(-10.5+k*3,-11.6,8.9),STM)
o=prism(25,8.5,3.2,(0,-14.8,11.7),STM); o.rotation_euler=(0,0,0); mbox([(1.4,0.2,3.6,-6+k*3,-14.9,3.6) for k in range(5)],DARK); mbox([(60,16,0.06,0,2,0.0)],CONC); mbox([(80,30,0.05,0,-10,-0.02)],GRASS); endset('wash')
# ---- hill road
SL=0.20
def hz(x): return SL*x
def hd(x,y): b=hz(max(-60,min(60,x))); return b+(0 if abs(y)<4.2 else (0.5*NZ.noise((x*0.2,y*0.2,2))*ease_((abs(y)-4.2)/3) if y>0 else ease_((-4.2-y)/9)*(5+4*NZ.noise((x*0.09,y*0.09,3)))))
grid(rng(-90,90,100),rng(-60,14,60),hd,[DRY,ROCK],lambda h:0,'hill'); o=mbox([(130,5.2,0.08,0,0,0)],PATH); o.rotation_euler=(0,-math.atan(SL),0); o.location=(0,0,0.05)
for k in range(16): x=rl.uniform(-45,45); y=rl.choice((rl.uniform(-12,-6),rl.uniform(-9,-5))); inst(ACA[k%3],(x,y,hd(x,y)-0.1),k,rl.uniform(0.3,0.55))
endset('hill')
# ---- mail truck (nose +x)
TG=flat('tgr',(0.05,0.22,0.12),0.35,0.1); MT=empty(); MTB=empty(); MTB.parent=MT
for o in [box(6.4,1.3,0.22,(0,0,1.0),BLK),box(1.5,1.35,0.95,(2.5,0,1.6),TG,bev=0.1),box(0.12,1.2,0.85,(3.28,0,1.6),GOLD),box(1.3,1.9,0.9,(1.1,0,1.5),TG),box(1.9,2.1,0.12,(0.9,0,3.35),TG),box(3.9,2.2,0.14,(-1.6,0,1.25),PINE)]+[box(0.09,0.09,1.5,(x,y,2.6),BLK) for x in (0.1,1.7) for y in (-0.95,0.95)]+[mbox([(3.9,0.1,0.28,-1.6,s*1.08,1.5) for s in (-1,1)]+[(0.1,2.2,0.28,x,0,1.5) for x in (-3.5,0.3)],PINE2)]+[ball((0.12,0.2,0.2),(3.35,s*0.8,1.75),GOLD,2) for s in (-1,1)]+[box(1.5,0.45,0.1,(2.4,s*0.98,1.25),BLK) for s in (-1,1)]: par(o,MTB)
par(mbox([(2.9,0.07,0.75,-1.6,1.15,1.62)],CREAM),MTB); text('U.S. MAIL',(-1.6,1.2,1.62),0.55,BLK,MTB)
LOAD=[inst(CRM,(-2.85+(k%3)*1.28,(-0.5,0.5)[(k//3)%2],1.33+0.62*(k//6)),0,0.98,MTB) for k in range(18)]; MW=[inst(CWH,(x,s*1.05,0.62),0,0.66,MT) for x in (2.3,-2.3) for s in (-1,1)]
def truck(x,y,z,t,pitch=0,roll=0,s=1.0,rz=0,bump=1):
    MT.location=(x,y,z+0.05*abs(math.sin(t*13))*bump); MT.rotation_mode='XYZ'; MT.rotation_euler=(roll,pitch+0.015*math.sin(t*11)*bump,rz); MT.scale=(s,)*3; [setattr(w,'rotation_euler',(0,x/(0.62*s),0)) for w in MW]
# ---- props
BRM_=proto([box(0.95,0.45,0.32,(0,0,0),BRD,bev=0.03)],'brk'); BR2=proto([box(0.95,0.45,0.32,(0,0,0),BRD2,bev=0.03)],'brk2'); WRM=proto([box(0.99,0.49,0.36,(0,0,0),PAP,bev=0.04),mbox([(0.05,0.52,0.39,0.0,0,0),(1.02,0.05,0.39,0,0,0)],CREAM)],'wrap'); HLF=proto([box(0.45,0.45,0.32,(0,0,0),BRD,bev=0.05)],'half')
CR=[inst(CRM,(0,0,-60)) for k in range(90)]; BR_=[inst((BRM_,BR2)[k%2],(0,0,-60)) for k in range(40)]; WR=[inst(WRM,(0,0,-60)) for k in range(12)]; HF=[inst((HLF,BRM_)[k%3==2],(0,0,-60)) for k in range(26)]
def brickbig():
    e=empty(); par(box(3.0,1.1,1.35,(0,0,0),BRB,bev=0.04),e); par(mbox([(0.95,0.06,1.0,-0.8,0.57,0.05)],CREAM),e); par(mbox([(0.8,0.08,0.84,-0.8,0.58,0.05)],STP),e); text('54c',(-0.8,0.64,0.05),0.42,WHITE,e); par(mbox([(1.2,0.06,0.8,0.65,0.57,0)],CREAM),e); text('MAIL',(0.65,0.62,0.0),0.42,RED,e); return e
BB_=brickbig()
N15=big('15,000',1.5,YE); Y16=big('1916',1.7,YE); VER=big('VERNAL, UTAH',0.72,BLK,6.0,PINE,WOOD); WCO=big('W. COLTHARP',0.68,BLK,5.4,PINE,WOOD); X4=big('x4',2.4,REDE); L50=big('50 POUNDS',0.85,RED,5.4); C54=big('54 CENTS',0.95,GRN,5.4,CREAM,LGRN); TEN=big('10',1.8,YE); N1500=big('1,500',1.7,YE); EXC=big('!!!',2.0,REDE); T37=big('37 TONS',1.15,RED,5.6); LOS=big('-21 CENTS',0.9,REDE,5.6,CREAM,RED); WSH=big('WASHINGTON',0.72,BLK,5.4,CREAM,NAVY); R200=big('200 LB MAX',0.85,RED,5.8); LATE=big('TOO LATE!',0.95,RED,5.6); TOD=big('TODAY',1.3,GRN,5.2,CREAM,LGRN); QM=big('?',2.6,YE); OK_=big('OK!',1.3,GRN,3.6,CREAM,LGRN)
SIG=[N15,Y16,VER,WCO,X4,L50,C54,TEN,N1500,EXC,T37,LOS,WSH,R200,LATE,TOD,QM,OK_]
BLB=empty(); [par(o,BLB) for o in [ball((0.5,0.5,0.55),(0,0,0),emis('bulb',(1,0.62,0.1),1.8),3),cyl(0.26,0.4,(0,0,-0.62),STEEL,v=16)]+[box(0.09,0.09,0.4,(0.95*math.cos(a),0,0.95*math.sin(a)),YE,(0,H-a,0)) for a in (0.1,0.8,1.57,2.3,3.0)]]
SCL=empty(); [par(o,SCL) for o in [box(2.0,1.3,0.3,(0,0,0.15),BLK),box(1.7,1.1,0.1,(0,0,0.5),STEEL),cyl(0.7,0.2,(0,-0.6,2.1),CREAM,(H,0,0),28),cyl(0.78,0.12,(0,-0.64,2.1),GOLD,(H,0,0),28),box(0.25,0.2,1.6,(0,-0.64,0.9),BLK)]]; NDL=empty((0,-0.45,2.1)); NDL.parent=SCL; par(box(0.07,0.04,0.55,(0,0,0.25),RED),NDL)
STK=empty(); [par(o,STK) for o in [box(1.5,1.1,0.25,(0,0,0.12),BLK),cyl(0.2,1.3,(0,0,0.85),WOOD,v=16),ball((0.33,0.33,0.33),(0,0,1.6),RED,3)]]
COI=[inst(proto([cyl(0.5,0.16,(0,0,0),GOLD,v=28),cyl(0.40,0.2,(0,0,0),YEL,v=28)],'coinz'),(0,0,-60)) for k in range(60)]
exec(sec('\nHM=proto(','SMM=proto(',WO)); SMM=proto([ball((1,1,0.9),(0,0,0),flat('smoke',(0.85,0.84,0.82),1),3)],'smoke'); SMO=[inst(SMM,(0,0,-60)) for k in range(22)]
BTUB=empty(); BMT=flat('brs',(0.85,0.55,0.1),0.2,0.9); [par(o,BTUB) for o in [cyl(0.25,1.6,(0,0,0.9),BMT,v=20,r2=0.4),cyl(0.4,0.7,(0,0,2.0),BMT,v=24,r2=1.0),cyl(0.5,0.5,(0.35,0,0.5),BMT,(H,0,0),24)]]
CAC=empty(); [par(o,CAC) for o in [cyl(0.5,0.6,(0,0,0.3),BRD2,v=20,r2=0.62),cyl(0.33,1.7,(0,0,1.4),LG,v=16),ball((0.33,0.33,0.33),(0,0,2.25),LG,3),cyl(0.16,0.6,(0.55,0,1.3),LG,(0,H,0),12),cyl(0.16,0.7,(0.82,0,1.6),LG,v=12),ball((0.16,0.16,0.16),(0.82,0,1.95),LG,2),cyl(0.16,0.5,(-0.5,0,1.6),LG,(0,H,0),12),cyl(0.16,0.5,(-0.74,0,1.85),LG,v=12),ball((0.16,0.16,0.16),(-0.74,0,2.1),LG,2)]]
endset('prop')
BB.clear(); WHO={'post':'postman','bk':'boss','drv':'driver','gov':'gov','cl':'clerk','f1':'farmer','kid':'kid','lady':'clerk2','w1':'artist','o1':'old1'}
for k,n in WHO.items(): person(k,n,(0,0,-60),0,1.9)
endset('people')
exec(FTS[FTS.index("# ---------- animation helpers"):FTS.index("def spin(ps,t)")]); exec(sec('PEOPLE=list(BB)','def clr():',IS))
ALL=SIG+[BLB,SCL,STK,BB_,BTUB,CAC,CRT,MT,BKE]+COI+HRT+DST+SMO+CR+BR_+WR+HF+[e for e,_ in OX]
P0_=P
def P(key,x,y,z,t,h=2.2,**k): P0_(key,x,y,z,t,h*1.16 if h>=2.1 and key!='drv' else h,**k)
def clr():
    VIS.clear()
    for e in ALL: e.location=(0,0,-90)
    for c in CR: c.scale=(1,1,1); c.rotation_euler=(0,0,0)
    for l in LOAD: l.scale=(0.98,)*3
    LOC.location=(-200,TY,0.36); LOC.scale=(TS,)*3
BGW=S.world.node_tree.nodes['Background']; exec(bsec('def train(','def notes('))
def cart(x,y,t):
    CRT.location=(x,y,0.04*abs(math.sin(t*9))); [setattr(w,'rotation_euler',(0,x/0.95,0)) for w in CW]
    for k,(o,L_) in enumerate(OX): o.location=(x+4.3,y+(k*1.5-0.75),0.05*abs(math.sin(t*5+k))); o.rotation_euler=(0,0.02*math.sin(t*5),0); [setattr(l,'rotation_euler',(0,0.4*math.sin(t*5+k+(j%3 and math.pi)),0)) for j,l in enumerate(L_)]
def pile(x,y,cols,rows,h,k0=0,drop=None,s=1.0,seed=0): # wall of crates; drop(k)->0..1 lands from above
    k=k0
    for r in range(h):
        for d in range(rows):
            for c in range(cols-(r if d==0 else r//2)):
                if k>=len(CR): return k
                o=CR[k]; q=1 if drop is None else drop(k-k0); w=cols-(r if d==0 else r//2)
                o.location=(x+(c-(w-1)/2)*1.32*s+0.05*math.sin(k*3),y-d*0.95*s,r*0.63*s+9*(1-q)**2 if q>0 else -90); o.rotation_euler=(0,0,0.06*math.sin(k*5+seed)); o.scale=(s,)*3; k+=1
    return k
def coins(x,y,n,k0,q=1,z=0):
    for j in range(n): u=cl_(q*n-j); o=COI[k0+j]; o.location=(x+0.04*math.sin(j*7),y+0.04*math.cos(j*5),z+0.1+j*0.21+3*(1-u)) if u>0 else (0,0,-90); o.rotation_euler=(0,0,0); o.scale=(1,)*3
G=('prop','people'); TW_=('sav','town','flag')+G; SV=('sav','rail','stn','train')+G
T=[0,1.8,4.45,6.2,8.0,9.5,11.05,13.2,15.7,17.45,19.75,21.5,24.05,26.7,29.6,30.65,33.7,35.1,37.2,38.9,41.0,42.15,43.95,47.6,51.1,53.15,55.2,56.45,58.45,61.0,63.95,66.9]
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); mode('day'); C.data.dof.use_dof=True; BGW.inputs['Strength'].default_value=0.9; FLP.rotation_euler=(0,0.05*math.sin(t*3),0.3*math.sin(t*2.3))
    if i==0: # you're a mailman
        use('po',*TW_); y=-3.5+lt*1.9; cam(mix((1.6,7.6,1.7),(-0.4,6.8,2.1),e),(0,-1,2.4),(0,y,2),24,11); P('post',0,y,0,t,2.6,tk=True,amp=0.14,f=2.4); P('lady',-3.6,-5.0,0,t,2.2,amp=0.1); P('kid',3.3,-4.4,0,t,1.7,amp=0.2)
    elif i==1: # crates rain down
        use('po',*TW_); cam(mix((-1.6,9.0,2.4),(1.0,10.6,3.0),e),mix((0,-1,2.5),(0,-1,3.0),e),(0,0,2),24,11); pile(0,-3.0,7,3,4,drop=lambda k:cl_((lt-0.02*k)/0.45)); P('post',0,0.3,0,t,2.5,s='_shock',amp=0.25,f=3); popin(N15,(0,-0.8,5.0),(lt-1.15)/0.3,1.0,0.05*math.sin(t*6)); dust(0,-1.5,(lt%0.6)*1.2,1.6,10)
    elif i==2: # in the mail: hero brick
        use('po',*TW_); pile(0,-4.0,7,3,4); cam(mix((1.0,6.4,2.2),(-0.5,5.0,2.5),e),(0,0,2.7),(0,0.6,2.7),24,11); BB_.location=(0,0.6,3.55+0.1*math.sin(t*5)); BB_.rotation_euler=(0.08*math.sin(t*4),0.1*math.sin(t*3),0.55*math.sin(lt*3.2)+(1-cl_(lt/0.4))*5); BB_.scale=(0.95*cl_(lt/0.25)+0.001,)*3; P('post',0,-0.6,0,t,2.35,s='_shock',amp=0.16,f=3)
    elif i==3: # 1916
        use('po',*TW_); cam(mix((9,15,9.0),(3,12.5,4.4),e),mix((2,-9,2.5),(0,-7,3.5),e),(0,-5,2),24,11); popin(Y16,(0.4,-1.5,7.9),(lt-0.2)/0.3,1.15); cart(-7+lt*2.0,-1.8,t); P('f1',5.0,-3.5,0,t,2.3,amp=0.12); P('lady',-2.5-lt*0.6,-5,0,t,2.2,amp=0.12)
    elif i==4: # tiny Vernal, Utah
        use('po',*TW_); cam(mix((-4,10.5,2.2),(0.4,8.4,2.5),e),mix((-1,-3,3.0),(0,-2,2.9),e),(0,-0.5,2.4),24,11); popin(VER,(0,-0.6,4.75),(lt-0.1)/0.3,0.9,0.04*math.sin(t*5)); P('f1',-1.8,-0.3,0,t,2.4,tk=True,amp=0.14); P('kid',0.4,0.3,0,t,1.7,amp=0.3); P('lady',2.0,-0.5,0,t,2.3,amp=0.12)
    elif i==5: # the banker
        use(*TW_); cam(mix((1.8,6.0,1.7),(-0.6,4.9,2.4),e),(0,0,2.75),(0,-0.2,2),24,11); P('bk',0,-0.2,0,t,2.8,tk=True,amp=0.08); popin(WCO,(0,-0.6,4.55),(lt-0.55)/0.3,0.72)
    elif i==6: # wants a beautiful bank: dream bank pops out of the empty lot
        use('bank',*TW_); cam(mix((-2.5,10.5,2.6),(1.2,12.5,3.2),e),mix((0,-5,3.0),(0,-6,3.9),e),(0,-3,2.5),24,11); u_=cl_((lt-0.2)/0.5); bank(0,-10,1.2,max(0.001,u_*(1+0.35*math.sin(u_*math.pi)))); dust(0,-7,(lt-0.2)*0.9,2.6,12); P('bk',2.2,1.2,0,t,2.4,tk=True,amp=0.25); hearts(0,-4,6.8,t,6) if lt>0.8 else None
    elif i==7: # bricks are in Salt Lake City
        use(*SV); cam(mix((-6.5,9.0,4.8),(-3.4,8.4,2.6),e),mix((-6.5,-8,3.5),(-4.2,-4,2.9),e),(-4,0,1.5),24,11)
        for k in range(40): r=k//9; c=k%9; q=cl_((lt-k*0.02)/0.35); BR_[k].location=(-4.2+(c%5-2+0.25*(r%2))*1.0,-0.3-0.5*(c//5),0.18+r*0.34+4*(1-q)**2) if q>0 else (0,0,-90); BR_[k].rotation_euler=(0,0,0.05*math.sin(k*7))
        P('w1',-1.4,-0.2,0,t,2.3,tk=True,amp=0.15); train(-2+lt*5,t)
    elif i==8: # hauling by wagon
        use('sav','cart',*G); x=-4.2+lt*1.5; cart(x,-1.2,t); cam(mix((x+6.4,10.8,1.7),(x+2.6,11.0,2.8),e),(x+2.2,-1,2.4),(x,-1,2),24,11); trail(x-1,-1.2,t)
        for k in range(6): infr=(x-0.95+(k%2)*1.15,-1.2+(k//2-1)*0.0,1.35+(k//2)*0.6); CR[k].location=infr; CR[k].scale=(0.95,)*3
        P('f1',x+1.35,-1.1,1.3,t,1.9,s='_shock' if lt>1 else '',amp=0.06,f=4)
    elif i==9: # 4x the price
        use('sav',*G); cam(mix((-1.6,9.6,2.2),(0.6,8.2,2.6),e),(0,0,2.6),(0,0,1.5),24,11); coins(2.5,0,4,0,cl_(lt/0.3)); [coins(0.3-1.15*j,0,11,4+11*j,cl_((lt-0.15-0.12*j)/0.7)) for j in range(4)]; popin(X4,(-1.0,-0.5,4.4),(lt-0.1)/0.25,0.95,0.07*math.sin(t*7)); popin(EXC,(0,0,-90),0)
        for k in range(3): BR_[k].location=(2.5+(k-1)*0.5*(k<2)-0.25*(k==2),0.9,0.18+0.34*(k==2)); BR_[k].rotation_euler=(0,0,0.2*k)
        P('bk',2.5,-1.7,0,t,2.5,s='_shock',amp=0.2,f=3)
    elif i==10: # finds a loophole
        use('pin','ctr',*G); cam(mix((1.8,7.8,2.0),(-0.3,6.0,2.4),e),(0,0,2.5),(0,0.9,2.2),24,11); P('bk',0.6,0.95,0,t,2.6,tk=lt>0.5,amp=0.12 if lt<0.6 else 0.3,f=2.6); q=cl_((lt-0.55)/0.25); BLB.location=(0.6,0.7,4.2+0.06*math.sin(t*8)); BLB.scale=(max(0.001,0.85*q*(1+0.4*math.sin(q*math.pi))),)*3; P('post',-1.5,-1.0,0,t,2.6,amp=0.06)
    elif i==11: # 50-pound package on the scale
        use('pin','ctr',*G); cam(mix((-1.6,6.6,2.6),(0.5,5.8,2.7),e),(0,0,2.75),(0,0.2,2),24,11); SCL.location=(0.5,0,1.21); q=cl_((lt-0.3)/0.3); CR[0].location=(0.5,0.1,1.76+3.0*(1-q*q)); CR[0].scale=(1.15,)*3; NDL.rotation_euler=(0,1.9*ease(q)+0.25*math.sin(t*16)*max(0,1-(lt-0.6))*(q>=1)-0.95,0); popin(L50,(0,-0.9,4.7),(lt-1.3)/0.3,0.85); P('post',-1.35,-1.2,0,t,2.75,tk=True,amp=0.08); P('bk',2.5,-1.5,0,t,2.5,amp=0.1)
    elif i==12: # 54 cents: stamp slams
        use('pin','ctr',*G); cam(mix((1.6,5.4,2.9),(-0.3,6.2,2.7),e),(0,0,2.7),(0,0.2,2),24,11); CR[0].location=(0,0.15,1.21); CR[0].scale=(1.7,)*3; q=abs(math.sin(min(lt*3.2,math.pi*1.5))) if lt<1.48 else 1; STK.location=(0,0.15,2.27+1.5*(1-q)*(lt<0.49) if lt<0.49 else 2.27); SL_=ease(cl_((lt-0.65)/0.3)); STK.location=(2.6*SL_,0.15+0.1*SL_,STK.location[2]+0.5*math.sin(SL_*math.pi)-1.06*SL_); STK.scale=(0.8,)*3; popin(C54,(0,-0.9,4.75),(lt-0.5)/0.3,0.85); P('post',-1.9,-1.1,0,t,2.6,tk=True,amp=0.12); P('bk',1.9,-1.1,0,t,2.5,amp=0.35)
        [setattr(COI[k],'location',((k-2)*0.62+5*(1-ease(cl_((lt-0.55-0.09*k)/0.4))),0.95,1.3)) for k in range(5)]; [setattr(COI[k],'scale',(0.55,)*3) for k in range(5)]
    elif i==13: # wrapping line: bricks slide past and turn into parcels
        use('pin','ctr',*G); cam(mix((-1.2,4.9,2.7),(1.0,5.2,2.7),e),(0,0,2.1),(0,0.4,1.6),24,11)
        for k in range(9):
            x=-4.8+((k*1.25+lt*2.2)%11.25); o=BR_[k] if x<0 else WR[k]; o.location=(x,0.2,1.45+0.5*max(0,1-abs(x)/0.8)); o.rotation_euler=(0,0,0.0 if abs(x)>0.8 else (0.8-abs(x))*4); o.scale=(1.1*(1+0.25*max(0,1-abs(x)/0.6)),)*3
        P('post',1.5,-1.1,0,t,2.6,amp=0.12,f=3); P('w1',-1.4,-1.1,0,t,2.6,tk=True,amp=0.2,f=3.2)
    elif i==14: # ten to a crate
        use('pin','ctr',*G); cam(mix((0.8,5.0,4.3),(-0.5,4.5,3.7),e),(0,0,2.3),(0,0.2,1.8),24,11); mb=CR[0]; mb.location=(0,0.2,1.21); mb.scale=(2.6,2.2,1.0)
        for k in range(10): q=cl_((lt-0.05*k)/0.28); WR[k].location=((k%5-2)*0.53,0.2+(0.45 if k<5 else -0.45),1.75+0.05*(k%2)+3.0*(1-q)**2); WR[k].rotation_euler=(0,0,H); WR[k].scale=(0.95,)*3
        popin(TEN,(0,-1.1,4.0),(lt-0.1)/0.25,0.95)
    elif i==15: # 1,500 crates go in the mail
        use(*SV); LOC.location=(-200,TY,0); cam(mix((-3.5,9.0,3.2),(1.0,10.6,4.2),e),mix((-1,-2,2.4),(0,-3,3.3),e),(0,-1,1.5),24,11)
        for k in range(80): row=k%4; x=-13+((k//4)*1.5+lt*(2.2 if row%2 else 3.0)+row*0.4)%28; CR[k].location=(x,-4.6+row*1.35,0.06*abs(math.sin(t*9+k))); CR[k].rotation_euler=(0,0,0.05*math.sin(k))
        popin(N1500,(0,-3.5,5.9),(lt-0.5)/0.3,1.1,0.04*math.sin(t*5)); P('post',0.6,2.3,0,t,2.1,tk=True,amp=0.25,f=3); P('bk',-1.9,2.0,0,t,2.1,amp=0.3)
    elif i==16: # two trains
        use('sav','rail','train',*G); x=-5+lt*8.5; train(x,t,whistle=1); cam(mix((8,6.5,1.7),(3.0,7.2,2.9),e),mix((-1,TY,3.0),(2.5,TY,3.1),e),(0,TY,3),24,11)
        for k in range(14): CR[k].location=(x-12*TS+3.6-(k%7)*1.25,TY+0.4*(k//7),0.36+3.85*TS); CR[k].scale=(0.95,)*3
    elif i==17: # trucks across the desert
        use('sav',*G); x=-4+lt*4.0; truck(x,-1.5,0,t,s=1.0); cam(mix((x+7.0,7.8,1.5),(x+1.2,9.0,2.8),e),(x+0.1,-1.5,2.0),(x,-1.2,1.8),24,11); trail(x-1.5,-1.5,t); P('drv',x+1.0,-1.35,1.55,t,1.75,amp=0.05,f=4)
    elif i==18: # brakes fail on the hill
        use('hill',*G); x=0.6+0.9*math.sin(min(lt,0.8)/0.8*H)-2.2*max(0,lt-1.0)**2; truck(x,0,hz(x)+0.1,t,pitch=-math.atan(SL)); cam(mix((2.6,9.0,2.2),(-0.4,7.6,2.6),e),(x+0.2,0,hz(x)+2.4),(x,0,1.8),24,11); P('drv',x+1.0,0.15,hz(x)+1.75,t,1.8,s='_shock' if lt>0.7 else '',amp=0.08,f=5); popin(EXC,(x+0.4,-1.2,hz(x)+5.0),(lt-0.75)/0.25,0.9,0.12*math.sin(t*14))
    elif i==19: # rolls backward, flips
        use('hill',*G); x=0.4-3.2*lt-1.6*min(lt,1.1)**2 if lt<1.1 else -5.06-2.6*(1-math.exp(-2.2*(lt-1.1))); f=ease(cl_((lt-0.95)/0.6)); r=-math.pi*0.97*f; s=1.0; truck(x,0.4*f,hz(x)+0.1+1.6*math.sin(f*math.pi)+2.5*f,t,pitch=-math.atan(SL)*(1-2*f*0),roll=r,s=s,bump=1-f)
        cam(mix((3.0,9.8,3.4),(x-1.5,11.0,2.4),e),(x+0.2,0,hz(x)+2.0),(x,0,hz(x)+2),24,11); trail(x+2,0,t,-1); [setattr(DST[k],'location',DST[k].location+Vector((0,0,hz(x)))) for k in range(12)]
        if f>0:
            q=lt-0.95
            for l in LOAD[6:]: l.scale=(0.001,)*3
            for k in range(26): vx=5*math.sin(k*2.4); vz=5+3*math.sin(k*1.7); px=x+vx*q*0.8; pz=hz(px)+1.5+vz*q-7*q*q; HF[k].location=(px,0.8+2.4*abs(math.sin(k*3.1))*q,max(hz(px)+0.2,pz)); HF[k].rotation_euler=(k+q*7,q*5,k)
        if lt<1.0: P('drv',x+1.0,0.15,hz(x)+1.75,t,1.8,s='_shock',amp=0.1,f=6)
        else: q=cl_((lt-1.0)/0.8); X=x+1+3.0*q; P('drv',X,1.6,hz(X)+3.0*math.sin(q*math.pi),t,2.0,s='_shock',amp=0.0)
    elif i==20: # the driver is fine
        use('hill',*G); X=-7.7; truck(X,-0.6,hz(X)+2.75,t,pitch=-math.atan(SL),roll=-math.pi*0.97,bump=0); [setattr(l,'scale',(0.001,)*3) for l in LOAD]; cam(mix((-4.4,8.6,1.2),(-6.0,7.0,1.4),e),(-6.3,0.8,hz(-6.3)+2.4),(-6.3,1.8,0.8),24,11); P('drv',-6.2,1.8,hz(-6.2),t,2.5,tk=True,amp=0.3,f=3); popin(OK_,(-6.2,0.9,hz(-6.2)+4.35),(lt-0.25)/0.25,0.8)
        for k in range(26): px=-9.5+6.5*((k*0.37)%1); HF[k].location=(px,0.9+1.8*((k*0.61)%1),hz(px)+0.2); HF[k].rotation_euler=(k,k*2,k)
    elif i==21: # the bricks, not so much
        use('hill',*G); X=-9.3; truck(X,-1.6,hz(X)+2.75,t,pitch=-math.atan(SL),roll=-math.pi*0.97,bump=0); [setattr(l,'scale',(0.001,)*3) for l in LOAD]; cam(mix((-6.0,6.4,1.0),(-7.6,5.2,1.2),e),(-7.0,1.0,hz(-7)+1.6),(-7,1.8,0),24,11)
        for k in range(26): r=0 if k<14 else (1 if k<22 else 2); n_=(14,8,4)[r]; j=k-(0,14,22)[r]; px=-7+(j%7-(min(7,n_)-1)/2)*0.62; q=cl_((lt-0.15*r-0.02*k)/0.3); HF[k].location=(px,1.2+0.6*(j//7),hz(px)+0.22+0.33*r+3*(1-q)**2); HF[k].rotation_euler=(0.3*math.sin(k*3),0.4*math.sin(k*5),k*1.3)
        P('drv',-5.5,0.4,hz(-5.5),t,2.4,s='_shock',amp=0.1); q=(lt*0.9)%1; BR_[0].location=(-8.2,1.9,hz(-8.2)+0.22) if lt<0.9 else (-8.2-0.25*cl_((lt-0.9)*5),1.9,hz(-8.2)+0.22); dust(-7,1.2,lt*0.9,0.9,10); [setattr(DST[k],'location',DST[k].location+Vector((0,0,hz(-7)))) for k in range(12)]
    elif i==22: # 37 tons bury the town
        use('po',*TW_); cam(mix((-3.5,9.5,2.4),(1.6,14.0,5.4),e),mix((0,-3,2.4),(0,-5,3.5),e),(0,-2,2),24,11); k=pile(0,-4.5,9,3,4,0,lambda k:cl_((lt-0.018*k)/0.45)); pile(5.0,-1.0,2,1,2,k,lambda k:cl_((lt-1.2-0.06*k)/0.4)); popin(T37,(0,-2.5,5.4),(lt-0.35)/0.3,1.05,0.04*math.sin(t*5)); P('post',0,0.6+0.6*e,0,t,2.3,s='_shock',amp=0.3,f=3.4); P('kid',-2.6,0.5,0,t,1.6,s='_shock',amp=0.3); P('lady',2.7,0.2,0,t,2.1,s='_shock',amp=0.15)
    elif i==23: # loses money on every crate
        use('po',*TW_); pile(0,-4.5,9,3,4); cam(mix((1.6,8.6,2.4),(-0.5,7.2,2.6),e),(0,0,2.7),(0,0.2,2),24,11); popin(LOS,(0,-0.8,4.75),(lt-0.8)/0.3,0.85,0.05*math.sin(t*6)); P('post',0,0,0,t,2.6,s='_shock' if lt>1.2 else '_talk',amp=0.16,f=3)
        for k in range(14): q=(lt*0.75+k/14)%1; COI[k].location=((1 if k%2 else -1)*(0.7+3.2*q),0.6+0.5*math.sin(k*3),1.2+3.2*q-3.6*q*q); COI[k].rotation_euler=(H+t*4+k,t*3,k); COI[k].scale=(0.62,)*3
    elif i==24: # Washington
        use('wash',*G); cam(mix((-7,15,2.2),(-1.2,11.5,2.6),e),mix((0,-8,5.0),(0,-3,3.4),e),(0,0,2),24,11); popin(WSH,(0,-0.8,4.9),(lt-0.4)/0.3,0.9); P('gov',0,0,0,t,2.6,tk=True,amp=0.15); P('cl',-2.1,-0.6,0,t,2.3,amp=0.08); P('o1',2.1,-0.6,0,t,2.3,amp=0.08)
    elif i==25: # 200 pounds a day
        use('wash',*G); cam(mix((1.8,8.4,1.7),(-0.4,6.8,2.4),e),(0,0,2.6),(0,0,2),24,11); popin(R200,(0,-0.8,4.7),(lt-0.4)/0.3,0.85,0.04*math.sin(t*6)); P('gov',-0.5,0,0,t,2.75,tk=True,amp=0.2,f=3); CR[0].location=(1.6,0.4,0); CR[1].location=(1.65,0.4,0.63); CR[2].location=(1.55,0.4,1.26); CR[3].location=(1.6,0.4,1.89); popin(CR[4],(1.6,0.4,2.52+3*cl_((lt-1.1)/0.6)),1,1.0,t*3 if lt>1.1 else 0)
    elif i==26: # too late: courses race up
        use('bank',*TW_); cam(mix((-4.0,9.0,1.8),(-1.0,11.0,3.0),e),mix((0,-8,2.6),(0,-8,3.8),e),(0,-8,3),24,11); bank(0,-10,0.35+0.5*u); popin(LATE,(0,-4.5,6.1),(lt-0.2)/0.25,1.0,0.06*math.sin(t*8)); P('bk',1.4,-0.6,0,t,2.3,tk=True,amp=0.25)
        for k in range(16): q=(lt*1.5+k/16)%1; BR_[k].location=(-5.5+11*((k*0.37)%1),-9.4+6*(1-q),0.5+4.4*q+2.0*math.sin(q*math.pi)); BR_[k].rotation_euler=(q*6,q*4,k)
    elif i==27: # bricks on the wall
        use('bank',*TW_); cam(mix((3.4,10.0,2.0),(0.0,13.0,3.4),e),mix((0,-8,3.6),(0,-7,4.0),e),(0,-8,3),24,11); bank(0,-10,0.85+0.32*cl_(lt/0.9)); P('bk',0,1.0,0,t,2.3,tk=True,amp=0.4,f=3); P('post',-2.2,0.6,0,t,2.2,amp=0.2); P('w1',2.2,0.6,0,t,2.2,tk=True,amp=0.3); dust(0,-8,(lt-0.9)*1.1,2.4,12); hearts(0,-5,7.2,t,6) if lt>1 else None
    elif i==28: # still standing today
        use('bank',*TW_); mode('sunset' if 0.75<lt<1.3 else 'day'); cam(mix((-7.5,11.5,2.2),(4.5,12.5,3.6),e),(0,-9,4.1),(0,-9,3),24,11); bank(0,-10,1.2); popin(TOD,(0,-4.0,6.6),(lt-1.2)/0.3,1.05); P('kid',-1.2+lt*0.6,0.6,0,t,1.6,amp=0.25); P('lady',-2.6+lt*0.6,0.2,0,t,2.2,tk=True,amp=0.12); P('o1',2.6,-1.5,0,t,2.2,amp=0.1)
    elif i==29: # weirdest thing to mail
        use('po',*TW_); cam(mix((1.8,9.4,2.2),(-0.6,8.2,2.7),e),(0,0,2.6),(0,0.2,2),24,11); popin(QM,(0,-1.0,4.9),(lt-0.1)/0.3,0.85,0.25*math.sin(t*4)); P('post',0,-0.2,0,t,2.5,s='_shock' if lt>2 else '_talk' if int(t*6)%2 else '',amp=0.12)
        for k,(o,s,x) in enumerate(((BTUB,0.85,2.35),(CAC,0.85,-2.35))): CR[k].location=(x,0.5,0); CR[k].scale=(1.35,)*3; popin(o,(x,0.5,0.8+0.08*abs(math.sin(t*6+k))),(lt-0.5-0.6*k)/0.3,s,0.3*math.sin(t*3+k))
        OX[0][0].location=(1.2+lt*0.5,-5.2,0.05*abs(math.sin(t*5))); OX[0][0].rotation_euler=(0,0,0)
    else: # finale
        use('bank',*TW_); e=ease(min(1,lt/2.8)); cam(mix((1.4,8.6,2.1),(-0.6,12.0,3.2),e),mix((0,0,2.5),(0,-4,3.7),e),(0,0,2),24,11); bank(0,-10,1.2)
        for k,(n,x,y) in enumerate((('post',0,0.9),('bk',-1.7,0.4),('drv',1.7,0.4),('lady',-3.2,-0.6),('w1',3.2,-0.6),('kid',0.9,1.6))): P(n,x,y,0,t+0.17*k,1.6 if n=='kid' else 2.4,tk=k%2==0,amp=0.35,f=2.4)
        hearts(0,-2.5,5.2,t,6)
exec(SP[SP.index('S.cycles.samples=5;'):])
