import bpy, math, random, sys
from mathutils import Vector
random.seed(5); A='/home/claude/bl/assets/'
SHOT=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'A'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=40; S.cycles.use_denoising=True
S.render.resolution_x=720; S.render.resolution_y=1280; S.view_settings.view_transform='AgX'; S.view_settings.exposure=0.2
def pbr(name,slug,scale=1.0,tint=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links.new; b=N['Principled BSDF']
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,scale,scale); L(tc.outputs['UV'],mp.inputs['Vector'])
    def img(f,col):
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(A+f'tex/{slug}/{f}.jpg'); t.image.colorspace_settings.name='sRGB' if col else 'Non-Color'; L(mp.outputs['Vector'],t.inputs['Vector']); return t
    d=img('diff',1)
    if tint: mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1; L(d.outputs['Color'],mx.inputs[6]); mx.inputs[7].default_value=(*tint,1); L(mx.outputs[2],b.inputs['Base Color'])
    else: L(d.outputs['Color'],b.inputs['Base Color'])
    L(img('rough',0).outputs['Color'],b.inputs['Roughness'])
    nm=N.new('ShaderNodeNormalMap'); L(img('nor_gl',0).outputs['Color'],nm.inputs['Color']); L(nm.outputs['Normal'],b.inputs['Normal']); return m
def flat(name,col,r=0.7,met=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=met; return m
def box(sx,sy,sz,loc,m,rot=(0,0,0),uvs=None,bev=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.cube_project(cube_size=uvs or 1.0); bpy.ops.object.mode_set(mode='OBJECT')
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=2
    o.data.materials.append(m); return o
def prism(w,d,h,loc,m,rz=0):  # gable roof, ridge along y
    x0,y0,z0=loc; z0-=h/2; v=[(-w/2,-d/2,0),(w/2,-d/2,0),(0,-d/2,h),(-w/2,d/2,0),(w/2,d/2,0),(0,d/2,h)]; f=[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)]
    me=bpy.data.meshes.new('roof'); me.from_pydata(v,[],f); o=bpy.data.objects.new('roof',me); bpy.context.collection.objects.link(o); o.location=(x0,y0,z0); o.data.materials.append(m); return o
def imp(path,loc,rz=0,s=1.0,recolor=False):
    bpy.ops.import_scene.gltf(filepath=path); objs=bpy.context.selected_objects; root=[o for o in objs if o.parent is None]
    for r in root: r.location=loc; r.rotation_euler[2]+=rz; r.scale=(s,s,s)
    if recolor:
        for o in objs:
            for sl in getattr(o,'material_slots',[]):
                m=sl.material; b=m.node_tree.nodes.get('Principled BSDF') if m and m.use_nodes else None
                if not b: continue
                c=b.inputs['Base Color'].default_value; br=(c[0]+c[1]+c[2])/3
                b.inputs['Base Color'].default_value=(0.05,0.05,0.05,1) if br<0.12 else (0.16,0.19,0.09,1) if c[1]>=c[0] else (0.22,0.24,0.13,1)
                b.inputs['Roughness'].default_value=0.62
    return root
def billboard(png,loc,h,rz,flip=False):
    img=bpy.data.images.load(png); w=h*img.size[0]/img.size[1]
    bpy.ops.mesh.primitive_plane_add(size=1,location=(loc[0],loc[1],h/2+loc[2]),rotation=(math.pi/2,0,rz)); p=bpy.context.object; p.scale=(-w if flip else w,h,1)
    m=bpy.data.materials.new(png); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=img; nt.links.new(t.outputs['Color'],b.inputs['Base Color']); nt.links.new(t.outputs['Alpha'],b.inputs['Alpha']); b.inputs['Roughness'].default_value=1; p.data.materials.append(m); return p
def kv2(loc,rz,length=6.9):
    bpy.ops.import_scene.gltf(filepath=A+'kv2/scene.gltf'); names=[o.name for o in bpy.context.selected_objects]
    for n in list(names):
        o=bpy.data.objects[n]
        if o.type=='MESH' and any(sl.material and 'floor' in sl.material.name.lower() for sl in o.material_slots): names.remove(n); bpy.data.objects.remove(o,do_unlink=True)
    objs=[bpy.data.objects[n] for n in names]
    for o in objs:
        for sl in getattr(o,'material_slots',[]):
            m=sl.material
            if not m or not m.use_nodes or m.get('lit'): continue
            m['lit']=1; nt=m.node_tree; b=nt.nodes.get('Principled BSDF')
            if not b or not b.inputs['Base Color'].links: continue
            src=b.inputs['Base Color'].links[0].from_socket; hv=nt.nodes.new('ShaderNodeHueSaturation'); hv.inputs['Value'].default_value=2.0; hv.inputs['Saturation'].default_value=1.25
            nt.links.new(src,hv.inputs['Color']); nt.links.new(hv.outputs['Color'],b.inputs['Base Color'])
    root=[o for o in objs if o.parent is None]; bpy.context.view_layer.update()
    mn=Vector((1e9,)*3); mx=Vector((-1e9,)*3)
    for o in objs:
        if o.type!='MESH': continue
        for v in o.bound_box:
            w=o.matrix_world@Vector(v); mn=Vector(map(min,mn,w)); mx=Vector(map(max,mx,w))
    L=max(mx.x-mn.x,mx.y-mn.y); k=length/L; c=(mn+mx)/2
    E=bpy.data.objects.new('kvroot',None); bpy.context.collection.objects.link(E)
    for r in root: r.parent=E; r.matrix_parent_inverse=E.matrix_world.inverted()
    E.location=(-c.x*k,-c.y*k,-mn.z*k); E.scale=(k,k,k); bpy.context.view_layer.update()
    P=bpy.data.objects.new('kvpos',None); bpy.context.collection.objects.link(P); E.parent=P; P.location=loc; P.rotation_euler=(0,0,rz); return P
# HDRI world
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes['Background']; et=nt.nodes.new('ShaderNodeTexEnvironment'); et.image=bpy.data.images.load(A+'sky.hdr'); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value=(0,0,math.radians(120)); nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'],et.inputs['Vector']); nt.links.new(et.outputs['Color'],bg.inputs['Color']); bg.inputs['Strength'].default_value=1.0
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(52),0,math.radians(145))); L=bpy.context.object; L.data.energy=4.5; L.data.color=(1,0.9,0.78); L.data.angle=math.radians(1.5)
