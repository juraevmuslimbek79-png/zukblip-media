# LOOK 5.6 library: exec(open('/home/claude/bl/look56.py').read()) after a template's props + people (needs tex/flat/emis/mbox/box/cyl/par/empty/text/proto/inst/grid/rng/NZ/mode/BGW).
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
            ad([(0.05,0.08,z1-z0,w,-0.40,(z0+z1)/2),(0.90,0.06,0.06,w,-0.405,(z0+z1)/2)]+[(0.06,0.1,z1-z0,w+s*0.42,-0.40,(z0+z1)/2) for s in (-1,1)],TRIM)
            if not lit: ad([(0.2,0.03,z1-z0-0.1,w+s*0.32,-0.42,(z0+z1)/2) for s in (-1,1)],CUR_)
    ad([(1.12,0.22,0.12,w,0.05,z0-0.06) for z0,_ in ZF for w in WX]+[(1.16,0.16,0.24,w,0.03,z1+0.1) for _,z1 in ZF for w in WX]+[(0.2,0.2,0.32,w,0.05,z1+0.12) for _,z1 in ZF for w in WX],TRIM)
    ad([(6.0,0.7,0.22,0,0.12,h+0.1),(6.0,0.45,0.18,0,0.05,h-0.1),(6.0,0.18,0.14,0,0.05,h-0.75)]+[(0.16,0.42,0.42,-2.8+k*0.56,0.1,h-0.38) for k in range(11)],TRIM)
    ad([(6.0,0.35,0.5,0,-0.1,h+0.45)],m)
    ad([(5.98,0.4,0.75,0,-0.08,3.42),(0.35,0.4,2.7,-2.82,-0.05,1.75),(0.35,0.4,2.7,2.82,-0.05,1.75),(0.22,0.4,2.7,-0.72,-0.05,1.75),(0.22,0.4,2.7,0.72,-0.05,1.75),(4.0,0.0,0.0,0,0,0)][:5],tr)
    ad([(1.9,0.35,0.55,s*1.75,-0.1,0.67) for s in (-1,1)],tr); ad([(1.9,0.05,1.9,s*1.75,-0.5,1.95) for s in (-1,1)],WARM)
    ad([(0.05,0.09,1.9,s*1.75+q,-0.2,1.95) for s in (-1,1) for q in (-0.48,0,0.48)]+[(1.88,0.07,0.05,s*1.75,-0.205,2.45) for s in (-1,1)],TRIM)
    for s in (-1,1):                                                                 # goods in the window
        for k in range(5): hh=R.uniform(0.25,0.7); ad([(0.24,0.18,hh,s*1.75-0.72+k*0.36,-0.33,0.97+hh/2)],R.choice((TIMD,DKG,DKR,CRM5,DKB)))
    ad([(1.15,0.08,2.35,0,-0.22,1.6)],TIM); ad([(0.75,0.04,1.0,0,-0.17,2.05)],WARM); ad([(0.07,0.1,0.07,0.42,-0.13,1.5)],GLD)
    for k in range(12):
        o=par(box(0.49,1.35,0.05,(0,0,0),(STRP[j%3],CRM5)[k%2]),e); o.location=(x-2.7+k*0.49,0.72,2.92); o.rotation_euler=(-0.38,0,0); par(mbox([(0.49,0.03,0.24,x-2.7+k*0.49,1.35,2.56)],(STRP[j%3],CRM5)[k%2]),e)
    ad([(5.2,0.08,0.62,0,0.16,3.48)],tr); text(sign,(x,0.23,3.48),0.46,GLD,e)
# jackscrews with visible thread
def jackp():
    o=[cyl(0.34,0.08,(0,0,0.04),IRN,v=20),cyl(0.27,0.62,(0,0,0.38),IRN,v=20,r2=0.15),cyl(0.19,0.12,(0,0,0.72),IRN,v=20),cyl(0.085,1.0,(0,0,1.0),STL,v=14)]
    return o+[cyl(0.115,0.035,(0,0,0.82+k*0.07),STL,v=14) for k in range(8)]+[cyl(0.2,0.1,(0,0,1.42),IRN,v=16)]
JP5=proto(jackp(),'jack5'); JB5=proto([cyl(0.035,1.5,(0,0,0),STL,(0,H,0),8)],'jbar5')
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
def mudstreet(): # call once, before endset(); street runs along x, ruts at y=1.4..7.2
    grid(rng(-60,-14,60)+rng(-14,14,260)+rng(14,60,60),rng(-30,16,300),mz,[MD],lambda h:0,'mud5')
    PUD=flat('pud5',(0.05,0.035,0.02),0.03); mbox([(140,60,0.02,0,0,-0.02)],PUD)
    mbox([(400,300,0.02,0,-170,-0.02)],MD)
def quality(q='video'): # 'video' = daily render, 'still' = slow showcase
    S.render.resolution_percentage=100; S.cycles.use_denoising=True; S.render.use_persistent_data=True
    if q=='still': S.render.resolution_x,S.render.resolution_y,S.cycles.samples,bn=1080,1920,40,(5,3,3)
    else: S.render.resolution_x,S.render.resolution_y,S.cycles.samples,bn=int(os.environ.get('RX',540)),int(os.environ.get('RX',540))*16//9,int(os.environ.get('SPP',8)),(3,2,2)
    S.cycles.max_bounces,S.cycles.diffuse_bounces,S.cycles.glossy_bounces=bn
def light(m='day'): # call in state() after clr(); replaces mode()
    mode({'gold':'day'}.get(m,m)); S.view_settings.exposure=0.45
    if m in ('day','gold'): SUN.data.energy=5.2; SUN.data.color=(1,0.8,0.56); SUN.data.angle=0.02; SUN.rotation_euler=(math.radians(57),0,math.radians(142)); BGW.inputs['Strength'].default_value=1.0
def shops(e,names,styles=(0,1,2),h=9.3): # row of joined 6 m wide shops centred on e (front face at local y=0, facing +y)
    n=len(names); [building(e,((n-1)/2-k)*6.0,styles[k%len(styles)],s,h) for k,s in enumerate(names)]
def runloop(): # use INSTEAD of exec(SP[SP.index('S.cycles.samples=5;'):]); same OUT/PREV/FR/START/STEP switches, resumes finished frames
    import time
    quality()
    if os.environ.get('PREV'): S.render.resolution_x,S.render.resolution_y,S.cycles.samples=270,480,4
    os.makedirs(OUT,exist_ok=True); N=int(T[-1]*FPS); fr=[int(q) for q in os.environ['FR'].split(',')] if os.environ.get('FR') else range(int(os.environ.get('START',0)),N,int(os.environ.get('STEP',1)))
    for f in fr:
        fn=f'{OUT}/f{f:04d}.png'
        if os.path.exists(fn): continue
        state(f/FPS)
        for k in BB:
            if k not in VIS: BB[k].location=(0,0,-60)
        t0=time.time(); S.render.filepath=fn; bpy.ops.render.render(write_still=True); print('FT',f,round(time.time()-t0,1),flush=True)
    print('ANIM DONE')
