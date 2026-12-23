exec(open('/home/claude/jobs2/lib3.py').read())
import numpy as np
f3=lambda n,c,r=0.55,**k: mat(n,c,r,**k)
TE1=f3('te1',(0.035,0.23,0.36)); TE2=f3('te2',(0.07,0.38,0.52)); TE3=f3('te3',(0.18,0.56,0.70)); NV=f3('nv',(0.012,0.045,0.11)); NV2=f3('nv2',(0.025,0.10,0.20)); ICE=f3('ice',(0.52,0.80,0.90)); WH_=f3('wh_',(0.85,0.93,0.97)); YL=f3('yl',(1.0,0.62,0.05)); GD=mat('gd',(1.0,0.62,0.10),0.3,0.7); PK=f3('pk',(0.92,0.06,0.33)); RDm=f3('rdm',(0.78,0.03,0.05)); GRa=f3('gra',(0.05,0.45,0.30)); GRb=f3('grb',(0.03,0.33,0.28)); GRc=f3('grc',(0.12,0.58,0.36)); WD=f3('wd',(0.42,0.17,0.06)); WDb=f3('wdb',(0.05,0.17,0.26)); FLR=f3('flr',(0.24,0.55,0.68),0.25,coat=0.2); GLO=emis('glo',(1.0,0.66,0.22),3.0); GLW=emis('glw',(0.75,0.93,1.0),2.0); DK=f3('dk',(0.008,0.02,0.045))
def B(sx,sy,sz,x,y,z,m,rz=0,ry=0,bev=0.04): return box((sx,sy,sz),(x,y,z),m,None,(0,ry,rz),bev)
def T_(s,x,y,z,sz,m,ex=0.05): c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=sz; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ex; c.font=bpy.data.fonts.load('/home/claude/jobs2/Lilita.ttf',check_existing=True); o=bpy.data.objects.new('t',c); COL.objects.link(o); o.location=(x,y,z); o.rotation_euler=(H,0,0); c.materials.append(m); return o
def sign(s,x,y,z,w,h,sz,sub=None):
    B(w,0.25,h,x,y,z,NV,bev=0.06); B(w+0.16,0.18,h+0.16,x,y+0.08,z,TE2,bev=0.06); T_(s,x,y-0.16,z+(0.16 if sub else 0),sz,YL); sub and T_(sub,x,y-0.16,z-h*0.30,sz*0.42,WH_)
    for s_ in (-1,1): B(0.06,0.06,6,x+s_*w*0.36,y+0.05,z+h/2+3,NV2)
def glass(x0,x1,y,z0,z1,n,m=TE2): # wall of big panes with diagonal reflections
    B(x1-x0,0.2,z1-z0,(x0+x1)/2,y+0.25,(z0+z1)/2,m); w=(x1-x0)/n
    for i in range(n+1): B(0.16,0.3,z1-z0,x0+i*w,y,(z0+z1)/2,NV2)
    for i in range(n):
        for k,(dx,ww) in enumerate(((0.30,0.55),(0.62,0.20))): o=B(ww,0.03,(z1-z0)*1.05,x0+(i+dx)*w,y+0.13,(z0+z1)/2,TE3,ry=0.28,bev=0.005)
    for z in (z0+1.2,z0+3.2): B(x1-x0,0.34,0.13,(x0+x1)/2,y,z,NV2)
def floor(m=FLR,tile=None,y1=40,line=TE3):
    B(80,60,0.2,0,y1-30,-0.1,m,bev=0.001)
    if tile: 
        for k in range(-20,21): B(0.05,60,0.02,k*tile,10,0.005,line,bev=0.001)
        for k in range(-8,16): B(80,0.05,0.02,0,k*tile,0.005,line,bev=0.001)
def tree(x,y,s,m): cyl(0.16*s,1.6*s,(x,y,0.8*s),WD,v=7); [fuse([ball((0.95*s*q,0.95*s*q,0.8*s*q),(x+dx*s,y,z*s))],0.16*s,m,None,1) for dx,z,q in ((0,2.3,1.15),(-0.6,1.9,0.8),(0.6,2.0,0.85),(0.05,3.1,0.75))]
def fir(x,y,s,m): cyl(0.16*s,1.2*s,(x,y,0.6*s),WD,v=7); [cyl((1.35-0.28*k)*s,1.35*s,(x,y,(1.4+0.85*k)*s),m,v=9,r2=0.10*s) for k in range(4)]
def cloud(x,y,z,s): fuse([ball((s*q,s*0.6*q,s*0.62*q),(x+dx*s,y,z+dz*s)) for dx,dz,q in ((0,0,1),(-1.0,-0.2,0.7),(1.05,-0.18,0.75),(-0.45,0.35,0.75),(0.5,0.42,0.7),(-1.7,-0.32,0.42),(1.75,-0.3,0.45))],0.10*s,WH_,None,2)
def house(x,y,w,h,m,lit,rz=0,side=0):
    e=emp((x,y,0),(0,0,rz)); a=lambda sx,sy,sz,px,py,pz,mm,bev=0.04: box((sx,sy,sz),(px,py,pz),mm,e,(0,0,0),bev)
    a(w,4,h,0,2,h/2,m); a(w+0.3,4.3,0.35,0,1.95,h,NV2); a(w+0.15,0.2,0.18,0,0,h*0.36,TE3); ro=a(w*0.8,3.4,1.2,0,2.2,h+0.6,NV); a(0.6,0.7,1.8,w*0.28,1.6,h+1.5,NV2)
    n=max(1,int(w/1.7))
    for r,z in enumerate((h*0.20,h*0.55,h*0.82)):
        for i in range(n):
            px=(i-(n-1)/2)*w/n
            if r==0 and i==n//2: a(1.0,0.2,2.0,px,-0.02,1.0,NV); a(1.2,0.5,0.15,px,-0.1,2.15,TE3); ball(0.05,(px+0.3,-0.16,1.0),GD,e); continue
            g_=GLO if R.random()<lit else NV2; a(0.86,0.12,1.24,px,0.0,z,WH_); a(0.68,0.14,1.05,px,-0.02,z,g_); a(0.06,0.17,1.05,px,-0.03,z,WH_); a(0.68,0.17,0.06,px,-0.03,z,WH_); a(1.05,0.35,0.12,px,-0.05,z-0.68,TE3)
def lamp(x,y,h=5.2): cyl(0.10,h,(x,y,h/2),DK,v=10); cyl(0.26,0.5,(x,y,0.25),DK,v=10,r2=0.14); ball((0.30,0.30,0.38),(x,y,h+0.35),GLO,sub=2); cyl(0.36,0.22,(x,y,h+0.78),DK,v=8,r2=0.05); pl(x,y-0.6,h,260,(1,0.62,0.25))
def pl(x,y,z,e,c,r=0.5): l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); o.location=(x,y,z); COL.objects.link(o)
def ar(loc,to,size,e,c): l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=c; l.size=size; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); COL.objects.link(o)
def world(top,bot,s=1.0):
    W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; nt=W.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],cr.inputs[0]); cr.color_ramp.elements[0].color=(*bot,1); cr.color_ramp.elements[1].color=(*top,1); cr.color_ramp.elements[1].position=0.45; nt.links.new(cr.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=s
def day(e=1.0): world((0.03,0.22,0.72),(0.50,0.82,0.98),0.9*e); sun(3.6*e,(1,0.94,0.82))
def sun(e,c,rot=(0.85,0.15,-0.6),a=0.05): l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=c; l.angle=a; o=bpy.data.objects.new('s',l); o.rotation_euler=rot; COL.objects.link(o)
def indoor(): world((0.30,0.55,0.75),(0.30,0.55,0.75),0.55); ar((-5,-8,9),(0,3,2),5,900,(1,0.96,0.90)); ar((7,-3,7),(0,5,2),4,420,(0.65,0.88,1.0))
# ---------------- sets (characters stand at y=0, camera looks +y)
def S_hall(): indoor(); floor(tile=2.0); glass(-11,11,9,0,17,5); sign('JOB CENTER',0,6.5,7.55,6.4,1.45,0.92); [B(0.9,0.9,11,s*5.6,7.5,5.5,NV2) for s in (-1,1)]; B(12,1.4,1.5,0,8,0.75,NV); B(12.4,1.7,0.18,0,8,1.55,TE3); [B(1.0,0.08,1.3,x,7.2,2.35,m) for x,m in ((-3.6,YL),(3.6,PK))]
def S_st1():
    world((0.012,0.05,0.18),(0.05,0.20,0.42),0.9); sun(0.9,(0.55,0.78,1.0),(0.7,0.2,0.5)); ar((-4,-9,7),(0,4,2),5,650,(0.75,0.90,1.0)); floor(TE1,1.0,line=NV2)
    [house(s*(6.6+0.0*k),2.5+7.2*k,6.8,8.5+1.3*((k+s)%3),(TE1,TE2,NV2)[(k+(s>0))%3],0.45,rz=-s*H*0.93) for k in range(5) for s in (-1,1)]; house(0,38,9,11,TE2,0.6); [B(1.6,60,0.22,s*4.6,20,0.05,TE2) for s in (-1,1)]; [lamp(s*3.6,y) for s,y in ((-1,5),(1,11),(-1,18),(1,26))]; ball((3.2,3.2,3.2),(5.5,75,28),GLW)
def S_st2():
    world((0.012,0.05,0.18),(0.05,0.20,0.42),0.9); sun(0.9,(0.55,0.78,1.0),(0.7,0.2,0.5)); ar((-4,-9,7),(0,4,2),5,650,(0.75,0.90,1.0)); floor(TE1,1.0,line=NV2); [house(-9+6.2*k,5,6.0,8+1.6*(k%3),(TE2,NV2,TE1,TE2)[k],0.5) for k in range(4)]; B(80,2.4,0.22,0,3.9,0.05,TE2); lamp(-3.4,2.6); lamp(4.4,2.6); ball((1.6,1.6,1.6),(-4.8,40,18.5),GLW)
def S_wall():
    world((0.012,0.05,0.18),(0.05,0.20,0.42),1.0); ar((-5,-9,9),(0,2,4),5,800,(0.80,0.92,1.0)); B(24,1,30,0,2.6,8,TE1)
    [B(1.02,0.12,0.44,-9+1.12*i+(0.56 if j%2 else 0),2.06,-5+0.52*j,(TE1,TE2,TE1,NV2)[(i*7+j*3)%4],bev=0.03) for j in range(38) for i in range(17) if (i*5+j*11)%4<3]; [B(0.34,0.4,30,s*4.9,1.9,8,NV2) for s in (-1,1)]; pl(-3,0,2.5,160,(1,0.6,0.25))
def S_doc():
    indoor(); floor(tile=1.6); B(22,0.4,12,0,7,6,TE1); [B(22,0.3,0.1,0,6.8,z,TE2) for z in (3.2,8.8)]; [B(9,1.0,0.16,x,6.2,z,WDb) for x in (0,) for z in (3.4,5.1,6.8,8.5)]; [B(0.2,1.0,7.2,s*4.5,6.2,5.2,WDb) for s in (-1,1)]
    for z in (3.48,5.18,6.88):
        for i in range(9): 
            m=(PK,YL,ICE,GRc,RDm,TE3)[(i*3+int(z*2))%6]; x=-4+i; h=0.6+0.4*((i*7)%3)/2; cyl(0.30,h,(x,6.0,z+h/2),m,v=12); cyl(0.17,0.2,(x,6.0,z+h+0.1),WH_,v=10)
    B(2.6,0.12,2.6,-0.0,5.6,9.9,WH_); B(0.6,0.10,1.9,0,5.52,9.9,RDm,bev=0.02); B(1.9,0.14,0.6,0,5.50,9.9,RDm,bev=0.02); B(4,1.6,1.7,5.0,4.2,0.85,NV2)
def S_pond():
    world((0.04,0.26,0.50),(0.42,0.76,0.86),0.9); sun(2.4,(1,0.95,0.85),(0.8,0.2,-0.7)); WAT=mat('wat',(0.015,0.22,0.30),0.06,coat=1); B(120,120,0.1,0,40,-0.30,WAT,bev=0.001); fuse([ball((60,9,1.8),(0,30,-0.4))],0.6,GRb,None,2); [fir(-17+2.7*k+R.uniform(-.6,.6),25+R.uniform(-3,5),R.uniform(2.0,3.0),(GRa,GRb,f3('fb',(0.03,0.26,0.32)))[k%3]) for k in range(14)]; [fir(s*(6.4+1.9*k),13+2*k,2.0-0.1*k,GRa) for s in (-1,1) for k in range(3)]
    [tube([(x,y,-0.3),(x+0.06,y,1.2),(x+R.uniform(-.3,.3),y,2.1+R.uniform(0,.8))],0.05,GRc) and cyl(0.11,0.55,(x+0.06,y,1.7),WD,v=8) for x,y in [(s*R.uniform(3.6,5.8),R.uniform(3,7)) for s in (-1,1) for _ in range(9)]]; [cyl(0.55*q,0.05,(x,y,-0.22),GRc,v=14) for x,y,q in ((-3.2,2.5,1),(3.4,1.0,1.2),(-2.0,6,0.9),(2.4,5.2,0.8),(-3.6,-1.5,1.1))]; [cloud(x,70,z,s) for x,z,s in ((-13,26,4.5),(11,31,5.0))]
def S_ball(yaw=0):
    indoor(); floor(tile=2.2); B(26,0.4,14,0,8,7,TE1); [B(2.7,0.12,6.2,x,7.7,5.2,TE2) for x in (-6.6,-2.2,2.2,6.6)]; [B(2.95,0.1,6.45,x,7.74,5.2,GD) for x in (-6.6,-2.2,2.2,6.6)]
    for s in (-1,1): cyl(0.55,11,(s*4.4,6.6,5.5),ICE,v=18); cyl(0.85,0.6,(s*4.4,6.6,0.3),GD,v=18); cyl(0.85,0.6,(s*4.4,6.6,10.2),GD,v=18)
    B(4.6,60,0.05,0,-10,0.03,RDm); [B(0.16,60,0.07,s*2.2,-10,0.03,GD) for s in (-1,1)]; B(3.2,0.1,5.0,0,7.4,6.4,RDm); T_('H',0,7.3,6.8,2.4,YL); B(26,0.5,0.5,0,7.7,1.3,GD)
def S_ball2(): S_ball(); [B(1.9,0.5,9,s*6.4,5.6,5.5,PK) for s in (-1,1)]
def S_loo():
    indoor(); floor(tile=1.1); B(24,0.4,14,0,7,7,TE2); [B(24,0.06,0.06,0,6.78,k*0.9,ICE,bev=0.005) for k in range(1,14)]; [B(0.06,0.06,12,-10+k*1.1,6.78,6,ICE,bev=0.005) for k in range(19)]; B(24,0.12,0.6,0,6.74,4.1,GD)
    for s in (-1,1): [cyl(0.42,11,(s*(3.9+0.62*k),5.4+0.22*(k%2),5.5),RDm,v=14) for k in range(5)]; B(1.9,0.2,0.25,s*5.0,5.0,3.6,GD)
    sign('ROYAL TOILET',0,5.6,8.1,6.2,1.35,0.80); [cyl(0.16,0.9,(s*3.1,5.6,4.9),WH_,v=12) and ball((0.13,0.13,0.24),(s*3.1,5.6,5.5),GLO) and pl(s*3.0,4.9,5.5,120,(1,0.62,0.25)) for s in (-1,1)]
def S_gar():
    day(); B(140,120,0.2,0,50,-0.1,GRc,bev=0.001); [B(5.4,120,0.03,-16+8*k,50,0.01,GRa,bev=0.001) for k in range(5)]; [B(3.4,2.0,2.4,-15+3.5*k,17,1.2,GRb,bev=0.35) for k in range(10)]; [tree(s*(6.8+2.2*k),12+2.5*k,1.9,(GRa,GRb)[k%2]) for s in (-1,1) for k in range(3)]
    B(15,6,7,0,42,3.5,ICE); B(16,6.4,0.7,0,42,7.2,WH_); B(4.6,7.5,8.6,0,41.6,4.3,WH_); [B(1.0,0.2,1.7,x,38.8,z,NV2) for x in (-6.2,-4.2,4.2,6.2) for z in (2.0,5.0)]; o=cyl(3.4,1.9,(0,41.6,9.5),NV2,v=4,r2=0.3); [cloud(x,80,z,s) for x,z,s in ((-15,24,4.6),(12,33,6.0),(-6,44,4.8),(17,20,3.5))]; [cyl(0.05,0.5,(x,y,0.25),GRa,v=5) and ball((0.17,0.17,0.12),(x,y,0.55),m,sub=2) for x,y,m in [(R.uniform(-6,6),R.uniform(4,13),(PK,YL,WH_)[k%3]) for k in range(30)]]
def S_pub():
    world((0.08,0.25,0.42),(0.08,0.25,0.42),0.6); ar((-5,-8,9),(0,3,2),5,750,(1,0.86,0.66)); ar((7,-3,7),(0,5,2),4,300,(0.45,0.80,1.0)); floor(WDb,None); [B(0.05,60,0.02,-10+k*0.9,10,0.005,NV,bev=0.001) for k in range(24)]; B(24,0.4,14,0,8,7,TE1); [B(0.4,0.3,14,-9+3*k,7.75,7,NV2) for k in range(7)]; B(24,0.7,0.7,0,7.2,10.6,NV2)
    B(13,1.5,2.5,0,6,1.25,WD); B(13.5,1.9,0.22,0,5.9,2.6,YL); [B(1.7,0.1,1.7,-5.2+2.1*k,5.2,1.3,f3('wd2',(0.55,0.25,0.08))) for k in range(6)]
    for z in (4.4,6.1):
        B(10,0.8,0.15,0,7.4,z,WD); [cyl(0.22,0.8,(-4.4+0.8*i,7.3,z+0.48),(PK,GRc,YL,ICE,RDm)[(i*2+int(z))%5],v=10) and cyl(0.09,0.4,(-4.4+0.8*i,7.3,z+1.05),(PK,GRc,YL,ICE,RDm)[(i*2+int(z))%5],v=8) for i in range(12)]
    sign('PUB',0,5.4,9.1,3.6,1.6,1.25); [cyl(0.5,0.45,(x,3.5,8.2),YL,v=16,r2=0.12) and ball(0.2,(x,3.5,7.95),GLO) and cyl(0.03,4,(x,3.5,10.4),DK,v=6) and pl(x,3.0,7.4,330,(1,0.66,0.28)) for x in (-3.6,3.6)]
import time
for k in os.environ['SET'].split(','):
    R.seed(5)
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    globals()['S_'+k](); cd=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',cd); COL.objects.link(C); S.camera=C; C.location=(0,-10.95,3.2); C.rotation_euler=(H,0,0); cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.lens=36/(2*math.tan(math.radians(25))); cd.clip_end=500
    S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.render.film_transparent=False; S.render.resolution_x=1350; S.render.resolution_y=2400; S.render.resolution_percentage=int(100*Q); S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.exposure=0.0; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGB'; S.render.filepath=f'/home/claude/jobs2/pl_{k}.png'; t0=time.time(); bpy.ops.render.render(write_still=True); print('SHOT',k,round(time.time()-t0),flush=True)
print('SETSDONE')
