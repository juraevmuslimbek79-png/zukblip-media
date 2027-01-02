exec(open('/home/claude/real/lib.py').read())
setup(int(os.environ.get('RX',540)),int(os.environ.get('SPP',32)))
# --- pool, water surface at z=0, depth 5
def tile(N,t):
    g=N('TexCoord');b=N('TexBrick',i_Vector=g.outputs['UV'],i_Scale=1.,i_Color1=(.05,.27,.40,1),i_Color2=(.10,.38,.50,1),i_Mortar=(.35,.58,.64,1),offset=0.);b.inputs['Brick Width'].default_value=.05;b.inputs['Row Height'].default_value=.05;b.inputs['Mortar Size'].default_value=.0028
    p=N('BsdfPrincipled',i_Base_Color=b.outputs[0],i_Roughness=.12,i_Normal=N('Bump',i_Strength=.4,i_Distance=.002,i_Height=b.outputs[1],invert=True).outputs[0]);return fog(N,t,p)
TM=mat('tile',tile)
def quad(a,b,c,d,m,us=1,uv=None):
    me=bpy.data.meshes.new('q');me.from_pydata([a,b,c,d],[],[(0,1,2,3)]);u=me.uv_layers.new();L1=(Vector(b)-Vector(a)).length;L2=(Vector(d)-Vector(a)).length
    for i,q in enumerate([(0,0),(L1,0),(L1,L2),(0,L2)]):u.data[i].uv=q
    me.materials.append(m);o=bpy.data.objects.new('q',me);S.collection.objects.link(o);return o
X,Y0,Y1,Z=7,-8,7,-5
quad((-X,Y1,Z),(X,Y1,Z),(X,Y1,.25),(-X,Y1,.25),TM);quad((-X,Y0,Z),(-X,Y1,Z),(-X,Y1,.25),(-X,Y0,.25),TM);quad((X,Y1,Z),(X,Y0,Z),(X,Y0,.25),(X,Y1,.25),TM);quad((-X,Y0,Z),(X,Y0,Z),(X,Y1,Z),(-X,Y1,Z),TM)
LM=mat('lane',lambda N,t:fog(N,t,N('BsdfPrincipled',i_Base_Color=(.01,.03,.12,1),i_Roughness=.2)))
for x in(-4.4,-1.5,1.5,4.4):quad((x-.14,Y0,Z+.004),(x+.14,Y0,Z+.004),(x+.14,Y1-1,Z+.004),(x-.14,Y1-1,Z+.004),LM);quad((x-.14,Y1-.004,Z),(x+.14,Y1-.004,Z),(x+.14,Y1-.004,-1),(x-.14,Y1-.004,-1),LM)
# water surface
from scipy.ndimage import gaussian_filter as gf
def grid(nx,ny,x0,x1,y0,y1,zf,m,name='g'):
    xs=np.linspace(x0,x1,nx);ys=np.linspace(y0,y1,ny);XX,YY=np.meshgrid(xs,ys);ZZ=zf(XX,YY);v=np.c_[XX.ravel(),YY.ravel(),ZZ.ravel()];i=np.arange(nx*ny).reshape(ny,nx);f=np.c_[i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel()];return mesh(name,v.astype('f4').tolist(),f.tolist(),m)
TT=float(os.environ.get('T','.06'))
def wave(x,y,t=0):
    z=0
    for k,(a,l,d) in enumerate([(.016,1.3,.3),(.012,.8,1.9),(.009,.5,4.1),(.006,.33,2.6),(.004,.21,5.5)]):z=z+a*np.sin((x*math.cos(d)+y*math.sin(d))*6.283/l+k*2+t*4/math.sqrt(l))
    r=np.hypot(x,y);return z+.10*np.exp(-((r-.42)/.11)**2)-.04*np.exp(-((r-.9)/.25)**2)
WM=mat('water',lambda N,t:fog(N,t,N('BsdfGlass',i_Color=(.85,.97,1,1),i_Roughness=0.,i_IOR=1.33),.05))
grid(420,420,-X,X,Y0,Y1,lambda x,y:np.where(np.hypot(x,y)<.20,.02,wave(x,y)),WM,'surf')
# sky, lights
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree;e=n.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load('/home/claude/real/kloofendal_48d_partly_cloudy_puresky.hdr');n.links.new(e.outputs[0],n.nodes['Background'].inputs[0]);n.nodes['Background'].inputs[1].default_value=.32
def light(kind,loc,to,energy,col=(1,1,1),size=.2,caust=False,ang=60):
    l=bpy.data.lights.new('l',kind);l.energy=energy;l.color=col;o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
    if kind=='AREA':l.size=size;o.visible_glossy=False;o.visible_transmission=False
    if kind=='SPOT':l.spot_size=math.radians(ang);l.shadow_soft_size=size;l.spot_blend=.6
    if caust:
        l.use_nodes=True;t=l.node_tree;em=t.nodes['Emission'];g=t.nodes.new('ShaderNodeTexCoord');no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=9;mx=t.nodes.new('ShaderNodeMixRGB');mx.inputs[0].default_value=.035;vo=t.nodes.new('ShaderNodeTexVoronoi');vo.feature='SMOOTH_F1';vo.inputs['Scale'].default_value=17;vo.inputs['Smoothness'].default_value=.25;pw=t.nodes.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=3.2;ml=t.nodes.new('ShaderNodeMath');ml.operation='MULTIPLY_ADD';ml.inputs[1].default_value=11;ml.inputs[2].default_value=.25
        t.links.new(g.outputs['Normal'],no.inputs[0]);t.links.new(g.outputs['Normal'],mx.inputs[1]);t.links.new(no.outputs[1],mx.inputs[2]);t.links.new(mx.outputs[0],vo.inputs[0]);t.links.new(vo.outputs[0],pw.inputs[0]);t.links.new(pw.outputs[0],ml.inputs[0]);t.links.new(ml.outputs[0],em.inputs['Strength'])
    return o
for o in bpy.data.objects:
    if o.name.startswith('surf'):o.visible_shadow=False;o.visible_diffuse=False
light('SPOT',(-3,-4,13),(0,.8,-2.5),7500,(1,.96,.86),.02,True,75)
light('AREA',(2.6,-3.0,-1.),(0,0,-1.),70,(.55,.85,1),1.6);light('AREA',(-2.4,2.6,-.8),(0,0,-1.),190,(.45,.85,1),1.2)
# --- the man: legs in, slight crouch under load
L=man(muscles=('vastus','rectus femoris','gastrocnem','soleus','biceps femoris','sartorius'))
POSE={'thl':(-16,0,3),'thr':(-9,0,-3),'shl':(24,0,0),'shr':(15,0,0),'ftl':(28,0,0),'ftr':(30,0,0),'ab':(7,0,0),'ch':(6,3,0),'nk':(10,0,0),'hd':(6,0,0),'ual':(-14,-52,0),'uar':(-20,58,0),'fal':(-34,-10,0),'far':(-40,12,0)}
ZF=float(os.environ.get('ZF','-1.80'))
TF=fk(POSE,(0,0,ZF));put(L,TF)
if os.environ.get('CAM')=='spine':
    hv=L['bone'].v.copy();SH,OF=shatter(L,['Vertebra L1'],11);put(L,TF);SH.put(TF,OF*.016);L['bone'].v=hv
hurt(L,[(cen('Vertebra L1'),.045,1),(cen('Vertebra T12'),.035,.7),(J['shl'],.05,.9),(cen('Calcaneus.r'),.05,.8)])
# --- air: bubbles and torn cavity
def bub(N,t):
    lw=N('LayerWeight',i_Blend=.25);f=N('Math',operation='POWER',i_0=lw.outputs['Facing'],i_1=1.5);g=N('BsdfGlossy',i_Color=(1,1,1,1),i_Roughness=.03);e=N('Emission',i_Color=(.65,.92,1,1),i_Strength=.35);a=N('AddShader',i_0=g.outputs[0],i_1=e.outputs[0]);k=N('Math',operation='MULTIPLY_ADD',i_0=f.outputs[0],i_1=.85,i_2=.05);return N('MixShader',i_0=k.outputs[0],i_1=N('BsdfTransparent').outputs[0],i_2=a.outputs[0])
BM=mat('bub',bub)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);ic=bpy.context.object;ic.data.shade_smooth();ic.data.materials.append(BM)
def points(name,P,rad):
    me=bpy.data.meshes.new(name);me.from_pydata(P.tolist(),[],[]);a=me.attributes.new('rad','FLOAT','POINT');a.data.foreach_set('value',np.asarray(rad,'f4'));o=bpy.data.objects.new(name,me);S.collection.objects.link(o)
    g=bpy.data.node_groups.new(name,'GeometryNodeTree');g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry');i=g.nodes.new('NodeGroupInput');u=g.nodes.new('NodeGroupOutput');q=g.nodes.new('GeometryNodeInstanceOnPoints');ob=g.nodes.new('GeometryNodeObjectInfo');ob.inputs[0].default_value=ic;r=g.nodes.new('GeometryNodeInputNamedAttribute');r.data_type='FLOAT';r.inputs[0].default_value='rad';g.links.new(i.outputs[0],q.inputs['Points']);g.links.new(ob.outputs['Geometry'],q.inputs['Instance']);g.links.new(r.outputs[0],q.inputs['Scale']);g.links.new(q.outputs[0],u.inputs[0]);m=o.modifiers.new('g','NODES');m.node_group=g;return o
ic.location=(0,0,-50)
n=15000;h=R.random(n)**.8;zb=-1.85*h;an=R.random(n)*6.283;rr=(.20+.22*(1-h)**.8+.05*np.sin(an*5+zb*7))*(1+.30*R.normal(size=n)*(.35+h));B=np.c_[rr*np.cos(an),rr*np.sin(an)*.9+.02,zb];rb=.0012+.009*R.random(n)**7+.0016*R.random(n)**2
m2=1500;B2=np.c_[R.normal(0,.55,m2),R.normal(0,.5,m2),-abs(R.normal(0,.5,m2))];B=np.r_[B,B2];rb=np.r_[rb,.0015+.006*R.random(m2)**4]
if os.environ.get('CAM')=='spine':
    q=np.array([-.50,.84,-.62]);d=np.array([0,.03,-.685])-q;l_=np.linalg.norm(d);d/=l_;t_=(B-q)@d;per=np.linalg.norm(B-q-t_[:,None]*d,axis=1);k=~((t_<l_+.02)&(per<.10+.25*t_)&(R.random(len(B))<.93));B=B[k];rb=rb[k]*.7
points('bubbles',B,rb)
c={'wide':((.9,-3.3,-1.35),(0,0,-.86),45,3.35),'spine':((-.50,.84,-.62),(-.005,.03,-.685),62,.93),'close':((.55,-1.5,-.95),(0,0,-.62),52,1.55)}[os.environ.get('CAM','wide')]
cam(c[0],c[1],c[2],c[3],2.2,2)
S.render.filepath=os.environ.get('OUT','/home/claude/real/uw.png');import time;t0=time.time();bpy.ops.render.render(write_still=True);print('## t',time.time()-t0)
