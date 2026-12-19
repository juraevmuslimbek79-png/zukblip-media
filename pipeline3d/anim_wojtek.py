# WOJTEK THE SOLDIER BEAR — desert camp / troop ship dock / Italian battle mountain / zoo template; posable bear bear(), truck(), crates, shells, paybook, badge
import os
SP=open('/home/claude/bl/anim_spin.py').read(); PW=open('/home/claude/bl/anim_pigwar.py').read(); IS=open('/home/claude/bl/anim_island.py').read(); os.environ.setdefault('OUT','/home/claude/bl/anim_wojtek')
def sec(a,b,S_=SP): return S_[S_.index(a):S_.index(b)]
exec(SP[:SP.index('# ---- city prototypes')].replace("/home/claude/bl/anim_spin'","/home/claude/bl/anim_wojtek'"))
exec(sec('def text(',"for i in (0,5,10,15)")); exec(sec('def par(o,p)','SEA,SMAP=',PW))
from mathutils import noise as NZ
def ease_(u): u=max(0,min(1,u)); return u*u*(3-2*u)
cl_=lambda u:max(0,min(1,u)); H=math.pi/2
BLK=flat('blk',(0.02,0.02,0.02),0.3); ROCK,_m=seam('rock',(0.36,0.31,0.26),0.12,1.0); ROCK.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.95
WAT,WMAP=seam('wat',(0.01,0.17,0.30),0.35,0.45); PINE=flat('pine',(0.72,0.50,0.27),0.75); PINE2=flat('pine2',(0.50,0.33,0.16),0.75); TENT=flat('tentm',(0.72,0.62,0.42),0.9); TENT2=flat('tentm2',(0.36,0.38,0.2),0.9); BRASS=flat('brass',(0.85,0.58,0.16),0.25,0.8); CREAM=flat('cream',(0.93,0.87,0.70),0.8)
DSAND=tex('dsand','forest_ground_04',0.12,(1.9,1.45,0.95),0.05); MUD=tex('mud','forest_ground_04',0.2,(1.15,0.9,0.68),0.06)
exec(sec('def fir(i):','for k in range(95)',PW)); exec(sec('GB=[flat(','for cx in (0,61)',PW))
rl=random.Random(4)
def ground(cx,cy,wx,wy,n,z=0,avoid=lambda x,y:False):
    for k in range(n):
        x=cx+rl.uniform(-wx,wx); y=cy+rl.uniform(-wy,wy)
        if avoid(x,y): continue
        inst(rl.choice(TF) if rl.random()<0.8 else rl.choice(FL),(x,y,z),rl.uniform(0,6),rl.uniform(0.7,1.4))
# ---- shared prototypes: tent, truck (nose +x), crate, shell
TNM=[proto([prism(4.4,6,3.0,(0,0,1.5+0.35),m),box(4.3,5.9,0.4,(0,0,0.2),m),box(1.2,0.08,1.9,(0,3.0,0.95),BLK)],'tent') for m in (TENT,TENT2)]
TRG=flat('trg',(0.25,0.28,0.12),0.55,0.1)
def truckp():
    P=[box(6.6,2.1,0.3,(0,0,0.95),DARK),box(1.5,1.5,0.9,(2.9,0,1.6),TRG,bev=0.12),box(1.5,2.2,1.9,(1.35,0,2.1),TRG,bev=0.12),box(0.1,1.8,0.75,(2.1,0,2.55),GLASS),box(1.0,2.24,0.7,(1.4,0,2.5),GLASS),box(4.0,2.4,0.9,(-1.5,0,1.6),TRG),box(0.1,1.1,0.7,(3.68,0,1.6),DARK)]
    o=cyl(1.28,4.0,(-1.5,0,2.2),TENT2,(0,H,0),24); P.append(o); P.append(box(4.02,2.46,0.5,(-1.5,0,2.2),TENT2))
    for x in (2.6,-0.7,-2.4):
        for s in (-1,1): P+=[cyl(0.58,0.4,(x,s*1.05,0.58),BLK,(H,0,0),20),cyl(0.25,0.44,(x,s*1.05,0.58),TRG,(H,0,0),14)]
    for s in (-1,1): P+=[ball((0.12,0.2,0.2),(3.7,s*0.85,1.55),WHITE,2),box(1.4,0.5,0.12,(2.6,s*1.05,1.28),TRG)]
    return P
TRK=proto(truckp(),'truck')
CRM=proto([box(1.25,0.85,0.62,(0,0,0.31),OLIVE),mbox([(1.3,0.06,0.1,0,s*0.43,z) for s in (-1,1) for z in (0.08,0.54)]+[(0.08,0.9,0.64,s*0.5,0,0.31) for s in (-1,1)],PINE2),box(0.5,0.02,0.2,(0,0.45,0.31),WHITE)],'crate')
SHM=proto([cyl(0.2,0.75,(0,0,0.375),BRASS,v=24),cyl(0.205,0.12,(0,0,0.82),RED,v=24),cyl(0.2,0.6,(0,0,1.15),DARK,v=24,r2=0.03)],'shell')
def stack(x,y,n,rz=0,s=1.0):
    for k in range(n): inst(CRM,(x+(k%3-1)*1.35*s,y+0.05*(k//3),(k//3)*0.63*s),rz+0.03*math.sin(k*5),s)
_seen|=set(o.name for o in bpy.data.objects)
# ---- desert camp (Iran)
def dz(x,y):
    z=0.0 if y>-22 else 1.5*NZ.noise((x*0.03,y*0.03,1)); r=ease_((-60-y)/150)
    return z+r*(62*(1-abs(NZ.noise((x*0.010+7,y*0.010,0.3)))*1.8)+14*NZ.noise((x*0.04,y*0.04,5)))
grid(rng(-420,420,150),sorted(set(rng(-480,-45,90)+rng(-45,60,40))),dz,[DSAND,ROCK],lambda h:0 if h<24 else 1,'des')
for x,y,r in [(-13,-13,0.2),(-6.5,-15,0.05),(0.5,-16,0),(7.5,-15,-0.05),(14,-13,-0.2),(-17,-24,0),(-9,-26,0),(-1,-27,0),(8,-26,0),(17,-25,0)]: inst(TNM[0],(x,y,0),r,1.15)
for k in range(130): x=rl.uniform(-60,60); y=rl.uniform(-60,12); s=rl.uniform(0.08,0.3); o=inst(CRM,(0,0,-50)); bpy.data.objects.remove(o); ball((s*1.4,s,s*0.7),(x,y,0.02),ROCK,2)
for k in range(60): inst(TF[k%4],(rl.uniform(-25,25),rl.uniform(-12,8),0),k,rl.uniform(0.8,1.4))
stack(-8.5,-7.5,5); stack(10,-8,4,0.3); endset('camp')
# ---- dock
box(160,30,2,(0,9,-1.0),CONC); mbox([(160,0.6,0.3,0,-5.6,0.15)],YEL); box(1600,900,0.1,(0,-455,-2.6),WAT); [cyl(0.35,0.9,(x,-4.9,0.45),DARK,v=14) for x in range(-40,41,10)]
exec(sec('GRY=flat(','GS=proto(greyship()',IS))
GS=proto(greyship(),'greyship'); SHIP=empty(); inst(GS,(0,0,0),0,1,SHIP); GANG=beam((1.2,-4.5,0.1),(6.5,-10.5,5.4),1.9,WOOD,0.14); stack(-9,-3.2,7); stack(10.5,-3.4,5); GANGT=inst(TRK,(-15,-1.5,0),0.15,1.05); endset('dock')
# ---- Italian mountain + ruined abbey
def iz(x,y):
    d=math.hypot((x+4)/1.25,y+175); z=0.35*NZ.noise((x*0.05,y*0.05,1))*ease_((-9-y)/12)
    a=66*ease_(1-(d-16)/105)*(1+0.22*NZ.noise((x*0.03,y*0.03,4))*min(1,max(0,(d-18)/20))); b=ease_((-230-y)/160)*(85*(1-1.5*abs(NZ.noise((x*0.009+2,y*0.009,2)))))
    return z+max(a,b)+(3.0*NZ.noise((x*0.09,y*0.09,7)) if a>3 and d>20 else 0)
grid(sorted(set([x for x in rng(-420,420,120) if abs(x)>110]+rng(-110,110,130))),sorted(set(rng(-520,-260,40)+rng(-260,-40,130)+rng(-40,40,40))),iz,[MUD,GRASS,ROCK],lambda h:0 if h<0.4 else 1 if h<34 else 2,'mt')
ra=random.Random(7); ab=[]; aw=[]
for k in range(13): x=-30+k*4.3; h=ra.uniform(12,24); ab.append((4.4,12,h+14,x,-160,56+h/2)); aw+=[(1.2,0.3,2.2,x+a,-153.9,63+z) for a in (-1.1,1.1) for z in (4.5,9,13.5,18) if z+2.5<h]
ab+=[(8,9,44,14,-163,71),(4,7,52,14,-163,73)]; mbox(ab,CREAM); mbox(aw,BLK)
for k in range(420):
    x=rl.uniform(-130,130); y=rl.uniform(-175,-26); z=iz(x,y)
    if z>52: continue
    if y>-45 and abs(x)<14: continue
    inst(rl.choice(TREE),(x,y,z-0.2),rl.uniform(0,6),rl.uniform(0.6,1.2))
for x,y,r in [(-14,-15,0.25),(14.5,-16,-0.25),(21,-22,0)]: inst(TNM[1],(x,y,0),r,1.1)
ground(0,-2,26,12,380); stack(-7.5,-7.0,8); stack(8.0,-7.5,7,0.1); endset('italy')
# ---- zoo
box(700,700,0.1,(0,0,-0.06),GRASS); ground(0,1,20,10,420,0,lambda x,y:y>4.2); box(60,5,0.08,(0,9.0,0.0),MUD)
rk=random.Random(2)
for k in range(26): x=rk.uniform(-15,15); s=rk.uniform(1.0,2.6); y=-8.5-rk.uniform(0,4); o=ball((s*1.3,s,s*(1.0+0.8*rk.random())),(x,y,0.3),ROCK,3); md=o.modifiers.new('d','DISPLACE'); md.texture=tx; md.strength=0.5
ball((2.6,1.5,0.06),(-5.0,-2.2,0.0),WAT,4); 
for k in range(46): x=rk.uniform(-60,60); inst(TREE[k%4],(x,rk.uniform(-50,-17),0),k,rk.uniform(1.0,1.7))
CAS=ball((46,24,26),(22,-150,0),ROCK,4); mbox([(46,10,9,22,-142,27),(10,13,15,6,-142,30),(12,14,18,34,-142,31),(8,8,13,46,-142,28)]+[(2,10.4,2,-1+k*4,-142,32.4) for k in range(13)],CONC); endset('zoo')
FEN=mbox([(0.12,0.12,1.15,-20+i*1.0,4.4,0.57) for i in range(41)]+[(40,0.1,0.12,0,4.4,z) for z in (0.5,1.1)],DARK); SGZ=empty((3.3,-3.8,0)); par(mbox([(3.6,0.2,1.7,0,0,3.0)],TRG),SGZ); par(mbox([(0.18,0.18,3,s*1.3,-0.03,1.5) for s in (-1,1)],WOOD),SGZ); text('ZOO',(0,0.14,2.98),1.35,CREAM,SGZ); endset('fence')
# ---- bear (faces +x)
FUR=flat('fur',(0.27,0.135,0.055),0.85); FUR2=flat('fur2',(0.62,0.40,0.21),0.85); PAW=flat('paw',(0.10,0.055,0.03),0.7); BRT=flat('brt',(0.24,0.16,0.075),0.9)
def bn(m): # fur bump
    nt=m.node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=16; tc=nt.nodes.new('ShaderNodeTexCoord'); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=0.5; bu.inputs['Distance'].default_value=0.06; L=nt.links.new; L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs['Fac'],bu.inputs['Height']); L(bu.outputs['Normal'],nt.nodes['Principled BSDF'].inputs['Normal'])
bn(FUR); bn(FUR2)
def body(): return [ball((0.64,0.66,0.80),(0,0,1.12),FUR,4),ball((0.50,0.52,0.60),(0.19,0,1.04),FUR2,4),ball((0.5,0.56,0.40),(0.02,0,1.58),FUR,4),ball((0.14,0.14,0.14),(-0.62,0,0.75),FUR,3)]
def head(): return [ball((0.46,0.49,0.45),(0,0,0),FUR,4),ball((0.30,0.26,0.21),(0.36,0,-0.12),FUR2,4),ball((0.09,0.125,0.085),(0.63,0,-0.02),BLK,3)]+[x for s in (-1,1) for x in (ball((0.10,0.115,0.125),(0.35,s*0.20,0.135),WHITE,3),ball((0.05,0.065,0.072),(0.43,s*0.205,0.14),BLK,3),ball((0.02,0.022,0.024),(0.475,s*0.19,0.175),WHITE,1),ball((0.10,0.17,0.17),(-0.04,s*0.39,0.36),FUR,3),ball((0.05,0.10,0.10),(0.045,s*0.39,0.36),FUR2,3))]
def armp(): return [ball((0.175,0.175,0.36),(0,0,-0.28),FUR,3),ball((0.16,0.16,0.24),(0.0,0,-0.58),FUR,3),ball((0.15,0.16,0.14),(0.0,0,-0.78),PAW,3)]
def legp(): return [ball((0.28,0.26,0.36),(0,0,-0.16),FUR,3),ball((0.34,0.2,0.13),(0.11,0,-0.50),PAW,3)]
def berp(): return [ball((0.40,0.46,0.15),(-0.02,0.06,0.44),BRT,4),cyl(0.37,0.1,(0,0,0.34),PAW,v=24),ball((0.04,0.07,0.08),(0.37,0.0,0.43),STEEL,2)]
BM={v:[proto(f(),n+v) for f,n in ((body,'bo'),(head,'he'),(armp,'ar'),(legp,'le'),(berp,'be'))] for v in ('',)}
def dark(me): m=me.copy(); [m.materials.__setitem__(i,BLK) for i in range(len(m.materials))]; m.use_fake_user=True; return m
BM['k']=[dark(m) for m in BM['']]
JAW=proto([ball((0.13,0.12,0.08),(0.42,0,-0.30),BLK,3),ball((0.09,0.08,0.04),(0.43,0,-0.34),flat('tong',(0.8,0.2,0.25),0.5),2)],'jaw')
def mkbear(v=''):
    e=empty(); B_,H_,A_,L_,R=BM[v]; inst(B_,(0,0,0),0,1,e); h=empty((0.08,0,2.12)); h.parent=e; inst(H_,(0,0,0),0,1,h); j=inst(JAW,(0,0,0),0,1,h); b=inst(R,(0,0,0),0,1,h); a=[inst(A_,(0.08,s*0.56,1.66),0,1,e) for s in (1,-1)]; l=[inst(L_,(0.02,s*0.32,0.62),0,1,e) for s in (1,-1)]
    for o in a: o.rotation_mode='QUATERNION'
    return dict(e=e,h=h,j=j,b=b,a=a,l=l)
BR=[mkbear() for k in range(2)]; endset('bear')
def point(o,d): o.rotation_quaternion=Vector(d).to_track_quat('-Z','Y')
POSE={'down':((0.15,0.35,-1),(0.15,-0.35,-1)),'salute':((0.05,0.28,-1),(0.42,0.30,0.72)),'carry':((1,-0.05,-0.18),(1,0.05,-0.18)),'wave':((0.1,0.7,1),(0.1,-0.7,1)),'one':((0.1,0.65,1),(0.15,-0.35,-1)),'drink':((0.8,-0.42,0.22),(0.8,0.42,0.22)),'hug':((1,0.1,0.15),(1,-0.1,0.15)),'hips':((0.3,0.1,-1),(0.3,-0.1,-1))}
def bear(x,y,z,t,s=1.1,rz=None,arm='down',walk=0,amp=0.05,f=2.2,ber=1,jaw=0,nod=0.06,off=0,k=0,look=0,pitch=0,tilt=0):
    q=BR[k]; e=q['e']; r=(math.atan2(C.location[1]-y,C.location[0]-x) if rz is None else rz)+off; b=abs(math.sin(t*f*math.pi))
    e.location=(x,y,z+b*amp*s); e.scale=(s,s,s*(1-0.04*(1-b)*(amp>0))); e.rotation_mode='ZYX'; e.rotation_euler=(0.05*math.sin(t*f*math.pi)*(1+walk),pitch,r); q['h'].rotation_euler=(tilt,nod*math.sin(t*6)+0.02,0.10*math.sin(t*2.1)+look)
    w=0.22*math.sin(t*10); p=POSE[arm]; pl,pr_=[list(v) for v in p]
    if arm in('wave','one'): pl[1]+=2.2*w
    if arm=='wave': pr_[1]-=2.2*w
    if arm=='down' and walk: pl[0]+=0.8*math.sin(t*f*math.pi); pr_[0]-=0.8*math.sin(t*f*math.pi)
    if arm=='hug': pl[2]+=1.5*w; pr_[2]-=1.5*w
    point(q['a'][0],pl); point(q['a'][1],pr_)
    for i,l in enumerate(q['l']): l.rotation_euler=(0,walk*0.75*math.sin(t*f*math.pi+i*math.pi),0)
    q['b'].scale=(max(0.001,ber),)*3; j=(0.35+0.65*abs(math.sin(t*13)))*jaw; q['j'].scale=(1 if jaw else 0.001,1 if jaw else 0.001,max(0.001,j))
def infront(o,d=1.0,h=1.35,k=0,s=None):  # put object in front of bear k
    e=BR[k]['e']; r=e.rotation_euler[2]; q=e.scale[0]; o.location=(e.location[0]+math.cos(r)*d*q,e.location[1]+math.sin(r)*d*q,e.location[2]+h*q); o.rotation_euler=(0,0,r+H); o.scale=((s or q),)*3
# ---- props
CR=[inst(CRM,(0,0,-60)) for k in range(22)]; SHL=[inst(SHM,(0,0,-60)) for k in range(8)]; TR=[inst(TRK,(0,0,-60)) for k in range(5)]
YE=emis('ye',(1,0.16,0.0),1.1); LB=empty(); text('200 LB',(0,0,0),1.75,YE,LB).data.extrude=0.15
ZR=empty(); par(mbox([(6.3,0.1,1.4,0,-0.1,0)],CREAM),ZR); par(mbox([(6.6,0.08,1.7,0,-0.16,0)],RED),ZR); text('0 DROPPED',(0,0,0),1.05,RED,ZR)
SGN=empty(); par(mbox([(4.0,0.2,1.9,0,0,2.9)],CREAM),SGN); par(mbox([(0.2,0.2,2.9,s*1.4,-0.05,1.4) for s in (-1,1)],WOOD),SGN); text('IRAN',(0,0.14,3.28),0.9,BLK,SGN); text('1942',(0,0.14,2.45),0.75,RED,SGN)
NPS=empty(); par(mbox([(4.3,0.2,2.3,0,0,0)],WHITE),NPS); par(mbox([(4.5,0.16,2.5,0,-0.03,0)],RED),NPS); text('NO PETS',(0,0.14,0.42),0.92,RED,NPS); text('ALLOWED',(0,0.14,-0.5),0.78,BLK,NPS)
NPL=empty(); par(mbox([(4.4,0.18,1.15,0,0,0.55)],PINE),NPL); text('WOJTEK',(0,0.12,0.55),1.0,BLK,NPL)
BTL=proto([cyl(0.17,0.5,(0,0,-0.25),flat('milk',(0.95,0.95,0.92),0.15),v=18),cyl(0.17,0.16,(0,0,0.08),flat('milk2',(0.85,0.9,0.95),0.1),v=18,r2=0.07),cyl(0.07,0.22,(0,0,0.25),WHITE,v=14),ball((0.09,0.09,0.08),(0,0,0.37),flat('teat',(0.75,0.35,0.15),0.6),2)],'bottle'); BOT=inst(BTL,(0,0,-60)); BOT.rotation_mode='QUATERNION'
BOOK=empty(); par(mbox([(5.0,0.14,3.4,0,-0.08,0)],flat('cover',(0.33,0.17,0.08),0.7)),BOOK); par(mbox([(2.35,0.16,3.15,s*1.2,0,0) for s in (-1,1)],CREAM),BOOK); text('PAYBOOK',(-1.2,0.1,1.2),0.42,BLK,BOOK); text('WOJTEK',(-1.2,0.1,0.62),0.45,RED,BOOK); BL=[text('PRIVATE',(-1.2,0.1,-0.15),0.46,BLK,BOOK),text('No. 253',(-1.2,0.1,-0.95),0.5,BLK,BOOK)]; par(mbox([(1.8,0.06,2.3,1.2,0.07,0.15)],flat('pho',(0.35,0.5,0.6),0.8)),BOOK)
ph=empty((1.2,0.12,0.1)); ph.parent=BOOK; ph.scale=(1.35,0.35,1.35); inst(BM[''][1],(0,0,0),H,1,ph); inst(BM[''][4],(0,0,0),H,1,ph); par(mbox([(1.8,0.10,0.22,1.2,0.09,-1.28)],BLK),BOOK)
CHV=empty(); par(mbox([(2.5,0.12,2.3,0,0,0)],TRG),CHV)
for z in (0.35,-0.35):
    par(mbox([(1.9,0.14,0.36,0,0.1,z)],emis('ch%d'%(z*10),(1,0.55,0.08),1.2)),CHV)
BDG=empty(); bd=[cyl(3.0,0.3,(0,0,0),RED,(H,0,0),64),cyl(2.72,0.34,(0,0.02,0),CREAM,(H,0,0),64)]; [par(o,BDG) for o in bd]
BK=mkbear('k'); BK['e'].parent=BDG; BK['e'].location=(0.25,0.28,-1.95); BK['e'].scale=(1.35,0.14,1.35); BK['e'].rotation_euler=(0,0,math.pi); BK['b'].scale=(0.001,)*3; BK['j'].scale=(0.001,)*3; BK['h'].rotation_euler=(0,0,0)
for o,d in zip(BK['a'],((1,0,0.05),(1,0,-0.25))): point(o,d)
BK['l'][0].rotation_euler=(0,0.45,0); BK['l'][1].rotation_euler=(0,-0.45,0); SB=inst(dark(SHM),(-1.1,0.32,-0.1),0,1.25,BDG); SB.rotation_euler=(0,-0.25,0); SB.scale=(1.3,0.4,1.3)
BUB=empty(); par(ball((1.75,0.12,0.8),(0,0,0),WHITE,4),BUB); o=cyl(0.35,0.9,(1.0,0,-0.85),WHITE,(0,2.6,0),4,0.0); o.scale=(1,0.3,1); par(o,BUB); text('CZEŚĆ!',(0,0.14,0),0.82,RED,BUB)
HM=proto([ball((0.2,0.12,0.2),(-0.15,0,0.12),RED,3),ball((0.2,0.12,0.2),(0.15,0,0.12),RED,3),cyl(0.31,0.46,(0,0,-0.17),RED,(math.pi,0,0),20,0.01)],'heart'); HRT=[inst(HM,(0,0,-60)) for k in range(8)]
DSM=proto([ball((0.42,0.42,0.2),(0,0,0),flat('dust',(0.50,0.34,0.19),1),2)],'dust'); DST=[inst(DSM,(0,0,-60)) for k in range(12)]
SMM=proto([ball((1,1,0.9),(0,0,0),flat('smoke',(0.62,0.56,0.50),1),3)],'smoke'); SMO=[inst(SMM,(0,0,-60)) for k in range(18)]; FLM=proto([ball((1,1,1),(0,0,0),emis('fl',(1,0.5,0.12),14),2)],'flash'); FLA=[inst(FLM,(0,0,-60)) for k in range(6)]
bpy.ops.mesh.primitive_grid_add(x_subdivisions=16,y_subdivisions=6,size=1); o=bpy.context.object; m=flat('Fpl',(1,1,1),0.8); tt=m.node_tree.nodes.new('ShaderNodeTexImage'); tt.image=bpy.data.images.load(CH+'plflag.png'); m.node_tree.links.new(tt.outputs['Color'],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); o.data.materials.append(m); FNL=o.data; bpy.data.objects.remove(o); FNL.use_fake_user=True; FV=[v.co.copy() for v in FNL.vertices]
exec(sec('def flagon(h=6','FL1=flagon()',IS)); FLG=flagon(7,3.6); endset('prop')
# ---- people
BB.clear(); WHO={'off':'off','cap':'cap','old1':'old1','old2':'old2','kid':'kid','lady':'clerk2'}
for k in range(1,8): WHO['s%d'%k]='pol' if k%2 else 'pol2'
for k,n in WHO.items(): person(k,n,(0,0,-60),0,1.9)
endset('people')
exec(FTS[FTS.index("# ---------- animation helpers"):FTS.index("def spin(ps,t)")]); exec(sec('PEOPLE=list(BB)','def clr():',IS))
ALL=[LB,ZR,SGN,NPS,NPL,BOT,BOOK,CHV,BDG,BUB,FLG]+CR+SHL+TR+HRT+DST+SMO+FLA
def clr():
    VIS.clear()
    for e in ALL: e.location=(0,0,-90)
    for q in BR: q['e'].location=(0,0,-90)
BGW=S.world.node_tree.nodes['Background']
T=[0,2.35,5.0,7.3,10.05,11.5,13.4,15.45,16.35,17.65,19.25,21.0,22.35,24.1,25.6,28.4,31.65,33.05,35.7,38.0,39.6,41.0,43.85,46.9,48.4,49.65,51.45,57.2]
def popin(o,p,q,s=1,r=0): o.location=p; o.scale=(max(0.001,s*cl_(q)*(1+0.5*math.sin(cl_(q)*math.pi))),)*3; o.rotation_euler=(0,0,r)
def dust(x,y,q,r=1.0,n=10):
    if 0<q<0.8:
        for k in range(n): o=DST[k]; a=k*0.63; o.location=(x+math.cos(a)*(0.8+2.4*q)*r,y+math.sin(a)*(0.6+1.6*q)*r,0.2+0.6*q); o.scale=(max(0.001,(0.5+q)*(1-q/0.8)),)*3
def trail(x,y,t,d=1): # driving dust
    for k in range(12): q=(t*1.1+k/12)%1; DST[k].location=(x-d*(2.5+5*q),y+0.8*math.sin(k*2.3),0.3+1.1*q); DST[k].scale=(1.6*(0.4+q)*(1-q)+0.001,)*3
def hearts(x,y,z,t,n=5):
    for k in range(n): q=(t*0.55+k/n)%1; HRT[k].location=(x+1.5*math.sin(k*2.6)+0.25*math.sin(t*4+k),y,z+2.0*q); HRT[k].scale=(1.1*math.sin(q*math.pi)+0.001,)*3; HRT[k].rotation_euler=(0,0.2*math.sin(t*5+k),0)
def war(t,sc=1.0): # bursts of smoke + flashes on the mountainside
    for k in range(6):
        per=1.5; q=((t+k*0.43)%per)/per; n=int((t+k*0.43)/per); r=random.Random(n*7+k); x=r.uniform(-34,30); y=r.uniform(-150,-95); z=iz(x,y)
        FLA[k].location=(x,y,z+2); FLA[k].scale=(sc*5.5*max(0,1-q*7)+0.001,)*3
        for j in range(3): o=SMO[k*3+j]; o.location=(x+(j-1)*2.6*(0.6+q),y,z+2+q*9+j%2*2.5); o.scale=(sc*(2.2+4.5*q)*(1-q)**0.4+0.001,)*3
def hold(o,key,dz=0.0,d=0.35,s=1.0): b=BB[key]; a=b.rotation_euler[2]-H; o.location=(b.location[0]+math.cos(a)*d,b.location[1]+math.sin(a)*d,b.location[2]-0.45+dz); o.rotation_euler=(0,0,a+H); o.scale=(s,)*3
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); wave(t); mode('day'); C.data.dof.use_dof=True; WMAP.inputs['Location'].default_value=(t*0.5,t*0.2,t*0.1); G=('prop','people','bear')
    if i==0: # line-up reveals the bear
        use('camp',*G); x=mix((0.7,0,0),(3.2,0,0),ease(lt/2.1))[0]; cam((x+1.2,6.4,2.0),(x,0,1.75),(x,0,1.5),24,11); FLG.location=(1.2,-6,0)
        for k in range(5): P('s%d'%(k+1),-7.6+k*2.1,0,0,t+k*0.13,2.5,amp=0.05,tk=k==3)
        bear(3.5,0.1,0,t,1.2,arm='salute' if lt>1.5 else 'down',amp=0.04); P('s6',6.3,0,0,t,2.5,s='_shock',amp=0.1)
    elif i==1: # 200 LB
        use('camp',*G); cam(mix((1.8,9.2,1.9),(-0.6,7.8,2.2),e),mix((0,0,2.5),(0,0,2.65),e),(0,1,1.5),24,11); bear(0.2,0.6,0,t,1.3,arm='wave' if lt>1.1 else 'down',amp=0.14,jaw=lt>1.1); P('s1',-2.6,-0.2,0,t,2.6,s='_shock',amp=0.2); P('s2',2.9,-0.3,0,t+.2,2.6,tk=True,amp=0.1); popin(LB,(0.1,-0.8,4.75),(lt-0.15)/0.3,0.92); dust(0.2,0.8,(lt-0.2)*0.8,1.1)
    elif i==2: # Iran 1942
        use('camp',*G); x=8.5-lt*4.6; TR[0].location=(x,-3.2,0.05*abs(math.sin(t*14))); TR[0].rotation_euler=(0.015*math.sin(t*13),0,math.pi); TR[0].scale=(1.15,)*3; trail(x,-3.2,t,-1); cam(mix((-3,14,5.4),(1.5,10.5,2.6),e),mix((0,-6,2.5),(0.2,-3,2.4),e),(0,-1,1.5),24,11); SGN.location=(2.0,1.0,0); FLG.location=(-4.6,-6.5,0); P('s1',-1.0,1.4,0,t,2.4,tk=True,amp=0.12); P('s2',-2.8,0.8,0,t+.3,2.4,amp=0.1)
    elif i==3: # tiny cub
        use('camp',*G); cam(mix((2.2,8.6,2.6),(-0.6,5.0,1.5),e),mix((0,0,1.9),(0,0.6,1.05),e),(0,1,0.9),24,11); bear(0,1.0,0,t,0.5+0.0*lt,arm='wave' if lt>1.2 else 'down',ber=0,amp=0.25,f=2.6,tilt=0.2*math.sin(t*3)); P('s1',-1.9,-0.6,0,t,2.5,tk=True,amp=0.1); P('s2',1.8,-0.7,0,t+.3,2.5,amp=0.15); P('s3',0.0,-2.0,0,t+.5,2.5,amp=0.1); hearts(0,0.2,1.5,t,6)
    elif i==4: # bottle
        use('camp',*G); cam(mix((1.9,4.4,1.5),(0.9,3.7,1.4),e),(0,0.3,1.15),(0,0.6,1.1),24,11); CR[0].location=(0,0.4,0); CR[0].scale=(1.1,)*3; CR[0].rotation_euler=(0,0,0.1); bear(0,0.4,0.68,t,0.5,arm='drink',ber=0,amp=0.05,f=3,off=0.85); b=BR[0]['e']; r=b.rotation_euler[2]; BOT.location=(b.location[0]+0.56*math.cos(r),b.location[1]+0.56*math.sin(r),b.location[2]+0.98); BOT.scale=(0.95,)*3; BOT.rotation_quaternion=Vector((-math.cos(r),-math.sin(r),0.25+0.12*math.sin(t*9))).to_track_quat('Z','Y'); P('s1',-1.7,-0.7,0,t,2.5,amp=0.12); P('s2',1.6,-0.8,0,t+.3,2.5,tk=True,amp=0.1)
    elif i==5: # name plate
        use('camp',*G); cam(mix((-1.6,7.2,2.2),(0.4,6.0,2.0),e),(0,0,1.8),(0,1,1.3),24,11); popin(NPL,(0,0.2,2.75),(lt-0.25)/0.3,0.72); bear(0,0.4,0.55,t,0.62,arm='wave',ber=0,amp=0.2,f=2.8,jaw=1); P('s1',-2.1,-0.9,0,t,2.5,tk=True,amp=0.4); P('s2',2.1,-1.0,0,t+.2,2.5,amp=0.4); P('s3',0.1,-2.4,0,t+.4,2.5,amp=0.3)
    elif i==6: # grows up
        use('camp',*G); q=(0.5,0.72,0.95,1.2); j=min(3,int(lt/0.42)); p=cl_((lt-j*0.42)/0.18); s=q[j]+(0.12*math.sin(p*math.pi)); cam(mix((1.0,6.6,1.6),(-0.6,8.6,2.5),e),mix((0,0,1.3),(0,0,1.9),e),(0,0.5,1.4),24,11); bear(0,0.6,0,t,s,arm='hips' if j<3 else 'salute',ber=0 if j<1 else 1,amp=0.06); P('s1',-2.4,-0.3,0,t,2.5,amp=0.08,s='_shock' if j>2 else ''); P('s4',2.4,-0.3,0,t+.2,2.5,amp=0.08,s='_shock' if j>1 else ''); dust(0,0.6,(lt-j*0.42)*1.2,0.7)
    elif i==7: # wrestling
        use('camp',*G); x=0.35*math.sin(t*7); cam(mix((2.2,7.4,2.0),(0.2,6.6,2.2),e),(0,0,1.7),(0,0,1.5),24,11); bear(0.85+x,0,0,t,1.15,rz=math.pi-0.55,arm='hug',amp=0.1,f=4,walk=0.5,pitch=0.12,jaw=1); P('s1',-1.0+x,0.1,0,t,2.5,s='_shock',amp=0.3,f=4); P('s2',-3.2,-2.0,0,t,2.4,tk=True,amp=0.35,f=3); P('s3',3.3,-2.0,0,t+.2,2.4,tk=True,amp=0.35,f=3); dust(0,0.5,(lt%0.45)*1.4,0.9)
    elif i==8: # marching
        use('camp',*G); x=2.2-lt*2.6; cam((x-0.6,8.8,1.9),(x+0.4,0,1.75),(x,0,1.5),24,11); bear(x+0.3,0.4,0,t,1.2,rz=math.pi-0.35,walk=1,amp=0.06,f=2.4); [P('s%d'%(k+1),x+(-2.6,2.9,5.4,-5.0)[k],0.0,0,t,2.5,amp=0.22,f=2.4) for k in range(4)]; FLG.location=(x*0.2+3,-7,0)
    elif i==9: # salute
        use('camp',*G); cam(mix((1.7,7.4,1.7),(0.3,5.6,2.2),e),mix((0,0,1.9),(0,0,2.2),e),(0,0.8,1.8),24,11); bear(0.9,0.4,0,t,1.2,arm='salute' if lt>0.35 else 'down',amp=0.03); P('off',-1.35,0.2,0,t,2.6,s='_shock' if lt>0.6 else '',tk=True,amp=0.1); FLG.location=(3.4,-5,0)
    elif i==10: # troop ship
        use('dock',*G); SHIP.location=(8,-19,1.0+0.2*math.sin(t*1.4)); SHIP.scale=(2.1,)*3; SHIP.rotation_euler=(0.01*math.sin(t*1.2),0,math.pi); cam(mix((-8,18,3.0),(-4,15,7.0),e),mix((0,-6,5),(2,-8,5.5),e),(0,-3,3),24,11)
        for k in range(5):
            q=lt*0.16+k*0.2-0.1; p=mix((1.2,-4.5,0.2),(6.5,-10.5,5.5),cl_(q)); x0=1.2-8*max(0,-q); P('s%d'%(k+1),p[0] if q>0 else x0,p[1] if q>0 else -4.3,p[2],t+k*.2,2.4,amp=0.14)
        bear(-3.2+lt*0.8,-1.2,0,t,1.2,rz=0.35,walk=1,amp=0.06); P('s6',-6.2+lt*0.8,-1.6,0,t,2.5,amp=0.14)
    elif i==11: # problem!
        use('dock',*G); SHIP.location=(8,-19,1.0); SHIP.rotation_euler=(0,0,math.pi); cam(mix((2.0,8.4,2.0),(0.2,6.2,2.2),e),mix((0,0,1.9),(0,0,2.05),e),(0,0.5,1.6),24,11); P('cap',-1.5,0.3,0,t,2.6,tk=True,amp=0.22,f=3); bear(1.15,0.3,0,t,1.15,rz=2.2,arm='down',amp=0.03,nod=0.1,look=0.0,tilt=0.15); P('s1',3.4,-1.5,0,t,2.5,s='_shock',amp=0.1)
    elif i==12: # no pets
        use('dock',*G); SHIP.location=(8,-19,1.0); cam(mix((-1.4,9.0,2.2),(0.4,7.2,2.5),e),mix((0,0,2.5),(0,0,2.6),e),(0,0.8,2),24,11); z=3.7+3.5*(1-ease(lt/0.22)); NPS.location=(0,0.2,z+0.12*math.sin(min(1,lt/0.5)*9)*(lt<0.5)); NPS.scale=(0.95,)*3; NPS.rotation_euler=(0,0.03*math.sin(t*5),0); bear(0.2,1.7,0,t,0.92,arm='hips',amp=0.02,nod=0.02,tilt=0.28*math.sin(t*2.4),pitch=0.08); P('cap',-2.35,0.7,0,t,2.5,tk=True,amp=0.12); P('s1',2.3,0.6,0,t,2.4,s='_shock',amp=0.1)
    elif i==13: # drafted: beret drops
        use('dock',*G); SHIP.location=(8,-19,1.0); cam(mix((2.0,8.0,2.4),(-0.6,6.4,2.3),e),(0,0,2.15),(0,0.6,2),24,11); q=cl_(lt/0.5); bear(0,0.5,0,t,1.25,arm='salute' if lt>0.8 else 'down',amp=0.02 if lt<0.5 else 0.08,jaw=lt>0.5); BR[0]['b'].location=(0,0,1.6*(1-q)**2); P('off',-2.4,-0.1,0,t,2.6,tk=True,amp=0.15); P('s1',2.4,-0.2,0,t+.2,2.5,amp=0.4 if lt>0.6 else 0.08,f=2.8); FLG.location=(3.2,-3.4,0)
    elif i==14: # paybook
        use('dock',*G); SHIP.location=(8,-19,1.0); cam(mix((-1.4,10.2,2.7),(0.9,9.0,2.9),e),(0,0.4,2.75),(0,0.8,2.6),24,11); popin(BOOK,(0,0.6,4.05+0.06*math.sin(t*3)),(lt-0.1)/0.35,0.84,0.12*math.sin(t*1.5)); [setattr(o,'scale',(max(0.001,cl_(lt-a)/1*5 if lt-a<0.2 else 1),)*3) for o,a in zip(BL,(1.2,2.0))]; bear(1.1,0.9,0,t,0.98,arm='one',amp=0.08,jaw=0); P('off',-1.3,0.9,0,t,2.3,tk=True,amp=0.08)
    elif i==15: # Monte Cassino
        use('italy',*G); SUN.data.color=(1,0.78,0.55); BGW.inputs['Strength'].default_value=0.75; war(t,1.2); cam(mix((-7,15,3.4),(2.0,13.5,3.8),e),mix((-1,-40,13),(-0.5,-60,19),e),(0,-30,8),26,11)
        for k in range(3): x=13-k*8.5-lt*3.2; TR[k].location=(x,-7-k*0.4,0.05*abs(math.sin(t*13+k))); TR[k].rotation_euler=(0.015*math.sin(t*12+k),0,math.pi); TR[k].scale=(1.1,)*3
        P('s1',4.4-lt*0.8,0.4,0,t,2.4,amp=0.16); P('s2',-0.2-lt*0.8,0.2,0,t+.3,2.4,amp=0.16); bear(2.2-lt*0.8,0.8,0,t,1.15,rz=math.pi+0.5,walk=1,amp=0.05)
    elif i==16: # he watches them
        use('italy',*G); SUN.data.color=(1,0.78,0.55); war(t); cam(mix((1.6,9.0,2.3),(-0.4,8.2,2.3),e),(0,0,2.0),(0,1,1.8),24,11); x=-4.2+lt*3.4; P('s1',x,-0.9,0,t,2.5,amp=0.16,f=3); hold(CR[0],'s1'); P('s2',x-2.6,-1.1,0,t+.2,2.5,amp=0.16,f=3); hold(CR[1],'s2'); bear(0.5,1.5,0,t,1.2,rz=1.75,look=0.9-0.6*lt*1.2,amp=0.03,tilt=0.12)
    elif i==17: # carries a crate
        use('italy',*G); SUN.data.color=(1,0.78,0.55); war(t); x=3.4-lt*2.4; cam(mix((x-2.2,8.6,2.0),(x-1.8,7.0,2.3),e),(x-0.2,0,1.85),(x,0.5,1.6),24,11); bear(x,0.6,0,t,1.25,rz=math.pi-0.75,arm='carry',walk=1,amp=0.06,f=2.0); infront(CR[0],0.98,1.12,s=1.25); CR[0].rotation_euler[1]=0.05*math.sin(t*6); P('s1',x+2.9,-0.6,0,t,2.5,amp=0.16,tk=True); hold(CR[1],'s1'); P('s2',x-3.4,-2.2,0,t,2.5,s='_shock',amp=0.1)
    elif i==18: # never dropped one
        use('italy',*G); SUN.data.color=(1,0.78,0.55); war(t); cam(mix((-1.8,9.4,1.8),(1.0,8.0,2.4),e),(0,0,2.45),(0,1,2),24,11); bear(0.0,0.9,0,t,1.25,arm='carry',amp=0.07,walk=0.5,f=2.2); [infront(CR[k],1.02,0.74+0.53*k,s=1.05) for k in range(2)]; [setattr(CR[k],'rotation_euler',(0.0,0.06*math.sin(t*5+k),CR[k].rotation_euler[2]+0.08*k*math.sin(t*4))) for k in range(2)]; popin(ZR,(0,-1.0,4.65),(lt-0.1)/0.3,0.74)
        for k in range(6): CR[4+k].location=((-3.0 if k<3 else 3.0),-0.8,(k%3)*0.75); CR[4+k].scale=(1.2,)*3; CR[4+k].rotation_euler=(0,0,0.1*math.sin(k*4))
        P('s1',-2.9,-2.2,0.6,t,2.4,s='_shock',amp=0.15); P('s2',2.9,-2.2,0.6,t,2.4,tk=True,amp=0.35)
    elif i==19: # corporal
        use('italy',*G); cam(mix((1.8,8.4,2.2),(-0.4,6.8,2.5),e),(0,0,2.45),(0,0.6,2),24,11); bear(0.0,0.5,0,t,1.25,arm='salute',amp=0.04); P('off',-2.3,0.2,0,t,2.6,tk=True,amp=0.15); P('s1',2.4,-0.3,0,t,2.5,amp=0.45,f=2.8); popin(CHV,(0.0,-0.6,4.75),(lt-0.45)/0.3,0.72,0.3*math.sin(t*3))
    elif i==20: # carrying a shell
        use('italy',*G); war(t); x=1.6-lt*2.2; cam(mix((x-1.0,7.8,1.9),(x-0.4,6.6,2.1),e),(x-0.3,0,1.85),(x,0.3,1.6),24,11); bear(x,0.4,0,t,1.2,rz=math.pi-0.2,arm='carry',walk=1,amp=0.06,f=2.2); infront(SHL[0],0.86,0.95,s=1.25); SHL[0].rotation_euler=(0,-0.2,0); P('s2',x+3.0,-1.2,0,t,2.5,amp=0.18)
    elif i==21: # badge
        use('italy',*G); cam(mix((1.6,9.6,2.6),(-0.8,8.4,2.9),e),(0,0,3.0),(0,0.6,3),24,11); q=ease(lt/0.6); popin(BDG,(0,0.2,3.75),lt/0.35,0.82,(1-q)*5.0+0.22*math.sin(t*1.8)); P('s1',-1.75,1.2,0,t,2.1,tk=True,amp=0.12); P('s2',1.75,1.2,0,t+.3,2.1,amp=0.25); TR[0].location=(7-lt*3,-9,0); TR[0].rotation_euler=(0,0,math.pi)
    elif i==22: # zoo
        use('zoo','fence',*G); cam(mix((-5,13.5,5.0),(0.5,10.4,3.6),e),mix((0,-4,2.5),(0.5,-2,1.9),e),(0,-1,1.5),24,11); bear(-0.6+0.5*math.sin(t*0.9),0.6,0,t,1.35,arm='one',amp=0.06);
    elif i==23: # old friends walk up
        use('zoo',*G); x=ease(lt/1.2); cam(mix((-1.5,9.4,2.2),(0.2,8.0,2.2),e),(0,0,1.95),(0,1,1.8),24,11); P('old1',-3.6+2.6*x,1.0,0,t,2.6,amp=0.14 if x<1 else 0.05); P('old2',-5.1+2.6*x,0.3,0,t+.2,2.6,amp=0.14 if x<1 else 0.05); bear(1.7,-0.2,0,t,1.3,rz=0.6,amp=0.02,ber=0,look=0.5)
    elif i==24: # spoke Polish
        use('zoo',*G); cam(mix((0.6,7.8,2.2),(0.2,7.0,2.35),e),(0,0,2.35),(0,0.8,1.9),24,11); P('old1',-1.5,0.8,0,t,2.6,tk=True,amp=0.14); bear(1.4,0.1,0,t,1.3,rz=0.6+1.6*ease((lt-0.25)/0.5),amp=0.02,ber=0); popin(BUB,(-0.55,0.2,4.0),(lt-0.1)/0.25,0.85)
    elif i==25: # he knew them
        use('zoo',*G); cam(mix((-1.2,8.6,2.2),(0.8,7.0,2.3),e),(0,0,2.1),(0,0.8,1.9),24,11); bear(0,0.5,0,t,1.35,arm='wave',amp=0.22,f=2.4,ber=0,jaw=1); P('old1',-2.1,0.5,0,t,2.6,amp=0.25,tk=True); P('old2',2.2,0.4,0,t+.3,2.6,amp=0.25,tk=True); hearts(0,0.0,3.2,t,8)
    else: # finale
        use('camp',*G); e=ease(min(1,lt/4)); cam(mix((1.4,7.6,2.2),(-0.6,9.4,2.8),e),mix((0,0,2.1),(0,0,2.4),e),(0,1,1.8),24,11); bear(0,1.0,0,t,1.35,arm='one' if lt<2 else 'salute' if lt<3.6 else 'wave',amp=0.1,jaw=lt<2); [P('s%d'%(k+1),(-2.1,2.1,-3.6,3.6,-1.2,1.3)[k],(0.4,0.4,-1.2,-1.2,-1.9,-1.9)[k],0,t+k*.17,2.5,tk=k%2==0,amp=0.3) for k in range(6)]; FLG.location=(0.6,-5.5,0); TR[0].location=(9-lt*2.5,-9,0); TR[0].rotation_euler=(0,0,math.pi); bear(-60,0,-90,t,k=1)
    if i!=13: BR[0]['b'].location=(0,0,0)
exec(SP[SP.index('S.cycles.samples=5;'):])
