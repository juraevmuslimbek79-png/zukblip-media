import os
SP=open('/home/claude/bl/anim_spin.py').read(); os.environ.setdefault('OUT','/home/claude/bl/anim_stilts')
def sec(a,b): return SP[SP.index(a):SP.index(b)]
exec(SP[:SP.index('# ---- main building')].replace("/home/claude/bl/anim_spin'","/home/claude/bl/anim_stilts'"))
BLD=empty()
def par(o,p=BLD): o.parent=p; return o
wp=[flat('wp%d'%i,c,0.9) for i,c in enumerate([(0.55,0.75,0.8),(0.9,0.75,0.5),(0.7,0.82,0.6),(0.9,0.62,0.55)])]
exec(sec('def text(',"for i in (0,5,10,15)"))
def beam(a,b,w,m,d=None):
    a,b=Vector(a),Vector(b); o=mbox([(w,d or w,(b-a).length,0,0,0)],m); o.location=(a+b)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(b-a).to_track_quat('Z','Y'); return o
# ---- TOWER on 4 mid-side stilts (front +y)
TW=empty(); ALU=flat('alu',(0.78,0.8,0.84),0.35,0.25); DGL=flat('dgl',(0.05,0.10,0.18),0.12,0.3); B0,TH,TWD=17,100,26
NB=44; st=TH/NB
par(mbox([(TWD,TWD,TH,0,0,B0+TH/2)],ALU),TW); par(mbox([(TWD+0.12,TWD+0.12,st*0.5,0,0,B0+(k+0.55)*st) for k in range(1,NB-1)],DGL),TW)
me=bpy.data.meshes.new('wedge'); h=TWD/2; z=B0+TH; v=[(-h,-h,z),(h,-h,z),(h,h,z),(-h,h,z),(-h,-h,z+19),(h,-h,z+19)]; me.from_pydata(v,[],[(0,1,2,3),(0,4,5,1),(3,2,5,4),(0,3,4),(1,5,2)]); me.materials.append(ALU); o=bpy.data.objects.new('wedge',me); col.objects.link(o); par(o,TW)
par(mbox([(4.2,4.2,B0+0.5,0,s*10.8,B0/2) for s in (-1,1)]+[(4.2,4.2,B0+0.5,s*10.8,0,B0/2) for s in (-1,1)]+[(6.5,6.5,B0,0,0,B0/2)],ALU),TW)
par(mbox([(4.3,4.3,0.12,0,s*10.8,k*2.4) for s in (-1,1) for k in range(1,7)]+[(4.3,4.3,0.12,s*10.8,0,k*2.4) for s in (-1,1) for k in range(1,7)],DARK),TW)
endset('tower')
rl=random.Random(8); WG=[]; LIT2=emis('lit2',(1,0.78,0.4),3.0)
for g in range(8):
    L_=[]
    for k in range(g*5+1,min(NB-1,g*5+6)):
        for i in range(11):
            for s in (-1,1):
                if rl.random()<0.6: L_.append((1.7,0.1,st*0.46,-11.8+i*2.36,s*(h+0.08),B0+(k+0.55)*st))
                if rl.random()<0.6: L_.append((0.1,1.7,st*0.46,s*(h+0.08),-11.8+i*2.36,B0+(k+0.55)*st))
    WG.append(par(mbox(L_,LIT2),TW))
endset('lit')
CHV=emis('chv',(0.15,0.5,1),2.5); FLM=emis('flm',(0.75,0.9,1),30); fb=proto([ball((1,1,1),(0,0,0),FLM,2)],'fb'); FLS=[]; t6=TH/6
for q in range(4):
    e=empty(); e.parent=TW; e.rotation_euler=(0,0,q*math.pi/2)
    for k in range(6):
        z0=B0+k*t6
        for s in (-1,1):
            par(beam((0,h+0.25,z0+0.3),(s*h,h+0.25,z0+t6-0.3),0.55,CHV,0.3),e)
            for u in (0.02,0.35,0.68,0.98): FLS.append((inst(fb,(s*h*u,h+0.5,z0+t6*u),0,0.6,e),rl.random(),rl.uniform(0,9)))
    par(beam((0,h+0.25,B0),(0,h+0.25,B0+TH),0.5,CHV,0.3),e)
endset('xray')
# ---- church under the corner
CHU=empty((7.9,8.6,0.15)); STN=tex('stn','plastered_wall_02',0.35,(1.1,0.85,0.65))
par(mbox([(7,10,5.5,0,0,2.75)],STN),CHU); par(prism(7.9,10.8,3.6,(0,0,7.3),ROOFS[0]),CHU); par(mbox([(3,2.4,8.6,0,5.4,4.3)],STN),CHU); bpy.ops.mesh.primitive_cone_add(radius1=2.2,radius2=0.02,depth=4,location=(0,5.4,10.6),vertices=4,rotation=(0,0,math.pi/4)); o=bpy.context.object; o.data.materials.append(ROOFS[0]); par(o,CHU)
par(mbox([(0.16,0.16,1.5,0,5.4,13.2),(0.8,0.16,0.16,0,5.4,13.4)],YEL),CHU); par(mbox([(1.5,0.2,2.6,0,6.62,1.3)],WOOD),CHU); par(mbox([(0.9,0.14,2.4,0,6.62,5.8)]+[(0.14,1.0,2.6,s*3.52,-3.4+i*2.6,3.1) for s in (-1,1) for i in range(3)],LIT),CHU)
endset('church')
exec(sec('# ---- office room','# ---- switchboard'))
# ---- steel joint room
JY=900; J=empty((0,JY,0)); RS=flat('rust',(0.42,0.13,0.07),0.55,0.3); GP=flat('gus',(0.5,0.2,0.1),0.5,0.4)
par(mbox([(16,12,0.2,0,0,-0.1)],CONC),J); par(mbox([(16,0.3,9,0,-2.6,4.5)],wp[1]),J); par(mbox([(4.6,0.34,7,0,-2.55,3.4)],flat('hole',(0.1,0.08,0.07),0.9)),J)
for x,a in ((-3.4,0.16),(3.5,-0.2)): o=par(mbox([(1.9,0.12,3.0,0,0,1.5)],WHITE),J); o.location=(x,-2.0,0); o.rotation_euler=(-0.14,a,0)
def ibeam(a,b): 
    for d in (-0.32,0.32): par(beam((a[0],a[1]+d,a[2]),(b[0],b[1]+d,b[2]),0.75,RS,0.12),J)
    par(beam(a,b,0.14,RS,0.6),J)
ibeam((0,-1.4,0),(0,-1.4,9)); ibeam((0,-1.4,2.6),(-4.6,-1.4,7.6)); ibeam((0,-1.4,2.6),(4.6,-1.4,7.6)); par(box(2.5,0.14,2.3,(0,-0.98,2.9),GP,bev=0.04),J)
blt=proto([cyl(0.13,0.16,(0,0,0),STEEL,(math.pi/2,0,0),6),cyl(0.18,0.05,(0,-0.08,0),STEEL,(math.pi/2,0,0),16)],'bolt'); BOL=[]
for i in range(4):
    for j in range(4): BOL.append((inst(blt,(-0.9+i*0.6,-0.82,2.1+j*0.53),0,1,J),i,j))
PLT=par(box(1.9,0.16,2.0,(0,0,0),STEEL,bev=0.04),J); HOT=emis('hot',(1,0.35,0.05),9); BEAD=[]
for k in range(40):
    u=k/40*4; s=int(u); f=u-s; x,z=[(-1+2*f,1),(1,1-2*f),(1-2*f,-1),(-1,-1+2*f)][s]; BEAD.append(inst(proto([ball((0.07,0.07,0.07),(0,0,0),HOT,1)],'bd') if k==0 else BEAD[0].data,(x*0.97,-0.72,2.9+z*1.02),0,1,J))
spk=proto([box(0.035,0.035,0.16,(0,0,0),emis('spk',(1,0.6,0.15),22))],'spk'); SPK=[(inst(spk,(0,0,-9),0,1,J),R_.uniform(0,1),R_.uniform(-2.4,2.4),R_.uniform(0.5,3.0),R_.uniform(0.5,3.4)) for k in range(46)]
ARC=inst(fb,(0,0,0),0,0.12,J); TOR=par(beam((0,0,0),(0.55,0.5,-0.25),0.07,DARK),empty()).parent; TOR.parent=J
bpy.ops.object.light_add(type='POINT',location=(0,0,3)); WL=bpy.context.object; WL.parent=J; WL.data.color=(0.6,0.8,1); WL.data.shadow_soft_size=0.15
bpy.ops.object.light_add(type='AREA',location=(1,4.5,6),rotation=(math.radians(-42),0,0)); JL=bpy.context.object; JL.parent=J; JL.data.size=4; JL.data.color=(1,0.88,0.72)
endset('joint')
# ---- storm: rain + bolt + clouds
RN=[]
for k in range(5):
    r=random.Random(k); RN.append(mbox([(0.05,0.05,2.6,r.uniform(-30,30),r.uniform(-30,30),r.uniform(0,60)) for _ in range(420)],emis('rain',(0.5,0.65,0.9),0.5)))
CLD=flat('cld',(0.13,0.14,0.18),1); cp=proto([ball((9,9,4.5),(0,0,0),CLD,3),ball((7,7,4),(8,2,-0.5),CLD,3),ball((6,6,3.6),(-8,-1,0.4),CLD,3),ball((6,7,4),(2,-6,1.6),CLD,3)],'cp'); CL=[(inst(cp,(R_.uniform(-90,90),R_.uniform(-80,20),R_.uniform(128,150)),R_.uniform(0,6),R_.uniform(1.2,2.1)),) for k in range(16)]; CL0=[o[0].location.copy() for o in CL]
pts=[(-34,-40,135)]; r=random.Random(5)
while pts[-1][2]>25: p=pts[-1]; pts.append((p[0]+r.uniform(-7,7),p[1],p[2]-r.uniform(8,14)))
BT=empty(); [par(beam(a,b,0.9,emis('btm',(0.8,0.88,1),40) if i==0 else bpy.data.materials['btm']),BT) for i,(a,b) in enumerate(zip(pts,pts[1:]))]
endset('storm')
# ---- sea map
MX=empty((0,-1500,0)); par(mbox([(260,260,0.4,0,0,-0.2)],flat('sea',(0.02,0.16,0.34),0.25)),MX); rm=random.Random(2); LN=[]
def land(m,zt,sh):
    v=[(-130,-130,zt)]+[(-10+sh+5*math.sin(y*0.11)+4*math.sin(y*0.27+1)+rm.uniform(-1,1)-y*0.12,y,zt) for y in range(-130,131,4)]+[(-130,130,zt)]; n=len(v); v+=[(a,b,-0.3) for a,b,_ in v]; me=bpy.data.meshes.new('ld'); me.from_pydata(v,[],[tuple(range(n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); me.materials.append(m); o=bpy.data.objects.new('ld',me); col.objects.link(o); return par(o,MX)
land(flat('sand',(0.8,0.68,0.42),0.9),0.15,1.6); land(CANV,0.9,0)
par(mbox([(w,w,hh,-17+rm.uniform(-7,5),rm.uniform(-9,9),0.9+hh/2) for w,hh in [(rm.uniform(1,1.8),rm.uniform(1.5,5)) for _ in range(38)]],LIME),MX); par(mbox([(2.4,2.4,10,-12,0,7),(0.7,0.7,2,-12,0,1.5)],ALU),MX)
HUR=empty(); HUR.parent=MX; WC=flat('wc',(0.95,0.96,1),1); hb=[proto([ball((1,1,0.5),(0,0,0),WC,2)],'hb')]
for a in range(4):
    for k in range(34): th=a*math.pi/2+k*0.15; rr=2.4+k*0.46; inst(hb[0],(rr*math.cos(th)+rm.uniform(-.5,.5),rr*math.sin(th)+rm.uniform(-.5,.5),5+rm.uniform(-.4,.4)-k*0.05),0,rm.uniform(1.5,2.5)*(1.25-k/34*0.8),HUR)
PIN=empty((-12,0,0)); PIN.parent=MX; par(cyl(1.3,3.2,(0,0,15.6),RED,(math.pi,0,0),20,0.02),PIN); par(ball((1.5,1.5,1.5),(0,0,18),RED,3),PIN)
text('NEW YORK',(-18.5,-15,1.1),3.6,WHITE,MX,(0,0,0)); endset('map')
# ---- evacuation ring
bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=0.035,major_segments=72,minor_segments=8); RG=bpy.context.object; RG.data.materials.append(emis('rgm',(1,0.04,0.02),1.3)); RG2=inst(RG.data,(0,0,0)); endset('ring')
# ---- calendar / paper
CAL=empty(); par(box(3.6,0.16,3.2,(0,0,0),WHITE,bev=0.06),CAL); par(box(3.6,0.2,0.8,(0,0.02,1.5),RED,bev=0.06),CAL); YT=text('1978',(0,0.1,-0.35),1.45,DARK,CAL)
NP=empty(); par(box(2.0,0.06,2.6,(0,0,0),flat('npp',(0.88,0.85,0.76),0.9)),NP); text('SECRET',(0,0.045,0.95),0.5,DARK,NP); text('TOWER FIXED AT NIGHT',(0,0.045,0.6),0.145,DARK,NP); par(mbox([(0.8,0.05,0.04,s*0.48,0.02,-0.15-i*0.12) for s in (-1,1) for i in range(9)]+[(1.75,0.05,0.02,0,0.02,0.42)],DARK),NP); par(mbox([(0.24,0.05,0.42,0.0,0.03,0.14),(0.05,0.05,0.14,0,0.03,-0.1)],DARK),NP); endset('cal')
BRM=empty(); par(mbox([(0.07,0.07,1.6,0,0,0.9),(0.6,0.2,0.3,0,0,0.12)],WOOD),BRM); BOXT=empty(); par(mbox([(0.6,0.35,0.32,0,0,0.16)],RED),BOXT); endset('prop')
for k,n in [('wa','welder'),('wb','worker'),('wc','welder'),('wd','worker2'),('we','welder')]: person(k,n,(0,0,-50),0,1.9)
exec(sec('# ---- people','def rollers'))
exec(sec('def room(rz)','T_now=0')); PEOPLE=list(BB)
T=[0,2.9,5.45,10.3,12.8,17.2,20.6,22.75,26.15,28.6,30.5,32.65,35.0,36.9,40.95,43.3,47.0,49.2,50.5,53.5,59.3]
BGW=S.world.node_tree.nodes['Background']
def night(s=0.16,e=1.6): mode('night'); BGW.inputs['Strength'].default_value=s; SUN.data.energy=e
def rain(t,c):
    for k,o in enumerate(RN): o.location=(c[0]+(t*6+k*7)%9-5,c[1],-((t*62+k*12)%60)+(30 if k%2 else 0)); o.rotation_euler=(0,0.14,0)
def clouds(t):
    for (o,),p in zip(CL,CL0): o.location=(((p.x+t*9+90)%180)-90,p.y,p.z)
def lit(on=8): 
    for k,o in enumerate(WG): o.hide_render=k>=on
def lfl(t,ts): return max([math.exp(-(t-a)*7) if t>=a else 0 for a in ts])
def steel(t,lt,weld):
    S2=0.55+0.45*abs(math.sin(t*37)*math.sin(t*23+1)); u=(lt*0.36)%1*4 if weld else 0; s=int(u)%4; f=u-int(u); x,z=[(-1+2*f,1),(1,1-2*f),(1-2*f,-1),(-1,-1+2*f)][s]; p=(x*0.97,-0.66,2.9+z*1.02)
    WL.data.energy=900*S2 if weld else 0; WL.location=(p[0],0.1,p[2]); ARC.location=p if weld else (0,0,-9); ARC.scale=(0.1+0.1*S2,)*3; TOR.location=p if weld else (0,0,-9); TOR.rotation_euler=(0,0,0)
    for k,o in enumerate(BEAD): o.hide_render=not(weld and k/10<u)
    for o,ph,vx,vy,vz in SPK:
        q=(t*1.5+ph)%1*0.9
        if weld: o.location=(p[0]+vx*q,p[1]+vy*q,max(0.05,p[2]+vz*q-5.5*q*q)); o.rotation_euler=(0,math.atan2(vx,vz-11*q),0)
        else: o.location=(0,0,-9)
def state(t):
    global T_now; T_now=t
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    cars(t); L0=('city','people','prop'); clr(); TW.rotation_euler=(0,0,0); TW.location=(0,0,0.15); BRM.location=BOXT.location=(0,0,-60); C.data.dof.use_dof=True
    if i==0:
        use(*L0,'tower','church','storm'); mode('sunset'); BGW.inputs['Strength'].default_value=0.45; SUN.data.energy=3.2; rain(t,(12,36)); clouds(t); f=lfl(t,(0.5,2.0)); BT.location=(0,0,0) if f>0.35 else (0,0,-900); SUN.data.energy+=7*f
        TW.rotation_euler=(0.03*math.sin(t*2),0.05*math.sin(t*2.6)-0.10*ease(u*1.3),0); cam(mix((17,47,1.3),(15.6,45.2,1.2),e),mix((1,0,32),(0,0,34),e),None,18,11)
        for k,(x,y) in enumerate([(13.6,38.2),(11.2,36.6),(9.6,38.6)]): P(['c3','c2','wb'][k],x,y,0.18,t+k*.3,img_=['oper_shock','clerk2_shock','worker_shock'][k],amp=0.25,f=3)
    elif i in (1,6):
        use(*L0,'office'); R=room(0.5+lt*0.25 if i==1 else 2.2-lt*0.15); q=R((0.1,-0.75,0.1))
        if i==1: mode('day'); cam(R(mix((1.2,4.6,1.95),(-0.4,3.5,1.8),e)),R((0,-1,1.6)),R((0,0,1.7)),29,8); P('archi',*q,t,2.1,'archi_shock' if lt>1.4 else 'archi',tk=lt<1.4,amp=0.12 if lt>1.4 else 0.04,f=3); hold(BP.parent,'archi',0.5,0.05*math.sin(t*9))
        else:
            off=t>22.0; night(0.12,1.2); l.data.energy=12 if off and not(22.2<t<22.28) else 170; bpy.data.materials['bulb'].node_tree.nodes['Emission'].inputs['Strength'].default_value=0.1 if off else 12
            cam(R(mix((-1.0,4.2,1.9),(0.5,3.3,1.75),e)),R((0,-1,1.6)),R((0,0,1.7)),29,8); P('archi',*q,t,2.1,'archi_shock' if off else 'archi',tk=not off,amp=0.05)
    elif i==2:
        use(*L0,'tower','church'); mode('day'); cam(mix((30,46,2.2),(52,72,58),e),mix((2,0,14),(0,0,72),e),None,18,11)
    elif i==3:
        use(*L0,'tower','church'); mode('day'); cam(mix((-21,27,1.8),(-15,33,2.2),e),mix((-1,4,15),(0,4,10),e),(0,11,6),21,11); P('c1',-13.5+lt*1.5,24.5,0.18,t,2.3,amp=0.14,f=3); P('c3',-15.3+lt*1.5,23.6,0.18,t+.3,2.2,amp=0.14,f=3,tk=True)
    elif i==4:
        use(*L0,'tower','church'); mode('day'); d=bounce(seg(t,13.9,15.6)); TW.location=(0,0,0.15+62*d); k=0.25*math.exp(-max(0,t-15.1)*4)*math.sin(t*40) if t>15.1 else 0
        cam(mix((25,36,2.4+k),(31,31,4.6+k),e),mix((6,8,9),(4,5,15),e),(8,12,5),20,11); P('boss',20.0,27.2,0.18,t,2.5,'boss_shock' if 13.9<t<15.6 else 'boss',tk=t<13.9 or t>15.8,amp=0.1)
    elif i==5:
        use('people','joint'); night(0.25,0.5); JL.data.energy=420; steel(t,lt,False); PLT.location=(0,0,-9); sh=ease(seg(t,18.8,19.6))
        for o,a,b in BOL:
            n=a*4+b; dq=max(0,t-19.55-(n%5)*0.12) if n in (3,6,9,13,14) else 0; o.location=(-0.9+a*0.6+0.015*sh*math.sin(t*50+n),-0.82+dq*1.6+0.05*sh*abs(math.sin(t*13+n)),max(0.15,2.1+b*0.53-4.9*dq*dq)); o.rotation_euler=(0,(t*3 if n%2 else -t*3)*sh,0)
        cam(mix((1.4,JY+6.6,2.4),(-0.5,JY+4.7,2.7),e),(0.1,JY-1,2.75),(0.1,JY-0.9,2.6),24,8); P('archi',1.45,JY+0.5,0,t,2.0,'archi_shock' if t>19.0 else 'archi',tk=t<18.9,amp=0.1)
    elif i==7:
        use(*L0,'tower','lit','storm','church'); night(0.16,1.3); lit(0); rain(t,(26,40)); clouds(t); f=lfl(t,(22.95,24.1,25.1)); BT.location=(0,0,0) if f>0.3 else (0,0,-900); SUN.data.energy+=8*f; BGW.inputs['Strength'].default_value+=0.5*f
        TW.rotation_euler=(0.02*math.sin(t*3),0.075*math.sin(t*2.9),0); cam(mix((40,54,20),(30,62,30),e),mix((0,0,58),(0,0,66),e),None,18,11)
    elif i==8:
        use(*L0,'tower','lit','church'); night(0.2,1.6); lit(8-int(8*seg(t,26.5,28.3))); cam(mix((-38,58,26),(-30,64,40),e),mix((0,0,62),(0,0,72),e),None,18,11)
    elif i==9:
        use(*L0,'tower','church'); night(0.28,2.6); cam(mix((-3,30.5,1.5),(-1.6,28.8,1.7),e),mix((-1,12,4.6),(-0.6,12,3.4),e),(-1,22,1.5),22,8)
        for k,n in enumerate(['wa','wb','wc','wd']): P(n,-4.6+k*1.6+lt*0.9,22.6-(k%2)*1.5-lt*0.5,0.18,t+k*.17,2.2,img_=['welder','worker','welder','worker2'][k],amp=0.16,f=3)
        o=BB['wb']; BOXT.location=(o.location[0]+0.75,o.location[1]+0.1,o.location[2]-0.75)
    elif i==10:
        use('people','joint'); night(0.1,0.2); JL.data.energy=110; PLT.location=(0,-0.76+0.9*(1-ease(lt/0.35)),2.9); steel(t,lt+0.2,True); 
        for o,a,b in BOL: o.location=(0,0,-9)
        cam(mix((-1.0,JY+5.6,2.1),(0.4,JY+5.0,2.4),e),(0,JY-1,2.7),(0,JY-0.5,2.7),24,8); P('wa',1.4,JY+0.0,0.0,t,2.2,'welder',amp=0.03); P('wb',-1.45,JY-0.1,0,t+.3,2.1,'worker',tk=True,amp=0.06)
    elif i==11:
        use(*L0,'tower','xray','church'); night(0.12,0.9); 
        for o,a,ph in FLS: on=a*1.5<lt; s=(0.45+0.75*abs(math.sin(t*21+ph*5)*math.sin(t*13+ph))) if on else 0.001; o.scale=(s,)*3
        a=0.5+lt*0.22; cam((88*math.sin(a),88*math.cos(a),50+lt*8),(0,0,66),None,20,11)
    elif i==12:
        use(*L0,'tower','church'); mode('sunset'); SUN.data.energy=1.5+3*e; SUN.rotation_euler=(math.radians(84-16*e),0,math.radians(140)); cam(mix((2.6,30.4,1.4),(1.6,28.6,1.6),e),mix((0,12,5.4),(0.3,12,4.0),e),(0.6,22.5,1.5),22,8)
        s=math.sin(t*7); P('wb',0.6+0.25*s,22.5,0.18,t,2.2,'worker',amp=0.05); BRM.location=(1.5+0.6*s,22.9,0.2); BRM.rotation_euler=(0,0.35*s,0); P('wa',-1.0-lt*0.8,21.6,0.18,t,2.2,'welder',amp=0.15,f=3)
    elif i==13:
        use(*L0,'office'); mode('day'); l.data.energy=170; bpy.data.materials['bulb'].node_tree.nodes['Emission'].inputs['Strength'].default_value=12; R=room(0.4+lt*0.09); cam(R(mix((-1.3,4.6,2.0),(1.0,4.1,1.85),e)),R((0,-1,1.75)),R((0,0,1.7)),23,8)
        P('c3',*R((-0.85,-0.6,0.1)),t,1.9,'oper',tk=lt<2.2,amp=0.05); P('c2',*R((0.8,-0.6,0.1)),t+.4,1.95,'clerk2',tk=lt>1.6,amp=0.05); P('wa',*R((-3.4+lt*1.75,-2.2,0.1+0.35)),t,2.1,'welder',amp=0.12,f=2)
    elif i in (14,16):
        use('map'); mode('day'); HUR.rotation_euler=(0,0,t*1.7); PIN.scale=(1,1,1+0.12*math.sin(t*9)) 
        if i==14: p=mix((32,-30,0),(11,-9,0),e); cam(mix((1,-1500-50,62),(-4,-1500-42,50),e),mix((3,-1504,0),(-4,-1502,0),e),None,24,11)
        else: w=ease(u); p=(11+10*w+26*w*w,-9+30*math.sin(w*1.5),0); cam(mix((-4,-1500-42,50),(3,-1500-50,66),e),mix((-4,-1502,0),(5,-1494,0),e),None,24,11)
        HUR.location=p
    elif i==15:
        use(*L0,'tower','church','ring'); mode('sunset'); SUN.data.energy=2.6; BGW.inputs['Strength'].default_value=0.7; g=ease(seg(lt,0.2,2.8)); RG.location=(0,0,37); RG.scale=(20+85*g,20+85*g,30); q=(lt*0.9)%1; RG2.location=(0,0,37); r=20+85*g*q; RG2.scale=(r,r,14); a=0.35+lt*0.1; cam((mix((95,0,0),(150,0,0),e)[0]*math.sin(a),mix((95,0,0),(150,0,0),e)[0]*math.cos(a),125+lt*14),(0,0,30),None,20,11)
    elif i==17:
        use(*L0,'tower','church'); mode('day'); cam(mix((-1,28.6,1.4),(0.3,27.6,1.5),e),mix((0,12,5.0),(0,12,4.4),e),(0,21.5,1.5),22,8)
        for k,n in enumerate(['wa','wb','wc','wd']): P(n,-2.25+k*1.5,21.3-(k%2)*1.3,0.18,t+k*.2,2.2,img_=['welder','worker','welder','worker2'][k],tk=True,amp=0.55,f=2)
    elif i==18:
        use(*L0,'tower','church','cal'); mode('day'); y=1978+int(round(17*seg(t,50.6,52.1))); YT.data.body=str(y); CAL.location=(0,21.5,5.3+0.12*abs(math.sin(t*14))*(y<1995)); CAL.rotation_euler=(0.0,0.05*math.sin(t*12)*(y<1995),0)
        n=ease(seg(t,52.0,52.5)); cam(mix((-1.6,31.5,2.0),(0.4,30.2,2.2),e),(0,20,3.6),(0,22,3),23,8); sk=t>52.2
        P('c1',-1.9,22,0.18,t,2.2,'clerk_shock' if sk else 'clerk',amp=0.25 if sk else 0.05,f=3); P('c3',1.9,22,0.18,t+.3,2.1,'oper_shock' if sk else 'oper',amp=0.25 if sk else 0.05,f=3); NP.location=(0,23.2,-3+4.7*n); NP.rotation_euler=(0,(1-n)*5,0)
    else:
        use(*L0,'tower','church'); mode('day'); e=ease(min(1,lt/4.5)); cp_=mix((-3,34,1.5),(17,46,2.0),e); cam(cp_,mix((0,6,16),(0,0,34),e),None,18,11)
        a=math.atan2(-cp_[1],-cp_[0])
        for k,n in enumerate(['archi','wa','wb','c1','c3','wc','boss']): d=8.6+(k%2)*1.5; w=(k-3)*1.0; P(n,cp_[0]+d*math.cos(a)-w*math.sin(a),cp_[1]+d*math.sin(a)+w*math.cos(a),0.18,t+k*.13,2.2,img_={'wa':'welder','wc':'welder','wb':'worker'}.get(n),tk=k%3==0,amp=0.4,f=2.2)
S.cycles.samples=5; S.cycles.max_bounces=2; S.cycles.diffuse_bounces=2; S.cycles.glossy_bounces=1
exec(SP[SP.index('N=int(T[-1]*FPS)'):])
