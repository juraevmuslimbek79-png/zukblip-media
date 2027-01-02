exec(open('/home/claude/real/lib.py').read())
setup(int(os.environ.get('RX',540)),int(os.environ.get('SPP',32)))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree;e=n.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load('/home/claude/real/kloofendal_48d_partly_cloudy_puresky.hdr');mp=n.nodes.new('ShaderNodeMapping');tc=n.nodes.new('ShaderNodeTexCoord');n.links.new(tc.outputs['Generated'],mp.inputs[0]);mp.inputs['Rotation'].default_value=(0,0,math.radians(float(os.environ.get('RZ','200'))));n.links.new(mp.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],n.nodes['Background'].inputs[0]);n.nodes['Background'].inputs[1].default_value=1.0
l=bpy.data.lights.new('s','SUN');l.energy=4.2;l.angle=.01;l.color=(1,.95,.86);o=bpy.data.objects.new('s',l);o.rotation_euler=(Vector((.55,.75,-.62))).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
L=man(uw=False)
put(L,fk({'thl':(-34,0,6),'thr':(12,0,-4),'shl':(46,0,0),'shr':(38,0,0),'ftl':(30,0,0),'ftr':(34,0,0),'ab':(5,0,0),'ch':(4,0,8),'nk':(12,0,0),'hd':(12,0,6),'ual':(-22,-92,0),'uar':(-12,104,0),'fal':(-30,-18,0),'far':(-26,26,0),'pe':(-8,6,24)},(0,0,0)))
# concrete diving tower beside him
import subprocess
for k in('diff','rough','nor_gl'):
    fn=f'/home/claude/real/cw_{k}.jpg'
    if not os.path.exists(fn):subprocess.run(['curl','-sf','-m','60','-o',fn,f'https://dl.polyhaven.org/file/ph-assets/Textures/jpg/2k/concrete_wall_008/concrete_wall_008_{k}_2k.jpg'])
def con(N,t):
    g=N('TexCoord');m=N('Mapping',i_Vector=g.outputs['Object'],i_Scale=(.35,.35,.35));d=N('TexImage',image=bpy.data.images.load('/home/claude/real/cw_diff.jpg'),projection='BOX',projection_blend=.2,i_Vector=m.outputs[0]);return N('BsdfPrincipled',i_Base_Color=d.outputs[0],i_Roughness=.8,i_Normal=N('Bump',i_Strength=.35,i_Distance=.01,i_Height=d.outputs[0]).outputs[0])
CM=mat('con',con);ST=mat('steel',lambda N,t:N('BsdfPrincipled',i_Base_Color=(.75,.78,.8,1),i_Metallic=1.,i_Roughness=.18))
def box(sx,sy,sz,x,y,z,m,bv=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,scale=True);b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=2;o.data.materials.append(m);return o
def rod(a,b,r,m):
    a,b=Vector(a),Vector(b);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(b-a).length,location=(a+b)/2,vertices=16);o=bpy.context.object;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();o.data.materials.append(m);o.data.shade_smooth()
TX,TY=2.6,2.4
box(1.1,1.6,60,TX+1.2,TY+1.2,-8,CM,.05)
for z in(7.5,2.6,-2.6,-7.8):
    box(2.6,6.2,.28,TX,TY-1.2,z,CM)
    for s in(-1.2,1.2):
        for h in(.55,1.05):rod((TX+s,TY-4.0,z+.14+h),(TX+s,TY+1.8,z+.14+h),.022,ST)
        for y in(-4,-2.5,-1,.5,1.8):rod((TX+s,TY+y,z+.14),(TX+s,TY+y,z+1.2),.02,ST)
cam((-.75,-2.9,-.75),(.28,0,1.02),30,3.3,4,-8)
S.render.filepath=os.environ.get('OUT','/home/claude/real/air.png');import time;t0=time.time();bpy.ops.render.render(write_still=True);print('## t',time.time()-t0)
