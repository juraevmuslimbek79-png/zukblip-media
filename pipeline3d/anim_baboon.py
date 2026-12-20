# JACK THE BABOON SIGNALMAN — savanna railway station template: steam train(), lever frame LV_, semaphore, posable baboon (bear() API), ox cart, market, cottage room, coach window
import os
SP=open('/home/claude/bl/anim_spin.py').read(); PW=open('/home/claude/bl/anim_pigwar.py').read(); IS=open('/home/claude/bl/anim_island.py').read(); WO=open('/home/claude/bl/anim_wojtek.py').read(); os.environ.setdefault('OUT','/home/claude/bl/anim_baboon')
def sec(a,b,S_=SP): return S_[S_.index(a):S_.index(b,S_.index(a))]
exec(SP[:SP.index('# ---- city prototypes')].replace("/home/claude/bl/anim_spin'","/home/claude/bl/anim_baboon'"))
exec(sec('def text(',"for i in (0,5,10,15)")); exec(sec('def par(o,p)','SEA,SMAP=',PW))
exec(sec('from mathutils import noise as NZ','# ---- shared prototypes',WO)); exec(sec('CRM=proto(','SHM=proto(',WO)); exec(sec('def stack(','_seen|=',WO))
DRY=tex('dry','aerial_grass_rock',0.16,(1.75,1.35,0.6),0.05); PATH=tex('path','forest_ground_04',0.2,(1.9,1.35,0.85)); NAVY=flat('navy',(0.03,0.05,0.16),0.5); GOLD=flat('gold',(0.9,0.6,0.12),0.25,0.8); MAR=flat('mar',(0.45,0.04,0.05),0.35); LGRN=flat('lgrn',(0.02,0.16,0.08),0.3,0.2); LIME2=flat('lime2',(0.95,0.93,0.87),0.85)
def acacia(i):
    rr=random.Random(i+40); P=[cyl(0.22,3.2,(0,0,1.6),TK,v=10,r2=0.13)]
    for j in range(9): a=j*0.7+rr.random(); r=rr.uniform(0.2,2.3); k=rr.uniform(0.9,1.4); o=ball((k*1.25,k*1.25,0.42),(r*math.cos(a),r*math.sin(a),3.5+rr.uniform(0,0.6)),LEAF[j%3],3); md=o.modifiers.new('d','DISPLACE'); md.texture=tx; md.strength=0.4; P.append(o)
    return P
ACA=[proto(acacia(i),'aca%d'%i) for i in range(3)]
# ---- wheels, loco (nose +x), coach
WHL=proto([cyl(0.62,0.16,(0,0,0),BLK,(H,0,0),28),cyl(0.5,0.18,(0,0,0),MAR,(H,0,0),28)]+[box(0.98,0.2,0.09,(0,0,0),CREAM,(0,a,0)) for a in (0,H/1.5,2*H/1.5)]+[cyl(0.13,0.24,(0,0,0),GOLD,(H,0,0),12)],'wheel')
def locop():
    P=[box(8.2,2.0,0.35,(0,0,1.15),BLK),cyl(0.95,4.6,(1.5,0,2.25),LGRN,(0,H,0),32),cyl(1.0,0.7,(3.9,0,2.25),BLK,(0,H,0),32),cyl(0.62,0.06,(4.28,0,2.25),GOLD,(0,H,0),24)]
    P+=[cyl(0.98,0.1,(x,0,2.25),GOLD,(0,H,0),32) for x in (-0.6,0.9,2.4)]+[cyl(0.24,1.2,(3.7,0,3.7),BLK,v=20),cyl(0.28,0.4,(3.7,0,4.35),BLK,v=20,r2=0.48),ball((0.42,0.42,0.5),(1.7,0,3.25),GOLD),cyl(0.09,0.5,(0.2,0,3.35),GOLD,v=12),cyl(0.15,0.16,(0.2,0,3.6),GOLD,v=12)]
    P+=[box(0.12,2.1,1.5,(-2.9,0,1.9),LGRN),box(1.9,2.2,1.2,(-1.95,0,1.9),LGRN),box(2.5,2.6,0.16,(-1.95,0,4.35),BLK,bev=0.05)]+[box(0.12,0.12,1.9,(x,y,3.4),LGRN) for x in (-2.85,-1.05) for y in (-1.04,1.04)]
    P+=[cyl(0.25,0.35,(4.15,0,3.45),GOLD,(0,H,0),16),ball((0.06,0.2,0.2),(4.32,0,3.45),WHITE,2),box(0.2,2.3,0.35,(4.6,0,1.0),RED)]
    for k in range(6): P.append(box(0.09,0.12,1.1,(4.95,(k-2.5)*0.36,0.6),RED,(0,-0.55,0)))
    P+=[box(3.4,2.1,1.7,(-5.3,0,1.9),LGRN),box(3.1,1.8,0.3,(-5.3,0,2.8),BLK),box(3.5,2.14,0.12,(-5.3,0,2.5),GOLD)]
    return P
LOCM=proto(locop(),'loco')
def coachp(m):
    P=[box(8.6,2.3,0.25,(0,0,1.1),BLK),box(8.4,2.2,1.15,(0,0,1.75),m),box(8.4,2.2,0.35,(0,0,3.45),m),box(8.4,1.9,1.0,(0,0,2.8),flat('cin',(0.9,0.66,0.35),0.8)),box(8.8,2.5,0.16,(0,0,3.75),CREAM,bev=0.05),box(8.44,2.24,0.08,(0,0,2.3),GOLD)]
    for k in range(7): P.append(box(0.16,2.24,1.0,(-4.1+k*1.367,0,2.8),m))
    for k in range(6):
        for s in (-1,1):
            x=-3.42+k*1.367
            if (k+s)%3: P+=[ball((0.3,0.1,0.3),(x,s*0.98,2.75),WHITE,2),ball((0.34,0.08,0.16),(x,s*0.98,3.02),(NAVY,WOOD,BLK)[k%3],2)]+[ball((0.04,0.03,0.05),(x+d,s*1.08,2.78),BLK,1) for d in (-0.1,0.1)]
    return P
CHM=[proto(coachp(m),'coach') for m in (MAR,NAVY)]
LOC=empty(); inst(LOCM,(0,0,0),0,1,LOC); inst(CHM[0],(-12,0,0),0,1,LOC); inst(CHM[1],(-21.2,0,0),0,1,LOC); inst(CHM[0],(-30.4,0,0),0,1,LOC); WH=[]
for x in (3.1,1.6,0.1,-4.4,-6.2,-9,-15,-18.2,-24.2,-27.4,-33.4):
    for s in (-1,1): WH.append(inst(WHL,(x,s*0.98,0.66),0,1 if x>0 else 0.85,LOC))
RODS=[par(box(3.5,0.1,0.14,(0,0,0),STEEL),LOC) for s in (-1,1)]; endset('train')
TY=-7.5; TS=1.25
# ---- savanna terrain + rails + station
def dz(x,y):
    r=ease_((-70-y)/140); return 0.6*NZ.noise((x*0.04,y*0.04,1))*ease_((-18-y)/15)+r*(34*max(0,0.55+NZ.noise((x*0.009+7,y*0.009,0.3)))+5*NZ.noise((x*0.04,y*0.04,5)))
grid(rng(-420,420,130),sorted(set(rng(-480,-45,80)+rng(-45,60,40))),dz,[DRY,ROCK],lambda h:0 if h<26 else 1,'sav')
for k in range(70): x=rl.uniform(-110,110); y=rl.uniform(-120,-20); inst(ACA[k%3],(x,y,dz(x,y)-0.1),k,rl.uniform(0.9,1.7))
endset('sav')
mbox([(300,3.4,0.16,0,TY,0.04)],ROCK); mbox([(0.3,3.0,0.14,-60+k*0.85,TY,0.14) for k in range(142)],WOOD); mbox([(300,0.12,0.16,0,TY+s*0.98*TS,0.28) for s in (-1,1)],STEEL)
ground(0,0,30,12,520,0,lambda x,y:abs(y-TY)<2.2 or (abs(x)<3 and abs(y)<1.6)); endset('rail')
STN=empty((-9,-14.5,0)); 
for o in [box(13,6,4.2,(0,0,2.1),LIME2),box(13.06,6.06,0.7,(0,0,0.35),BRICK)]: par(o,STN)
r=prism(8.0,14.4,2.6,(0,0,5.5),ROOFS[0]); r.rotation_euler=(0,0,H); par(r,STN); par(box(14,2.6,0.14,(0,4.2,3.7),IRON,(0.12,0,0)),STN); par(mbox([(0.16,0.16,3.6,-6.5+k*2.6,5.3,1.8) for k in range(6)],MAR),STN); par(mbox([(1.3,0.1,2.4,x,3.05,1.2) for x in (-3.9,1.3)]+[(1.3,0.1,1.3,x,3.05,2.1) for x in (-1.3,3.9)],NAVY),STN); par(box(15,4,0.5,(0,4.6,0.2),CONC),STN)
SG=empty((-9,-8.9,4.6)); 
for o in (mbox([(6.6,0.12,1.1,0,0,0)],NAVY),): par(o,SG)
text('UITENHAGE',(0,0.1,0),0.95,WHITE,SG)
for o in [cyl(1.5,2.4,(13,-14,6.0),WOOD,v=28),cyl(1.6,0.8,(13,-14,7.5),ROOFS[0],v=28,r2=0.05)]+[cyl(0.14,5,(13+a,-14+b,2.5),DARK,v=10) for a in (-1,1) for b in (-1,1)]+[cyl(1.52,0.1,(13,-14,z),DARK,v=28) for z in (5.3,6.7)]: pass
stack(5.5,-11.8,5,0.1); endset('stn')
# ---- lever frame: pivots along x, handles swing in y; plates 1-4
FRM=mbox([(3.9,0.75,0.5,0,0,0.25),(4.1,0.95,0.12,0,0,0.5)],BLK); LCOL=[RED,flat('lb',(0.04,0.22,0.75),0.4),YEL,flat('lg',(0.04,0.5,0.12),0.4)]; LV_=[]
for k in range(4):
    e=empty((1.35-k*0.9,0,0.5)); par(cyl(0.06,1.55,(0,0,0.78),STEEL,v=12),e); par(cyl(0.085,0.42,(0,0,1.45),LCOL[k],v=14),e); par(ball((0.12,0.12,0.12),(0,0,1.7),LCOL[k],3),e); par(box(0.5,0.05,0.5,(0,0.1,0.62),LCOL[k]),e); text(str(k+1),(0,0.14,0.62),0.5,WHITE,e); LV_.append(e)
endset('lev')
SEM=empty((4.4,-3.6,0)); par(cyl(0.13,6.4,(0,0,3.2),WHITE,v=14),SEM); par(cyl(0.18,0.4,(0,0,6.5),RED,v=14,r2=0.02),SEM); ARM=empty((0,0.18,5.7)); ARM.parent=SEM; par(box(2.0,0.08,0.45,(-1.0,0,0),RED),ARM); par(box(0.28,0.1,0.46,(-1.6,0.01,0),WHITE),ARM); LMP=par(ball((0.2,0.2,0.2),(0.3,0.1,5.6),emis('lgt',(0.1,1,0.2),2),2),SEM); endset('sem')
# ---- market
mbox([(120,9,0.06,0,0,0.0)],PATH)
for k,x in enumerate((-15,-7.5,0.5,8.5,16)): inst(HOUSE[2 if k%2 else 0],(x,-13,0),0,1.15)
for k,(x,c) in enumerate(((-8,RED),(-3.2,YEL),(6.6,LCOL[1]),(11.5,LCOL[3]))):
    mbox([(0.12,0.12,2.9,x+a,-6+b,1.45) for a in (-1.6,1.6) for b in (-1,1)]+[(3.4,1.6,0.12,x,-5.8,1.1)],WOOD); box(3.9,1.4,0.1,(x,-5.2,3.1),c,(0.35,0,0)); box(3.9,1.4,0.1,(x,-6.5,3.1),WHITE,(-0.35,0,0)); [ball((0.2,0.2,0.2),(x-1.3+j*0.37,-5.5+0.2*(j%2),1.3),LCOL[(j+k)%4] if j%3 else YEL,2) for j in range(8)]
stack(3.2,-6.5,5,0.2); ground(0,8,20,4,80); endset('mkt')
OXM=flat('ox',(0.42,0.22,0.10),0.85); OXB=proto([ball((1.15,0.55,0.62),(0,0,1.35),OXM,4),ball((0.5,0.45,0.5),(0.75,0,1.65),OXM,3),ball((0.42,0.3,0.32),(1.5,0,1.65),OXM,3),ball((0.2,0.24,0.2),(1.85,0,1.52),flat('oxn',(0.8,0.55,0.45),0.7),3)]+[x for s in (-1,1) for x in (cyl(0.08,0.75,(1.4,s*0.5,2.0),CREAM,(-s*0.9,0,0),10,0.015),ball((0.06,0.05,0.08),(1.75,s*0.2,1.78),BLK,2),ball((0.1,0.2,0.1),(1.3,s*0.38,1.78),OXM,2))]+[box(0.16,1.3,0.16,(0.95,0,2.1),WOOD)],'ox')
OXL=proto([cyl(0.13,1.0,(0,0,-0.45),OXM,v=12),cyl(0.15,0.16,(0,0,-0.95),BLK,v=12)],'oxl'); OX=[]
for k in range(2):
    e=empty(); inst(OXB,(0,0,0),0,1,e); OX.append((e,[inst(OXL,(x,y,1.02),0,1,e) for x in (-0.75,0.7) for y in (-0.3,0.3)]))
CWH=proto([cyl(0.95,0.14,(0,0,0),WOOD,(H,0,0),28),cyl(0.8,0.16,(0,0,0),PINE,(H,0,0),28)]+[box(1.7,0.2,0.1,(0,0,0),PINE2,(0,a*H/2,0)) for a in range(4)],'cwheel'); CRT=empty()
for o in [box(3.2,1.8,0.16,(0,0,1.2),PINE),box(5.2,0.14,0.14,(3.2,0,1.25),WOOD)]+[box(3.2,0.1,0.5,(0,s*0.9,1.5),PINE2) for s in (-1,1)]+[box(0.5,1.5,0.5,(0.9,0,1.5),PINE2)]: par(o,CRT)
CW=[inst(CWH,(-0.2,s*1.05,0.95),0,1,CRT) for s in (-1,1)]; endset('cart')
# ---- cottage room
box(14,9,0.1,(0,0,-0.05),tex('flr','forest_ground_04',0.6,(1.6,1.0,0.6))); mbox([(0.03,9,0.02,-7+k*0.7,0,0.005) for k in range(21)],DARK); WLP=flat('wlp',(0.35,0.55,0.58),0.9); mbox([(14,0.2,14,0,-3.6,7),(0.2,6,14,-5,-1,7),(0.2,6,14,5,-1,7)],WLP); mbox([(14,0.1,0.5,0,-3.46,0.25)],CREAM)
box(2.2,0.1,2.0,(1.9,-3.45,3.5),CREAM); box(1.9,0.12,1.7,(1.9,-3.43,3.5),emis('sky',(0.55,0.8,1.0),1.3)); mbox([(0.1,0.16,1.7,1.9,-3.42,3.5),(1.9,0.16,0.1,1.9,-3.42,3.5)],CREAM)
box(1.5,0.1,1.2,(-2.0,-3.45,3.6),WOOD); box(1.2,0.12,0.9,(-2.0,-3.43,3.6),YEL); mbox([(2.2,1.2,0.12,3.3,-2.3,1.3)]+[(0.12,0.12,1.3,3.3+a,-2.3+b,0.65) for a in (-1,1) for b in (-0.5,0.5)],WOOD); box(2.6,1.6,0.6,(-3.6,-2.6,0.4),WOOD); box(2.5,1.5,0.35,(-3.6,-2.6,0.85),RED); box(0.7,1.2,0.25,(-4.4,-2.6,1.1),WHITE); endset('room')
# ---- coach window close-up
mbox([(30,0.2,6.0,0,-1,-1.3),(30,0.2,2.2,0,-1,5.5)]+[(1.7,0.2,3.0,x*4.6-2.3,-1,3.0) for x in range(-2,4)],MAR); mbox([(30,0.26,0.16,0,-1,1.6),(30,0.26,0.16,0,-1,4.5)]+[(0.14,0.26,2.9,x*4.6+s*1.45,-1,3.05) for x in range(-2,3) for s in (-1,1)],GOLD); box(30,0.2,9,(0,-4.2,3),flat('cin2',(0.75,0.5,0.25),0.8)); mbox([(2.2,0.6,2.2,x*2.3,-3.8,1.6) for x in range(-5,6)],LGRN); box(30,4,0.1,(0,-2.5,0.2),WOOD); endset('win')
# ---- baboon (faces +x): olive-brown, long dark muzzle, mane, arched tail
FUR=flat('fur',(0.19,0.115,0.045),0.9); FUR2=flat('fur2',(0.36,0.25,0.115),0.9); PAW=flat('paw',(0.07,0.05,0.045),0.7); MUZ=flat('muz',(0.17,0.10,0.085),0.6); AMB=flat('amb',(0.75,0.36,0.05),0.2)
exec(sec('def bn(m)','bn(FUR); ',WO)); bn(FUR); bn(FUR2)
def body():
    P=[ball((0.44,0.46,0.66),(0,0,1.12),FUR,4),ball((0.36,0.36,0.50),(0.14,0,1.05),FUR2,4),ball((0.46,0.56,0.42),(-0.02,0,1.62),FUR,4),ball((0.12,0.2,0.16),(-0.40,0,0.72),MUZ,3)]
    for k in range(12): a=k/11; P.append(ball((0.09,0.085,0.10),(-0.42-0.75*math.sin(a*1.9),0,0.85+0.75*a-0.95*a*a*(a>0.4)*0.9+0.1*math.sin(a*3)),FUR,2))
    return P
def head():
    return [ball((0.40,0.44,0.41),(-0.04,0,0.05),FUR,4),ball((0.30,0.50,0.40),(-0.16,0,-0.08),FUR2,4),ball((0.22,0.32,0.11),(0.24,0,0.20),FUR,3),ball((0.44,0.20,0.17),(0.48,0,-0.10),MUZ,4),ball((0.12,0.17,0.13),(0.86,0,-0.07),BLK,3)]+[x for s in (-1,1) for x in (ball((0.10,0.115,0.12),(0.30,s*0.15,0.10),WHITE,3),ball((0.055,0.075,0.08),(0.38,s*0.15,0.10),AMB,3),ball((0.03,0.042,0.045),(0.425,s*0.148,0.10),BLK,2),ball((0.03,0.035,0.03),(0.965,s*0.06,-0.03),MUZ,1),ball((0.06,0.12,0.15),(-0.02,s*0.46,0.08),MUZ,3))]
def armp(): return [ball((0.13,0.13,0.36),(0,0,-0.28),FUR,3),ball((0.105,0.105,0.28),(0,0,-0.60),FUR2,3),ball((0.12,0.12,0.12),(0,0,-0.86),PAW,3)]+[ball((0.035,0.035,0.08),(0.05,(j-1)*0.06,-0.97),PAW,2) for j in range(3)]
def legp(): return [ball((0.19,0.18,0.34),(0,0,-0.14),FUR,3),ball((0.25,0.13,0.085),(0.11,0,-0.53),PAW,3)]
def berp(): return [cyl(0.40,0.26,(-0.04,0,0.50),NAVY,v=28,r2=0.46),cyl(0.46,0.07,(-0.04,0,0.655),NAVY,v=28),cyl(0.41,0.08,(-0.04,0,0.39),GOLD,v=28),ball((0.30,0.30,0.035),(0.30,0,0.35),BLK,3),ball((0.05,0.09,0.09),(0.38,0,0.53),GOLD,2)]
BM={'':[proto(f(),n) for f,n in ((body,'bo'),(head,'he'),(armp,'ar'),(legp,'le'),(berp,'be'))]}
JAW=proto([ball((0.24,0.13,0.07),(0.60,0,-0.27),BLK,3),ball((0.16,0.09,0.04),(0.62,0,-0.31),flat('tong',(0.8,0.2,0.25),0.5),2)],'jaw')
exec(sec('def mkbear(','BR=[mkbear',WO)); BR=[mkbear() for k in range(2)]; endset('bear')
exec(sec('def point(','# ---- props',WO)); POSE['push']=((1,0.05,-0.25),(1,-0.05,-0.25)); POSE['chin']=((0.15,0.3,-1),(0.75,0.45,0.25)); POSE['ear']=((0.1,0.45,0.95),(0.15,-0.35,-1))
def reach(i,k=0,side=None): # baboon k grabs lever i
    e=BR[k]['e']; bpy.context.view_layer.update(); h=LV_[i].matrix_world@Vector((0,0,1.62)); s=0 if side is None and (e.matrix_world.inverted()@h).y>0 else 1; s=s if side is None else side; a=BR[k]['a'][s]; l=e.matrix_world.inverted()@h-Vector(a.location); point(a,l); a.scale=(1,1,min(1.7,max(0.6,l.length/0.88)))
def lever(i,q): LV_[i].rotation_euler=(0.42-0.84*q,0,0)
# ---- props
CR=[inst(CRM,(0,0,-60)) for k in range(6)]; YE=emis('ye',(1,0.16,0.0),1.1); GRN=emis('grn',(0.05,0.85,0.12),1.3); REDE=emis('rede',(1,0.04,0.02),1.2)
TRL=empty(); [par(o,TRL) for o in [box(2.0,1.5,0.14,(0,0,0.62),PINE),box(0.1,1.5,0.5,(-0.95,0,0.9),PINE2),box(0.9,1.1,0.12,(0.15,0,1.05),RED),box(0.12,1.1,0.8,(-0.35,0,1.4),RED)]]; TW=[inst(WHL,(x,s*0.8,0.36),0,0.58,TRL) for x in (-0.6,0.6) for s in (-1,1)]
BRM=empty(); [par(o,BRM) for o in [cyl(0.05,2.3,(0,0,1.45),PINE,v=10),cyl(0.36,0.6,(0,0,0.3),YEL,v=14,r2=0.12),cyl(0.15,0.1,(0,0,0.62),RED,v=14)]]
BIN=empty(); [par(o,BIN) for o in [cyl(0.42,1.0,(0,0,0.5),STEEL,v=20,r2=0.52),cyl(0.55,0.08,(0,0,1.0),DARK,v=20)]+[ball((0.22,0.2,0.18),(0.25*math.cos(k*1.3),0.25*math.sin(k*1.3),1.1),(WHITE,YEL,PINE,WHITE,RED)[k],1) for k in range(5)]]
def big(s,size,m,w=0,bg=None,fr=None):
    e=empty(); 
    if w: par(mbox([(w,0.1,size*1.45,0,-0.1,0)],bg or CREAM),e); par(mbox([(w+0.3,0.08,size*1.45+0.3,0,-0.16,0)],fr or RED),e)
    o=text(s,(0,0,0),size,m,e); 
    if not w: o.data.extrude=0.12
    return e
SA=big('SOUTH AFRICA',0.62,BLK,5.4); Y81=big('1881',1.7,YE); HLP=big('HELP WANTED',0.6,RED,5.0); NPL=big('JACK',1.35,BLK,4.4,PINE,WOOD); TST=big('TEST',1.1,RED,3.8); HIR=big('HIRED!',1.35,GRN,5.2,CREAM,LGRN); C20=big('20 CENTS',0.95,RED,5.6); Y9=big('9 YEARS',1.1,RED,5.4); M0=big('0 MISTAKES',0.95,GRN,6.4,CREAM,LGRN); EXC=big('!!!',2.0,REDE); NUM=[big(str(k+1),1.9,m) for k,m in enumerate((REDE,emis('be',(0.05,0.25,1),1.6),YE))]; JMS=big('JAMES WIDE',0.72,BLK,5.2,PINE,WOOD)
CHK=[]
for k in range(4): e=empty(); par(box(0.28,0.22,0.75,(0.28,0,0.02),GRN,(0,0.75,0)),e); par(box(0.28,0.22,1.45,(-0.32,0,0.25),GRN,(0,-0.62,0)),e); CHK.append(e)
COI=[inst(proto([cyl(0.42,0.1,(0,0,0),GOLD,(H,0,0),28),cyl(0.33,0.13,(0,0,0),YEL,(H,0,0),28)],'coin'),(0,0,-60)) for k in range(8)]
AMBG=flat('beer',(0.85,0.38,0.03),0.1); BGL=flat('bgl',(0.10,0.26,0.10),0.1); BTL=empty(); [par(o,BTL) for o in [cyl(0.42,0.9,(0,0,0.45),AMBG,v=28),cyl(0.42,0.75,(0,0,1.27),BGL,v=28),cyl(0.42,0.4,(0,0,1.84),BGL,v=28,r2=0.16),cyl(0.15,0.6,(0,0,2.3),BGL,v=18),cyl(0.18,0.14,(0,0,2.6),GOLD,v=18),cyl(0.435,0.55,(0,0,1.2),CREAM,v=28)]]; text('BEER',(0,0.45,1.2),0.28,RED,BTL)
NTM=proto([ball((0.2,0.1,0.15),(0,0,0),YE,2),box(0.07,0.07,0.75,(-0.17,0,0.36),YE),box(0.34,0.07,0.14,(-0.02,0,0.7),YE)],'note'); NTE=[inst(NTM,(0,0,-60)) for k in range(6)]
exec(sec('\nHM=proto(','SMM=proto(',WO)); SMM=proto([ball((1,1,0.9),(0,0,0),flat('smoke',(0.85,0.84,0.82),1),3)],'smoke'); SMO=[inst(SMM,(0,0,-60)) for k in range(22)]; endset('prop')
BB.clear(); WHO={'jw':'james','rich':'gov','b1':'boss','b2':'off','f1':'farmer','kid':'kid','lady':'clerk2','c1':'clerk','w1':'worker2','o1':'old1'}
for k,n in WHO.items(): person(k,n,(0,0,-60),0,1.9)
endset('people')
exec(FTS[FTS.index("# ---------- animation helpers"):FTS.index("def spin(ps,t)")]); exec(sec('PEOPLE=list(BB)','def clr():',IS))
ALL=[TRL,BRM,BIN,SA,Y81,HLP,NPL,TST,HIR,C20,Y9,M0,EXC,JMS,BTL,CRT]+NUM+CHK+COI+NTE+HRT+DST+SMO+CR+[e for e,_ in OX]
def clr():
    VIS.clear()
    for e in ALL: e.location=(0,0,-90)
    for q in BR:
        q['e'].location=(0,0,-90)
        for a in q['a']: a.scale=(1,1,1)
    for k in range(4): lever(k,0)
    ARM.rotation_euler=(0,0,0); LOC.location=(-200,TY,0.36); LOC.scale=(TS,)*3
BGW=S.world.node_tree.nodes['Background']
exec(sec('def popin(','def war(',WO))
def train(x,t,v=1,puff=1,whistle=0):
    LOC.location=(x,TY,0.36+0.015*math.sin(t*25)); a=x/(0.62*TS)
    for w in WH: w.rotation_euler=(0,a,0)
    for s,o in zip((-1,1),RODS): o.location=(1.6+0.32*math.cos(-a),s*1.12,0.66+0.32*math.sin(-a))
    for k in range(13): q=(t*(0.9 if v else 0.5)+k/13)%1; SMO[k].location=(x+3.7*TS-v*9*q+0.3*math.sin(k*3),TY+0.3*math.sin(k*5),0.36+4.6*TS+3.6*q*(1 if v else 1.6)); SMO[k].scale=((0.35+1.15*q)*puff*(1-q)**0.3+0.001,)*3
    if whistle>0:
        for k in range(8): q=(t*2.6+k/8)%1; SMO[13+k].location=(x+0.2*TS+0.2*math.sin(k*4)*q,TY,0.36+3.7*TS+2.6*q); SMO[13+k].scale=(whistle*(0.12+0.55*q)*(1-q)**0.4+0.001,)*3
def notes(x,y,z,t,n=5):
    for k in range(n): q=(t*0.8+k/n)%1; NTE[k].location=(x-2.6*q+0.2*math.sin(t*5+k),y,z+1.1*math.sin(q*3)+0.35*math.sin(k*2.4)); NTE[k].scale=(1.1*math.sin(q*math.pi)+0.001,)*3; NTE[k].rotation_euler=(0,0.3*math.sin(t*6+k),0)
def jack(t,y=-0.95,x=0,**k): bear(x,y,0,t,k.pop('s',1.2),rz=k.pop('rz',H),**k) # behind the lever frame, facing camera
def pull(t,per,seq): # pull levers in sequence; returns index and progress
    j=int(t/per); i=seq[j%len(seq)]; q=(t%per)/per; return i,ease(q/0.45) if q<0.6 else 1-ease((q-0.6)/0.4)
G=('prop','people','bear'); SV=('sav','rail','stn','train','sem')+G
T=[0,1.85,3.2,5.0,7.35,8.95,10.65,12.35,13.5,15.8,17.2,19.0,22.6,24.1,25.85,27.3,29.2,31.95,33.65,36.5,39.5,41.3,43.25,45.45,46.85,47.95,50.6,52.1,54.1,56.5,58.65,62.0,63.4,66.9]
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); wave_=0; mode('day'); C.data.dof.use_dof=True; BGW.inputs['Strength'].default_value=0.9
    if i==0: # train thunders by
        use(*SV); x=-9+lt*9; train(x,t,whistle=1); cam(mix((9,7.5,1.6),(3,6.5,2.6),e),mix((-2,TY,3.0),(3,TY,3.2),e),(0,TY,3),26,11); P('kid',5.6,0.6,0,t,2.0,s='_shock',amp=0.2)
    elif i==1: # baboon at the levers
        use('lev',*SV); train(-6+lt*6,t); a,q=pull(lt+0.1,0.5,(1,2,0)); lever(a,q); cam(mix((1.2,7.6,2.0),(0.1,4.9,2.2),e),mix((0,0,2.0),(0,0,2.25),e),(0,-0.6,2),24,11); jack(t,ber=1,amp=0.06,jaw=1); reach(a)
    elif i==2: # it really happened: salute
        use('lev',*SV); train(-2+lt*5,t); cam(mix((-1.8,7.8,1.8),(0.6,7.0,2.3),e),(0,0,2.15),(0,-0.5,2),24,11); jack(t,arm='salute' if lt>0.3 else 'down',amp=0.05,jaw=lt<1.2); P('lady',-2.5,-0.6,0,t,2.4,s='_shock',amp=0.18); P('rich',2.5,-0.6,0,t+.3,2.5,s='_shock',amp=0.18)
    elif i==3: # South Africa 1881
        use(*SV); train(-30+lt*9,t); cam(mix((-6,16,7.5),(-1.5,11.5,3.4),e),mix((-4,-12,5),(-1,-6,3.5),e),(0,-5,2),24,11); popin(Y81,(-0.8,-0.5,6.4),(lt-0.05)/0.3,1.0); popin(SA,(-0.8,-0.5,4.75),(lt-0.75)/0.3,0.85); P('jw',-0.9,0,0,t,2.5,amp=0.1)
    elif i==4: # James Wide
        use('lev',*SV); cam(mix((1.6,7.4,1.8),(-0.5,6.0,2.2),e),(0,0,2.2),(0,-0.8,1.8),24,11); lever(1,ease(lt/0.8)); P('jw',0,-0.8,0,t,2.7,tk=True,amp=0.08); popin(JMS,(0,-1.0,4.15),(lt-0.5)/0.3,0.82); train(8+lt*2,t)
    elif i==5: # wooden legs, walking with a stick
        use(*SV); x=1.5-lt*1.5; cam(mix((2.4,4.6,1.0),(-1.0,5.0,1.7),e),mix((0.6,0,1.1),(-0.4,0,1.5),e),(x,0,1.4),24,11); P('jw',x,0,0,t,2.6,amp=0.12,f=1.6); BRM.location=(0,0,-90); train(-16+lt*2,t,v=1)
    elif i==6: # needs help
        use('lev',*SV); cam(mix((-1.4,9.4,2.4),(0.5,8.0,2.6),e),(0,0,2.5),(0,0,2),24,11); popin(HLP,(0,-1.2,4.3),(lt-0.2)/0.3,0.95,0.05*math.sin(t*6)); P('jw',-0.2,-0.9,0,t,2.6,s='_shock',amp=0.22,f=3); [lever(k,0.5+0.5*math.sin(t*9+k*1.7)) for k in range(4)]; train(6-0*lt,t,v=0,whistle=1)
    elif i==7: # market
        use('sav','mkt','cart',*G); cam(mix((-5,9.5,3.8),(-0.8,6.2,2.2),e),mix((-1.5,-5,2.0),(0,-3,2.2),e),(0,-3,1.8),24,11); P('jw',-0.4+lt*0.5,0.5,0,t,2.5,amp=0.1); P('lady',-3.2,-4.0,0,t,2.3,amp=0.1); P('f1',2.4+0.5*lt,-3.4,0,t,2.4,tk=True,amp=0.12); P('kid',-2.6+lt*1.5,-1.8,0,t,1.8,amp=0.3); P('w1',5.2,-4.2,0,t,2.4,amp=0.1)
    elif i==8: # baboon drives the ox cart
        use('sav','mkt','cart',*G); x=-5.2+lt*2.3; CRT.location=(x,-1.2,0.04*abs(math.sin(t*9))); [setattr(w,'rotation_euler',(0,x/0.95,0)) for w in CW]
        for k,(o,L_) in enumerate(OX): o.location=(x+4.3,-1.2+(k*1.5-0.75),0.05*abs(math.sin(t*5+k))); o.rotation_euler=(0,0.02*math.sin(t*5),0); [setattr(l,'rotation_euler',(0,0.4*math.sin(t*5+k+(j%3 and math.pi)),0)) for j,l in enumerate(L_)]
        cam(mix((x+5.0,10.2,2.4),(x+2.0,9.2,3.0),e),(x+2.3+0.3*(1-e),-1,2.3),(x,-1,2.3),24,11); bear(x+0.1,-1.1,1.3,t,1.05,rz=0.75,arm='push',ber=0,amp=0.06,f=3,jaw=lt>1.0); trail(x-1,-1.2,t); P('jw',4.2,1.0,0,t,2.4,s='_shock',amp=0.12); P('f1',-5.5,-4,0,t,2.4,tk=True)
    elif i==9: # walk home together
        use('sav','mkt',*G); x=-0.9+lt*1.3; cam((x+0.8,7.6,2.0),(x,0,2.0),(x,0,1.7),24,11); P('jw',x-1.0,0,0,t,2.6,amp=0.1,f=1.8,tk=True); bear(x+1.1,0.1,0,t,1.1,rz=0.6,walk=1,ber=0,amp=0.07); hearts(x,0.0,3.0,t,6); P('kid',3.9,-2.6,0,t,1.8,s='_shock',amp=0.2)
    elif i==10: # name plate
        use(*SV); cam(mix((-1.6,7.6,2.2),(0.4,6.2,2.3),e),(0,0,2.25),(0,0.4,2),24,11); popin(NPL,(0,-0.3,4.2),(lt-0.6)/0.3,0.9,0.04*math.sin(t*5)); bear(0.75,0.5,0,t,1.2,arm='wave' if lt>0.7 else 'down',ber=0,amp=0.14,jaw=lt>0.7); P('jw',-1.4,0.2,0,t,2.5,tk=True,amp=0.12); train(-22,t,v=0)
    elif i==11: # pushes the trolley along the line
        use('sav','rail','stn','sem',*G); x=-5.2+lt*2.3; TRL.location=(x+1.5,TY+6.3,0.03*abs(math.sin(t*16))); [setattr(w,'rotation_euler',(0,x/0.36,0)) for w in TW]; P('jw',x+1.65,TY+6.3,0.55,t,2.3,tk=lt<2.2,amp=0.04,f=4); bear(x-0.35,TY+6.4,0,t,1.1,rz=0.3,arm='push',walk=1.2,amp=0.07,f=3,ber=0); trail(x-0.4,TY+6.3,t); cam(mix((x+3.6,7.2,1.7),(x-0.4,6.4,2.2),e),(x+0.7,TY+6.3,1.75),(x,TY+6.3,1.6),24,11)
    elif i==12: # sweeping
        use('room',*G); x=0.5*math.sin(t*5); cam(mix((1.6,7.2,2.6),(-0.4,6.0,2.4),e),(0,0,2.0),(0,0.3,1.8),24,11); bear(x*0.5,0.4,0,t,1.2,rz=H-0.3,arm='carry',ber=0,amp=0.08,f=3,walk=0.4); BRM.location=(x+0.15,1.25,0.0); BRM.rotation_euler=(0.12,0.38*math.sin(t*5+0.5),0); dust(x,1.2,(lt%0.6)*1.1,0.5,8); P('jw',-2.5,-1.2,0,t,2.4,amp=0.06)
    elif i==13: # trash
        use('sav','rail','stn',*G); x=-1.6+lt*1.7; cam(mix((x+1.5,7.6,2.0),(x+0.2,6.6,2.2),e),(x+0.2,0,1.9),(x,0.4,1.7),24,11); bear(x,0.3,0,t,1.2,rz=0.75,arm='carry',walk=1,ber=0,amp=0.07,f=2.6); infront(BIN,0.95,0.72,s=0.95); BIN.rotation_euler[1]=0.06*math.sin(t*8)
    elif i==14: # watching
        use('lev',*SV); cam(mix((2.6,6.8,2.2),(1.6,4.6,2.3),e),mix((0.6,0,2.0),(1.0,0,2.3),e),(1.6,0.6,2.2),24,11); P('jw',-0.9,-0.8,0,t,2.5,amp=0.06); lever(1,0.5+0.5*math.sin(t*5)); bear(1.7,0.7,0,t,1.15,off=-0.45+0.5*e,arm='chin',ber=0,amp=0.02,look=-0.55+0.75*ease((lt-0.7)/0.4),tilt=0.18*math.sin(t*3)); train(-14+lt*3,t)
    elif i==15: # whistle counts
        use(*SV); x=-3.0+lt*0.6; k=min(2,int((lt-0.15)/0.5)); w=1 if lt>0.15 and ((lt-0.15)%0.5)<0.34 else 0.15; train(x,t,v=0.3,whistle=2.2*w); cam(mix((5.0,4.5,2.6),(3.4,3.6,3.2),e),mix((-0.5,TY,4.4),(0.2,TY,5.1),e),(0,TY,4),24,11); [popin(NUM[j],(2.2-2.1*j,TY+2.0,8.1),(lt-0.15-j*0.5)/0.22,1.0) for j in range(3)]
    elif i==16: # each number = a lever
        use('lev',*SV); cam(mix((-1.9,5.4,1.5),(1.4,4.9,2.0),e),mix((-0.7,0,1.7),(0.5,0,1.9),e),(0,0,1.4),24,11); [lever(k,ease((lt-0.35-k*0.5)/0.28)) for k in range(4)]; [popin(NUM[j],(1.45-1.45*j,-0.3,3.55+0.08*math.sin(t*5+j)),(lt-0.3-j*0.5)/0.2,0.75) for j in range(3)]; train(-9+lt*2,t)
    elif i==17: # hears the whistle
        use('lev',*SV); train(-7.5+lt*1.2,t,whistle=1.8); cam(mix((-1.5,6.8,2.0),(0.2,5.2,2.3),e),(0.0,0,2.35),(0,-0.9,2.2),24,11); jack(t,x=0.4,arm='ear',ber=0,amp=0.03,tilt=-0.22,look=0.25*math.sin(t*7)); notes(1.6,-0.6,3.7,t,6)
    elif i==18: # pulls the lever, signal drops
        use('lev',*SV); q=ease((lt-0.25)/0.35); lever(2,q); cam(mix((-1.4,6.4,2.0),(1.2,9.0,2.9),e),mix((0.2,0,2.1),(1.2,0,2.9),e),(0.4,-0.5,2),24,11); jack(t,x=0.1,ber=0,amp=0.05 if lt<0.7 else 0.16,jaw=lt>0.7); reach(2); ARM.rotation_euler=(0,-0.8*ease((lt-0.6)/0.25),0); train(-16+lt*6.5,t); P('jw',-2.5,-0.7,0,t,2.5,tk=lt>0.8,amp=0.3 if lt>0.8 else 0.05); hearts(0.1,-1.2,3.6,t,4) if lt>1.2 else None
    elif i==19: # passenger at the window
        use('win',*G); s=0.04*math.sin(t*17); cam(mix((3.4,6.8,3.2),(0.2,3.6,3.2),e),mix((1.2,-1,3.0+s),(0,-1,3.15+s),e),(0,-1.6,3),24,11); P('rich',0.0,-1.45,0.95+s,t,3.3,s='_shock' if lt>1.9 else '',amp=0.05,f=3); P('lady',-4.6,-1.7,1.1+s,t,2.6,tk=True,amp=0.05); P('o1',4.6,-1.7,1.1+s,t,2.6,amp=0.05)
    elif i==20: # sees the baboon at the controls
        use('lev',*SV); a,q=pull(lt,0.6,(0,3,1)); lever(a,q); cam(mix((-3.4,7.0,2.4),(2.4,5.6,2.4),e),(0,0,2.15),(0,-0.6,2),24,11); jack(t,ber=0,arm='one',amp=0.1,jaw=1,rz=H-0.35+0.6*e); reach(a); train(4+lt*3,t)
    elif i==21: # complains
        use(*SV); cam(mix((-1.5,7.8,2.0),(0.6,6.4,2.4),e),(0,0,2.45),(0,0.4,2),24,11); P('rich',-1.1,0.5,0,t,2.75,tk=True,amp=0.35,f=4); P('b1',1.5,0.2,0,t,2.6,s='_shock',amp=0.08); popin(EXC,(-0.9,-0.4,4.5),(lt-0.15)/0.25,0.85,0.12*math.sin(t*14)); train(-12,t,v=0)
    elif i==22: # the test
        use('lev',*SV); cam(mix((1.8,10.0,2.6),(-0.2,8.2,2.7),e),(0,0,2.6),(0,0,2),24,11); popin(TST,(0,-1.6,4.75),(lt-0.9)/0.3,0.95,0.05*math.sin(t*5)); jack(t,s=1.1,ber=0,amp=0.04,look=0.5*math.sin(t*3)); P('b1',-2.6,0.2,0,t,2.6,tk=True,amp=0.1); P('b2',2.6,0.2,0,t,2.6,amp=0.06); train(-15+lt,t)
    elif i==23: # whistle after whistle
        use(*SV); w=1 if (lt%0.36)<0.22 else 0.1; train(-2.6+0.5*lt,t,v=0.3,whistle=2.4*w); cam(mix((-3.6,4.2,3.0),(3.0,3.8,3.2),e),(-1.2,TY,4.7),(-1,TY,4),24,11); notes(1.4,TY+2,7.8,t*1.4,6)
    elif i==24: # lever after lever
        use('lev',*SV); a,q=pull(lt,0.275,(0,3,1,2)); lever(a,q); cam(mix((1.4,5.4,2.0),(-0.6,4.6,2.3),e),(0,0,2.15),(0,-0.6,2),24,11); jack(t,ber=0,amp=0.1,f=4,jaw=1); reach(a); train(-10+lt*5,t)
    elif i==25: # every single one right
        use('lev',*SV); a,q=pull(lt,0.5,(1,3,0,2)); lever(a,q); cam(mix((-1.6,9.4,2.5),(0.6,8.2,2.8),e),(0,0,2.75),(0,0,2),24,11); jack(t,s=1.1,ber=0,amp=0.12,jaw=lt>1.6,arm='wave'); reach(a) if lt<1.7 else None; [popin(CHK[k],(1.95-1.3*k,-1.5,4.75),(lt-0.1-0.42*k)/0.2,0.85) for k in range(4)]; P('b1',-2.6,0.1,0,t,2.6,s='_shock',amp=0.1); P('b2',2.6,0.1,0,t+.3,2.6,s='_shock',amp=0.12); train(-18+lt*5,t)
    elif i==26: # hired, cap drops on
        use(*SV); q=cl_(lt/0.45); cam(mix((1.8,7.8,2.2),(-0.4,6.6,2.4),e),(0,0,2.45),(0,0.5,2),24,11); bear(0,0.5,0,t,1.25,arm='salute' if lt>0.7 else 'down',amp=0.1,jaw=lt>0.5); BR[0]['b'].location=(0,0,1.7*(1-q)**2); popin(HIR,(0,-0.6,4.65),(lt-0.35)/0.3,0.85,0.05*math.sin(t*6)); P('b1',-2.4,0,0,t,2.5,tk=True,amp=0.2); P('jw',2.4,0,0,t,2.5,amp=0.35)
    elif i==27: # 20 cents
        use(*SV); cam(mix((-1.6,8.0,2.0),(0.6,6.8,2.5),e),(0,0,2.5),(0,0.5,2),24,11); bear(0,0.5,0,t,1.2,arm='wave',amp=0.08,jaw=1); popin(C20,(0,-0.5,4.75),(lt-0.75)/0.3,0.92)
        for k in range(8): q=cl_((lt-0.3-k*0.11)/0.55); COI[k].location=((k-3.5)*0.78,1.5+0.3*(k%2),0.5+6.5*(1-q*q)+0.35*abs(math.sin(min(1,max(0,lt-0.85-k*0.11)*2)*math.pi))*(q>=1)); COI[k].rotation_euler=(0,0,t*5+k)
        P('b1',-2.6,-1.0,0,t,2.4,amp=0.1); train(-14,t,v=0)
    elif i==28: # half a bottle of beer
        use(*SV); cam(mix((1.6,8.0,2.2),(-0.4,6.4,2.2),e),(0,0,2.1),(0,0.6,2),24,11); bear(1.0,0.2,0,t,1.2,arm='one' if lt>1.2 else 'hips',amp=0.1,jaw=lt>1.2,rz=H+0.25); popin(BTL,(-1.15,0.5,0.75+0.06*math.sin(t*4)),(lt-0.3)/0.3,1.25,0.35*math.sin(t*2)); CR[0].location=(-1.15,0.5,0.0); CR[0].scale=(1.15,)*3; CR[0].rotation_euler=(0,0,0); train(-20+lt*4,t)
    elif i==29: # nine years: day turns to sunset, trains go by
        use('lev',*SV); f=0.5+0.5*math.sin(lt*5.5-1.5); mode('sunset' if f>0.6 else 'day'); BGW.inputs['Strength'].default_value=0.9-0.35*(f>0.6); a,q=pull(lt,0.45,(0,2,1,3)); lever(a,q); train(-16+lt*15,t); cam(mix((-2.0,10.0,2.6),(0.8,8.8,2.8),e),(0,0,2.7),(0,-0.5,2),24,11); jack(t,amp=0.08); reach(a); popin(Y9,(0,-1.6,4.85),(lt-0.7)/0.3,0.95)
    elif i==30: # zero mistakes
        use('lev',*SV); mode('day'); cam(mix((1.8,9.2,2.2),(-0.5,7.8,2.6),e),(0,0,2.6),(0,-0.4,2),24,11); jack(t,arm='salute' if 0.9<lt<2.2 else 'wave',amp=0.08,jaw=lt>2.2); popin(M0,(0,-1.6,4.75),(lt-0.75)/0.3,0.82,0.04*math.sin(t*4)); P('jw',-2.5,-0.4,0,t,2.5,tk=True,amp=0.25); P('b1',2.5,-0.4,0,t,2.5,amp=0.2); train(-22+lt*6,t)
    elif i==31: # would you ride his train? Jack in the cab
        use(*SV); x=2.0+lt*1.6; train(x,t,whistle=1); cam(mix((x+0.4,-0.6,4.0),(x-1.8,-1.6,4.3),e),(x-1.9*TS,TY,4.15),(x-2,TY+1,4),24,11); bear(x-1.95*TS,TY+0.55,1.75,t,1.12,rz=H,arm='one',amp=0.06,jaw=1)
    else: # finale
        use('lev',*SV); e=ease(min(1,lt/3)); train(-22+lt*7,t,whistle=1); cam(mix((1.4,7.8,2.1),(-0.5,9.6,2.7),e),mix((0,0,2.2),(0,0,2.45),e),(0,-0.4,1.9),24,11); jack(t,s=1.3,arm='one' if lt<1.6 else 'salute' if lt<2.6 else 'wave',amp=0.1,jaw=lt<2.2); P('jw',-2.4,-0.3,0,t,2.6,tk=True,amp=0.3); P('b1',2.4,-0.3,0,t+.2,2.6,amp=0.3); P('rich',3.7,-1.6,0,t+.1,2.5,amp=0.2); P('lady',-3.7,-1.6,0,t+.4,2.4,tk=True,amp=0.3); hearts(0,-1.2,3.9,t,6)
    if i!=26: BR[0]['b'].location=(0,0,0)
exec(SP[SP.index('S.cycles.samples=5;'):])
