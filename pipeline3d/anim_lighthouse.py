# THE LIGHTHOUSE THAT ROLLED (Cape Hatteras, NC, June 17 - July 9 1999): 4,830-ton brick tower lifted 6 ft, set on steel track beams + roller dollies, pushed 5 ft at a time by hydraulic jacks, 2,900 ft in 23 days. LOOK 5.6 (via anim_hotel -> look56.py).
import os
os.environ.setdefault('OUT','/home/claude/bl/anim_lighthouse')
S1=open('/home/claude/bl/anim_hotel.py').read(); exec(S1[:S1.index("T=[0,4.977")])
from mathutils import Matrix,Vector
RL=random.Random(11)
# ---------------- spiral-striped tower material (object space, two black bands)
def spiral(name,turns=0.075):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links.new; b=N['Principled BSDF']
    tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sp.inputs[0])
    at=N.new('ShaderNodeMath'); at.operation='ARCTAN2'; L(sp.outputs['Y'],at.inputs[0]); L(sp.outputs['X'],at.inputs[1])
    a2=N.new('ShaderNodeMath'); a2.operation='MULTIPLY'; a2.inputs[1].default_value=2/(2*math.pi); L(at.outputs[0],a2.inputs[0])
    zz=N.new('ShaderNodeMath'); zz.operation='MULTIPLY'; zz.inputs[1].default_value=turns*2; L(sp.outputs['Z'],zz.inputs[0])
    ad=N.new('ShaderNodeMath'); ad.operation='ADD'; L(a2.outputs[0],ad.inputs[0]); L(zz.outputs[0],ad.inputs[1])
    fr=N.new('ShaderNodeMath'); fr.operation='FRACT'; L(ad.outputs[0],fr.inputs[0])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; r.color_ramp.elements[0].position=0.0; r.color_ramp.elements[0].color=(0.86,0.85,0.8,1); r.color_ramp.elements[1].position=0.5; r.color_ramp.elements[1].color=(0.025,0.025,0.03,1)
    L(fr.outputs[0],r.inputs['Fac']); L(r.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=0.55
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=40; bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=0.15; L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs['Fac'],bu.inputs['Height']); L(bu.outputs['Normal'],b.inputs['Normal'])
    return m
SPI=spiral('spi7'); GRAN=tex('gran7','concrete_floor_worn_001',0.3,(0.95,0.85,0.78)); BRK7=brick('brk7',(1.2,0.7,0.6))
LAMP=emis('lamp7',(1,0.85,0.5),18)
BEAM=bpy.data.materials.new('beam7'); BEAM.use_nodes=True; _n=BEAM.node_tree; _e=_n.nodes.new('ShaderNodeEmission'); _e.inputs['Color'].default_value=(1,0.9,0.6,1); _e.inputs['Strength'].default_value=0.3; _tr=_n.nodes.new('ShaderNodeBsdfTransparent'); _ad=_n.nodes.new('ShaderNodeAddShader'); _n.links.new(_e.outputs[0],_ad.inputs[0]); _n.links.new(_tr.outputs[0],_ad.inputs[1]); _n.links.new(_ad.outputs[0],_n.nodes['Material Output'].inputs['Surface']); BLK7=flat('blk7',(0.02,0.02,0.025),0.4,0.4); GLS7=flat('gls7',(0.25,0.35,0.4),0.05,0.2)
STL7=flat('stl7',(0.32,0.33,0.36),0.35,0.85); YJ=flat('yj7',(0.95,0.62,0.05),0.4); DUN=flat('dun7',(0.55,0.6,0.3),0.8)
# ---------------- lighthouse (origin at ground centre)
LH=empty(); TH=40.0
def la(o): return par(o,LH)
la(cyl(5.6,2.6,(0,0,1.3),GRAN,v=8)); la(cyl(5.9,0.4,(0,0,2.7),GRAN,v=8)); la(cyl(5.4,1.0,(0,0,3.4),BRK7,v=8))
la(mbox([(1.6,0.3,2.4,0,5.5,2.0)],BLK7)); la(mbox([(2.0,0.4,0.35,0,5.55,3.35)],GRAN))
la(cyl(4.3,TH-3.9,(0,0,3.9+(TH-3.9)/2),SPI,v=40,r2=2.9))
for z in (12,21,30): la(mbox([(0.55,0.15,0.9,0,-3.9+0.0*z+(z-3.9)/(TH-3.9)*1.35,z)],GLS7));
la(cyl(3.9,0.4,(0,0,TH+0.2),BLK7,v=24)); la(cyl(3.3,0.6,(0,0,TH-0.3),BLK7,v=24,r2=2.9))
la(mbox([(0.07,0.07,1.1,3.7*math.cos(a),3.7*math.sin(a),TH+0.95) for a in [k*math.pi/12 for k in range(24)]],BLK7)); la(cyl(3.75,0.08,(0,0,TH+1.5),BLK7,v=24))
la(cyl(1.9,1.0,(0,0,TH+0.9),BLK7,v=16)); la(cyl(1.6,2.6,(0,0,TH+2.7),GLS7,v=16)); la(cyl(0.7,1.3,(0,0,TH+2.7),LAMP,v=12))
la(mbox([(0.08,0.08,2.6,1.6*math.cos(a),1.6*math.sin(a),TH+2.7) for a in [k*math.pi/4 for k in range(8)]],BLK7))
la(cyl(1.9,1.6,(0,0,TH+4.8),BLK7,v=16,r2=0.25)); la(cyl(0.08,1.6,(0,0,TH+6.0),BLK7,v=6)); la(ball((0.25,0.25,0.25),(0,0,TH+5.7),BLK7,2))
BM=empty((0,0,TH+2.7)); BM.parent=LH; o=cyl(0.4,40,(0,20,0),BEAM,(H,0,0),12,2.6); o.parent=BM; o2=cyl(0.4,40,(0,-20,0),BEAM,(-H,0,0),12,2.6); o2.parent=BM
# steel support frame (main beams + cross beams) under the base, moves with the tower
FRM=empty(); FRM.parent=LH
par(mbox([(14,0.7,0.9,0,q,-0.45) for q in (-4.5,-1.5,1.5,4.5)]+[(0.7,13,0.9,q,0,-1.35) for q in (-1.57-2.73,-1.57,1.16,1.16+2.73)],STL7),FRM)
par(mbox([(0.5,0.5,0.25,q,w,-1.9) for q in (-4.3,-1.57,1.16,3.89) for w in (-5.4,-2.7,0,2.7,5.4)],YJ),FRM)
# keepers' house
KH=empty(); par(mbox([(9,6,4.2,0,0,2.1)],WALL),KH); par(prism(9.6,6.6,2.4,(0,0,5.4),ROOF6),KH);
par(mbox([(1.1,0.1,1.5,x,3.02,2.4) for x in (-3,-1,1,3)],GL),KH); par(mbox([(1.4,0.2,0.15,x,3.1,1.6) for x in (-3,-1,1,3)],TRM6),KH); par(mbox([(1.2,0.1,2.2,0,3.03,1.1)],GRN6),KH)
par(mbox([(10,2.0,0.2,0,4.0,0.1)],DECK),KH); par(mbox([(0.18,0.18,3.6,x,4.9,1.8) for x in (-4.6,-1.6,1.6,4.6)],TRM6),KH); par(prism(10.4,2.4,0.7,(0,4.0,4.0),ROOF6),KH)
# dunes with grass tufts behind
for k in range(14): x=-90+k*14+RL.uniform(-3,3); y=58+RL.uniform(0,14); o=ball((9,6,2.4),(x,y,-0.6),SAND,2)
TUF=proto([cyl(0.04,0.9,(math.cos(a)*0.15,math.sin(a)*0.15,0.45),DUN,(0.25*math.sin(a),0.25*math.cos(a),0),3) for a in [k*0.9 for k in range(7)]],'tuf7')
for k in range(260): inst(TUF,(RL.uniform(-80,80),RL.uniform(14,70),0.0),RL.uniform(0,6),RL.uniform(0.7,1.4))
# hydraulic push jacks (cylinder + rod + track clamp), one per inner track
PJ=[]
for x in (-4.3,-1.57,1.16,3.89):
    e=empty(); par(mbox([(0.9,1.2,0.5,0,0,0.42)],YJ),e); c=cyl(0.28,2.2,(0,1.7,0.5),YJ,(H,0,0),14); par(c,e); r=cyl(0.15,2.2,(0,1.1,0.5),STL7,(H,0,0),12); par(r,e); PJ.append((e,r,x))
# signs
SG7=[big('4,830 TONS',1.3,YE),big('1870',1.8,YE),big('1,500 FEET',1.2,YE),big('120 FEET!',1.3,RED,6.4,CREAM,RED),big('1999',1.8,YE),big('6 FEET UP',1.3,YE),
     big('STEEL TRACKS',1.1,YE),big('5 FEET A PUSH',1.0,YE),big('23 DAYS',1.5,YE),big('2,900 FEET',1.4,YE),big('STILL SHINING',1.0,GRN,7.4,CREAM,LGRN),big('CAPE HATTERAS',0.75,BLK,7.4,CREAM,NAVY)]
(S4830,S1870,S1500,S120,S1999,S6UP,SSTL,S5FT,S23,S2900,SSHN,SCH)=SG7
AR7=empty(); par(mbox([(0.25,30,0.25,0,0,0)],REDE),AR7); [par(cyl(0.9,1.6,(0,s*15.4,0),REDE,(s*H,0,0),3,0.0),AR7) for s in (-1,1)]
endset('lh7')
G7=('prop','people','beach6','hot6','hib','lh7')
ROAM+= [LH,KH,AR7]+SG7+[e for e,_,_ in PJ]
TK7=(9,10,11,12,13,14)   # tracks under the tower (TX[k])
def tracks7(q=1.0,y=0):
    for n,k in enumerate(TK7):
        s=cl_(q*7-n); e=TRK[k]; e.location=(0,y,0 if s>0 else -90); e.scale=(1,max(0.001,ease(s)),1)
def dollies(y,z,n=1.0):
    for j,k in enumerate((10,11,12,13)):
        for i in range(5): o=CARS[j*5+i]; q=cl_(n*1.6-0.1*i-0.05*j); o.location=(TX[k],y-5.4+2.7*i+(1-ease(q))*-18,0); o.scale=(1.2,1.0,max(0.3,min(1.0,(z-0.1)/1.2)) if z>0.2 else 0.35)
def lh(y,z=0,t=0,beam=False,spin=0.0):
    LH.location=(0,y,z); BM.scale=(1,1,1) if beam else (0.001,0.001,0.001); BM.rotation_euler=(0,0,spin)
def pushj(y,ph):
    for e,r,x in PJ: e.location=(x,y-8.2-ph*0.0,0.05); r.location=(0,1.1+1.3*ph,0.5)
MSG=Matrix(((-1,0,0),(0,0,1),(0,1,0)))
def sgn(o,lt,s=1.0,d=16,up=0.36,x=0.0):  # sign floats in front of the camera, upper third, facing it
    Rc=C.rotation_euler.to_matrix(); q=cl_(lt/0.3); o.location=C.location+Rc@Vector((x,d*up,-d)); o.rotation_euler=(Rc@MSG).to_euler()
    o.scale=(max(0.001,s*q*(1+0.5*math.sin(q*math.pi))),)*3
def keepers(y=0): KH.location=(-17,y+3,0)
T=[0,5.737,10.899,17.661,22.242,26.394,30.446,35.878,38.649,43.18]
Y0=-6.0; Y1=Y0+32.0
def state(t):
    i=max(k for k in range(len(T)-1) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    clr(); light('gold'); use(*G7); C.data.dof.use_dof=True; keepers(Y0)
    if i==0: # hook: the tower rolling on tracks, jacks pushing
        s=lt*0.75; y=Y0+8+1.5*(math.floor(s)+ease(s%1)); lh(y,1.8,t); tracks7(); dollies(y,1.8); pushj(y,1-(s%1)); waves(t)
        cam(mix((26,y+22,3),(18,y+18,2.0),e),mix((0,y,17),(0,y,20),e),(0,y,8),20,14)
        sgn(S4830,lt-0.4,1.6)
        P('wk',5.5,y-6,0,t,2.2,amp=0.15,f=3); P('wk2',-6,y-4,0,t,2.2,tk=True,amp=0.12,f=3)
    elif i==1: # 1870: far from the sea
        lh(Y0+12,0,t); waves(t); keepers(Y0+12)
        cam(mix((40,-2,3),(30,6,7),e),mix((2,Y0-2,14),(-2,Y0+2,18),e),(0,Y0+12,10),20,14)
        (sgn(S1870,lt-0.3,1.6) if lt<1.6 else sgn(SCH,lt-1.6,1.2)) if lt<2.9 else None
        AR7.location=(4,Y0-4,1.5); AR7.scale=(1,max(0.001,ease(cl_((lt-2.2)/1.2))),1); sgn(S1500,lt-2.9,1.2) if lt>2.9 else None
        P('lady',6+0.4*lt,Y0+18,0,t,2.2,amp=0.07); P('kid',8+0.8*lt,Y0+17,0,t,1.6,amp=0.25,f=3)
    elif i==2: # storms eat the beach: sea creeps to the tower
        q=ease(cl_(lt/4.5)); lh(Y0,0,t); keepers(Y0); sh=-25+12*q
        SEA.location=(0,12*q,0.12+0.12*math.sin(t*2.2)); waves(t,sh+3,1.8); [setattr(o,'location',(0,o.location[1],SEA.location[2]+0.07)) for o in FO]
        for k,o in enumerate(SZ6): qq=cl_((lt-0.6-0.9*k)/0.8); o.location=(-12+k*7,sh+1.2,-0.1-1.4*ease(qq)); o.rotation_euler=(0.4*qq,0,0.1*k)
        cam(mix((30,-40,2.0),(24,-30,3.2),e),(0,Y0,15),(0,Y0,8),20,14)
        sgn(S120,lt-2.4,1.4) if lt>2.4 else None; SDG.location=(0,0,-90)
        P('f1',12,Y0-3,0,t,2.3,s='_shock',amp=0.15,f=3)
    elif i==3: # 1999: lifted six feet
        z=1.8*ease(cl_((lt-0.6)/3.2)); lh(Y0,z,t); waves(t); SEA.location=(0,12,0.14); waves(t,-10,1.2)
        for k in range(24): a=k*math.pi/12; JK6[k].location=(5.2*math.cos(a),Y0+5.2*math.sin(a),0); JK6[k].scale=(1,1,0.8+z*0.8)
        cam(mix((-26,Y0+22,2.0),(-16,Y0+16,3.4),e),mix((0,Y0,8),(0,Y0,12),e),(0,Y0,4),20,10)
        sgn(S1999,lt-0.3,1.6) if lt<1.9 else sgn(S6UP,lt-1.9,1.1)
        for k,n in enumerate(('wk','wk2','drv')): P(n,-9+k*3.0,Y0+9,0,t+0.3*k,2.2,amp=0.18,f=3.5)
    elif i==4: # steel tracks + roller dollies
        lh(Y0,1.8,t); waves(t); SEA.location=(0,12,0.14); waves(t,-10,1.2); tracks7(cl_(lt/2.0),0); dollies(Y0,1.8,cl_((lt-1.5)/1.6))
        cam(mix((16,Y0+20,1.0),(9,Y0+14,1.6),e),mix((0,Y0+6,1.0),(0,Y0+2,2.4),e),(0,Y0+5,1),20,8)
        sgn(SSTL,lt-0.6,1.2); P('wk',6,Y0+9,0,t,2.2,tk=True,amp=0.15,f=3)
    elif i==5: # pushed five feet at a time
        s=lt*0.8; y=Y0+1.5*(math.floor(s)+ease(min(1,(s%1)*1.4))); lh(y,1.8,t); tracks7(); dollies(y,1.8); pushj(y,1-min(1,(s%1)*1.4)); waves(t); SEA.location=(0,12,0.14); waves(t,-10,1.2)
        cam(mix((10,y-20,1.4),(7,y-14,2.2),e),(0,y-6,1.2),(0,y-8,1),20,8)
        sgn(S5FT,lt-0.5,0.8); P('wk2',-5.5,y-10,0,t,2.2,amp=0.15,f=3)
    elif i==6: # 23 days, 2,900 feet: sun sweeps over, tower travels inland
        y=Y0+1.5*5+(Y1-Y0-7.5)*e; lh(y,1.8,t); tracks7(1,6.5); dollies(y,1.8); pushj(y,(lt*2)%1); waves(t); SEA.location=(0,12,0.14); waves(t,-10,1.2)
        SUN.rotation_euler=(math.radians(55),0,math.radians(100+lt*25)); MK.location=(7,Y0+4,0)
        cam(mix((44,Y0+6,6),(40,Y1+8,8),e),(0,y,16),(0,y,8),20,14)
        sgn(S23,lt-0.3,1.5) if lt<2.6 else sgn(S2900,lt-2.6,1.5)
        for k,(n,dx) in enumerate((('lady',0),('o1',2.2),('kid',4.0))): P(n,14+dx,y+4+k,0,t+0.2*k,1.6 if n=='kid' else 2.3,amp=0.22,f=2.8)
    elif i==7: # night: the light still shines
        light('night'); lh(Y1,0,t,True,t*1.6); keepers(Y1); waves(t); SEA.location=(0,12,0.14); waves(t,-10,1.2)
        cam(mix((-30,Y1+34,3),(-22,Y1+28,6),e),(0,Y1,24),(0,Y1,20),20,14)
        sgn(SSHN,lt-0.5,1.5)
    else: # cheering crowd at sunset
        light('sunset'); lh(Y1,0,t); keepers(Y1); waves(t); SEA.location=(0,12,0.14); waves(t,-10,1.2)
        cam(mix((6,Y1+30,2.5),(4,Y1+36,5),e),(0,Y1,19),(0,Y1+16,3),20,16)
        sgn(SCH,lt-0.5,1.5)
        for k,(n,x) in enumerate((('bk',0),('lady',-2.2),('wk',2.2),('kid',-4.2),('o1',4.2),('wk2',-6.4),('f1',6.4),('drv',8.4))): P(n,x,Y1+16+0.8*(k%2),0,t+0.17*k,1.6 if n=='kid' else 2.3,tk=k%2==0,amp=0.35,f=2.4)
        hearts(0,Y1+16,4.5,t,6)
runloop()
