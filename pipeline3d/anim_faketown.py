import os, sys, time
sys.argv=[sys.argv[0],'--','none']
src=open('/home/claude/bl/animbase.py').read(); a,b=src.split("if VID=='kv':"); b=b[b.index('def mode(m):'):]
exec(a+b)
S.cycles.samples=8; S.render.use_persistent_data=True; S.cycles.max_bounces=4
FPS=12; OUT=os.environ.get('OUT','/home/claude/bl/anim_ft'); os.makedirs(OUT,exist_ok=True)
R_=random.Random(11); col=bpy.context.collection
# ---------- materials
def tex(name,slug,scale,tint=None,noise=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links.new; b=N['Principled BSDF']
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3; L(tc.outputs['Object'],mp.inputs['Vector'])
    def img(f,c):
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(A+f'tex/{slug}/{f}.jpg',check_existing=True); t.projection='BOX'; t.projection_blend=0.2; t.image.colorspace_settings.name='sRGB' if c else 'Non-Color'; L(mp.outputs['Vector'],t.inputs['Vector']); return t
    out=img('diff',1).outputs['Color']
    def mul(s,c=None,sock=None):
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1; L(s,mx.inputs[6])
        if sock: L(sock,mx.inputs[7])
        else: mx.inputs[7].default_value=(*c,1)
        return mx.outputs[2]
    if tint: out=mul(out,tint)
    if noise:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=noise; L(tc.outputs['Object'],n.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=0.35; r.color_ramp.elements[1].position=0.65; r.color_ramp.elements[0].color=(0.62,0.7,0.55,1); r.color_ramp.elements[1].color=(1.25,1.15,0.95,1); L(n.outputs['Fac'],r.inputs['Fac']); out=mul(out,sock=r.outputs['Color'])
    L(out,b.inputs['Base Color']); L(img('rough',0).outputs['Color'],b.inputs['Roughness']); nm=N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=0.6; L(img('nor_gl',0).outputs['Color'],nm.inputs['Color']); L(nm.outputs['Normal'],b.inputs['Normal']); return m
def emis(name,c,s):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; e=nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value=(*c,1); e.inputs['Strength'].default_value=s; nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs['Surface']); return m
GRASS=tex('grass','aerial_grass_rock',0.16,(0.95,1.35,0.55),0.05); CANV=tex('canvasgreen','aerial_grass_rock',0.12,(1.0,1.45,0.6),0.15)
ASPH=tex('asph','asphalt_02',0.25,(1.5,1.5,1.55)); CONC=tex('conc','concrete_floor_worn_001',0.2); IRON=tex('iron','corrugated_iron_02',0.25,(1.1,1.1,1.1)); BRICK=tex('brick','red_brick_03',0.4)
WHITE=flat('white',(0.9,0.9,0.88)); DARK=flat('dark',(0.04,0.04,0.05),0.5); WOOD=flat('wood',(0.35,0.2,0.1),0.8); GLASS=flat('glass',(0.12,0.22,0.35),0.1,0.3); SIDE=flat('sidewalk',(0.6,0.59,0.56),0.9)
ROOFS=[tex('rf%d'%i,'roof_tiles_14',0.45,c) for i,c in enumerate([(1.5,0.8,0.65),(0.8,0.9,1.25),(1.15,1.0,0.8)])]
WALLS=[flat('wl%d'%i,c,0.85) for i,c in enumerate([(0.92,0.86,0.7),(0.75,0.85,0.9),(0.95,0.94,0.9),(0.93,0.75,0.6),(0.72,0.82,0.62)])]
BURL=tex('burlap','plastered_wall_02',0.6,(0.8,0.6,0.36)); STEEL=flat('steel',(0.62,0.64,0.66),0.3,0.85); OLIVE=flat('olive',(0.24,0.27,0.13),0.5,0.1); RED=flat('red',(0.75,0.06,0.05),0.5); YEL=flat('yel',(0.95,0.68,0.08),0.5)
# leaves w/ variation
def leafm(i,c):
    m=flat('leaf%d'%i,c,0.75); nt=m.node_tree; b=nt.nodes['Principled BSDF']; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=7; n.inputs['Detail'].default_value=4; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=1.0; bu.inputs['Distance'].default_value=0.35; nt.links.new(n.outputs['Fac'],bu.inputs['Height']); nt.links.new(bu.outputs['Normal'],b.inputs['Normal'])
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=0.35; r.color_ramp.elements[1].position=0.7; r.color_ramp.elements[0].color=(*[x*0.45 for x in c],1); r.color_ramp.elements[1].color=(*[min(1,x*1.5) for x in c],1); nt.links.new(n.outputs['Fac'],r.inputs['Fac']); nt.links.new(r.outputs['Color'],b.inputs['Base Color']); return m
LEAF=[leafm(i,c) for i,c in enumerate([(0.10,0.30,0.05),(0.17,0.36,0.06),(0.07,0.24,0.06)])]
# ---------- prototypes
def join(objs,name):
    for o in objs:
        bpy.context.view_layer.objects.active=o
        for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    if len(objs)>1: bpy.ops.object.join()
    o=bpy.context.object
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); me=o.data; me.name=name; return o
def proto(objs,name): o=join(objs,name); me=o.data; me.use_fake_user=True; bpy.data.objects.remove(o); return me
def inst(me,loc,rz=0,s=1,parent=None):
    o=bpy.data.objects.new(me.name,me); col.objects.link(o); o.location=loc; o.rotation_euler=(0,0,rz); o.scale=(s,s,s)
    if parent: o.parent=parent
    return o
def cyl(r,d,loc,m,rot=(0,0,0),v=16,r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=d,location=loc,rotation=rot,vertices=v)
    o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') and False else None; return o
def ball(s,loc,m,sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=1,subdivisions=sub,location=loc); o=bpy.context.object; o.scale=s; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def house(wall,roof,w=7,d=8,h=3.0,blank=False):
    P=[box(w,d,h,(0,0,h/2),wall),prism(w+1,d+1,2.3,(0,0,h+1.15),roof)]
    if blank: return P
    P+=[box(0.7,0.7,1.8,(w*0.25,-d*0.2,h+1.9),BRICK),box(1.1,0.1,2.1,(0,d/2+0.02,1.05),WOOD),box(2.2,1.4,0.2,(0,d/2+0.7,0.1),SIDE)]
    for sx,sy,ax in [(-2.2,d/2,0),(2.2,d/2,0),(-2,-d/2,0),(2,-d/2,0)]: P+=[box(1.5,0.1,1.3,(sx,sy,1.75),WHITE),box(1.25,0.14,1.05,(sx,sy,1.75),GLASS)]
    for sx in (-w/2,w/2):
        for y in (-2,2): P+=[box(0.1,1.5,1.3,(sx,y,1.75),WHITE),box(0.14,1.25,1.05,(sx,y,1.75),GLASS)]
    return P
HOUSE=[proto(house(WALLS[i],ROOFS[i%3],6.5+i%2,7.5,2.9),'house%d'%i) for i in range(5)]
def tree(i):
    P=[cyl(0.28,3,(0,0,1.5),TK,v=10,r2=0.18)]; rr=random.Random(i)
    for j in range(13):
        a=rr.uniform(0,6.28); r=rr.uniform(0,1.35); z=rr.uniform(3,5.6); k=rr.uniform(0.75,1.25)*(1.15-0.12*abs(z-4)); o=ball((k,k,k*0.85),(r*math.cos(a),r*math.sin(a),z),LEAF[(i+j%2)%3]); md=o.modifiers.new('d','DISPLACE'); md.texture=tx; md.strength=0.5; P.append(o)
    return P
TREE=[proto(tree(i),'tree%d'%i) for i in range(4)]
def car(m):
    P=[box(1.7,4.3,0.65,(0,0,0.62),m,bev=0.2),box(1.45,2.2,0.65,(0,-0.2,1.2),m,bev=0.22),box(1.5,1.9,0.36,(0,-0.2,1.22),GLASS),box(1.5,0.1,0.2,(0,2.15,0.5),STEEL)]
    for x in (-0.8,0.8):
        for y in (-1.35,1.35): P.append(cyl(0.36,0.22,(x,y,0.36),DARK,(0,math.pi/2,0)))
        P.append(ball((0.16,0.08,0.16),(x*0.75,2.15,0.72),WHITE,2))
    return P
CAR=[proto(car(flat('cr%d'%i,c,0.3,0.2)),'car%d'%i) for i,c in enumerate([(0.6,0.05,0.04),(0.05,0.16,0.42),(0.75,0.6,0.25),(0.08,0.28,0.16)])]
CLC=[flat('clo%d'%i,c,0.9) for i,c in enumerate([(0.85,0.1,0.1),(0.93,0.93,0.9),(0.12,0.3,0.75),(0.95,0.7,0.12),(0.93,0.93,0.9)])]
def laundry(): 
    P=[cyl(0.06,2.3,(x,0,1.15),WOOD) for x in (-3.2,3.2)]+[box(6.4,0.03,0.03,(0,0,2.2),WHITE)]
    return P+[box(0.9,0.04,1.1,(-2.3+i*1.15,0,1.62),CLC[i]) for i in range(5)]
LAUN=proto(laundry(),'laundry')
def star(loc,r,rot=(0,0,0)):
    v=[]; 
    for k in range(10): a=math.pi/2+k*math.pi/5; q=r if k%2==0 else r*0.42; v.append((q*math.cos(a),q*math.sin(a),0))
    me=bpy.data.meshes.new('st'); me.from_pydata(v,[],[tuple(range(10))]); o=bpy.data.objects.new('st',me); col.objects.link(o); o.location=loc; o.rotation_euler=rot; me.materials.append(WHITE); return o
BLUE=flat('blue',(0.03,0.07,0.25),0.5)
def plane(skin):  # nose +y, twin boom
    H=math.pi/2; P=[ball((0.75,2.9,0.8),(0,0.6,0),skin),ball((0.48,1.1,0.5),(0,0.9,0.62),GLASS),box(15,2.1,0.22,(0,0,-0.05),skin,bev=0.09),box(5,0.9,0.12,(0,-6.4,0.35),skin,bev=0.05)]
    for x in (-2.4,2.4): P+=[cyl(0.55,4.2,(x,0.6,0),skin,(H,0,0),20,0.42),cyl(0.42,5.4,(x,-4.0,0.12),skin,(H,0,0),20,0.2),ball((0.42,0.75,0.42),(x,2.75,0),skin),ball((0.16,0.4,0.16),(x,3.35,0),YEL,2),box(0.1,1.2,1.9,(x,-6.5,0.5),skin,bev=0.04)]
    P[4].rotation_euler=(-H,0,0)
    for j in (4,9): P[j].rotation_euler=(-H,0,0); 
    for j in (5,10): P[j].rotation_euler=(H,0,0)
    for x in (-5.6,5.6): P+=[cyl(0.85,0.02,(x,0,0.08),BLUE,v=24),star((x,0,0.1),0.8)]
    return P
PL_O=proto(plane(OLIVE),'planeO'); PL_S=proto(plane(STEEL),'planeS')
PROP=proto([box(0.18,0.06,3.0,(0,0,0),DARK)],'prop')
def mkplane(me,loc,rz=0,s=1):
    e=bpy.data.objects.new('pl',None); col.objects.link(e); e.location=loc; e.rotation_euler=(0,0,rz); e.scale=(s,s,s); inst(me,(0,0,0),0,1,e); pr=[]
    for x in (-2.4,2.4):
        for k in (0,1): q=inst(PROP,(x,3.45,0),0,1,e); q.rotation_euler=(0,k*math.pi/2,0); pr.append(q)
    return e,pr
SETS={}; _seen=set()
def endset(n):
    global _seen; cur=set(o.name for o in bpy.data.objects); SETS[n]=[bpy.data.objects[k] for k in cur-_seen]; _seen=cur
_seen=set(o.name for o in bpy.data.objects)
# ---------- global ground
box(1600,1600,0.1,(0,0,-0.06),GRASS); endset('world')
# ---------- TOWN at origin : blocks 30 x 44
XS=range(-150,151,30); YS=range(-220,221,44)
for x in XS: box(5.5,480,0.03,(x,0,0.0),ASPH); [box(1.0,480,0.05,(x+s*3.4,0,0.0),SIDE) for s in (-1,1)]
for y in YS: box(330,5.5,0.034,(0,y,0.002),ASPH)
for x in XS:
    for y in YS:
        for (dx,rz) in ((9,math.pi/2),(21,-math.pi/2)):
            for k in (0,1,2):
                hx=x+dx; hy=y+9+k*13
                inst(R_.choice(HOUSE),(hx,hy,0),-rz+0.0,R_.uniform(0.92,1.05))
                if R_.random()<0.75: inst(R_.choice(TREE),(hx+(-4.3 if dx==9 else 4.3)*0.9,hy+6.2,0),R_.uniform(0,6),R_.uniform(0.6,0.95))
        if R_.random()<0.7: inst(LAUN,(x+15,y+R_.choice((15,28)),0),math.pi/2)
        if R_.random()<0.8: inst(R_.choice(TREE),(x+15,y+36,0),R_.uniform(0,6),R_.uniform(0.8,1.1))
CARS=[]
for k in range(26):
    x=R_.choice((-60,-30,0,30,60)); s=R_.choice((-1,1)); o=inst(CAR[k%4],(x-s*1.4,0,0),0 if s>0 else math.pi); CARS.append((o,R_.uniform(-150,150),s*R_.uniform(6,9)))
endset('town')
FLY,FP=mkplane(PL_O,(0,0,40)); person('general','general',(0,0,0),0,2.3); BB['general'].parent=FLY; BB['general'].location=(0,0.75,0.62); endset('fly')
# ---------- FACTORY cutaway at x=300
FX=300; DK=9.0
box(60,40,0.12,(FX,0,0.0),CONC); box(60,0.5,DK,(FX,-20,DK/2),BRICK); 
for sx in (-30,30): box(0.5,40,DK,(FX+sx,0,DK/2),BRICK)
for gx in range(-30,31,10):
    for gy in (-8,6,19): box(0.35,0.35,DK,(FX+gx,gy,DK/2),STEEL)
for gy in (-8,6,19): box(60,0.3,0.45,(FX,gy,DK-0.3),STEEL)
for gx in range(-25,26,10):
    for gy in (-12,2,13): cyl(0.7,0.4,(FX+gx,gy,DK-1.2),YEL,v=20,r2=0.15); box(0.7,0.7,0.08,(FX+gx,gy,DK-1.45),emis('lamp%d%d'%(gx,gy),(1,0.85,0.55),14))
for gx in (-18,0,18):
    bpy.ops.object.light_add(type='AREA',location=(FX+gx,4,DK-1.6)); l=bpy.context.object; l.data.energy=2600; l.data.size=9; l.data.color=(1,0.86,0.62)
box(58,0.5,0.06,(FX,11.5,0.07),YEL); box(58,0.5,0.06,(FX,0.5,0.07),YEL)
for k in range(5): box(6,2.5,1.3,(FX-24+k*12,-15,0.65),flat('mc%d'%k,(0.2,0.36,0.34),0.5,0.3),bev=0.1); inst
ASM=[mkplane(PL_S,(FX-36+k*13,6,1.9),-math.pi/2,0.82) for k in range(6)]
for k,(n,x) in enumerate([('worker',-7),('worker2',4),('worker',15),('worker2',-17)]): person('fw%d'%k,n,(FX+x,14.5-(k%2)*0.6,0.07),0,1.9)
box(64,16,0.05,(FX,28,0.0),CONC); box(260,6,0.04,(FX,42,0.0),ASPH); box(260,6,0.04,(FX,-32,0.0),ASPH)
def hood(cx,rows,skip=lambda x,y:False,w=110):
    for y in rows:
        for x in range(-w,w+1,12):
            if skip(x,y): continue
            inst(R_.choice(HOUSE),(cx+x,y,0),R_.choice((0,math.pi)),R_.uniform(0.95,1.1)); inst(R_.choice(TREE),(cx+x+6,y+R_.uniform(-3,3),0),R_.uniform(0,6),R_.uniform(0.75,1.05))
hood(FX,(-40,-54,-76,-90,-112,-126,-148,-162,-184)); hood(FX,(8,-8,24),lambda x,y:abs(x)<42); hood(FX,(66,80,102),)
for y in (-65,-101,-137,-173,54,92): box(260,5,0.04,(FX,y,0.0),ASPH)
for x in (-36,-33,33,36): inst(TREE[x%4],(FX+x,33,0),x,0.95)
for x,y in ((-9,30),(-5,31),(12,30),(20,25),(-20,26)): inst(CAR[abs(x)%4],(FX+x,y,0.03),1.2+x*0.1)
endset('factory')
# deck layers (origin at left edge for unroll)
def edgebox(sx,sy,sz,y,z,m,name):
    o=box(sx,sy,sz,(sx/2,y,0),m); bpy.ops.object.transform_apply(location=True); o.location=(FX-31,0,z); return o
bpy.ops.mesh.primitive_grid_add(x_subdivisions=46,y_subdivisions=30,size=1); NET=bpy.context.object; NET.scale=(62,42,1); NET.location=(31,0,0); bpy.ops.object.transform_apply(location=True,scale=True); NET.location=(FX-31,0,DK+0.1)
for v in NET.data.vertices: v.co.z+=0.12*math.sin(v.co.x*0.9)*math.cos(v.co.y*0.8)
md=NET.modifiers.new('w','WIREFRAME'); md.thickness=0.13; NET.data.materials.append(flat('net',(0.75,0.72,0.55),0.8))
DECK=edgebox(62,42,0.3,0,DK+0.22,CANV,'deck'); ROLL=cyl(0.9,42,(FX,0,DK+0.9),CANV,(math.pi/2,0,0),24)
endset('deck')
DH=[]
DR=box(62,5,0.04,(FX,12.5,DK+0.39),ASPH)
for k in range(7): DH.append(inst(HOUSE[k%5],(FX-26+k*8.8,4,DK+0.37),0,0.85))
for k in range(6): DH.append(inst(HOUSE[(k+2)%5],(FX-22+k*9,-11,DK+0.37),0,0.85))
for k in range(7): DH.append(inst(TREE[k%4],(FX-21.6+k*8.8,7.5 if k%2 else 17.5,DK+0.37),k,0.62))
DC=[inst(CAR[k],(FX,12.5,DK+0.4),-math.pi/2) for k in (0,2)]
endset('deckstuff')
# ---------- EXPOSED factory at x=-300
EX=-300; box(150,120,0.05,(EX,0,0),CONC)
box(50,30,8,(EX,-18,4),BRICK)
for k in range(5):
    me=bpy.data.meshes.new('saw'); x0=EX-25+k*10; me.from_pydata([(x0,-33,8),(x0+10,-33,8),(x0,-33,12),(x0,-3,8),(x0+10,-3,8),(x0,-3,12)],[],[(0,1,2),(3,5,4),(1,4,5,2),(0,2,5,3)]); o=bpy.data.objects.new('saw',me); col.objects.link(o); me.materials.append(IRON)
for k in range(5): box(6,0.2,4.5,(EX-20+k*10,-2.9,2.3),STEEL if k%2 else GLASS)
for x in (-30,31): cyl(1.4,22,(EX+x,-25,11),BRICK,v=24,r2=1.0)
EXP=[mkplane(PL_S,(EX-32+k*16,9,1.5),0,0.8) for k in range(5)]+[mkplane(PL_S,(EX-24+k*16,24,1.5),0,0.8) for k in range(4)]
person('ex1','worker_shock',(EX+3,36,0.03),0,1.9); person('ex2','worker2_shock',(EX-3,38,0.03),0,1.9); person('ohmer','ohmer',(EX-1.2,47,0.03),0,1.9)
TG=emis('tg',(1,0.02,0.01),1.6); tg=bpy.data.objects.new('tgt',None); col.objects.link(tg)
for r in (13,8): bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=0.35,major_segments=64); o=bpy.context.object; o.data.materials.append(TG); o.parent=tg
for rz in (0,math.pi/2): o=box(34,0.6,0.5,(0,0,0),TG,(0,0,rz)); o.parent=tg
hood(EX,(-60,-74,-96,-110,-132,-150)); endset('exposed')
# ---------- STUDIO at y=-600
SY=-600; box(30,24,0.1,(0,SY,0),CONC); box(13,0.2,8,(0,SY-6,4.2),flat('bd',(0.3,0.6,0.85),0.9)); box(13,0.3,2.6,(0,SY-5.95,1.4),CANV)
inst(HOUSE[0],(-2.8,SY-6.3,0.1),0,0.8); inst(TREE[1],(3.6,SY-5.2,0.1),0,0.75)
for x in (-5.2,5.2):
    cyl(0.07,4.6,(x,SY-1,2.3),DARK); cyl(0.55,0.9,(x,SY-1,4.8),DARK,(math.radians(60),0,math.radians(-25 if x<0 else 25)),20,0.75); bpy.ops.object.light_add(type='SPOT',location=(x*0.95,SY-1.0,4.8)); l=bpy.context.object; l.data.energy=2500; l.data.spot_size=1.0; l.data.color=(1,0.85,0.6); l.rotation_euler=(Vector((0,SY-4,1.5))-l.location).to_track_quat('-Z','Y').to_euler()
CLP=bpy.data.objects.new('clap',None); col.objects.link(CLP); CLP.location=(0,SY+2.4,0.05)
o=box(2.4,0.12,1.5,(0,0,0.95),DARK); o.parent=CLP
for z in (0.55,0.9,1.25): o=box(2.1,0.02,0.04,(0,0.07,z),WHITE); o.parent=CLP
ARM=bpy.data.objects.new('arm',None); col.objects.link(ARM); ARM.parent=CLP; ARM.location=(-1.2,0,1.75)
for k in range(6): o=box(0.4,0.14,0.26,(0.2+k*0.4,0,0.14),WHITE if k%2 else DARK); o.parent=ARM
person('director','director',(-1.55,SY+0.8,0.05),0,1.9); person('artist','artist',(1.6,SY+0.8,0.05),0,1.9)
endset('studio')
# ---------- ROOFTOP closeups at x=600, z=9
RX=600; box(60,34,0.3,(RX,0,DK-0.15),CANV); box(60,34,DK-0.4,(RX,0,(DK-0.4)/2),BRICK)
for k in range(6): inst(HOUSE[k%5],(RX-25+k*10,-11,DK),0,0.85); inst(TREE[k%4],(RX-20+k*10,-13.5,DK),k,0.7)
box(60,4.5,0.03,(RX,-4.2,DK+0.01),ASPH); RC=inst(CAR[0],(RX,-4.2,DK),math.pi/2)
BH=inst(proto(house(BURL,BURL,5.5,5,2.6,True)+[box(1,0.1,1.9,(0,2.52,0.95),DARK),box(1.1,0.1,0.9,(-1.8,2.52,1.5),DARK),box(1.1,0.1,0.9,(1.8,2.52,1.5),DARK)],'bh'),(RX-12,2,DK))
person('rartist','artist',(RX-10.2,6.4,DK),0,1.9); person('rworker','worker',(RX-13.2,6.2,DK),0,1.9)
# feather tree
FTx=RX+2; cyl(0.2,3.2,(FTx,3,DK+1.6),WOOD,v=10)
CAGE=ball((1.75,1.75,1.5),(FTx,3,DK+3.9),flat('wire',(0.6,0.62,0.6),0.4,0.7),2); m_=CAGE.modifiers.new('w','WIREFRAME'); m_.thickness=0.05
FE=[]; me=bpy.data.meshes.new('fe'); me.from_pydata([(0,-0.28,0),(0.1,-0.05,0.03),(0.07,0.22,0.02),(0,0.32,0),(-0.07,0.22,0.02),(-0.1,-0.05,0.03)],[],[(0,1,2,3,4,5)]); FM=[me]
for i,c in enumerate([(0.13,0.42,0.06),(0.25,0.55,0.1),(0.09,0.3,0.06)]): q=me.copy(); q.materials.append(flat('fm%d'%i,c,0.8)); FM.append(q)
for k in range(520):
    z=R_.uniform(-1,1); a=R_.uniform(0,6.28); q=math.sqrt(1-z*z); r=R_.uniform(0.92,1.1); tgt=(FTx+1.8*r*q*math.cos(a),3+1.8*r*q*math.sin(a),DK+3.9+1.55*r*z)
    o=inst(FM[1+k%3],tgt,0,1.9); o.rotation_euler=(R_.uniform(-1.2,1.2),R_.uniform(-1.2,1.2),R_.uniform(0,6)); FE.append((o,tgt,k/520,R_.uniform(0,6.28),R_.uniform(3,6),tuple(o.rotation_euler)))
person('fartist','artist',(FTx-1.9,5.6,DK),0,1.9)
# laundry
LX=RX+15
for x in (-3.0,3.0): cyl(0.07,2.4,(LX+x,3,DK+1.2),WOOD)
box(6,0.035,0.035,(LX,3,DK+2.3),WHITE); CLO=[]
def garment(i,m):
    if i in (0,2,4): P=[box(0.75,0.05,0.95,(0,0,-0.5),m),box(0.3,0.05,0.36,(-0.46,0,-0.2),m,(0,0.5,0)),box(0.3,0.05,0.36,(0.46,0,-0.2),m,(0,-0.5,0))]
    else: P=[box(0.95,0.05,1.2,(0,0,-0.6),m)]
    return proto(P,'gar%d'%i)
for i in range(5): CLO.append(inst(garment(i,CLC[i]),(LX-2.2+i*1.1,3,DK+2.28)))
person('lworker','worker',(LX,3.8,DK),0,1.9); person('lworker2','worker2',(LX,3.8,DK),0,1.9)
hood(RX,(-34,-48,-70,-84,-106,-120,-142)); endset('roof')
# ---------- animation helpers
bpy.ops.object.camera_add(location=(0,0,0)); C=bpy.context.object; S.camera=C; C.data.sensor_width=36; C.data.dof.use_dof=True; C.data.dof.aperture_fstop=4; C.data.clip_end=3000
IM={}
def img(n):
    if n not in IM: IM[n]=bpy.data.images.load(CH+n+'.png')
    return IM[n]
def face(key,n):
    nd=[x for x in BB[key].data.materials[0].node_tree.nodes if x.type=='TEX_IMAGE'][0]
    if nd.image!=img(n): nd.image=img(n)
def talk(key,n,t): face(key,n+'_talk' if int(t*6)%2==0 else n)
base={k:tuple(p.location) for k,p in BB.items()}
def cl(u): return max(0,min(1,u))
def ease(u): u=cl(u); return u*u*(3-2*u)
def seg(t,a,b): return cl((t-a)/(b-a))
def bounce(u):
    u=cl(u)
    if u<0.5: return 1-(u/0.5)**2
    if u<0.8: v=(u-0.5)/0.3; return 0.16*4*v*(1-v)
    v=(u-0.8)/0.2; return 0.04*4*v*(1-v)
def mix(a,b,u): return tuple(a[i]+(b[i]-a[i])*u for i in range(3))
def cam(p,look,focus=None,lens=28,f=4):
    C.location=p; C.data.lens=lens; C.data.dof.aperture_fstop=f
    q=(Vector(look)-Vector(p)).to_track_quat('-Z','Y'); C.rotation_euler=q.to_euler(); C.data.dof.focus_distance=(Vector(focus or look)-Vector(p)).length
def pos(key,dx=0,dy=0,dz=0): b=base[key]; BB[key].location=(b[0]+dx,b[1]+dy,b[2]+dz)
def bob(key,t,amp=0.06,f=2.2,dx=0,dy=0): pos(key,dx,dy,abs(math.sin(t*f*math.pi))*amp); BB[key].rotation_euler[1]=0.05*math.sin(t*f*math.pi)
CUR=[None]
def use(*sets):
    if CUR[0]==sets: return
    CUR[0]=sets
    for n,L_ in SETS.items():
        for o in L_: o.hide_render=n not in sets
def spin(ps,t):
    for j,q in enumerate(ps): q.rotation_euler[1]=j*math.pi/2+t*17
def cars(t):
    for o,y0,v in CARS: o.location[1]=(y0+v*t+200)%400-200
def asm(t,v=1.0):
    for k,(e,p) in enumerate(ASM): e.location[0]=FX-36+((k*13+t*v)%78)
    for k in range(4): bob('fw%d'%k,t+k*0.37,0.07,1.8)
def deckstate(t):
    NET.scale[0]=1; DECK.scale[0]=1; ROLL.hide_render=True
    for o in DC: pass
    for k,o in enumerate(DC): o.location[0]=FX-26+((k*28+t*4)%52)
    for o in DH: o.scale=(0.85,)*3 if 'house' in o.name else (0.62,)*3
DHz=[tuple(o.location) for o in DH]
T=[0,4.2,7.4,10.5,14.85,20.65,23.7,25.5,31.05,32.6,35.6,40.35,43.7,46.25,54.6]
def state(t):
    i=max(k for k in range(14) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e=ease(u); lt=t-T[i]
    if i==0:
        use('world','town'); mode('day'); cars(t); cam(mix((19,78,34),(5,42,9),e*0.5+u*0.5),mix((2,0,0),(0,0,2.5),u),None,26,8)
    elif i in (1,13):
        use('world','factory','deck','deckstuff'); deckstate(t); asm(t,1.6)
        for o,b in zip(DH,DHz): o.location=b
        if i==1: mode('day'); cam(mix((FX+9,44,19),(FX+3,31,3.6),ease(u*1.1)),mix((FX,3,11),(FX,4,3.4),ease(u*1.1)),None,24,8)
        else:
            mode('sunset'); SUN.rotation_euler=(math.radians(68),0,math.radians(150)); a=ease(seg(t,46.6,50.6)); b_=ease(seg(t,50.2,54.6))
            cam(mix(mix((FX-6,30,3.2),(FX+2,34,18),a),(FX+20,62,66),b_),mix(mix((FX-2,4,3),(FX,3,8),a),(FX,-12,4),b_),None,24,8)
    elif i in (2,3,11,12):
        use('world','town','fly'); mode('day'); cars(t); spin(FP,t); BB['general'].hide_render=i!=11
        y=-120+(t-T[i])*17; roll=0.10*math.sin(t*1.3)
        if i==2: FLY.location=(6,y,36+math.sin(t*2)*0.5); FLY.rotation_euler=(0,roll,0); cam((6+mix((9,0,0),(-7,0,0),e)[0],y-17,36+6.5),(6,y+9,32),(6,y,36),26,8)
        if i==3: y=-60+lt*13; FLY.location=(4+math.sin(t)*1.5,y+5,27); FLY.rotation_euler=(0,roll,0); cam((10-4*e,y-7,50),(4+6*(1-e)*0.4,y+10,0),(4,y,20),26,11)
        if i==11:
            FLY.location=(15,y,36+math.sin(t*2)*0.4); FLY.rotation_euler=(0,roll*0.5,0); g=BB['general']; g.rotation_euler=(math.pi/2,0,math.radians(120)); g.location=(0,0.7,0.95+0.05*math.sin(t*9)); g.scale=(3.1*600/1100,3.1,1); talk('general','general',t) if u<0.65 else face('general','general_shock')
            cam((15+8.6-2*e,y+8.2-1.5*e,39.4),(15,y+0.2,37.2),(15,y+0.8,37),28,5.6)
        if i==12: y=-90+lt*24; FLY.location=(0,y,60); FLY.rotation_euler=(0,roll,0); cam((3,y-16,96+6*e),(0,y+12,0),(0,y,30),24,11)
    elif i==4:
        use('world','exposed'); mode('day'); d=seg(t,16.4,18.4); z=34*(1-ease(d))+8; tg.location=(EX,0,z); pz=1+0.06*math.sin(t*12)*(d>=1); tg.scale=(pz,pz,pz); tg.rotation_euler=(math.radians(84),(1-ease(d))*2.2,0); tg.scale=(0.62*pz,)*3
        BB['ohmer'].hide_render=True
        for k,s in (('ex1',1),('ex2',-1)): bob(k,t+s*0.2,0.16,3.4,s*(lt*0.9-2.2)*-1,0); 
        cam(mix((EX+24,58,13),(EX-4,57,9),e),mix((EX,-5,5),(EX,-8,9),e),None,25,8)
    elif i==5:
        use('world','exposed'); mode('day'); tg.location=(0,0,-500); BB['ex1'].hide_render=BB['ex2'].hide_render=True; BB['ohmer'].hide_render=False
        talk('ohmer','ohmer',t) if u>0.15 else face('ohmer','ohmer'); bob('ohmer',t,0.05,1.8,-2.4*(1-ease(u*3)))
        cam(mix((EX+1.6,53.5,1.5),(EX-0.9,50.0,1.5),e),mix((EX-1.0,40,2.6),(EX-1.1,40,2.1),e),(EX-1.2,47,1.2),26,4)
    elif i==6:
        use('world','studio'); mode('day'); ARM.rotation_euler[1]=-0.75*(1-ease(seg(lt,0.25,0.42)))
        CLP.location=(0,SY+2.4,0.05-3*ease(seg(lt,0.75,1.05)))
        talk('director','director',t); face('artist','artist'); bob('director',t,0.12,2.6); bob('artist',t+0.2,0.12,2.6)
        cam(mix((1.2,SY+9.8,1.6),(-0.4,SY+7.6,1.7),e),(0,SY-1,2.2),(0,SY+0.8,1.2),24,5.6)
    elif i==7:
        use('world','factory','deck','deckstuff'); mode('day'); deckstate(t); asm(t)
        n=ease(seg(t,27.6,29.5)); d=ease(seg(t,29.4,30.4)); NET.scale[0]=max(0.001,n); DECK.scale[0]=max(0.001,d); ROLL.hide_render=not(0.01<d<0.99); ROLL.location[0]=FX-31+62*d; ROLL.rotation_euler=(math.pi/2,d*60,0)
        for o in DH+DC+[DR]: o.hide_render=True
        if t>30.2:
            for k,(o,b) in enumerate(zip(DH,DHz)): v=seg(t,30.25+k*0.02,30.7+k*0.02); o.hide_render=v<=0; o.location=(b[0],b[1],b[2]+14*bounce(v))
        cam(mix((FX-14,36,17),(FX+9,40,25),e),mix((FX-4,6,5.5),(FX,2,5),e),None,24,8); CUR[0]=None if t>T[8]-0.1 else CUR[0]
    elif i==8:
        use('world','roof'); mode('day'); v=seg(lt,0.0,0.75); BH.location[2]=DK+9*bounce(v); sq=1-0.12*math.sin(seg(lt,0.36,0.6)*math.pi); BH.scale=(1.04/sq if sq<1 else 1,)*2+(sq,)
        face('rartist','artist_shock' if lt<0.6 else 'artist'); talk('rworker','worker',t); bob('rartist',t,0.1,2.5); bob('rworker',t+0.2,0.1,2.5); RC.location[0]=RX-20+lt*5
        cam(mix((RX-9.6,13.6,DK+1.7),(RX-11.0,12.2,DK+1.8),e),(RX-12,2,DK+2.0),(RX-12,5,DK+1),24,5.6)
    elif i==9:
        use('world','roof'); mode('day'); RC.location[0]=RX-14+lt*5
        for o,tg_,ph,a,r,ro in FE:
            s0=0.15+ph*1.75; v=ease(seg(lt,s0,s0+0.75)); o.hide_render=lt<s0
            k=(1-v); ang=a+k*4; o.location=(tg_[0]+k*r*math.cos(ang),tg_[1]+k*r*0.7*math.sin(ang)+k*0.3,tg_[2]+k*(1.5*math.sin(a*3)-1)); o.rotation_euler=(ro[0]+k*7,ro[1]+k*5,ro[2]+k*3)
        talk('fartist','artist',t); bob('fartist',t,0.09,2.2)
        cam(mix((FTx-3.4,13.2,DK+1.5),(FTx+1.6,11.6,DK+2.3),e),(FTx-0.3,3,DK+2.7),(FTx,3.6,DK+3),24,5.6)
    elif i==10:
        use('world','roof'); RC.location[0]=RX+2+lt*5; hang=t<37.85; mode('day' if hang else 'sunset')
        if not hang: SUN.rotation_euler=(math.radians(70),0,math.radians(150))
        for k,o in enumerate(CLO):
            v=seg(t,35.75+k*0.3,36.0+k*0.3) if hang else 1-seg(t,38.5+(4-k)*0.27,38.68+(4-k)*0.27); v_=v+0.18*math.sin(v*math.pi); o.hide_render=v<=0.02; o.scale=(max(.02,v_),)*3; o.rotation_euler=(0.22*math.sin(t*3.5+k),0,0.05*math.sin(t*2+k))
        if hang: BB['lworker2'].hide_render=True; BB['lworker'].hide_render=False; talk('lworker','worker',t); bob('lworker',t,0.1,2.6,-2.6+4.6*seg(t,35.7,37.5))
        else: BB['lworker']. hide_render=True; BB['lworker2'].hide_render=False; face('lworker2','worker2'); bob('lworker2',t,0.1,2.6,3.2-5.2*seg(t,37.9,40.2))
        cam(mix((LX-1.6,11.2,DK+1.5),(LX+1.0,10.2,DK+1.6),e),(LX,3,DK+1.75),(LX,3.4,DK+1.5),24,5.6)
N=int(T[-1]*FPS); START=int(os.environ.get('START',0)); STEP=int(os.environ.get('STEP',1)); FR=[int(x) for x in os.environ['FR'].split(',')] if os.environ.get('FR') else range(START,N,STEP)
for f in FR:
    fn=f'{OUT}/f{f:04d}.png'
    if os.path.exists(fn): continue
    t0=time.time() if 'time' in globals() else 0; state(f/FPS); S.render.filepath=fn; bpy.ops.render.render(write_still=True)
print('ANIM DONE')
