import sys; exec(open('/home/claude/jobs2/lib3.py').read())
import numpy as np
PPU=250; rs=np.random.default_rng(3)
def setup(cz=0,wu=4.2,hu=4.2):
    S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.render.film_transparent=True; S.render.resolution_x=int(wu*PPU); S.render.resolution_y=int(hu*PPU); S.render.resolution_percentage=int(100*Q); S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'; S.view_settings.exposure=-0.15; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.use_persistent_data=True
    if not S.camera:
        cd=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',cd); COL.objects.link(C); S.camera=C; cd.type='ORTHO'
        W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(0.75,0.82,0.95,1); W.node_tree.nodes['Background'].inputs[1].default_value=0.45
        for loc,size,en,col in (((6,-4.5,5.5),2.5,900,(1,0.9,0.78)),((5,5,1.5),4,170,(0.8,0.88,1)),((-4,4,5),2,700,(1,0.93,0.85)),((-4,-5,3),2,380,(0.8,0.9,1))):
            l=bpy.data.lights.new('a','AREA'); l.energy=en; l.color=col; l.size=size; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector((0,0,0.3))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); COL.objects.link(o)
    C=S.camera; C.data.ortho_scale=max(wu,hu); C.location=(12,0,cz+0.5); C.rotation_euler=(Vector((0,0,cz))-C.location).to_track_quat('-Z','Y').to_euler()
FURM=bpy.data.materials.new('furm'); FURM.use_nodes=True; nt=FURM.node_tree; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='col'; b=nt.nodes['Principled BSDF']; nt.links.new(at.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=0.55; b.inputs['Specular IOR Level'].default_value=0.35
def surf(o):
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); me=o.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); Nn=np.empty(len(me.vertices)*3); me.vertices.foreach_get('normal',Nn); Nn=Nn.reshape(-1,3); T=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',T); return V,Nn,T.reshape(-1,3)
class _RS: # noise-free colour evaluation
    def random(s,n): return np.full(n,0.5)
    def uniform(s,a,b,n=None): return np.full(n,(a+b)/2) if n is not None else (a+b)/2
    def normal(s,a,b,n): return np.full(n,float(a))
_rs=rs
def fur(o,n,comb,length,color,p=None,keep=None,rad=0,lift=0.55,messy=0.2,tufts=None,faces=2600,cut=False):
    global rs
    for nm_ in ('fd','wn'):
        if o.modifiers.get(nm_): o.modifiers.remove(o.modifiers[nm_])
    md=o.modifiers.new('dc','DECIMATE'); dg=bpy.context.evaluated_depsgraph_get(); dg.update(); nf=len(o.evaluated_get(dg).data.polygons); md.ratio=min(1,faces/max(1,nf)); sb=o.modifiers.new('sb','SUBSURF'); sb.subdivision_type='SIMPLE'; sb.levels=sb.render_levels=2
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); Nn=np.empty(len(me.vertices)*3); me.vertices.foreach_get('normal',Nn); Nn=Nn.reshape(-1,3)
    rs=_RS(); col=np.clip(color(V),0,1); rs=_rs; me.polygons.foreach_set('use_smooth',[False]*len(me.polygons)); me.materials.clear(); me.materials.append(FURM); a=me.color_attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([col,np.ones((len(V),1))],1).astype(np.float32).ravel())
    ob=bpy.data.objects.new('fm',me); COL.objects.link(ob); ob.parent=o.parent; ob.matrix_basis=o.matrix_basis; o.hide_render=True
    if cut:
        kk=keep(V); bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.where(~kk)[0]],context='VERTS'); bm.to_mesh(me); bm.free()
    k=tufts if tufts is not None else 0
    if k:
        I=_rs.integers(0,len(V),k*14); P,M=V[I],Nn[I]
        if keep is not None: q=keep(P); P,M=P[q],M[q]
        P,M=P[:k],M[:k]; D=comb(P); D=D-(D*M).sum(1,keepdims=True)*M; D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-6; L=length(P)*_rs.uniform(0.9,1.7,len(P)); rs=_RS(); c=np.clip(color(P),0,1); rs=_rs; c=c*_rs.uniform(0.85,1.12,(len(P),1)); VV=[];FF=[];CC=[]
        for q in range(len(P)):
            sd=np.cross(D[q],M[q]); w=L[q]*0.24+0.012; tip=P[q]+D[q]*L[q]*0.92+M[q]*L[q]*lift*0.55; mid=P[q]+D[q]*L[q]*0.35+M[q]*(L[q]*0.20+w*0.5); b_=len(VV); VV+=[P[q]-sd*w-M[q]*0.02,P[q]+sd*w-M[q]*0.02,mid,tip]; FF+=[(b_,b_+3,b_+2),(b_+1,b_+2,b_+3),(b_,b_+2,b_+1),(b_,b_+1,b_+3)]; CC+=[c[q]]*3+[np.clip(c[q]*1.15,0,1)]
        m2=bpy.data.meshes.new('tf'); m2.from_pydata([tuple(v) for v in VV],[],FF); m2.materials.append(FURM); a=m2.color_attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([np.array(CC),np.ones((len(CC),1))],1).astype(np.float32).ravel()); o2=bpy.data.objects.new('tf',m2); COL.objects.link(o2); o2.parent=o.parent; o2.matrix_basis=o.matrix_basis
    return ob
bez=lambda q:[tuple((1-u)**2*q[0][i]+2*u*(1-u)*q[1][i]+u*u*q[2][i] for i in range(3)) for u in [k/9 for k in range(10)]]
g=lambda d,s:np.exp(-(d/s)**2)
PAL={'rac':dict(base=(0.33,0.185,0.10),lite=(0.90,0.76,0.56),dark=(0.028,0.020,0.030)),'king':dict(base=(0.62,0.20,0.045),lite=(0.95,0.74,0.46),dark=(0.13,0.035,0.02))}
def headcol(pal):
    A=PAL[pal]; base,lite,dark=[np.array(A[k]) for k in ('base','lite','dark')]
    def f(P):
        x,y,z=P[:,0],np.abs(P[:,1]),P[:,2]; n=len(P); s=rs.random(n)
        c=np.where((s<0.16)[:,None],lite*0.75,base*rs.uniform(0.55,1.25,n)[:,None]); c=np.where((s>0.88)[:,None],dark,c)
        def mixin(c,w,t): w=np.clip(w*1.6+rs.normal(0,0.10,n),0,1)[:,None]; return c*(1-w)+t*w
        c=mixin(c,g(z-0.40-0.0*y,0.13)*g(y-0.50,0.42)*(x>0.0),lite)       # brows
        c=mixin(c,((x>0.62)&(z<0.05))*g(y-0.30,0.30)*0.9,lite)           # muzzle sides
        c=mixin(c,((x>0.1)&(z<-0.42))*0.9,lite)                             # chin
        m=(((y-0.42)*0.86+(z-0.05)*0.5)/0.47)**2+((-(y-0.42)*0.5+(z-0.05)*0.86+0.06*0)/0.255)**2; m2=((y-0.72)/0.32)**2+((z+0.22)/0.21)**2
        c=mixin(c,(np.minimum(m,m2)<1)*(x>-0.05)*0.9,dark*rs.uniform(0.7,1.8,n)[:,None])  # mask
        c=mixin(c,g(y,0.085)*(x>0.45)*(z>-0.25)*0.75,dark*2)               # nose stripe
        c=mixin(c,g(z+0.42,0.16)*g(y-0.95,0.25)*0.7,lite); return c
    return f
def make_head(pal='rac',opn=0.0,lid=0.0,tilt=0.0,low=0.0,gz=(0,0),es=1.0,yaw=0.30,pitch=0.0,n=1.0,tg=0):
    H0=emp((0,0,0),(0,pitch,yaw)); 
    hd=fuse([ball((0.92,0.98,0.86),(0,0,0.08)),ball((0.60,0.52,0.50),(0.12,0.56,-0.26)),ball((0.60,0.52,0.50),(0.12,-0.56,-0.26)),ball((0.62,0.40,0.31),(0.72,0,-0.22)),ball((0.34,0.27,0.215),(1.17,0,-0.23)),ball((0.24,0.17,0.20),(1.12,0.15,-0.30)),ball((0.24,0.17,0.20),(1.12,-0.15,-0.30))],0.035,DARK,H0,8)
    nose=np.array([1.5,0,-0.15]); comb=lambda P:(P-nose)/np.linalg.norm(P-nose,axis=1,keepdims=True)+np.array([0,0,-0.15]); ey=lambda P:np.minimum(*[np.linalg.norm(P-np.array([0.80,s*0.37,0.09]),axis=1) for s in (-1,1)])
    ln=lambda P:0.055+0.26*np.clip((1.15-P[:,0])/1.3,0,1)+0.12*g(np.abs(P[:,1])-0.95,0.3)*(P[:,2]<0.1)
    hc=headcol(pal); fur(hd,0,comb,ln,hc,H0,keep=lambda P:(ey(P)>0.40*es)&(P[:,0]<0.55)&((np.abs(P[:,1])>0.62)|(P[:,2]>0.72)),tufts=70,faces=2200)
    for s in (-1,1): # ears
        E=emp((-0.12,s*0.70,0.74),(s*-0.50,0.10,s*0.25),1,H0); er=fuse([ball((0.13,0.34,0.40),(0,0,0.12)),ball((0.17,0.36,0.25),(0,0,-0.12))],0.03,DARK,E,4)
        def ecol(P): c=np.tile(np.array(PAL[pal]['base'])*0.8,(len(P),1)); rim=(P[:,1]**2/0.105+(P[:,2]-0.1)**2/0.14)>0.82; c[rim]=PAL[pal]['lite']; inn=(P[:,0]>0.03)&~rim; c[inn]=np.array(PAL[pal]['base'])*0.35; return c*rs.uniform(0.7,1.2,(len(P),1))
        fur(er,int(26000*n),lambda P:P*np.array([0.2,1,1])+np.array([0,0,0.6]),lambda P:np.full(len(P),0.10),ecol,E,faces=420)
        R_=0.315*es; ec=(0.74,s*0.375,0.17); EE=emp(ec,(0,-gz[1]-0.05*s,gz[0]-s*0.16),es,H0); ball(0.315,(0,0,0),EYEB,EE,sub=5); tube([(ec[0]+0.05,ec[1]+R_*1.0*math.cos(a),ec[2]+R_*1.0*math.sin(a)) for a in [2*math.pi*k/20 for k in range(20)]],0.055,BAGM,H0,[1.25 if math.sin(2*math.pi*k/20)<0 else 0.8 for k in range(20)],True)
        for up in (1,0):
            bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=14,radius=0.338*es); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-0.001],context='VERTS'); me=bpy.data.meshes.new('lid'); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new('lid',me),LIDM,H0,False); o.location=ec; o.rotation_euler=(s*(-tilt if up else 0.0),(-0.80+0.90*lid) if up else math.pi+0.95-0.75*low,s*0.12); sd=o.modifiers.new('s','SOLIDIFY'); sd.thickness=0.03
        b0=0.40+0.16*max(0,-lid)*2-0.20*lid; tube([(1.00,s*0.10,ec[2]+b0+0.30*tilt),(1.02,s*0.36,ec[2]+b0+0.10),(0.86,s*0.70,ec[2]+b0-0.05-0.30*tilt)],0.052,BROWM,H0,[0.8,1.35,0.35],res=2)
    nb=fuse([ball((0.13,0.175,0.12),(1.47,0,-0.13)),ball((0.09,0.10,0.10),(1.49,0.09,-0.16)),ball((0.09,0.10,0.10),(1.49,-0.09,-0.16)),ball((0.06,0.05,0.12),(1.47,0,-0.25))],0.012,NOSE,H0,4); [ball((0.03,0.035,0.022),(1.565,s*0.085,-0.165),DARK,H0,sub=3) for s in (-1,1)]
    a=opn*0.62; JW=emp((0.30,0,-0.40),(0,a,0),1,H0); jw=fuse([ball((0.52,0.27,0.13),(0.52,0,-0.05)),ball((0.24,0.20,0.12),(0.86,0,-0.04)),ball((0.4,0.4,0.2),(0.12,0,-0.12))],0.028,DARK,JW,6)
    fur(jw,int(45000*n),lambda P:np.tile([-1.0,0,-0.35],(len(P),1)),lambda P:0.05+0.12*np.clip((0.9-P[:,0]),0,1),lambda P:np.array(PAL[pal]['lite'])*rs.uniform(0.7,1.1,(len(P),1)),JW,faces=420)
    if opn>0.05:
        ball((0.52,0.25,0.07),(0.55,0,0.07),MOUTH,JW); ball((0.74,0.25,0.10),(0.62,0,-0.44),MOUTH,H0)
        L_=0.15+1.0*max(0,opn-0.7); 
        if tg and opn>0.7: tube([(0.25,0,0.12),(0.70,0.02,0.20),(1.08,0.05,0.13),(1.22,0.09,-0.10*L_*2),(1.22,0.12,-0.10-L_)],0.125,TONG,JW,[1,1.15,1.25,1.2,0.85]); tube([(0.70,0.02,0.325),(1.10,0.05,0.255),(1.345,0.09,-0.05*L_*2),(1.345,0.12,-0.05-L_*0.75)],0.012,MOUTH,JW)
        else: ball((0.42,0.15,0.06),(0.58,0,0.12),TONG,JW)
        [box((0.05,0.085,0.13+0.03*(k%2)),(1.30-0.10*abs(k-1.5),-0.20+0.135*k,-0.50-0.012*(k%2)),TEETH,H0,(0.10*(-1)**k,0,0),0.012) for k in range(4)]; [box((0.05,0.08,0.10),(0.98,s*0.13,0.13),TEETH,JW,(0.12*s,0,0),0.012) for s in (-1,1)]
    strands([bez(q) for q in [[(1.18,s*(0.20+0.02*k),-0.27-0.045*(k%4)),(1.22,s*(0.55+0.05*k),-0.24-0.08*(k%4)+0.02*k),(1.12,s*(0.98+0.05*k),-0.36-0.13*(k%4)+0.03*k)] for s in (-1,1) for k in range(7)]],0.007,mat('wh',(0.85,0.83,0.78),0.4),H0)
    return H0
EYEB=eye_mat(); r_=[q for q in EYEB.node_tree.nodes if q.type=='VALTORGB'][0].color_ramp; els=list(r_.elements)
for e in els:
    p=e.position
    if p>=0.99: e.color=(0.002,0.002,0.002,1)
# big dark-brown iris
for e,pos,c in zip(sorted(els,key=lambda q:q.position)[1:],(0.930,0.936,0.942,0.957,0.960),((0.93,0.92,0.90),(0.012,0.007,0.004),(0.55,0.20,0.03),(0.85,0.42,0.06),(0.002,0.002,0.002))): e.position=pos; e.color=(*c,1)
EYEB.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=0.5
LIDM=mat('lidm',(0.30,0.14,0.20),0.55); BAGM=mat('bagm',(0.36,0.13,0.20),0.5); BROWM=mat('browm',(0.012,0.010,0.014),0.6); TEETH=mat('teeth2',(0.88,0.74,0.42),0.35); NOSE=mat('nose',(0.015,0.012,0.02),0.28,coat=0.5,bump=('leather',40,0.3)); MOUTH=mat('mouth',(0.16,0.012,0.03),0.4); TONG=mat('tong',(0.90,0.20,0.27),0.35,sss=0.3)
def wipe():
    for o in list(bpy.data.objects):
        if o.type not in('CAMERA','LIGHT'): bpy.data.objects.remove(o)
    for c in (bpy.data.meshes,bpy.data.hair_curves,bpy.data.curves):
        for d in list(c):
            if d.users==0: c.remove(d)
def shot(fn): 
    import time; t0=time.time(); S.render.filepath=fn; bpy.ops.render.render(write_still=True); print('SHOT',fn,round(time.time()-t0),flush=True)
BASE={'n':dict(),'sh':dict(lid=-0.25,es=1.14,tg=1),'an':dict(lid=0.30,tilt=-0.42,low=0.25),'sad':dict(lid=0.30,tilt=0.42,gz=(0,0.1)),'sm':dict(lid=0.55,low=0.30,gz=(-0.3,0)),'ha':dict(lid=0.95,low=0.95,pitch=-0.12,tg=1),'sl':dict(lid=1.05,low=0.55)}
EXPR={}
for k_,d_ in BASE.items():
    for q_ in range(5): e_=dict(d_); e_['opn']=[0,0.25,0.5,0.75,1.05][q_]*(0.55 if k_=='sl' else 1); EXPR[f'{k_}{q_}']=e_
EXPR['bl']=dict(lid=1.05,low=0.55)
if __name__=='__main__' and os.environ.get('E'):
    setup()
    for k in os.environ['E'].split(','):
        pal,_,e=k.rpartition(':'); wipe(); make_head(pal or 'rac',**EXPR[e]); shot(f"/home/claude/jobs2/sp/{'k' if pal else 'h'}_{e}.png")
