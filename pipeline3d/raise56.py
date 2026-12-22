# Upgraded look for the Chicago short: real brick block with recessed windows, wet mud with ruts and puddles, neighbours, golden light. Stills only.
import os,sys
os.environ['OUT']='/home/claude/bl/still56'; os.makedirs(os.environ['OUT'],exist_ok=True)
S0=open('/home/claude/bl/anim_raise.py').read(); exec(S0[:S0.rindex("exec(SP[SP.index(")])
import random; R=random.Random(4)
def brick(n,t): return tex(n,'red_brick_03',0.42,t,0.0)
BK=[brick('bkA',(1.15,0.75,0.62)),brick('bkB',(1.5,1.25,0.95)),brick('bkC',(0.8,0.62,0.6))]
TIM=tex('tim','forest_ground_04',0.5,(1.5,1.0,0.6)); TIM=flat('tim2',(0.36,0.21,0.10),0.8); TIMD=flat('tim3',(0.24,0.135,0.065),0.85)
TRIM=flat('trimc',(0.72,0.66,0.52),0.7); STN=flat('stn5',(0.42,0.40,0.36),0.9); DKG=flat('dkg',(0.03,0.10,0.07),0.4); DKR=flat('dkr',(0.24,0.03,0.025),0.4); DKB=flat('dkb',(0.03,0.055,0.13),0.4)
GL=flat('gl5',(0.05,0.075,0.09),0.06); WARM=emis('warm5',(1,0.55,0.2),2.2); CUR_=flat('cur5',(0.75,0.7,0.6),0.9); GLD=flat('gld5',(0.95,0.62,0.15),0.35,0.3); IRN=flat('irn5',(0.035,0.037,0.042),0.42,0.7); STL=flat('stl5',(0.55,0.55,0.58),0.28,0.9); STRP=[flat('aw%d'%k,c,0.8) for k,c in enumerate(((0.05,0.22,0.13),(0.5,0.05,0.04),(0.06,0.13,0.32)))]; CRM5=flat('crm5',(0.85,0.79,0.65),0.8)
WX=(-2.12,-0.71,0.71,2.12); ZF=((4.15,5.75),(6.65,8.15))
def building(e,x,j,sign,h=9.3):
    m=BK[j%3]; tr=(DKG,DKR,DKB)[j%3]; ad=lambda L_,mt: par(mbox([(a,b,c,x+p,q,r) for a,b,c,p,q,r in L_],mt),e)
    ad([(6,4.4,h-0.4,0,-2.85,0.4+(h-0.4)/2)],m)                                   # core
    edges=[-3]+[v for w in WX for v in (w-0.45,w+0.45)]+[3]; piers=[((edges[k]+edges[k+1])/2,edges[k+1]-edges[k]) for k in range(0,len(edges),2)]
    ad([(w,0.65,h-3.5,p,-0.33,3.5+(h-3.5)/2) for p,w in piers],m)                   # piers in front of recessed glass
    zs=[3.5]+[v for z in ZF for v in z]+[h]; ad([(6,0.62,zs[k+1]-zs[k],0,-0.34,(zs[k]+zs[k+1])/2) for k in range(0,len(zs),2)],m)
    for z0,z1 in ZF:
        for w in WX:
            lit=R.random()<0.35; ad([(0.92,0.06,z1-z0,w,-0.46,(z0+z1)/2)],WARM if lit else GL)
            ad([(0.05,0.08,z1-z0,w,-0.40,(z0+z1)/2),(0.92,0.08,0.06,w,-0.40,(z0+z1)/2)]+[(0.06,0.1,z1-z0,w+s*0.42,-0.40,(z0+z1)/2) for s in (-1,1)],TRIM)
            if not lit: ad([(0.2,0.03,z1-z0-0.1,w+s*0.32,-0.42,(z0+z1)/2) for s in (-1,1)],CUR_)
    ad([(1.12,0.22,0.12,w,0.05,z0-0.06) for z0,_ in ZF for w in WX]+[(1.16,0.16,0.24,w,0.03,z1+0.1) for _,z1 in ZF for w in WX]+[(0.2,0.2,0.32,w,0.05,z1+0.12) for _,z1 in ZF for w in WX],TRIM)
    ad([(6.1,0.7,0.22,0,0.12,h+0.1),(6.0,0.45,0.18,0,0.05,h-0.1),(6.0,0.18,0.14,0,0.05,h-0.75)]+[(0.16,0.42,0.42,-2.8+k*0.56,0.1,h-0.38) for k in range(11)],TRIM)
    ad([(6.0,0.35,0.5,0,-0.1,h+0.45)],m)
    ad([(5.98,0.4,0.75,0,-0.08,3.42),(0.35,0.4,2.7,-2.82,-0.05,1.75),(0.35,0.4,2.7,2.82,-0.05,1.75),(0.22,0.4,2.7,-0.72,-0.05,1.75),(0.22,0.4,2.7,0.72,-0.05,1.75),(4.0,0.0,0.0,0,0,0)][:5],tr)
    ad([(1.9,0.35,0.55,s*1.75,-0.1,0.67) for s in (-1,1)],tr); ad([(1.9,0.05,1.9,s*1.75,-0.5,1.95) for s in (-1,1)],WARM)
    ad([(0.05,0.09,1.9,s*1.75+q,-0.2,1.95) for s in (-1,1) for q in (-0.48,0,0.48)]+[(1.9,0.09,0.05,s*1.75,-0.2,2.45) for s in (-1,1)],TRIM)
    for s in (-1,1):                                                                 # goods in the window
        for k in range(5): hh=R.uniform(0.25,0.7); ad([(0.24,0.18,hh,s*1.75-0.72+k*0.36,-0.33,0.97+hh/2)],R.choice((TIMD,DKG,DKR,CRM5,DKB)))
    ad([(1.15,0.08,2.35,0,-0.22,1.6)],TIM); ad([(0.75,0.04,1.0,0,-0.17,2.05)],WARM); ad([(0.07,0.1,0.07,0.42,-0.13,1.5)],GLD)
    for k in range(12):
        o=par(box(0.49,1.35,0.05,(0,0,0),(STRP[j%3],CRM5)[k%2]),e); o.location=(x-2.7+k*0.49,0.72,2.92); o.rotation_euler=(-0.38,0,0); par(mbox([(0.49,0.03,0.24,x-2.7+k*0.49,1.35,2.56)],(STRP[j%3],CRM5)[k%2]),e)
    ad([(5.2,0.08,0.62,0,0.16,3.48)],tr); text(sign,(x,0.23,3.48),0.46,GLD,e)
B5=empty(); [building(B5,(1-j)*6.0,j,s) for j,s in enumerate(('DRY GOODS','CAFE','HARDWARE'))]
par(mbox([(18.1,4.9,0.42,0,-2.5,0.2)],STN),B5)
for q in (-0.35,-2.3,-4.3): par(mbox([(18.8,0.42,0.42,0,q,-0.21)],TIM),B5)
par(mbox([(0.36,5.6,0.36,-8.7+k*1.45,-2.4,-0.6) for k in range(13)],TIMD),B5)
N5=[]
for k,(x,y) in enumerate(((21,-3.2),(-21,-3.2),(39.5,-3.2),(-39.5,-3.2))): e=empty((x,y,-0.1)); [building(e,(1-j)*6.0,j+k+1,s,8.6+0.5*((j+k)%3)) for j,s in enumerate(('BAKERY','HATS & BOOTS','TAILOR'))]; N5.append(e)
# jackscrews with visible thread
def jackp():
    o=[cyl(0.34,0.08,(0,0,0.04),IRN,v=20),cyl(0.27,0.62,(0,0,0.38),IRN,v=20,r2=0.15),cyl(0.19,0.12,(0,0,0.72),IRN,v=20),cyl(0.085,1.0,(0,0,1.0),STL,v=14)]
    return o+[cyl(0.115,0.035,(0,0,0.82+k*0.07),STL,v=14) for k in range(8)]+[cyl(0.2,0.1,(0,0,1.42),IRN,v=16)]
JP5=proto(jackp(),'jack5'); JB5=proto([cyl(0.035,1.5,(0,0,0),STL,(0,H,0),8)],'jbar5'); LZ=1.47+0.78
for r in range(3):
    for k in range(19): x=-8.6+k*0.956; inst(JP5,(x,-3.0+(0.1,-2.3,-4.2)[r],0),R.uniform(0,6)); 
    for k in range(19): x=-8.6+k*0.956; r==0 and inst(JB5,(x,-2.9,1.33),R.uniform(-0.9,0.9))
B5.location=(0,-3,LZ)
for k in range(5): # timber cribs
    for z in range(5): mbox([((1.5,0.22,0.24)[0] if z%2 else 0.22,0.22 if z%2 else 1.5,0.24,-7.2+k*3.6+(0 if z%2 else s*0.55),-6.3+(s*0.55 if z%2 else 0),0.12+0.24*z) for s in (-1,1)],TIM)
# churned mud with cart ruts; standing water at z=0 makes the puddles
MD=tex('md5','forest_ground_04',0.33,(0.62,0.42,0.28)); 
for nd in MD.node_tree.nodes:
    if nd.type=='BSDF_PRINCIPLED':
        for l in list(nd.inputs['Roughness'].links): MD.node_tree.links.remove(l)
        nd.inputs['Roughness'].default_value=0.38
def mz(x,y):
    z=0.05+0.13*NZ.noise((x*0.32,y*0.45,2))+0.07*NZ.noise((x*1.3,y*1.3,5))
    for c in (1.4,3.0,5.6,7.2): d=abs(y-c-0.35*math.sin(x*0.21+c)); z-=0.15*math.exp(-(d/0.2)**2)-0.07*math.exp(-((d-0.42)/0.18)**2)
    return z*(1 if y>-2 else 0.35)
grid(rng(-60,-14,60)+rng(-14,14,260)+rng(14,60,60),rng(-30,16,300),mz,[MD],lambda h:0,'mud5')
PUD=flat('pud5',(0.05,0.035,0.02),0.03); mbox([(140,60,0.02,0,0,-0.02)],PUD)
mbox([(400,300,0.02,0,-170,-0.02)],MD)
mbox([(0.9,1.9,0.09,-10.5+k*0.98,0.0+0.05*math.sin(k*5),0.17+0.03*math.sin(k*3)) for k in range(22)],TIM) if 0 else None
ST5=[box(1.7,0.36,0.1,(0,-2.35+0.34*k,LZ+0.35-0.235*k),TIM) for k in range(11)]; [mbox([(0.1,0.1,1.0,s*0.85,-2.35+0.34*k,LZ+0.85-0.235*k)],TIMD) for k in (0,5,10) for s in (-1,1)]
for s,dz5,m5 in ((-1,0.17,TIMD),(1,0.17,TIMD),(-1,-0.95,TIM),(1,-0.95,TIM)): o=box(0.09,4.25,0.1 if dz5>0 else 0.3,(0,0,0),m5); o.location=(s*0.85,-0.65,LZ+dz5); o.rotation_euler=(-math.atan(0.235/0.34),0,0)
SG5=empty((5.7,-0.9,0)); par(mbox([(0.14,0.14,2.5,s*1.1,-0.1,1.1) for s in (-1,1)],TIMD),SG5); par(mbox([(2.7,0.1,1.25,0,0,1.95)],CRM5),SG5); text('LIFTING',(0,0.08,2.27),0.42,DKR,SG5); text('SHOPS OPEN',(0,0.08,1.68),0.34,DKB,SG5)
endset('n56')
for k in range(10): key='x%d'%k; WHO[key]=('worker','worker2','farmer','driver','worker2')[k%5]; person(key,WHO[key],(0,0,-60),0,1.9)
endset('ppl2'); PEOPLE=list(BB)
S.render.resolution_x=1080; S.render.resolution_y=1920; S.cycles.samples=int(os.environ.get('SPP',48)); S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.cycles.diffuse_bounces=3; S.cycles.glossy_bounces=3; S.render.resolution_percentage=int(os.environ.get('PCT',100))
def shot(n):
    clr(); mode('day'); use('people','ppl2','n56'); VIS.clear(); C.data.dof.use_dof=True
    SUN.data.energy=5.2; SUN.data.color=(1,0.8,0.56); SUN.data.angle=0.02; SUN.rotation_euler=(math.radians(57),0,math.radians(142)); BGW.inputs['Strength'].default_value=1.0; S.view_settings.exposure=0.45
    if n==0:
        cam((-6.8,12.2,2.1),(0.35,-3,4.75),(0,-1,2),23,9)
        P('bk',-4.3,4.6,0.02,0.03,2.4,s='_talk',amp=0); P('lady',0.0,-1.33,LZ-0.3,0,1.9,amp=0); P('kid',2.6,2.4,0,0,1.5,s='_shock',amp=0)
        for k,x in enumerate((-8.2,-6.6,-5.0,-2.4,2.2,3.7,7.6,9.0)): P('x%d'%k,x,-1.9+0.15*(k%2),0.02,0,2.0,s='' if k%3 else '_talk',amp=0)
    else:
        cam((-6.6,4.2,1.25),(-1.9,-3.0,1.95),(-3.4,-0.9,1.2),24,6)
        for k,x in enumerate((-6.3,-4.9,-1.7,2.0,3.6,5.2)): P('x%d'%k,x,-1.75+0.1*(k%2),0.02,0,2.0,s='' if k%2 else '_talk',amp=0)
        P('lady',0.0,-1.33,LZ-0.3,0,1.9,amp=0); P('bk',-3.3,-0.5,0.02,0,2.3,s='_talk',amp=0)
    for k in PEOPLE:
        if k not in VIS: BB[k].location=(0,0,-60)
    S.render.filepath=f"{os.environ['OUT']}/s{n}_{os.environ.get('PCT','100')}.png"; bpy.ops.render.render(write_still=True)
for n in [int(q) for q in os.environ.get('SH','0,1').split(',')]: shot(n)
print('DONE')
