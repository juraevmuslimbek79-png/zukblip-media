import bpy,bmesh,math,random,os,sys
from mathutils import Vector,Matrix,noise as NZ
R=random.Random(7); H=math.pi/2; FACET=0.16
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; COL=S.collection
Q=float(os.environ.get('Q',0.35)); SPP=int(os.environ.get('SPP',24)); OUT=os.environ.get('OUT','/home/claude/cine/p.png')
# ---------- materials
def mat(n,c,r=0.6,m=0,sss=0,coat=0,bump=None,var=None,sheen=0):
    M=bpy.data.materials.new(n); M.use_nodes=True; nt=M.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(1,0.35,0.2); b.inputs['Subsurface Scale'].default_value=0.02
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Sheen Weight'].default_value=sheen
    tc=N('ShaderNodeTexCoord')
    if var:
        n1=N('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=var[0]; n1.inputs['Detail'].default_value=8; L(tc.outputs['Object'],n1.inputs['Vector']); cr=N('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=0.32; cr.color_ramp.elements[1].position=0.68
        cr.color_ramp.elements[0].color=(*[x*var[1] for x in c],1); cr.color_ramp.elements[1].color=(*[min(1,x*var[2]) for x in c],1); L(n1.outputs['Fac'],cr.inputs['Fac']); L(cr.outputs[0],b.inputs['Base Color'])
    if bump:
        kind,sc,st=bump
        if kind=='leather': t=N('ShaderNodeTexVoronoi'); t.feature='DISTANCE_TO_EDGE'
        elif kind=='weave': t=N('ShaderNodeTexWave'); t.inputs['Distortion'].default_value=0.3
        else: t=N('ShaderNodeTexNoise'); t.inputs['Detail'].default_value=6
        t.inputs['Scale'].default_value=sc; L(tc.outputs['Object'],t.inputs['Vector']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=0.004; L(t.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    return M
def emis(n,c,s):
    M=bpy.data.materials.new(n); M.use_nodes=True; nt=M.node_tree; e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s; nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0]); return M
SKIN=mat('skin',(0.80,0.45,0.31),0.42,sss=0.35,bump=('n',60,0.06),var=(3,0.9,1.08)); LEA=mat('leather',(0.20,0.075,0.028),0.42,coat=0.15,bump=('leather',26,0.35),var=(3.5,0.55,1.5)); JAC=mat('jacket',(0.115,0.05,0.022),0.45,coat=0.1,bump=('leather',18,0.35),var=(3,0.6,1.5))
WOOL=mat('wool',(0.62,0.035,0.02),0.95,bump=('weave',16,0.9),sheen=0.6,var=(4,0.75,1.15)); FUR=mat('fur',(0.78,0.62,0.42),0.9,sheen=0.5); HAIR=mat('hair',(0.10,0.042,0.016),0.45)
BRASS=mat('brass',(1.0,0.58,0.08),0.3,0.7,var=(6,0.6,1.2)); STEEL=mat('steel',(0.50,0.60,0.72),0.33,0.7,var=(5,0.5,1.2)); DARK=mat('dark',(0.015,0.013,0.012),0.5); LIP=mat('lip',(0.55,0.2,0.15),0.4,sss=0.3); TEETH=mat('teeth',(0.85,0.8,0.7),0.3)
CANV=mat('canvas',(0.055,0.12,0.085),0.62,coat=0.12,bump=('weave',90,0.15),var=(1.6,0.7,1.25)); CREAM=mat('cream',(0.72,0.60,0.40),0.6,bump=('weave',90,0.15),var=(1.4,0.75,1.1)); WOODM=mat('wood',(0.36,0.16,0.055),0.35,coat=0.5,var=(5,0.6,1.4))
GLASS=bpy.data.materials.new('glass'); GLASS.use_nodes=True; g=GLASS.node_tree.nodes['Principled BSDF']; g.inputs['Base Color'].default_value=(0.75,0.88,0.9,1); g.inputs['Roughness'].default_value=0.03; g.inputs['Transmission Weight'].default_value=1; g.inputs['IOR'].default_value=1.2
def eye_mat():
    M=bpy.data.materials.new('eye'); M.use_nodes=True; nt=M.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    tc=N('ShaderNodeTexCoord'); s=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],s.inputs[0]); cr=N('ShaderNodeValToRGB'); r=cr.color_ramp; r.interpolation='LINEAR'
    for p,c in ((0.0,(0.88,0.84,0.79)),(0.845,(0.88,0.84,0.79)),(0.862,(0.02,0.03,0.03)),(0.885,(0.05,0.22,0.24)),(0.94,(0.16,0.46,0.44)),(0.957,(0.004,0.004,0.004))):
        e=r.elements.new(p); e.color=(*c,1)
    r.elements[0].color=(0.88,0.84,0.79,1); r.elements[len(r.elements)-1].color=(0.004,0.004,0.004,1)
    L(s.outputs[0],cr.inputs[0]); L(cr.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=0.12; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=0.02; return M
EYE=eye_mat()
# ---------- geometry helpers
def link(o,m=None,p=None,smooth=True):
    if o.name not in COL.objects: COL.objects.link(o)
    if m: o.data.materials.append(m)
    if p: o.parent=p
    if smooth and o.type=='MESH': o.data.shade_smooth()
    return o
def emp(loc=(0,0,0),rot=(0,0,0),s=1,p=None): e=bpy.data.objects.new('e',None); COL.objects.link(e); e.location=loc; e.rotation_euler=rot; e.scale=(s,)*3; e.parent=p; return e
def ball(s,loc,m=None,p=None,rot=(0,0,0),sub=4):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('b',me); s=(s,)*3 if not hasattr(s,'__len__') else s; o.scale=s; o.location=loc; o.rotation_euler=rot; return link(o,m,p)
def cyl(r,h,loc,m=None,p=None,rot=(0,0,0),r2=None,v=40):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=v,radius1=r,radius2=r if r2 is None else r2,depth=h); me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('c',me); o.location=loc; o.rotation_euler=rot; link(o,m,p,False); md=o.modifiers.new('b','BEVEL'); md.width=min(r,h)*0.12; md.segments=2; o.data.shade_smooth(); return o
def box(s,loc,m=None,p=None,rot=(0,0,0),bev=0.01):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=s,verts=bm.verts); me=bpy.data.meshes.new('x'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('x',me); o.location=loc; o.rotation_euler=rot; link(o,m,p,False); md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=3; o.data.shade_smooth(); return o
def tube(pts,r,m,p=None,radii=None,cyc=False,res=6,nm='t'):
    cu=bpy.data.curves.new(nm,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=True; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1); sp.use_cyclic_u=cyc; cu.resolution_u=8
    for i,(bp,q) in enumerate(zip(sp.bezier_points,pts)): bp.co=q; bp.handle_left_type=bp.handle_right_type='AUTO'; bp.radius=radii[i] if radii else 1
    o=bpy.data.objects.new(nm,cu); COL.objects.link(o); cu.materials.append(m); o.parent=p; return o
def strands(L_,r,m,p=None): # many tapered hairs in one curve
    cu=bpy.data.curves.new('h','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=1
    for pts in L_:
        sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
        for i,q in enumerate(pts): sp.points[i].co=(*q,1); sp.points[i].radius=1-0.85*i/(len(pts)-1)
    o=bpy.data.objects.new('h',cu); COL.objects.link(o); cu.materials.append(m); o.parent=p; return o
def fuse(objs,vox,m,p=None,smooth=12,cut=None): # join, voxel remesh, smooth => sculpted look
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); bm=bmesh.new()
    for o in objs:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_basis); bm.from_mesh(me); bpy.data.objects.remove(o)
    me=bpy.data.meshes.new('f'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('f',me); link(o,m,p); md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=vox; md.use_smooth_shade=True
    for c in cut or []: b=o.modifiers.new('bo','BOOLEAN'); b.operation='DIFFERENCE'; b.object=c; b.solver='EXACT'; c.hide_render=True; c.parent=p
    if cut: md=o.modifiers.new('r2','REMESH'); md.mode='VOXEL'; md.voxel_size=vox; md.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH'); s.factor=0.5; s.iterations=smooth; d=o.modifiers.new('fd','DECIMATE'); d.ratio=FACET; d.use_collapse_triangulate=True; fl=o.modifiers.new('wn','EDGE_SPLIT'); fl.split_angle=0.12; return o
