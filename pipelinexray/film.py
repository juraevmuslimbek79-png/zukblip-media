# one .blend, whole film. Usage: python3 film.py  -> film.blend
exec(open('/home/claude/real/lib.py').read())
FPS=30
SHOTS=[('A1',1.3),('W1',1.9),('A2',1.5),('W2',2.9),('A3',2.3),('W3',3.3),('W4',3.3)]
F0={};f=1
for n,d in SHOTS:F0[n]=(f,f+round(d*FPS)-1);f+=round(d*FPS)
S.frame_start=1;S.frame_end=f-1;S.render.fps=FPS;print('##',F0)
setup(1080,64);S.render.use_motion_blur=True;S.render.motion_blur_shutter=.45;S.render.motion_blur_position='START'
KEY=[] # (datablock, path, index, {frame:value})
def key(o,path,vals,idx=-1,last=()):
    for fr,v in vals:
        if idx<0:
            exec_path=path
            setattr(o,path,v);o.keyframe_insert(path,frame=fr)
        else:getattr(o,path)[idx]=v;o.keyframe_insert(path,index=idx,frame=fr)
ENDS={b for a,b in F0.values()}
def curves(ad):
    a=ad.action
    if hasattr(a,'fcurves') and len(getattr(a,'fcurves',[])):return list(a.fcurves)
    return [c for l in a.layers for s in l.strips for b in s.channelbags for c in b.fcurves]
def lin():
    for A in(bpy.data.objects,bpy.data.node_groups,bpy.data.shape_keys,bpy.data.lights,[m.node_tree for m in bpy.data.materials if m.node_tree],[w.node_tree for w in bpy.data.worlds if w.node_tree]):
        for o in A:
            if o.animation_data and o.animation_data.action:
                for c in curves(o.animation_data):
                    for k in c.keyframe_points:k.interpolation='CONSTANT' if round(k.co[0]) in ENDS else 'LINEAR'
def pershot(o,path,fn):
    for n,(a,b) in F0.items():
        v=fn(n);
        for fr in(a,b):setattr(o,path,v);o.keyframe_insert(path,frame=fr)
WET=lambda n:n[0]=='W'
# ---- fog with an on/off switch
UWV=[]
def fog(N,t,sh,d=.085,c=DEEP,st=1.0):
    lp=N('LightPath');e=N('Math',operation='MULTIPLY',i_0=lp.outputs['Ray Length'],i_1=-d);x=N('Math',operation='EXPONENT',i_0=e.outputs[0]);f=N('Math',operation='SUBTRACT',i_0=1.,i_1=x.outputs[0]);u=N('Value');UWV.append(u.outputs[0]);f2=N('Math',operation='MULTIPLY',i_0=f.outputs[0],i_1=u.outputs[0]);k=N('Math',operation='MULTIPLY',i_0=f2.outputs[0],i_1=lp.outputs['Is Camera Ray'])
    return N('MixShader',i_0=k.outputs[0],i_1=sh.outputs[0] if hasattr(sh,'outputs') else sh,i_2=N('Emission',i_Color=c,i_Strength=st).outputs[0])
# ---- man
MUS=('vastus','rectus femoris','gastrocnem','soleus','biceps femoris','sartorius','gluteus maximus','tibialis anterior')
L=man(muscles=MUS)
RIB=['Sixth rib.l','Seventh rib.l','Eighth rib.l','Seventh rib.r']
def ribmid(n):
    v=BN[n];k=np.argmax(abs(v[:,0]));return v[k]
b0=L['bone'];v0=b0.v[:,:3].copy()
def field(pts,v):
    h=np.zeros(len(v),'f4')
    for p,r,a in pts:h=np.maximum(h,a*np.exp(-(np.linalg.norm(v-np.array(p),axis=1)/r)**2))
    return h
SITE=[[(J['shl'],.055,1),(J['shr'],.05,.8),(cen('Calcaneus.l'),.05,.8)],[(ribmid(n),.035,1) for n in RIB],[(cen('Vertebra L1'),.045,1),(cen('Vertebra T12'),.035,.7)]]
H=np.stack([field(q,v0) for q in SITE],1)
SHL,OFL=shatter(L,['Vertebra L1'],12);SHR,OFR=shatter(L,RIB,6,5)
def col(o,h):
    a=o.data.attributes.new('hit','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(h,'f4').ravel())
col(b0.o,H);col(SHL.o,np.tile([0,0,.75],(len(SHL.v),1)));rh=field(SITE[1],SHR.v[:,:3]);col(SHR.o,np.c_[0*rh,rh,0*rh])
# red glow: three switches
bm=b0.o.data.materials[0].node_tree;at=[n for n in bm.nodes if n.type=='ATTRIBUTE'][0];at.attribute_name='hit';mu=[n for n in bm.nodes if n.type=='MATH' and n.inputs[0].is_linked and n.inputs[0].links[0].from_node==at][0]
sep=bm.nodes.new('ShaderNodeSeparateXYZ');bm.links.new(at.outputs['Vector'],sep.inputs[0]);HV=[];acc=None
for i in range(3):
    va=bm.nodes.new('ShaderNodeValue');HV.append(va.outputs[0]);m=bm.nodes.new('ShaderNodeMath');m.operation='MULTIPLY_ADD';bm.links.new(sep.outputs[i],m.inputs[0]);bm.links.new(va.outputs[0],m.inputs[1])
    if acc:bm.links.new(acc,m.inputs[2])
    else:m.inputs[2].default_value=0
    acc=m.outputs[0]
bm.links.new(acc,mu.inputs[0]);[setattr(n.outputs[0],'default_value',1) for n in HURT]
# armature (rest axes = world axes, so euler XYZ equals rot())
ad=bpy.data.armatures.new('rig');AR=bpy.data.objects.new('rig',ad);S.collection.objects.link(AR);bpy.context.view_layer.objects.active=AR;bpy.ops.object.mode_set(mode='EDIT');eb={}
for s in SG:
    e=ad.edit_bones.new(s);e.head=J[s];e.tail=J[s]+np.array([0,.05,0]);e.roll=0;eb[s]=e
    if PA[s]:e.parent=eb[PA[s]]
bpy.ops.object.mode_set(mode='OBJECT')
LAY=[x for x in L.values() if isinstance(x,Skinned)]+[SHL,SHR]
for k in LAY:
    o=k.o;o.data.vertices.foreach_set('co',k.v[:,:3].ravel())
    for i,s in enumerate(SG):
        w=np.round(k.W[:,i],2);nz=np.nonzero(w>.01)[0]
        if not len(nz):continue
        g=o.vertex_groups.new(name=s)
        for val in np.unique(w[nz]):g.add(np.nonzero(w==val)[0].tolist(),float(val),'REPLACE')
    m=o.modifiers.new('arm','ARMATURE');m.object=AR;o.parent=AR;o.modifiers.move(len(o.modifiers)-1,0);o.data.update()
for k,of,am in((SHL,OFL,.020),(SHR,OFR,.012)):
    k.o.shape_key_add(name='Basis');q=k.o.shape_key_add(name='break');q.data.foreach_set('co',(k.v[:,:3]+of*am).astype('f4').ravel());k.sk=q
for p in AR.pose.bones:p.rotation_mode='XYZ'
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
AIRX=60.
def air(u,t,n):
    w=t*{'A1':3.2,'A2':4.0,'A3':4.6}[n];a=.25+.75*min(1,t*2.2)
    return {'pe':(-7+4*math.sin(w*.5),5*math.sin(w*.4),18+10*t),'ab':(5*a,0,0),'ch':(4,0,7*math.sin(w*.7)),'nk':(12,0,0),'hd':(10+6*a,0,6*math.sin(w*.5)),'thl':(-(16+24*math.sin(w))*a,0,5),'thr':(-(16+24*math.sin(w+2.6))*a,0,-5),'shl':((36+18*math.sin(w-1))*a,0,0),'shr':((36+18*math.sin(w+1.6))*a,0,0),'ftl':(30*a,0,0),'ftr':(30*a,0,0),'ual':(-18,-70*a-32*a*math.sin(w*1.2),0),'uar':(-18,74*a+30*a*math.sin(w*1.2+1.4),0),'fal':(-28*a,-16,0),'far':(-28*a,16,0)}
def wat(t,hard):
    c=hard*ss(.0,.55,t)*(1-.45*ss(.9,2.6,t));up=ss(.15,1.3,t);d=.06*math.sin(t*2.1)
    return {'pe':(4*c,2*math.sin(t*1.3)*up,6*math.sin(t*.8)),'thl':(-34*c-4,0,3),'thr':(-26*c-3,0,-3),'shl':(58*c+6,0,0),'shr':(46*c+5,0,0),'ftl':(14-26*c,0,0),'ftr':(16-24*c,0,0),'ab':(13*c,0,0),'ch':(11*c,2*d*20,0),'nk':(20*c+4,0,0),'hd':(14*c,0,0),'ual':(-10,-22-92*up,0),'uar':(-12,22+98*up,0),'fal':(-16-14*up,-12-20*up,0),'far':(-18-14*up,12+22*up,0)}
HARD={'W1':.35,'W2':.75,'W3':1.,'W4':1.};DEP={'W1':2.45,'W2':2.25,'W3':2.15,'W4':2.15}
def wz(n,t):return -DEP[n]*(1-math.exp(-t*{'W1':1.5,'W2':1.25,'W3':1.05,'W4':1.05}[n]))+.02
W4T=1.0
def az(n,t):return {'A1':1.0,'A2':1.9,'A3':1.2}[n]-({'A1':.8,'A2':2.0,'A3':1.5}[n]*t+ {'A1':1.2,'A2':1.0,'A3':.35}[n]*t*t)
for n,(a,b) in F0.items():
    for fr in range(a,b+1):
        t=(fr-a)/FPS;T_=air(0,t,n) if n[0]=='A' else wat(t*.8+(W4T if n=='W4' else 0),HARD[n])
        AR.location=(AIRX,0,az(n,t)) if n[0]=='A' else (0,0,wz(n,t*(.35 if n=='W4' else .8)+(W4T if n=='W4' else 0)));AR.keyframe_insert('location',frame=fr)
        for p in AR.pose.bones:p.rotation_euler=[math.radians(x) for x in T_.get(p.name,(0,0,0))];p.keyframe_insert('rotation_euler',frame=fr)
def hv(i,fn):
    for n,(a,b) in F0.items():
        for fr in range(a,b+1,2) if (b-a)%2==0 else list(range(a,b,2))+[b]:
            HV[i].default_value=fn(n,(fr-a)/FPS);HV[i].keyframe_insert('default_value',frame=fr)
pul=lambda t:.86+.14*math.sin(t*9)
hv(0,lambda n,t:{'W2':.0,'W3':ss(.45,.85,t)*pul(t),'W4':0}.get(n,0));hv(1,lambda n,t:{'W2':ss(.85,1.15,t)*pul(t),'W3':ss(1.3,1.7,t)*pul(t),'W4':.35}.get(n,0));hv(2,lambda n,t:{'W3':ss(2.0,2.4,t)*pul(t),'W4':(.12+.88*ss(.75,1.0,t))*pul(t)}.get(n,0))
def sk(q,fn):
    for n,(a,b) in F0.items():
        for fr in range(a,b+1):q.value=fn(n,(fr-a)/FPS);q.keyframe_insert('value',frame=fr)
eo=lambda a,b,t:1-(1-min(1,max(0,(t-a)/(b-a))))**3
sk(SHL.sk,lambda n,t:{'W3':.35*eo(2.0,2.4,t),'W4':eo(.75,1.5,t)}.get(n,0));sk(SHR.sk,lambda n,t:{'W2':.9*eo(.85,1.3,t),'W3':.9*eo(1.3,1.7,t),'W4':.9}.get(n,0))
# ---- stages
src=open('/home/claude/real/uw.py').read()
def part(s,a,b):i=s.index(a);return s[i:s.index(b,i)]
before=set(bpy.data.objects);exec(part(src,'def tile(N,t):','# water surface'));exec(part(src,'from scipy.ndimage','TT=float').replace('from scipy.ndimage import gaussian_filter as gf',''))
WM=mat('water',lambda N,t:fog(N,t,N('BsdfGlass',i_Color=(.85,.97,1,1),i_Roughness=0.,i_IOR=1.33),.05))
def expr_group(name):
    g=bpy.data.node_groups.new(name,'GeometryNodeTree');g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry');i=g.nodes.new('NodeGroupInput');o=g.nodes.new('NodeGroupOutput')
    class E:
        def __init__(s,k):s.k=k
        def op(s,o_,q,r=False,w=None):
            m=g.nodes.new('ShaderNodeMath');m.operation=o_
            for j,x in enumerate(([q,s] if r else [s,q]) if q is not None else [s]):
                if isinstance(x,E):g.links.new(x.k,m.inputs[j])
                else:m.inputs[j].default_value=x
            return E(m.outputs[0])
        __add__=lambda s,q:s.op('ADD',q);__radd__=__add__;__mul__=lambda s,q:s.op('MULTIPLY',q);__rmul__=__mul__;__sub__=lambda s,q:s.op('SUBTRACT',q);__rsub__=lambda s,q:s.op('SUBTRACT',q,True);__truediv__=lambda s,q:s.op('DIVIDE',q);__rtruediv__=lambda s,q:s.op('DIVIDE',q,True);__neg__=lambda s:s*-1.
        sin=lambda s:s.op('SINE',None);exp=lambda s:s.op('EXPONENT',None);sqrt=lambda s:s.op('SQRT',None);mx=lambda s,q:s.op('MAXIMUM',q);mn=lambda s,q:s.op('MINIMUM',q)
    def attr(n,t='FLOAT'):
        a=g.nodes.new('GeometryNodeInputNamedAttribute');a.data_type=t;a.inputs[0].default_value=n
        if t=='FLOAT':return E(a.outputs[0])
        q=g.nodes.new('ShaderNodeSeparateXYZ');g.links.new(a.outputs[0],q.inputs[0]);return[E(x) for x in q.outputs]
    def xyz(a,b,c):
        q=g.nodes.new('ShaderNodeCombineXYZ')
        for j,x in enumerate((a,b,c)):
            if isinstance(x,E):g.links.new(x.k,q.inputs[j])
            else:q.inputs[j].default_value=x
        return q.outputs[0]
    return g,i,o,E,attr,xyz
TV=[] # per-tree slow-motion clock (value node)
def clock(g,E):v=g.nodes.new('ShaderNodeValue');TV.append(v.outputs[0]);return E(v.outputs[0])
sf=grid(560,600,-X,X,Y0,Y1,lambda x,y:0*x,WM,'surf');g,i,o,E,attr,xyz=expr_group('waves');t=clock(g,E);pn=g.nodes.new('GeometryNodeInputPosition');sp=g.nodes.new('ShaderNodeSeparateXYZ');g.links.new(pn.outputs[0],sp.inputs[0]);px,py=E(sp.outputs[0]),E(sp.outputs[1]);z=None
for k,(a,l,d) in enumerate([(.016,1.3,.3),(.012,.8,1.9),(.009,.5,4.1),(.006,.33,2.6),(.004,.21,5.5)]):
    q=((px*(math.cos(d)*6.283/l)+py*(math.sin(d)*6.283/l))+k*2.+t*(2.4/math.sqrt(l))).sin()*a;z=q if z is None else z+q
r=(px*px+py*py+.0001).sqrt();R0=t*.62+.18;amp=(t*-.55).exp()*.20*(t*5.).mn(1.);q=(r-R0)/.13;z=z+(q*q*-1.).exp()*amp;q=(r-R0*.55)/.10;z=z-(q*q*-1.).exp()*amp*.55;q=r/.24;z=z-(q*q*-1.).exp()*((t*-1.2).exp()*.45*(t*6.).mn(1.))
sq=g.nodes.new('GeometryNodeSetPosition');g.links.new(i.outputs[0],sq.inputs[0]);g.links.new(xyz(px,py,z),sq.inputs['Position']);g.links.new(sq.outputs[0],o.inputs[0]);m=sf.modifiers.new('w','NODES');m.node_group=g;sf.visible_shadow=False;sf.visible_diffuse=False
# lights
exec(part(src,'def light(kind','for o in bpy.data.objects:'))
W_=[light('SPOT',(-3,-4,13),(0,.8,-2.5),7500,(1,.96,.86),.02,True,75),light('AREA',(2.6,-3.0,-1.),(0,0,-1.),70,(.55,.85,1),1.6),light('AREA',(-2.4,2.6,-.8),(0,0,-1.),190,(.45,.85,1),1.2)]
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree;e=n.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load('/home/claude/real/kloofendal_48d_partly_cloudy_puresky.hdr');mp=n.nodes.new('ShaderNodeMapping');tc=n.nodes.new('ShaderNodeTexCoord');n.links.new(tc.outputs['Generated'],mp.inputs[0]);mp.inputs['Rotation'].default_value=(0,0,math.radians(200));n.links.new(mp.outputs[0],e.inputs[0]);n.links.new(e.outputs[0],n.nodes['Background'].inputs[0])
bg=n.nodes['Background'].inputs[1];pershot(bg,'default_value',lambda n:.32 if WET(n) else 1.)
l=bpy.data.lights.new('s','SUN');l.angle=.01;l.color=(1,.95,.86);o=bpy.data.objects.new('s',l);o.rotation_euler=(Vector((.55,.75,-.62))).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);pershot(l,'energy',lambda n:0. if WET(n) else 4.2)
# bubbles
exec(part(src,'def bub(N,t):','def points('));ic.location=(0,0,-50)
def bubbles(name,shot,n,hard,seed,cut=None):
    Q=np.random.default_rng(seed);h=Q.random(n)**.75;dp=DEP[shot];z1=-dp*.98*h-.02;an=Q.random(n)*6.283;rr=.10+.10*Q.random(n);P=np.c_[rr*np.cos(an),rr*np.sin(an),z1+.10*Q.random(n)]
    k={'W1':1.5,'W2':1.25}.get(shot,1.05);tb=-np.log(np.maximum(1-(-z1)/(dp*1.0),.03))/k+Q.random(n)**2*.5
    sp=(.25+.75*Q.random(n))*hard;V=np.c_[np.cos(an)*sp*(.35+.6*(1-h)),np.sin(an)*sp*(.35+.6*(1-h)),Q.normal(-.15,.35,n)*hard];rb=(.0011+.0085*Q.random(n)**7+.0016*Q.random(n)**2)
    me=bpy.data.meshes.new(name);me.from_pydata(P.tolist(),[],[])
    for nm,ty,d in(('v','FLOAT_VECTOR',V),('rad','FLOAT',rb),('tb','FLOAT',tb),('ph','FLOAT',Q.random(n)*6.28)):me.attributes.new(nm,ty,'POINT').data.foreach_set('vector' if 'VEC' in ty else 'value',np.asarray(d,'f4').ravel())
    ob=bpy.data.objects.new(name,me);S.collection.objects.link(ob);g,i,o,E,attr,xyz=expr_group(name);t=clock(g,E);pn=g.nodes.new('GeometryNodeInputPosition');sp_=g.nodes.new('ShaderNodeSeparateXYZ');g.links.new(pn.outputs[0],sp_.inputs[0]);p=[E(x) for x in sp_.outputs];v=attr('v','FLOAT_VECTOR');rd=attr('rad');a=(t-attr('tb')).mx(0.);ph=attr('ph');e_=(1.-(a*-2.2).exp())/2.2
    wob=rd*3.;x=p[0]+v[0]*e_+(a*7.+ph).sin()*wob;y=p[1]+v[1]*e_+(a*6.+ph*2.).sin()*wob;zz=(p[2]+v[2]*e_+a*(rd*18.+.05)).mn(-.02)
    s=g.nodes.new('GeometryNodeSetPosition');g.links.new(i.outputs[0],s.inputs[0]);g.links.new(xyz(x,y,zz),s.inputs['Position']);q=g.nodes.new('GeometryNodeInstanceOnPoints');g.links.new(s.outputs[0],q.inputs['Points']);oi=g.nodes.new('GeometryNodeObjectInfo');oi.inputs[0].default_value=ic;g.links.new(oi.outputs['Geometry'],q.inputs['Instance']);g.links.new((rd*(a*9.).mn(1.)).k,q.inputs['Scale']);g.links.new(q.outputs[0],o.inputs[0]);ob.modifiers.new('g','NODES').node_group=g;pershot(ob,'hide_render',lambda n:n!=shot);return ob
bubbles('b1','W1',16000,.55,1);bubbles('b2','W2',26000,.9,2);bubbles('b3','W3',34000,1.25,3);bubbles('b4','W4',9000,1.0,4)
for v in TV:
    for n,(a,b) in F0.items():
        for fr in(a,b):v.default_value=((fr-a)/FPS*(.35 if n=='W4' else .8)+(W4T if n=='W4' else 0)) if WET(n) else 0;v.keyframe_insert('default_value',frame=fr)
for v in UWV:pershot(v,'default_value',lambda n:float(WET(n)))
pool=[o for o in set(bpy.data.objects)-before if o.type in('MESH',) and o.name[:2]!='b' and not o.name.startswith('b') and o!=ic]+W_
# air stage
b2=set(bpy.data.objects);asrc=open('/home/claude/real/air.py').read();exec(part(asrc,'def con(N,t):','TX,TY='))
def tower(x0,zs):
    TX,TY=x0+2.6,2.4;box(1.1,1.6,90,TX+1.2,TY+1.2,-8,CM,.05)
    for z in zs:
        box(2.6,6.2,.28,TX,TY-1.2,z,CM)
        for s in(-1.2,1.2):
            for h in(.55,1.05):rod((TX+s,TY-4.0,z+.14+h),(TX+s,TY+1.8,z+.14+h),.022,ST)
            for y in(-4,-2.5,-1,.5,1.8):rod((TX+s,TY+y,z+.14),(TX+s,TY+y,z+1.2),.02,ST)
tower(AIRX,[-31+5.2*k for k in range(13)])
for o in set(bpy.data.objects)-b2:pershot(o,'hide_render',lambda n:WET(n))
for o in pool:pershot(o,'hide_render',lambda n:not WET(n))
# ---- cameras (one per shot, bound by markers)
TG=lambda n,t:az(n,t) if n[0]=='A' else 0
def cams(n,fn):
    c=bpy.data.objects.new('cam_'+n,bpy.data.cameras.new('cam_'+n));S.collection.objects.link(c);S.camera=c;a,b=F0[n]
    for fr in range(a,b+1):
        loc,to,lens,dof,fst,roll=fn((fr-a)/FPS,(fr-a)/(b-a));cam(loc,to,lens,dof,fst,roll);c.keyframe_insert('location',frame=fr);c.keyframe_insert('rotation_euler',frame=fr);c.data.keyframe_insert('lens',frame=fr);c.data.dof.keyframe_insert('focus_distance',frame=fr)
    m=S.timeline_markers.new(n,frame=a);m.camera=c
A_=AIRX
cams('A1',lambda t,u:((A_-.9,-3.1,-.7+.3*u),(A_+.25,0,1.0+az('A1',t)*.75),29,3.4,4,-7+3*u))
cams('A2',lambda t,u:((A_-1.3+.5*u,-2.9,1.9+az('A2',t)*.55),(A_+.2,0,1.0+az('A2',t)*.95),27,3.3,4,6-8*u))
cams('A3',lambda t,u:((A_-.4-.9*u,-2.3-.5*u,3.0+az('A3',t)-.9*u),(A_+.10,0,.95+az('A3',t)),25,2.9,4,-10+22*u))
mid=lambda n,t:wz(n,t*.8)+.98
cams('W1',lambda t,u:((.9-.3*u,-3.4,-1.45),(0,0,-.75+.45*(mid('W1',t)-(-.7))*.6),42,3.5,2.8,2))
cams('W2',lambda t,u:((-1.0+.5*u,-3.1+.9*u,-1.25),(.02,0,-.62+(mid('W2',t)+.9)*.45+.16*u),43+5*u,3.2-.9*u,2.8,-3))
cams('W3',lambda t,u:((1.1-1.5*u,-3.3+.5*u,-1.5+.25*u),(0,0,-.70+(mid('W3',t)+.8)*.5),43,3.4-.5*u,2.8,3-5*u))
L1=cen('Vertebra L1')
def w4(t,u):
    zc=L1[2]+wz('W4',t*.35+W4T)-.01;an=math.radians(122+26*u);d=1.02-.30*ss(0,1,u);return ((d*math.cos(an)*.95,d*math.sin(an),zc+.10),(0,.03,zc),60,d-.02,2.8,2)
cams('W4',w4)
lin();S.frame_set(1)
for im in bpy.data.images:
    if im.filepath:im.pack()
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/real/film.blend',compress=True);print('## saved',S.frame_end)
