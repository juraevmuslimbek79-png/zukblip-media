import os
import sys, json
exec(open('/home/claude/bl/base.py').read())
VID=sys.argv[sys.argv.index('--')+1]; ONLY=sys.argv[sys.argv.index('--')+2] if len(sys.argv)>sys.argv.index('--')+2 else None
CH='/home/claude/bl/ch/'
S.render.resolution_x=1080; S.render.resolution_y=1920
if os.environ.get('PREV'): S.render.resolution_x=270; S.render.resolution_y=480; S.cycles.samples=6
SUN=L
def trees_row(pts,LV,TK,tx):
    for (x,y,s) in pts:
        bpy.ops.mesh.primitive_cylinder_add(radius=0.25*s,depth=4*s,location=(x,y,2*s),vertices=10); bpy.context.object.data.materials.append(TK)
        for j in range(6):
            r=random.uniform(1.2,1.9)*s; bpy.ops.mesh.primitive_ico_sphere_add(radius=r,subdivisions=4,location=(x+random.uniform(-1.4,1.4)*s,y+random.uniform(-1.4,1.4)*s,(4.2+random.uniform(-0.5,1.6))*s)); o=bpy.context.object
            md=o.modifiers.new('d','DISPLACE'); md.texture=tx; md.strength=0.6*s; o.data.materials.append(random.choice(LV)); bpy.ops.object.shade_smooth()
TK=flat('trunk',(0.22,0.15,0.09),0.9); LV=[flat('lv%d'%i,c,0.8) for i,c in enumerate([(0.09,0.32,0.04),(0.16,0.42,0.06),(0.24,0.5,0.08)])]
tx=bpy.data.textures.new('lvn','CLOUDS'); tx.noise_scale=0.6
def tufts(x0,x1,y0,y1,n,avoid=()):
    GMs=[flat('gb%d'%i,c,0.6) for i,c in enumerate([(0.30,0.55,0.08),(0.55,0.62,0.12),(0.75,0.66,0.25)])]
    for k in range(n):
        x=random.uniform(x0,x1); y=random.uniform(y0,y1)
        if any(abs(x-a)<r and abs(y-b)<r for a,b,r in avoid): continue
        m=random.choice(GMs); h0=random.uniform(0.25,0.5)
        for j in range(random.randint(6,9)):
            a2=random.uniform(0,6.28); tl=random.uniform(0.15,0.6); h=h0*random.uniform(0.7,1.1)
            bpy.ops.mesh.primitive_cube_add(size=1,location=(x+math.cos(a2)*math.sin(tl)*h/2,y+math.sin(a2)*math.sin(tl)*h/2,h/2*math.cos(tl)),rotation=(math.sin(a2)*-tl,math.cos(a2)*tl,a2)); o=bpy.context.object; o.scale=(0.035,0.008,h); o.data.materials.append(m)
BB={}
def person(key,img,loc,rz,h=1.75,flip=False):
    p=billboard(CH+img+'.png',loc,h,rz,flip); BB[key]=p; return p
if VID=='kv':
    GR=pbr('grass','aerial_grass_rock',0.35,(1.15,1.0,0.45)); RD=pbr('road','forest_ground_04',0.25,(1.0,0.85,0.7))
    box(400,400,0.1,(0,0,-0.05),GR,uvs=1.0); box(5,300,0.06,(0,-100,0.0),RD,uvs=1.0); box(300,5,0.06,(0,-20,0.005),RD,uvs=1.0)
    WH=flat('wheat',(0.95,0.68,0.18),0.9); box(120,90,0.6,(-68,-80,0.3),WH); box(80,60,0.5,(50,-75,0.25),WH)
    PO=flat('pole',(0.32,0.24,0.16),0.9)
    for k in range(10):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.12,depth=8,location=(5,-30-k*16,4)); bpy.context.object.data.materials.append(PO); box(2.2,0.12,0.12,(5,-30-k*16,7.4),PO)
    trees_row([(random.uniform(-60,60),-55-random.uniform(0,40),random.uniform(0.9,1.4)) for k in range(30) if True]+[(-9,-6,1.3),(11,-9,1.2),(-14,10,1.3)],LV,TK,tx)
    tufts(-12,12,-16,14,120,avoid=((0,-20,4),(0,0,3)))
    KV=kv2((0,-20,0),math.radians(90))
    person('officer','officer',(2.4,6,0),math.radians(-5)); person('officer2','officer',(1.2,14,0),math.radians(0)); person('tanker','tanker',(2.6,-16.2,0),math.radians(20)); person('eng','engineer',(-3.5,-14,0),math.radians(40)); person('eng2','engineer',(-5.2,-12.5,0),math.radians(40))
    PL=[ # name, cam, look, focus, lens, chars visible, mode
     ('p0',(9,-5,2.2),(0,-20,2.0),(0,-20,1.5),35,[],'day'),
     ('p1',(3.6,10.5,1.3),(1.8,-10,2.4),(2.4,6,1.2),30,['officer'],'day'),
     ('p2',(1.6,19,1.6),(0,-20,1.8),(1.2,14,1.2),40,['officer2'],'day'),
     ('p3',(5.5,-11,0.8),(0,-20,2.4),(2.6,-16.2,1.2),24,['tanker'],'day'),
     ('p4',(0,-9.5,1.0),(0,-20,1.8),(0,-20,1.6),30,[],'day'),
     ('p5',(-8,-8,1.2),(-1,-20,1.6),(-3.5,-14,1.2),28,['eng','eng2'],'night'),
     ('p6',(20,-32,3.0),(0,-20,1.5),(0,-20,1.5),35,[],'sunset'),
     ('p7',(7,-26,1.5),(0,-20,2.4),(0,-20,1.8),26,[],'sunset'),
     ('p8',(14,-36,2.2),(0,-20,2.6),(0,-20,1.8),32,[],'sunset')]
else:
    GR=pbr('grass','aerial_grass_rock',0.5,(0.8,1.15,0.5)); ST=flat('street',(0.35,0.34,0.33),0.8)
    box(500,500,0.1,(0,0,-0.05),GR,uvs=1.0)
    for x in (-24,0,24): box(5,200,0.04,(x,0,0.005),ST)
    for y in (-48,-16,16): box(200,5,0.04,(0,y,0.006),ST)
    WALL=[flat('h%d'%i,c,0.8) for i,c in enumerate([(0.95,0.9,0.78),(0.85,0.75,0.6),(0.92,0.92,0.95),(0.98,0.85,0.72)])]
    RF=[flat('r%d'%i,c,0.6) for i,c in enumerate([(0.65,0.22,0.15),(0.3,0.33,0.45),(0.45,0.3,0.2)])]
    WIN=flat('w',(0.25,0.4,0.6),0.2,0.2)
    for gx in (-36,-12,12,36):
        for gy in (-60,-32,0,32):
            for k in range(2):
                x=gx+random.uniform(-3,3)+(k*9-4.5); y=gy+random.uniform(-2,2); w=random.uniform(5,7); dd=random.uniform(6,8); h=random.uniform(3,4)
                box(w,dd,h,(x,y,h/2),random.choice(WALL)); prism(w+0.6,dd+0.6,2.2,(x,y,h+1.1),random.choice(RF))
                box(0.08,1.2,1.0,(x+w/2+0.01,y-1.5,h*0.55),WIN); box(0.08,1.2,1.0,(x+w/2+0.01,y+1.5,h*0.55),WIN)
    trees_row([(random.uniform(-60,60),random.uniform(-80,50),random.uniform(0.7,1.1)) for k in range(55)],LV,TK,tx)
    CARC=[flat('c%d'%i,c,0.35,0.3) for i,c in enumerate([(0.7,0.1,0.08),(0.1,0.25,0.6),(0.1,0.4,0.2),(0.85,0.75,0.2)])]
    for k in range(10):
        x=random.choice((-24,0,24))+random.choice((-1.2,1.2)); y=random.uniform(-70,40); m=random.choice(CARC)
        box(1.8,4.2,0.8,(x,y,0.6),m,bev=0.25); box(1.6,2.2,0.7,(x,y-0.2,1.3),m,bev=0.25)
    # laundry line
    for x in (5.5,11.5): bpy.ops.mesh.primitive_cylinder_add(radius=0.05,depth=2.2,location=(x,8,1.1)); bpy.context.object.data.materials.append(TK)
    box(6,0.02,0.02,(8.5,8,2.15),flat('rope',(0.9,0.9,0.85),0.8))
    for i,c in enumerate([(0.9,0.2,0.2),(0.95,0.95,0.95),(0.2,0.4,0.85),(0.95,0.8,0.2)]): box(0.9,0.03,1.1,(6.3+i*1.4,8,1.55),flat('cl%d'%i,c,0.8))
    # cutaway: canvas deck on poles with factory underneath at x 120
    CV=flat('canvas',(0.8,0.82,0.7),0.9); BR=pbr('brick','red_brick_03',0.5)
    box(60,60,0.15,(120,0,9),CV)
    for gx in range(6):
        for gy in range(6): bpy.ops.mesh.primitive_cylinder_add(radius=0.15,depth=9,location=(95+gx*10,-25+gy*10,4.5)); bpy.context.object.data.materials.append(PO if False else TK)
    for k in range(5): x=110+k*5; box(5,7,3,(x,-5,10.6),random.choice(WALL)); prism(5.6,7.6,2,(x,-5,13.1),random.choice(RF))
    trees_row([(108+k*6,6,0.8) for k in range(4)],LV,TK,tx)
    box(40,30,0.1,(120,0,0.0),pbr('cob','cobblestone_floor_08',0.35))
    for k in range(4): box(10,4,2.5,(110+k*7,-12,1.25),flat('mach%d'%k,(0.45,0.5,0.45),0.5,0.6),bev=0.1)
    for (x,y) in [(105,-5),(120,-5),(135,-5),(112,8),(128,8)]:
        bpy.ops.object.light_add(type='POINT',location=(x,y,7)); bpy.context.object.data.energy=1500; bpy.context.object.data.color=(1,0.85,0.6)
    person('colonel','colonel',(1.5,14,0),math.radians(-10)); person('designer','designer',(3.5,10.5,0),math.radians(-20)); person('painter','painter',(7.5,9.2,0),math.radians(-10))
    person('w1','painter',(116,-2,0),math.radians(0)); person('w2','designer',(121,-3,0),math.radians(10))
    PL=[('q0',(30,60,55),(0,-10,0),(0,-10,0),35,[],'day'),
     ('q1',(124,42,4.5),(119,-2,6.5),(118,-2,3),26,['w1','w2'],'day'),
     ('q2',(3,22,1.4),(0,-20,3.5),(1.5,14,1.2),30,['colonel'],'day'),
     ('q3',(1.8,15.5,1.4),(4.2,7,1.8),(3.5,10.5,1.2),32,['designer'],'day'),
     ('q4',(13,15,1.6),(4,5,1.8),(7.5,9.2,1.2),28,['painter','designer'],'day'),
     ('q5',(-5,22,6),(10,-10,4),(6,0,4),35,[],'day'),
     ('q6',(16,14,1.5),(6,5,1.2),(8.5,8,1.4),28,[],'day'),
     ('q7',(-40,90,80),(0,-20,0),(0,-20,0),32,[],'day'),
     ('q8',(40,70,45),(0,-10,0),(0,-10,0),32,[],'sunset')]
def mode(m):
    W=S.world.node_tree.nodes['Background']
    if m=='day': SUN.data.energy=4.5; SUN.data.color=(1,0.86,0.68); SUN.rotation_euler=(math.radians(52),0,math.radians(145)); W.inputs['Strength'].default_value=1.0
    if m=='sunset': SUN.data.energy=4.0; SUN.data.color=(1,0.6,0.35); SUN.rotation_euler=(math.radians(76),0,math.radians(120)); W.inputs['Strength'].default_value=0.6
    if m=='night': SUN.data.energy=0.8; SUN.data.color=(0.55,0.65,1.0); SUN.rotation_euler=(math.radians(40),0,math.radians(150)); W.inputs['Strength'].default_value=0.08
bpy.ops.object.camera_add(location=(0,0,0)); C=bpy.context.object; S.camera=C; C.data.sensor_width=36
os.makedirs(f'/home/claude/bl/plates/{VID}',exist_ok=True) if False else None
import os; os.makedirs(f'/home/claude/bl/plates/{VID}',exist_ok=True)
for (nm,cam,look,focus,lens,chars,md) in PL:
    if ONLY and nm!=ONLY: continue
    if os.path.exists(f'/home/claude/bl/plates/{VID}/{nm}.png') and not os.environ.get('PREV'): continue
    for k,p in BB.items(): p.hide_render=k not in chars
    mode(md); C.location=cam; C.data.lens=lens; C.rotation_euler=(Vector(look)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); C.data.dof.use_dof=True; C.data.dof.focus_distance=(Vector(focus)-Vector(cam)).length; C.data.dof.aperture_fstop=2.8
    S.render.filepath=f'/home/claude/bl/plates/{VID}/{nm}.png'; bpy.ops.render.render(write_still=True); print('PLATE',nm)
