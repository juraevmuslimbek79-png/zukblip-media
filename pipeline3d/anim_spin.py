import os
FTS=open('/home/claude/bl/anim_faketown.py').read(); os.environ.setdefault('OUT','/home/claude/bl/anim_spin')
exec(FTS.split("CLC=[flat(")[0])
SETS={}; _seen=set(o.name for o in bpy.data.objects)
def endset(n):
    global _seen; cur=set(o.name for o in bpy.data.objects); SETS[n]=[bpy.data.objects[k] for k in cur-_seen]; _seen=cur
def mbox(L_,m,name='mb'):  # many boxes, one mesh
    v=[];f=[]
    for sx,sy,sz,x,y,z in L_:
        b=len(v)
        for dx,dy,dz in ((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)): v.append((x+dx*sx/2,y+dy*sy/2,z+dz*sz/2))
        f+=[tuple(b+i for i in q) for q in ((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(m); o=bpy.data.objects.new(name,me); col.objects.link(o); return o
def empty(loc=(0,0,0)): e=bpy.data.objects.new('e',None); col.objects.link(e); e.location=loc; return e
LIT=emis('lit',(1,0.8,0.45),1.6); LIME=tex('lime','plastered_wall_02',0.3,(1.15,1.08,0.95)); BR2=tex('br2','red_brick_03',0.35,(1.35,1.1,0.95)); RAIL=flat('rail',(0.5,0.52,0.56),0.35,0.8)
def wins(w,d,nf,fh,z0,nx,ny,lit=0.15,rr=R_,front=True):
    F=[];G=[];T_=[]
    for k in range(nf):
        z=z0+k*fh+fh*0.55
        for i in range(nx):
            x=-w/2+(i+0.5)*w/nx
            for s in ((-1,1) if front else (-1,)):
                if k==0 and s==1 and abs(x)<2.2 and front=='door': continue
                F.append((1.5,0.16,1.95,x,s*d/2,z)); (T_ if rr.random()<lit else G).append((1.2,0.24,1.65,x,s*d/2,z)); F.append((1.8,0.5,0.15,x,s*d/2,z-1.0)); 
        for i in range(ny):
            y=-d/2+(i+0.5)*d/ny
            for s in (-1,1): F.append((0.16,1.5,1.95,s*w/2,y,z)); (T_ if rr.random()<lit else G).append((0.24,1.2,1.65,s*w/2,y,z)); F.append((0.5,1.8,0.15,s*w/2,y,z-1.0))
    return F,G,T_
# ---- city prototypes
CITY=[]
for i,(w,d,nf,mw) in enumerate([(19,18,4,BRICK),(17,19,6,LIME),(19,19,8,BR2),(18,17,3,WALLS[3]),(19,18,10,LIME),(16,18,5,WALLS[0]),(18,19,7,BRICK)]):
    h=nf*3.3+1; F,G,T_=wins(w,d,nf,3.3,0.3,6,6); P=[mbox([(w,d,h,0,0,h/2)],mw),mbox(F+[(w+0.8,d+0.8,0.6,0,0,h),(w+0.5,d+0.5,0.4,0,0,3.8),(4,3,2.2,w*0.2,0,h+1.2)],LIME),mbox(G,GLASS)]
    if T_: P.append(mbox(T_,LIT))
    if i%2: P+=[cyl(1.5,2.6,(-w*0.22,2,h+3.0),WOOD,v=14),cyl(1.7,1.2,(-w*0.22,2,h+4.9),DARK,v=14,r2=0.05)]+[box(0.15,0.15,1.8,(-w*0.22+a,2+b,h+0.9),DARK) for a in (-1,1) for b in (-1,1)]
    CITY.append(proto(P,'city%d'%i))
box(1200,1200,0.1,(0,0,-0.06),ASPH)
cells=[14+28*k for k in range(-7,7)]; DASH=[]
SL=[]
for x in cells:
    for y in cells:
        if abs(x)<50 and abs(y)<50: continue
        SL.append((21,21,0.2,x,y,0.1)); near=max(abs(x),abs(y))<75
        k=R_.choice((0,3,5,1) if (y>50 and near) else range(7)); inst(CITY[k],(x,y,0.2),R_.choice((0,math.pi)))
        for s in (-1,1):
            if near: inst(R_.choice(TREE),(x+s*9.6*0.98,y+(10 if y<0 else -10),0.2),R_.uniform(0,6),0.6)
mbox(SL,SIDE)
for k in range(-60,60):
    for c in (-56,56): DASH+=[(0.18,1.6,0.02,c,k*5,0.01),(1.6,0.18,0.02,k*5,c,0.01)]
mbox(DASH,WHITE)
mbox([(105,105,0.16,0,0,0.04)],SIDE); box(99,99,0.1,(0,0,0.1),GRASS); box(78,60,0.12,(0,0,0.12),CONC)
for x,y in [(-46,44),(-38,47),(44,46),(47,38),(47,-30),(-47,-12),(-47,20),(46,8),(-30,-46),(0,-46),(30,-46),(-46,-40),(46,-44)]: inst(R_.choice(TREE),(x,y,0.15),x,1.05)
CARS=[]
for k in range(34):
    ax=k%2; c=R_.choice((-56,56,-84,84) if k%4>1 else (-56,56)); s=R_.choice((-1,1)); o=inst(CAR[k%4],(0,0,0)); CARS.append((o,ax,c,s,R_.uniform(-150,150),R_.uniform(7,11)))
endset('city')
# ---- main building 26x14, 8 floors, front (+y)
BW,BD,FH,NF=26,14,3.2,8; BH=BW and FH*NF+1.2; BLD=empty()
def par(o,p=BLD): o.parent=p; return o
rb=random.Random(3); F,G,T_=wins(BW,BD,NF,FH,0.2,9,5,0.22,rb,'door')
par(mbox([(BW,BD,BH,0,0,BH/2)],BR2)); par(mbox(F+[(BW+1.1,BD+1.1,0.8,0,0,BH),(BW+0.6,BD+0.6,0.45,0,0,3.55),(BW+0.5,BD+0.5,0.5,0,0,0.3),(4.2,0.6,3.4,0,BD/2,1.7)]+[(0.7,0.7,BH-4,s*(BW/2-0.2),t*(BD/2-0.2),BH/2+1.6) for s in (-1,1) for t in (-1,1)],LIME))
par(mbox(G,GLASS)); par(mbox(T_,LIT)); par(mbox([(2.6,0.7,2.6,0,BD/2+0.05,1.5)],DARK)); par(mbox([(5,2.2,0.2,0,BD/2+1.2,3.3)],RED)); par(mbox([(4,3,2.4,-6,0,BH+1.4),(3,3,1.6,5,1,BH+1.0)],BRICK))
fl=par(mbox([(0.18,0.18,7,0,0,BH+3.5)],STEEL)); 
bpy.ops.mesh.primitive_grid_add(x_subdivisions=14,y_subdivisions=4,size=1); FLAG=bpy.context.object; FLAG.parent=BLD; FLAG.data.materials.append(RED); FLAG.scale=(4,2.2,1); FLAG.rotation_euler=(math.pi/2,0,0); FLAG.location=(2.1,0,BH+5.8); FL0=[v.co.copy() for v in FLAG.data.vertices]
endset('bld')
# ---- cutaway dollhouse (shares BLD empty)
wp=[flat('wp%d'%i,c,0.9) for i,c in enumerate([(0.55,0.75,0.8),(0.9,0.75,0.5),(0.7,0.82,0.6),(0.9,0.62,0.55)])]
par(mbox([(0.5,BD,BH,s*BW/2,0,BH/2) for s in (-1,1)]+[(BW,0.4,BH,0,-BD/2,BH/2)],BR2)); par(mbox([(BW+0.6,BD,0.35,0,0,0.2+k*FH) for k in range(NF+1)]+[(BW+1,BD+1,0.6,0,0,BH)],LIME))
for k in range(NF): par(mbox([(BW-0.6,0.2,FH-0.3,0,-3,0.2+k*FH+FH/2)],wp[k%4]))
DK_=[];WN=[];LM=[];PH=[]
for k in range(NF):
    z=0.4+k*FH
    for i in range(6): x=-10.4+i*4.15; DK_+=[(2.3,1.1,0.12,x,4.6,z+0.85),(0.15,0.9,0.85,x-1,4.6,z+0.42),(0.15,0.9,0.85,x+1,4.6,z+0.42)]; PH+=[(0.35,0.3,0.3,x+0.75,4.6,z+1.05)]; LM+=[(1.2,0.5,0.1,x,3,z+2.65)]; WN+=[(1.2,0.1,1.2,x+2,-2.88,z+1.6)]
par(mbox(DK_,WOOD)); par(mbox(PH,DARK)); par(mbox(WN,GLASS)); par(mbox(LM,emis('lampc',(1,0.85,0.6),5)))
def unit(n):
    im=bpy.data.images.load(CH+n+'.png',check_existing=True); o=billboard(CH+n+'.png',(0,0,0),1,0); me=o.data; bpy.data.objects.remove(o); me.use_fake_user=True; return me
CN=['clerk','oper','clerk2','boss','oper2']; CM=[(unit(n),unit(n+'_talk')) for n in CN]; CROWD=[]
for k in range(NF):
    for i in range(6): o=inst(CM[0][0],(-8.35+i*4.15 if i<5 else -11.95,5.9,0.4+k*FH+1.02),0,1,BLD); o.rotation_euler=(math.pi/2,0,0); o.scale=(2.1*600/1100,2.1,1); CROWD.append((o,R_.randrange(5),0.4+k*FH+1.02,R_.uniform(0,3)))
endset('cut')
# ---- base: slab, rails, rollers
par(mbox([(BW+1.4,BD+1.4,0.7,0,0,-0.35)],CONC)); par(mbox([(BW+1.45,0.5,0.12,0,s*(BD/2+0.5),-0.12) for s in (-1,1)],YEL)); endset('slab')
RY=(7.2,0,-7.2)
mbox([(96,0.9,0.12,0,y,0.22) for y in RY]+[(96,0.3,0.35,0,y,0.42) for y in RY]+[(96,0.9,0.1,0,y,0.62) for y in RY]+[(0.5,17,0.14,x*2.4,0,0.14) for x in range(-19,20)],RAIL)
rp=proto([cyl(0.4,1.5,(0,0,0),RED,(math.pi/2,0,0),20),box(0.16,1.54,0.66,(0,0,0),YEL),box(0.66,1.54,0.16,(0,0,0),YEL)],'roller')
ROL=[(inst(rp,(0,y,1.07)),k) for y in RY for k in range(24)]
SZ=0.67+0.8+0.7   # building z when on rollers
endset('rail')
# ---- jacks on -x end
JK=[]
for k in range(5):
    y=5-k*3; e=empty((0,y,0)); par(cyl(0.32,1.5,(0.9,0,1.8),YEL,(0,math.pi/2,0),16),e); par(cyl(0.17,1.3,(2.1,0,1.8),STEEL,(0,math.pi/2,0),14),e); par(box(0.5,0.9,2.3,(0,0,1.25),WOOD),e); par(box(1.8,0.3,0.3,(-0.9,0.4,0.6),WOOD,(0,-0.6,0)),e); lv=empty((0.9,0.3,1.9)); lv.parent=e; par(box(0.12,0.12,1.5,(0,0,0.75),STEEL),lv); par(ball((0.14,0.14,0.14),(0,0,1.5),RED,2),lv); JK.append((e,lv,y))
endset('jack')
# ---- ruler
RUL=empty(); par(box(6.6,0.14,1.1,(0,0,0.55),YEL,bev=0.04),RUL); par(mbox([(0.05,0.03,0.5 if i%5==0 else 0.28,3-i*0.4,0.09,0.95-(0.11 if i%5==0 else 0)) for i in range(16)],DARK),RUL)
def text(s,loc,size,m,p,rot=(math.pi/2,0,math.pi)):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=0.03; c.offset=0.012; o=bpy.data.objects.new('t',c); col.objects.link(o); o.location=loc; o.rotation_euler=rot; c.materials.append(m); o.parent=p; return o
for i in (0,5,10,15): text(str(i),(3-i*0.4 if i else 2.95,0.1,0.35),0.5,DARK,RUL)
PTR=empty(); par(box(0.12,0.12,1.6,(0,0,1.7),RED),PTR); o=par(cyl(0.3,0.6,(0,0,1.25),RED,(math.pi,0,0),4,0.0),PTR); TAG=par(box(2.0,0.1,0.8,(0,0,2.8),RED,bev=0.05),PTR); text('1 HOUR',(0,0.09,2.8),0.48,WHITE,PTR)
endset('ruler')
# ---- ghost new HQ
GB=emis('ghost',(0.1,0.45,1),2.2); gz=[(0.22,0.22,52,sx*17,sy*11,26) for sx in (-1,1) for sy in (-1,1)]
for k in range(17): z=k*3.25; gz+=[(34,0.14,0.14,0,s*11,z) for s in (-1,1)]+[(0.14,22,0.14,s*17,0,z) for s in (-1,1)]
gz+=[(0.1,0.1,52,-17+i*4.25,s*11,26) for i in range(1,8) for s in (-1,1)]
GH=mbox(gz,GB); endset('ghost')
# ---- wrecking crane
CR=empty((0,0,0)); par(box(5,4,2.6,(0,0,1.9),YEL,bev=0.2),CR); par(box(1.8,1.6,1.4,(1,1,3.8),GLASS),CR)
for s in (-1.7,1.7): par(box(6,0.9,1.0,(0,s,0.55),DARK,bev=0.3),CR)
BA=math.atan2(13,22); o=par(mbox([(0.2,0.2,26,a,b,13) for a in (-0.5,0.5) for b in (-0.5,0.5)]+[(1.1,1.1,0.15,0,0,i*1.6) for i in range(17)],RED),CR); o.location=(-1,0,2.6); o.rotation_euler=(0,-BA,0)
TIP=empty((-1-26*math.sin(BA),0,2.6+26*math.cos(BA))); TIP.parent=CR; par(box(0.1,0.1,13,(0,0,-6.5),DARK),TIP); par(ball((1.6,1.6,1.6),(0,0,-14),DARK,4),TIP); endset('crane')
# ---- cables + pole
POL=mbox([(0.45,0.45,11,0,0,5.5),(3.4,0.25,0.25,0,0,10),(2.8,0.25,0.25,0,0,9)],WOOD); CB=[]
for k in range(3):
    c=bpy.data.curves.new('cb','CURVE'); c.dimensions='3D'; c.bevel_depth=0.13; c.materials.append([DARK,RED,YEL][k]); s=c.splines.new('POLY'); s.points.add(27); o=bpy.data.objects.new('cb',c); col.objects.link(o); CB.append(s)
def cable(s,a,b,sag,t,ph):
    for i,p in enumerate(s.points): u=i/27; q=[a[j]+(b[j]-a[j])*u for j in range(3)]; w=math.sin(u*math.pi); q[2]-=sag*w*(1+0.08*math.sin(t*3+ph)); q[0]+=w*0.5*math.sin(t*2.2+ph+u*5); p.co=(*q,1)
endset('cable')
# ---- gangway (local to building front, parented)
gw=mbox([(2.4,13,0.14,0,BD/2+6.8,0.15),(0.1,13,0.1,-1.15,BD/2+6.8,1.25),(0.1,13,0.1,1.15,BD/2+6.8,1.25)]+[(0.09,0.09,1.1,s*1.15,BD/2+0.6+i*1.55,0.7) for s in (-1,1) for i in range(9)]+[(0.2,0.2,2.0,s,BD/2+1.5+i*5,-0.95) for s in (-1,1) for i in range(3)],RAIL); par(gw); endset('gang')
# ---- footprint
FP=mbox([(BW+2,0.5,0.06,0,s*(BD/2+1),0.22) for s in (-1,1)]+[(0.5,BD+2,0.06,s*(BW/2+1),0,0.22) for s in (-1,1)],RED); endset('foot')
# ---- office room
RM=empty((0,0,11)); W_=8.4
par(mbox([(W_,6.5,0.15,0,-0.2,0)],WOOD),RM); par(mbox([(W_,0.2,0.9,0,-3.2,0.45),(W_,0.2,0.5,0,-3.2,3.25)]+[(0.5,0.2,3.5,x,-3.2,1.75) for x in (-4,-1.35,1.35,4)]+[(0.2,6.5,3.5,s*W_/2,-0.2,1.75) for s in (-1,1)],wp[1]),RM)
par(mbox([(2.3,0.08,0.07,x,-3.2,1.95) for x in (-2.7,0,2.7)]+[(0.07,0.08,2.2,x,-3.2,1.95) for x in (-2.7,0,2.7)]+[(W_,0.5,0.08,0,-3.05,0.93)],WHITE),RM)
par(mbox([(3.2,1.3,0.12,0,0.4,0.92),(0.15,1.1,0.9,-1.4,0.4,0.45),(0.15,1.1,0.9,1.4,0.4,0.45),(3,0.08,0.6,0,0.95,0.6)],flat('dsk',(0.45,0.22,0.09),0.4)),RM)
par(mbox([(0.45,0.35,0.16,-1.1,0.5,1.06),(0.5,0.14,0.1,-1.1,0.5,1.24)],DARK),RM); par(mbox([(0.6,0.42,0.1+0.0,1.0,0.6,1.03),(0.55,0.4,0.06,1.02,0.6,1.1)],WHITE),RM); CUP=par(cyl(0.11,0.24,(0.45,0.7,1.1),RED,v=16),RM)
par(box(W_,6.5,0.12,(0,-0.2,3.55),WHITE),RM); HL=empty((0,-0.6,3.5)); HL.parent=RM; par(box(0.03,0.03,0.8,(0,0,-0.4),DARK),HL); par(cyl(0.42,0.3,(0,0,-0.9),flat('shade',(0.1,0.4,0.25),0.4),v=20,r2=0.1),HL); par(ball((0.13,0.13,0.13),(0,0,-1.03),emis('bulb',(1,0.85,0.6),12),2),HL)
bpy.ops.object.light_add(type='AREA',location=(0,2.6,3.2),rotation=(math.radians(-40),0,0)); l=bpy.context.object; l.data.energy=170; l.data.size=3; l.data.color=(1,0.9,0.75); l.parent=RM
endset('office')
# ---- switchboard
WY=-900; box(16,12,0.1,(0,WY,0),WOOD); box(24,0.3,18,(0,WY-3,9),wp[2]); box(8.6,0.5,4.4,(0,WY-2.6,3.1),flat('swb',(0.16,0.09,0.05),0.5),bev=0.08); box(8.6,1.6,0.2,(0,WY+0.5,0.95),flat('swd',(0.3,0.16,0.07),0.5)); box(8.6,0.12,0.95,(0,WY+1.25,0.48),flat('swd2',(0.22,0.11,0.05),0.5))
def bulbm(m): return proto([ball((0.13,0.1,0.13),(0,0,0),m,2)],'bb')
ON=[bulbm(emis('on%d'%i,c,7)) for i,c in enumerate([(1,0.7,0.15),(0.2,1,0.3),(1,0.2,0.1)])]; OFF=bulbm(flat('off',(0.1,0.09,0.08),0.4)); BU=[]
for i in range(13):
    for j in range(7): BU.append((inst(OFF,(-3.7+i*0.62,WY-2.3,1.5+j*0.55)),i,j,R_.uniform(0,9)))
for k in range(7):
    c=bpy.data.curves.new('pc','CURVE'); c.dimensions='3D'; c.bevel_depth=0.045; c.materials.append([RED,YEL,WHITE][k%3]); s=c.splines.new('POLY'); s.points.add(15); a=R_.uniform(-3.6,0); b=a+R_.uniform(1.2,3.4)
    for i,p in enumerate(s.points): u=i/15; p.co=(a+(b-a)*u,WY-2.2+0.35*math.sin(u*math.pi),2.6+(k%3)*0.55-1.3*math.sin(u*math.pi),1)
    col.objects.link(bpy.data.objects.new('pc',c))
bpy.ops.object.light_add(type='AREA',location=(0,WY+5,6),rotation=(math.radians(-45),0,0)); SWL=bpy.context.object; SWL.data.energy=520; SWL.data.size=4; SWL.data.color=(1,0.88,0.7); endset('switch')
# ---- people
for k,n in [('clerk','clerk'),('boss','boss'),('archi','archi'),('kid','kid'),('op1','oper'),('op2','oper2'),('walk','clerk2'),('c1','clerk'),('c2','clerk2'),('c3','oper'),('c4','boss'),('w0','worker'),('w1','worker2'),('w2','worker'),('w3','worker2'),('w4','worker')]: person(k,n,(0,0,-50),0,1.9)
BP=par(box(1.5,0.04,0.95,(0,0,0),flat('bp',(0.03,0.16,0.55),0.7)),empty()); par(mbox([(1.3,0.03,0.03,0,0.03,0.35),(1.3,0.03,0.03,0,0.03,-0.35),(0.5,0.03,0.03,0,0.03,0.15),(0.03,0.03,0.5,-0.25,0.03,-0.1),(0.03,0.03,0.5,0.25,0.03,-0.1),(0.03,0.03,0.7,-0.63,0.03,0),(0.03,0.03,0.7,0.63,0.03,0)],WHITE),BP.parent)
BP.parent.scale=(0.75,)*3; BOOK=par(box(0.5,0.1,0.36,(0,0,0),RED),empty()); par(box(0.44,0.12,0.3,(0,0,0.02),WHITE),BOOK.parent)
endset('people')
exec(FTS[FTS.index("# ---------- animation helpers"):FTS.index("def spin(ps,t)")])
PEOPLE=list(BB)
def P(key,x,y,z,t,h=1.9,img_=None,tk=False,amp=0.07,f=2.2):
    n=img_ or {'op1':'oper','op2':'oper2','walk':'clerk2','c1':'clerk','c2':'clerk2','c3':'oper','c4':'boss','w0':'worker','w1':'worker2','w2':'worker','w3':'worker2','w4':'worker'}.get(key,key)
    face(key,n+'_talk' if tk and int(t*6)%2==0 else n); o=BB[key]; VIS.add(key)
    o.scale=(h*600/1100,h,1); o.location=(x,y,z+h/2+abs(math.sin(t*f*math.pi))*amp); o.rotation_euler=(math.pi/2,0.05*math.sin(t*f*math.pi),math.atan2(C.location[1]-y,C.location[0]-x)+math.pi/2)
def cars(t):
    for o,ax,c,s,p,v in CARS:
        q=(p+s*v*t+200)%400-200
        if ax: o.location=(c-s*2,q,0); o.rotation_euler[2]=0 if s>0 else math.pi
        else: o.location=(q,c+s*2,0); o.rotation_euler[2]=-math.pi/2*s
def bld(x,y,r=0,up=True): BLD.location=(x,y,SZ if up else 0.18); BLD.rotation_euler=(0,0,r)
def rollers(bx):
    for o,k in ROL: x=-27.6+k*1.2+bx/2; o.location[0]=x+14; o.rotation_euler[1]=bx/2/0.4; 
def flag(t):
    for v,c in zip(FLAG.data.vertices,FL0): v.co.z=0.22*math.sin(c.x*9-t*9)*(c.x+0.5)
def room(rz): 
    RM.rotation_euler[2]=rz; HL.rotation_euler=(0.1*math.sin(T_now*2.4),0.12*math.sin(T_now*2),0)
    c,s=math.cos(rz),math.sin(rz); return lambda p:(p[0]*c-p[1]*s,p[0]*s+p[1]*c,p[2]+11)
VIS=set()
def clr():
    VIS.clear()
    BP.parent.location=BOOK.parent.location=(0,0,-60)
def hold(e,key,dy=0.75,up=0.0):
    o=BB[key]; a=o.rotation_euler[2]-math.pi/2; e.location=(o.location[0]+0.25*math.cos(a),o.location[1]+0.25*math.sin(a),o.location[2]-o.scale[1]/2+dy+up); e.rotation_euler=(0.1,0,a-math.pi/2)
T_now=0
T=[0,2.7,4.4,8.6,11.42,13.0,14.9,18.12,21.05,26.0,29.0,31.08,33.4,35.54,37.3,40.68,44.64,49.15,53.0]
def state(t):
    global T_now; T_now=t
    i=max(k for k in range(18) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    cars(t); flag(t); L0=('city','people')
    if i==0:
        use(*L0,'bld','slab'); mode('day'); clr(); bld(0,-6,-0.5+u*1.9); BLD.location[2]=0.86; cam(mix((20,40,3.2),(9,47,15),e),mix((0,-6,15),(0,-6,12.5),e),None,24,11)
        for k,(x,y) in enumerate([(9.5,27),(12.5,25.5),(5,28)]): P(['c3','c2','c1'][k],x,y,0.18,t+k*.3,img_=['oper_shock','clerk2_shock','clerk_shock'][k],amp=0.2,f=3)
    elif i==1:
        use(*L0,'office'); mode('day'); clr(); R=room(0.5+lt*0.42); cam(R(mix((1.0,4.6,1.95),(-0.6,3.9,1.75),e)),R((0,-1,1.75)),R((0,0,1.7)),24,8); q=R((0,-0.55,0.1)); P('clerk',*q,t,2.0,'clerk_shock' if u>0.35 else 'clerk',amp=0.04)
    elif i==2:
        use(*L0,'bld'); mode('day'); clr(); bld(0,-10,0,False); cam(mix((-4,29,1.9),(2.6,21.6,1.6),e),mix((0,-8,11),(0.7,0,5.2),e),(0.9,17,1.5),25,8)
        P('boss',0.9+3.2*(1-ease(u*2.2)),17,0.18,t,2.2,tk=True); P('c2',-2.2,13.5,0.18,t+.3,2.0)
    elif i==3:
        use(*L0,'bld','ghost'); mode('day'); clr(); bld(0,-10,0,False); GH.location=(0,-10,0.2); g=ease(lt/1.5); GH.scale=(1,1,max(0.01,g)); cam(mix((22,50,9),(30,52,26),e),mix((0,-10,11),(0,-10,24),e),None,24,11)
    elif i==4:
        use(*L0,'bld','crane'); mode('day'); clr(); bld(-5,-10,0,False); CR.location=(33,-9,0.15); CR.rotation_euler=(0,0,0); a=0.95*math.cos(lt*2.6+0.2); TIP.rotation_euler=(0,-a*0.8 if a<0 else -a*0.75,0)
        TIP.rotation_euler[1]=(-0.05-0.72*math.cos(lt*2.2)); cam(mix((2,40,3),(8,34,5),e),mix((9,-8,13),(8,-8,13),e),None,24,11)
        P('w0',6.6,28.2,0.18,t,2.0,'worker_shock',amp=0.2,f=3)
    elif i in(5,12):
        use('people','switch'); mode('night'); clr(); n=0
        SWL.data.energy=520 if i==12 else 520-400*ease(seg(lt,0.2,1.2))
        for o,a,b,ph in BU:
            on=(math.sin(t*5+ph*3)>-0.2) if i==12 else (lt<0.15+0.085*a and ph>1.5); m=ON[(a+b)%3] if on else OFF
            if o.data!=m: o.data=m
        if i==5: cam(mix((0.9,WY+7.2,2.3),(0.2,WY+5.6,2.1),e),(0,WY-1,2.35),(0,WY-.2,1.7),24,8); s='_shock' if lt>0.6 else ''; P('op1',-0.95,WY-0.4,0.1,t,2.2,'oper'+s); P('op2',1.0,WY-0.5,0.1,t+.4,2.2,'oper2'+s)
        else: cam(mix((-1.4,WY+6.2,2.2),(0.9,WY+6.4,2.2),e),(0,WY-1,2.35),(0,WY-.2,1.7),24,8); P('op1',-0.95,WY-0.4,0.1,t,2.2,tk=True); P('op2',1.0,WY-0.5,0.1,t+.4,2.2,tk=True)
    elif i==6:
        use(*L0,'bld'); mode('day'); clr(); bld(-2,-12,0,False); j=ease(seg(t,17.4,17.7))
        cam(mix((1.2,22.4,1.4),(-0.4,21.0,1.5),e),mix((0,0,5.6),(0,0,4.6),e),(0,17,1.4),24,8); P('archi',0,17,0.18,t,2.2,tk=True,amp=0.06+0.2*j,f=2.2); hold(BP.parent,'archi',0.55,0.12*math.sin(t*5)*j)
        P('c4',-2.6,13.2,0.18,t+.2,2.1,'boss_shock' if t>17.3 else 'boss'); P('w1',2.7,13,0.18,t+.5,2.0)
    elif i==7:
        use(*L0,'cut','slab','rail'); mode('day'); clr(); bx=-3+lt*1.5; bld(bx,0); rollers(bx); BLD.rotation_euler[1]=0.006*math.sin(t*9)
        for o,c,z,ph in CROWD:
            me=CM[c][1 if int(t*5+ph*3)%3==0 else 0]; o.data=me; o.location[2]=z+0.12*abs(math.sin(t*5+ph*2))
        cam(mix((bx-3,16.5,21.6),(bx+3,33,14),e),mix((bx-1,0,20.8),(bx,0,14.2),e),None,24,11)
    elif i==8:
        use(*L0,'bld','slab','rail'); mode('day'); clr(); lift=ease(lt/1.1); bx=-6+max(0,lt-1.2)*1.7; bld(bx,0); BLD.location[2]+=1.3*(1-lift); rollers(bx); e2=ease(seg(lt,0.6,4.6))
        cam(mix((bx-9,15.5,2.0),(bx+8,15,3.0),e2),mix((bx-6,5,2.4),(bx+4,4,4.0),e2),(bx,7.5,1.3),24,8)
        P('w0',bx-7.6,9.6,0.18,t,1.9,tk=True); P('w1',bx+6.6,9.8,0.18,t+.4,1.9,tk=True)
    elif i==9:
        use(*L0,'bld','slab','rail','jack'); mode('day'); clr(); st=math.floor(lt*1.7)+ease((lt*1.7%1)*1.5); bx=2+st*0.14; bld(bx,0); rollers(bx); x0=bx-BW/2-0.7-2.75
        cam(mix((x0-7.5,12.2,2.4),(x0-5.0,13.6,3.2),e),mix((x0+1.0,2,3.0),(x0+2.2,1,4.0),e),(x0,6,1.5),24,8); sw=math.sin(lt*1.7*2*math.pi)
        for k,(o,lv,y) in enumerate(JK): o.location[0]=x0; lv.rotation_euler=(0,0.75*math.sin(lt*1.7*2*math.pi+k*.4),0); P('w%d'%k,x0-0.5+0.25*math.sin(lt*10.7+k*.4),y+1.4,0.3,t+k*.15,1.9,tk=k%2==0,amp=0.1,f=1.7)
    elif i==10:
        use(*L0,'bld','slab','rail','ruler'); mode('day'); clr(); bx=0+6*ease(seg(lt,0.2,1.9))*-1; bld(bx+12,0); rollers(bx); RUL.location=(0,12,0.2); PTR.location=(3+bx,12.3,0.15)
        cam(mix((1.4,19.6,2.4),(-1.0,18.6,2.2),e),(0,9,2.3),(0,12,1.2),24,8); P('w0',3.0+bx*0.75-0.9,10.9,0.18,t,2.0,tk=True,amp=.12)
    elif i==11:
        use(*L0,'bld','slab','rail','cable'); mode('day'); clr(); bx=-3+lt*2.2; bld(bx,0); rollers(bx); POL.location=(-17,15,0.15)
        for k,s in enumerate(CB): cable(s,(-17+(k-1)*1.3,15,9.9),(bx-9+k*2.9,7.2,8.2+k*0.4),6.6-lt*1.1-k*0.6,t,k*2)
        cam(mix((-13,31,2.6),(-7,33,4.4),e),mix((-9,5,6),(-5,5,8),e),(-8,10,6),24,11); P('w1',-10.2,20,0.18,t,2.2,tk=True); P('c1',-7.4,18.6,0.18,t+.4,2.1)
    elif i==13:
        use(*L0,'bld','slab','rail','gang'); mode('day'); clr(); bx=-2+lt*1.1; bld(bx,0); rollers(bx); cam(mix((bx+7,22.5,4.2),(bx+4.2,18.0,4.0),e),mix((bx-1.3,9,4.2),(bx-1.0,7,4.0),e),(bx,13,3),24,8)
        P('walk',bx,18.5-u*10.2,SZ+0.22,t,1.9,amp=0.14,f=3); P('c3',bx-0.2,20.3-u*9,SZ+0.22,t+.2,1.9,amp=0.14,f=3)
    elif i==14:
        use(*L0,'office'); mode('day'); clr(); R=room(2.2+lt*0.16); cam(R(mix((-1.2,4.3,2.0),(0.7,3.7,1.7),e)),R((0,-1,1.75)),R((0,0,1.7)),24,8); q=R((1.6*(1-ease(lt/0.8)),-0.55,0.1-0.12*ease(seg(lt,0.6,0.9)))); P('clerk2' if 0 else 'walk',*q,t,2.0,tk=lt>1.2,amp=0.1*(lt<0.8)+0.02)
    elif i==15:
        use(*L0,'bld','slab','foot'); clr(); m1=ease(seg(lt,0.1,1.0)); m2=ease(seg(lt,0.8,2.9)); m3=ease(seg(lt,2.2,3.5)); bld(16-30*m3,9-16*m1,math.pi/2*m2); BLD.location[2]=0.86; FP.location=(16,9,0)
        mode('day'); SUN.rotation_euler=(math.radians(50+8*math.sin(lt*5)),0,math.radians(145+60*math.sin(lt*4))); cam(mix((22,52,62),(-14,46,70),e),mix((7,1,3),(-3,-2,2),e),None,24,11)
    elif i==16:
        use(*L0,'bld','slab'); mode('day'); clr(); bld(-4,-14,math.pi/2); BLD.location[2]=0.4; cam(mix((2.0,24.0,1.5),(0.4,22.2,1.5),e),mix((-0.5,0,5.0),(0.1,0,3.8),e),(0,17,1.3),24,8)
        P('archi',-0.6,17,0.18,t,2.2,tk=lt<2.2 ); k=ease(seg(t,46.2,47.0)); P('kid',1.15+3*(1-k),17.3,0.18,t,1.3,tk=lt>2.4,amp=0.14,f=2.6); hold(BOOK.parent,'kid',0.5); hold(BP.parent,'archi',0.55)
    else:
        use(*L0,'bld','slab'); mode('sunset'); SUN.rotation_euler=(math.radians(66),0,math.radians(150)); clr(); bld(0,-12,math.pi/2); BLD.location[2]=0.4; e=ease(min(1,lt/3.3)); cam(mix((-3,23.5,1.9),(11,37,9),e),mix((0,0,5.5),(-2,-4,9),e),None,24,11)
        for k,n in enumerate(['c1','c3','c2','c4','op2','w0','w1','archi']): P(n,-5.6+k*1.6,15.5+(k%2)*1.1,0.18,t+k*.13,2.0 ,tk=k%3==0,amp=0.35,f=2.2)
S.cycles.samples=5; S.cycles.max_bounces=2; S.cycles.diffuse_bounces=2; S.cycles.glossy_bounces=1; N=int(T[-1]*FPS); START=int(os.environ.get('START',0)); STEP=int(os.environ.get('STEP',1)); FR=[int(x) for x in os.environ['FR'].split(',')] if os.environ.get('FR') else range(START,N,STEP)
for f in FR:
    fn=f'{OUT}/f{f:04d}.png'
    if os.path.exists(fn): continue
    state(f/FPS)
    for k in PEOPLE:
        if k not in VIS: BB[k].location=(0,0,-60)
    t0=time.time(); S.render.filepath=fn; bpy.ops.render.render(write_still=True); print('FT',f,round(time.time()-t0,1),flush=True)
print('ANIM DONE')
