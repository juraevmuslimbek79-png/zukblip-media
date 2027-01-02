import sys;sys.path.insert(0,'/home/claude/real')
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from body import *
from mathutils import Vector,Matrix
S=bpy.context.scene;R=np.random.default_rng(5)
def mat(n,build):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial')
    def N(k,**a):
        x=t.nodes.new('ShaderNode'+k)
        for q,v in a.items():
            if q.startswith('i_'):
                q=q[2:].replace('_',' ');s=x.inputs[int(q)] if q.isdigit() else x.inputs[q]
                if hasattr(v,'bl_idname') or isinstance(v,bpy.types.NodeSocket):t.links.new(v,s)
                else:s.default_value=v
            else:setattr(x,q,v)
        return x
    r=build(N,t);t.links.new(r.outputs[0] if hasattr(r,'outputs') else r,o.inputs['Surface']);return m
def ramp(N,f,*st):
    r=N('ValToRGB',i_Fac=f);e=r.color_ramp.elements
    while len(e)<len(st):e.new(.5)
    for q,(p,c) in zip(e,st):q.position=p;q.color=(*c,1) if len(c)==3 else c
    return r.outputs[0]
DEEP=(.002,.055,.115,1)
def fog(N,t,sh,d=.085,c=DEEP,st=1.0): # underwater haze by distance from the camera (camera rays only)
    lp=N('LightPath');e=N('Math',operation='MULTIPLY',i_0=lp.outputs['Ray Length'],i_1=-d);x=N('Math',operation='EXPONENT',i_0=e.outputs[0]);f=N('Math',operation='SUBTRACT',i_0=1.,i_1=x.outputs[0]);k=N('Math',operation='MULTIPLY',i_0=f.outputs[0],i_1=lp.outputs['Is Camera Ray'])
    return N('MixShader',i_0=k.outputs[0],i_1=sh.outputs[0] if hasattr(sh,'outputs') else sh,i_2=N('Emission',i_Color=c,i_Strength=st).outputs[0])
HURT=[] # value nodes [(name,node)]
def bonemat(name,pts,uw=True):
    def b(N,t):
        g=N('TexCoord');n=N('TexNoise',i_Vector=g.outputs['Object'],i_Scale=55.,i_Detail=8.);c=ramp(N,n.outputs[0],(.3,(.62,.50,.34)),(.7,(.90,.83,.70)))
        at=N('Attribute',attribute_name='hurt');am=N('Value');am.outputs[0].default_value=1;HURT.append(am);k=N('Math',operation='MULTIPLY',i_0=at.outputs['Fac'],i_1=am.outputs[0]);cc=N('MixRGB',i_Fac=N('Math',operation='MULTIPLY',i_0=k.outputs[0],i_1=3.,use_clamp=True).outputs[0],i_Color1=c,i_Color2=(.42,.003,.0,1))
        bp=N('Bump',i_Strength=.25,i_Distance=.002,i_Height=n.outputs[0]);p=N('BsdfPrincipled',i_Base_Color=cc.outputs[0],i_Roughness=.38,i_Normal=bp.outputs[0]);p.inputs['Subsurface Weight'].default_value=.0
        k4=N('Math',operation='MULTIPLY',i_0=k.outputs[0],i_1=3.5,use_clamp=True);em=N('MixRGB',i_Fac=k4.outputs[0],i_Color1=(.55,.62,.60,1),i_Color2=(1.,.004,.0,1));p.inputs['Emission Color'].default_value=(0,0,0,1);t.links.new(em.outputs[0],p.inputs['Emission Color']);k2=N('Math',operation='POWER',i_0=k.outputs[0],i_1=1.6);s=N('Math',operation='MULTIPLY_ADD',i_0=k2.outputs[0],i_1=1.5,i_2=.06);t.links.new(s.outputs[0],p.inputs['Emission Strength'])
        return fog(N,t,p) if uw else p
    return mat(name,b)
def skinmat(name='skin',tint=(.45,.80,1.),op=.9,uw=True):
    def b(N,t):
        lw=N('LayerWeight',i_Blend=.42);f=N('Math',operation='POWER',i_0=lw.outputs['Facing'],i_1=1.9);f=N('Math',operation='MULTIPLY_ADD',i_0=f.outputs[0],i_1=op*.80,i_2=.055);geo=N('NewGeometry');bf=N('Math',operation='SUBTRACT',i_0=1.,i_1=geo.outputs['Backfacing']);f=N('Math',operation='MULTIPLY',i_0=f.outputs[0],i_1=bf.outputs[0])
        g=N('BsdfGlossy',i_Color=(.8,.92,1,1),i_Roughness=.16);e=N('Emission',i_Color=(*tint,1),i_Strength=.42);a=N('AddShader',i_0=g.outputs[0],i_1=e.outputs[0]);return N('MixShader',i_0=f.outputs[0],i_1=N('BsdfTransparent',i_Color=(.96,.985,1,1)).outputs[0],i_2=a.outputs[0])
    return mat(name,b)
def orgmat(name,c,op=.55,em=.15):
    def b(N,t):
        n=N('TexNoise',i_Scale=70.,i_Detail=5.);p=N('BsdfPrincipled',i_Base_Color=(*c,1),i_Roughness=.35,i_Normal=N('Bump',i_Strength=.3,i_Distance=.003,i_Height=n.outputs[0]).outputs[0]);p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=em
        lw=N('LayerWeight',i_Blend=.4);f=N('Math',operation='MULTIPLY_ADD',i_0=lw.outputs['Facing'],i_1=1-op,i_2=op);return N('MixShader',i_0=f.outputs[0],i_1=N('BsdfTransparent').outputs[0],i_2=p.outputs[0])
    return mat(name,b)
SK=None
def man(uw=True,muscles=()):
    """returns dict of Skinned layers"""
    L={};import os
    c='/home/claude/real/an/sk.pkl'
    if os.path.exists(c):v,f,W=pickle.load(open(c,'rb'))
    else:
        v,f=cat([(v,f) for n,v,f in D['skin'] if 'urogenital' not in n.lower()]);v=v.copy();k=abs(v[:,0])<.007;v[k,0]=0;v,f=weld(v,f,.0016);W=weights(v,f,14);pickle.dump((v,f,W),open(c,'wb'))
    L['skin']=Skinned('skin',v,f,W,skinmat(uw=uw));L['skin'].o.modifiers.new('s','SUBSURF').render_levels=1
    # trunks: copy of the hip skin pushed out
    v2,f2=cat([(v,f) for n,v,f in D['skin']]);v2=v2.copy();k=abs(v2[:,0])<.007;v2[k,0]=0;v2,f2=weld(v2,f2,.0016);W2=weights(v2,f2,14)
    import bmesh,scipy.sparse as sp,scipy.sparse.csgraph as cg
    kp=(v2[:,2]>.66)&(v2[:,2]<.975)&(abs(v2[:,0])<.19)
    ed=np.array([(a,b) for q in f2 if all(kp[i] for i in q) for a,b in zip(q,q[1:]+q[:1])]);nc,lb=cg.connected_components(sp.coo_matrix((np.ones(len(ed)),(ed[:,0],ed[:,1])),(len(v2),len(v2))));kp&=lb==np.bincount(lb[kp]).argmax()
    # smooth cloth shape: shrink-wrapped tube rings for both legs and hips
    P=v2[kp];tv=[];tf=[];n=40
    def ring(pt,c,z,ease):
        an=np.linspace(0,2*np.pi,n,endpoint=False);d=pt[:,:2]-c;ang=np.arctan2(d[:,1],d[:,0]);rad=np.hypot(d[:,0],d[:,1]);o=[]
        for a in an:
            w_=np.abs((ang-a+np.pi)%(2*np.pi)-np.pi)<.22;o.append(np.percentile(rad[w_],92) if w_.any() else np.nan)
        o=np.array(o);ok=~np.isnan(o);o=np.interp(np.arange(n),np.arange(n)[ok],o[ok],period=n);o=(np.roll(o,1)+2*o+np.roll(o,-1))/4;o=o+ease;return [(c[0]+r*np.cos(a),c[1]+r*np.sin(a),z) for r,a in zip(o,an)]
    def tube(zs,sel,cf,ez):
        b0=len(tv)
        for z in zs:
            k=sel(P)&(abs(P[:,2]-z)<.014);tv.extend(ring(P[k],cf(z,P[k]),z,ez(z)))
        for i in range(len(zs)-1):
            for j in range(n):a=b0+i*n+j;b=b0+i*n+(j+1)%n;tf.append((a,b,b+n,a+n))
    tube(np.linspace(.97,.80,12),lambda p:np.ones(len(p),bool),lambda z,p:np.array([0,(p[:,1].min()+p[:,1].max())/2]),lambda z:.006+.03*max(0,.84-z))
    for sg in(1,-1):tube(np.linspace(.835,.685,10),lambda p:p[:,0]*sg>-.002,lambda z,p:np.array([(p[:,0].min()+p[:,0].max())/2,(p[:,1].min()+p[:,1].max())/2]),lambda z:.006+.10*max(0,.80-z))
    tv=np.array(tv,'f4');tW=np.zeros((len(tv),len(SG)),'f4');dd,ii=cKDTree(P).query(tv,k=12);ww=1/(dd+.01);ww/=ww.sum(1,keepdims=True);tW=(W2[kp][ii]*ww[...,None]).sum(1)
    def tb(N,t):
        g=N('TexCoord');w=N('TexWave',i_Vector=g.outputs['Object'],i_Scale=420.);p=N('BsdfPrincipled',i_Base_Color=(.85,.13,.02,1),i_Roughness=.65,i_Normal=N('Bump',i_Strength=.15,i_Distance=.0006,i_Height=w.outputs[0]).outputs[0]);lw=N('LayerWeight',i_Blend=.5);f=N('Math',operation='MULTIPLY_ADD',i_0=lw.outputs['Facing'],i_1=.45,i_2=.30);return N('MixShader',i_0=f.outputs[0],i_1=N('BsdfTransparent',i_Color=(1,.80,.70,1)).outputs[0],i_2=p.outputs[0])
    L['trunks']=Skinned('trunks',tv,tf,tW,mat('trunks',tb));m=L['trunks'].o.modifiers;m.new('b','SUBSURF').render_levels=1
    v,f=cat([(v,f) for n,v,f,s in BL if not n.startswith(('Upper alar','Major alar'))]);W=np.zeros((len(v),len(SG)),'f4');W[np.arange(len(v)),np.concatenate([np.full(len(v_),IX[s]) for n,v_,f_,s in BL if not n.startswith(('Upper alar','Major alar'))])]=1
    L['bone']=Skinned('bone',v,f,W,bonemat('bone',None,uw));L['bone'].o.data.attributes.new('hurt','FLOAT','POINT');L['parts']=[];i=0
    for n,v_,f_,s in BL:
        if n.startswith(('Upper alar','Major alar')):continue
        L['parts'].append((n,i,i+len(v_)));i+=len(v_)
    ds=[(v,f) for n,v,f in D['joint'] if n.startswith('Intervertebral disc') or 'eniscus' in n];v,f=cat(ds);L['disc']=Skinned('disc',v,f,weights(v,f,2),orgmat('disc',(.35,.55,.62),.9,.1))
    for nm,ks,c,o in(('lung',('lobe of',),(.95,.42,.38),.38),('heart',('ventricle','atrium','Pulmonary trunk'),(.75,.03,.03),.9),('liver',('Liver',),(.36,.07,.04),.5),('guts',('Stomach','colon','Duodenum'),(.75,.38,.28),.30)):
        q=[(v,f) for k in('vis','car') for n,v,f in D[k] if any(a in n for a in ks) and 'muscle' not in n and 'leaflet' not in n and (nm!='liver' or n=='Liver')]
        if q:v,f=cat(q);L[nm]=Skinned(nm,v,f,weights(v,f,4),orgmat(nm,c,o))
    if muscles:
        q=[(v,f) for n,v,f in D['mus'] if any(a.lower() in n.lower() for a in muscles) and 'bursa' not in n.lower()];v,f=cat(q);L['mus']=Skinned('mus',v,f,weights(v,f,4),orgmat('mus',(.70,.07,.05),.35,.10))
    return L
def put(L,T):
    for k,s in L.items():
        if isinstance(s,Skinned):s.put(T)
def hurt(L,pts): # pts: [(xyz rest position, radius, strength)]
    v=L['bone'].v[:,:3];h=np.zeros(len(v),'f4')
    for p,r,a in pts:h=np.maximum(h,a*np.exp(-(np.linalg.norm(v-np.array(p),axis=1)/r)**2))
    L['bone'].o.data.attributes['hurt'].data.foreach_set('value',h)
def cam(loc,to,lens,dof=None,f=2.8,roll=0):
    c=S.camera or bpy.data.objects.new('cam',bpy.data.cameras.new('cam'))
    if not S.camera:S.collection.objects.link(c);S.camera=c
    c.location=loc;c.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.rotation_euler.rotate_axis('Z',math.radians(roll));c.data.lens=lens;c.data.sensor_fit='VERTICAL';c.data.sensor_height=36;c.data.clip_end=5000
    c.data.dof.use_dof=dof is not None
    if dof:c.data.dof.focus_distance=dof;c.data.dof.aperture_fstop=f
    return c
def setup(w=1080,spp=48):
    S.render.engine='CYCLES';y=S.cycles;y.samples=spp;y.use_denoising=True;y.use_adaptive_sampling=True;y.adaptive_threshold=.03;y.max_bounces=7;y.diffuse_bounces=2;y.glossy_bounces=3;y.transmission_bounces=5;y.transparent_max_bounces=28;y.caustics_reflective=y.caustics_refractive=False;y.sample_clamp_indirect=4;S.render.use_persistent_data=True
    S.render.resolution_x=w;S.render.resolution_y=w*16//9;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'

def shatter(L,names,nc=9,seed=3): # real broken pieces: returns Skinned + per-vertex unit offsets
    Q=np.random.default_rng(seed);V=[];F=[];O=[];Wt=[];H=[];n=0;b=L['bone']
    for nm,i,j in L['parts']:
        if nm not in names:continue
        v=b.v[i:j,:3].copy();f=[x for x in BL if x[0]==nm][0][2];c=(v.min(0)+v.max(0))/2;sd=v[Q.choice(len(v),nc,replace=False)];fc=np.array([v[list(q)].mean(0) for q in f])
        cl=np.argmin(((fc[:,None]-sd[None])**2).sum(2)+Q.normal(0,2e-5,(len(f),nc)),1)
        for k in range(nc):
            fs=[q for q,a in zip(f,cl) if a==k]
            if not fs:continue
            u=sorted({a for q in fs for a in q});ix={a:n+m for m,a in enumerate(u)};V.append(v[u]);F+=[tuple(ix[a] for a in q) for q in fs];d=sd[k]-c;d=d/(np.linalg.norm(d)+1e-6)*Q.uniform(.5,1.4)+Q.normal(0,.25,3);O.append(np.tile(d,(len(u),1)));Wt.append(b.W[i:j][u]);n+=len(u)
        b.v[i:j,:3]=c
    v=np.concatenate(V).astype('f4');s=Skinned('shards',v,F,np.concatenate(Wt),b.o.data.materials[0]);m=s.o.modifiers.new('s','SOLIDIFY');m.thickness=.0035;m.offset=-1;a=s.o.data.attributes.new('hurt','FLOAT','POINT');a.data.foreach_set('value',np.full(len(v),.62,'f4'));return s,np.concatenate(O).astype('f4')
