CAM=Vector((2.3,-1.7,1.35)); LOOK=Vector((0.05,0.06,0.70))
# ================= PILOT (unit head, faces +x)
HD=emp((0,0,0.90),(0.05,0.10,-0.36),0.25)
parts=[ball((0.90,0.84,0.98),(0,0,0.05)),ball((0.42,0.40,0.36),(0.50,0.40,-0.30)),ball((0.42,0.40,0.36),(0.50,-0.40,-0.30)),ball((0.58,0.52,0.42),(0.32,0,-0.60)),ball((0.24,0.27,0.2),(0.72,0,-0.80)),
 ball((0.19,0.18,0.17),(1.06,0,-0.17)),ball((0.17,0.13,0.26),(0.92,0,0.03)),ball(0.105,(0.97,0.14,-0.21)),ball(0.105,(0.97,-0.14,-0.21)),ball((0.22,0.60,0.15),(0.70,0,0.44)),cyl(0.42,0.9,(-0.08,0,-0.95))]
FACE=fuse(parts,0.028,SKIN,HD,10)
for s in (-1,1):
    E_=emp((0.66,s*0.335,0.10),(0,0.02,-0.20),1,HD); ball(0.255,(0,0,0),EYE,E_,sub=5)
    for up in (1,0): # eyelids: spherical shells
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=32,radius=0.278); bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co.z<0.0)],context='VERTS'); me=bpy.data.meshes.new('lid'); bm.to_mesh(me); bm.free()
        o=bpy.data.objects.new('lid',me); link(o,SKIN,HD); o.location=(0.655,s*0.335,0.10); o.rotation_euler=(s*0.10,-0.78 if up else math.pi+0.60,0); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=0.03; sb=o.modifiers.new('b','SUBSURF'); sb.levels=sb.render_levels=1
    L_=[]
    for k in range(260): # eyebrow hair
        u=R.random(); y=s*(0.13+0.44*u); x=0.95-0.34*u*u-0.02*u; z=0.535+0.085*math.sin(u*2.6+0.25)-0.05*u+R.uniform(-0.045,0.045)*(1-0.5*u); d=Vector((0.02,s*0.13,0.05-0.09*u+R.uniform(-0.03,0.03))); p=Vector((x,y,z)); L_.append([p,p+d*0.6+Vector((0.025,0,0)),p+d*1.15])
    strands(L_,0.011,HAIR,HD)
    L_=[]
    for k in range(700): # moustache, swept up at the tips
        u=R.random()**0.8; y0=0.015+0.20*u; z0=-0.375+R.uniform(-0.055,0.055); x0=1.00-0.35*y0+R.uniform(-0.02,0.05); q=[]; ln=0.20+0.17*R.random()+0.16*u
        for j in range(6): w=j/5; q.append((x0-0.62*ln*w*w-0.05*w+0.05*math.sin(w*3),s*(y0+ln*w),z0-0.14*math.sin(w*2.4)+0.20*w**3.2*(0.4+u)))
        L_.append(q)
    strands(L_,0.012,HAIR,HD)
tube([(0.76,-0.29,-0.48),(0.895,-0.15,-0.585),(0.93,0,-0.615),(0.895,0.15,-0.585),(0.76,0.29,-0.48)],0.022,DARK,HD,[0.3,1,1.2,1,0.3]); ball((0.07,0.15,0.045),(0.895,0,-0.665),LIP,HD)
# helmet
cut=ball((0.95,0.70,0.80),(1.05,0,-0.17)); cut2=box((3,3,1.2),(0,0,-1.55)); shell=[ball((1.02,0.965,1.10),(-0.03,0,0.06)),ball((0.42,0.30,0.52),(0.10,0.72,-0.50)),ball((0.42,0.30,0.52),(0.10,-0.72,-0.50))]
HELM=fuse(shell,0.03,LEA,HD,8,[cut,cut2])
for y0 in (-0.30,0.30): # seams with stitching
    P_=[]; 
    for k in range(15): a=0.42+k*0.17; z=0.06+1.105*math.sin(a)*math.sqrt(1-(y0/0.965)**2); x=-0.03+1.025*math.cos(a)*math.sqrt(1-(y0/0.965)**2); P_.append((x,y0,z))
    tube(P_,0.022,LEA,HD)
    for k in range(len(P_)-1):
        for w in (0.2,0.5,0.8): p=Vector(P_[k]).lerp(Vector(P_[k+1]),w)*1.012; q=(Vector(P_[k+1])-Vector(P_[k])).normalized()*0.022; [tube([p-q+Vector((0,dy,0)),p+q+Vector((0,dy,0))],0.006,CREAM,HD,res=2) for dy in (-0.05,0.05)]
# goggles pushed up on the forehead
GG=emp((0.62,0,0.86),(0,-0.72,0),1,HD)
def ring(R1,r,m,p,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),v=64):
    bm=bmesh.new(); me=bpy.data.meshes.new('tor'); vs=[]; n=16
    for i in range(v):
        a=2*math.pi*i/v; vs.append([bm.verts.new((r*math.sin(2*math.pi*j/n),(R1+r*math.cos(2*math.pi*j/n))*math.cos(a),(R1+r*math.cos(2*math.pi*j/n))*math.sin(a))) for j in range(n)])
    for i in range(v):
        for j in range(n): bm.faces.new((vs[i][j],vs[(i+1)%v][j],vs[(i+1)%v][(j+1)%n],vs[i][(j+1)%n]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('tor',me); o.location=loc; o.rotation_euler=rot; o.scale=sc; return link(o,m,p)
for s in (-1,1):
    e=emp((0.02,s*0.33,0),(0,0,s*0.28),1,GG); ring(0.265,0.045,BRASS,e); ring(0.29,0.07,LEA,e,(-0.07,0,0)); ball((0.09,0.255,0.255),(0,0,0),GLASS,e); cyl(0.25,0.02,(-0.06,0,0),DARK,e,(0,H,0)); [ball(0.022,(0.035,0.265*math.cos(a),0.265*math.sin(a)),STEEL,e,sub=2) for a in (0.6,2.2,3.8,5.4)]
cyl(0.05,0.16,(0.05,0,0.02),BRASS,GG,(H,0,0))
o=ring(1.045,0.03,LEA,HD,(-0.14,0,0.50),(0,H-0.36,0),(3.0,0.87,0.90))
# scarf + tail in the wind
def scarf(z,Rx,Ry,r,ph):
    pts=[(Rx*math.cos(a)+0.02,Ry*math.sin(a),z+0.07*math.sin(a*2+ph)+0.03*math.sin(a*5+ph)) for a in [2*math.pi*k/14 for k in range(14)]]; return tube(pts,r,WOOL,HD,[1+0.12*math.sin(k*2.1+ph) for k in range(14)],True)
scarf(-1.02,0.60,0.62,0.17,0.3); scarf(-1.24,0.72,0.76,0.20,1.9); scarf(-1.42,0.80,0.90,0.17,3.3)
def ribbon(p0,ln,wd,ph,sag):
    bm=bmesh.new(); nu,nv=90,14; g=[]
    for i in range(nu):
        u=i/(nu-1); row=[]
        for j in range(nv): v=j/(nv-1)-0.5; row.append(bm.verts.new((p0[0]-ln*u,p0[1]+(0.10+0.16*u)*math.sin(u*8+ph)+0.03*math.sin(v*16+u*7)+0.12*v*math.sin(u*6),p0[2]+wd*v*(0.55+0.55*min(1,u*3))+sag*u+0.14*u*math.sin(u*6.5+ph*0.7)+0.02*math.sin(v*20)))) 
        g.append(row)
    for i in range(nu-1):
        for j in range(nv-1): bm.faces.new((g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]))
    me=bpy.data.meshes.new('rb'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('rb',me); link(o,WOOL); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=0.022; sb=o.modifiers.new('b','SUBSURF'); sb.render_levels=1
    strands([[ (p0[0]-ln, g_[1],g_[2]), (p0[0]-ln-0.05,g_[1]+R.uniform(-.02,.02),g_[2]+R.uniform(-.02,.02)), (p0[0]-ln-0.10,g_[1]+R.uniform(-.03,.03),g_[2]+R.uniform(-.04,.04))] for g_ in [tuple(me.vertices[(nu-1)*nv+j].co) for j in range(nv)] for _ in range(3)],0.007,WOOL); return o
ribbon((-0.16,-0.10,0.62),1.25,0.20,0.4,0.30); ribbon((-0.15,-0.02,0.60),0.85,0.18,2.2,0.12)
# jacket, fur collar, gloved hand on the rim
fuse([ball((0.23,0.33,0.22),(-0.05,0,0.36)),ball((0.13,0.14,0.16),(-0.02,-0.27,0.38)),ball((0.13,0.14,0.16),(-0.02,0.27,0.38)),ball((0.2,0.26,0.3),(-0.03,0,0.15))],0.012,JAC,None,8)
L_=[]
for k in range(5200):
    a=R.uniform(0,2*math.pi); b=R.uniform(-1.2,1.7); r=0.075; c=Vector((-0.03+0.215*math.cos(a),0.255*math.sin(a),0.535-0.035*math.cos(a))); n=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))); p=c+n*r*0.7; t=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1)))*0.016; L_.append([p,p+n*0.024+t*0.5,p+n*0.040+t*1.3+Vector((-0.008,0,-0.004))])
strands(L_,0.0026,FUR); o=ring(1,0.24,FUR,None,(-0.03,0,0.535),(0,H,0),(0.23,0.255,0.215))
gl=[ball((0.062,0.042,0.05),(0.33,-0.335,0.455))]+[tube([(0.30+0.034*k,-0.335,0.475),(0.302+0.035*k,-0.40,0.480),(0.303+0.035*k,-0.437,0.445),(0.302+0.034*k,-0.440,0.395)],0.0185,LEA) for k in range(4)]+[tube([(0.29,-0.33,0.46),(0.255,-0.37,0.475),(0.245,-0.41,0.46)],0.019,LEA),tube([(0.32,-0.32,0.45),(0.25,-0.28,0.40),(0.10,-0.26,0.36)],0.05,LEA)]
fuse(gl,0.006,LEA,None,5)
# ================= BIPLANE
def loft(secs,m,n=2.5,v=64,p=None):
    bm=bmesh.new(); rows=[]
    for x,w,zt,zb in secs:
        c=(zt+zb)/2; h=(zt-zb)/2; row=[]
        for k in range(v): a=2*math.pi*k/v; ca,sa=math.cos(a),math.sin(a); row.append(bm.verts.new((x,w*math.copysign(abs(ca)**(2/n),ca),c+h*math.copysign(abs(sa)**(2/n),sa))))
        rows.append(row)
    for i in range(len(rows)-1):
        for k in range(v): bm.faces.new((rows[i][k],rows[i][(k+1)%v],rows[i+1][(k+1)%v],rows[i+1][k]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('lo'); bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new('lo',me),m,p)
SEC=[(0.95,0.44,0.46,-0.45),(0.6,0.45,0.45,-0.46),(0.2,0.45,0.43,-0.46),(-0.3,0.45,0.42,-0.45),(-0.7,0.42,0.45,-0.42),(-1.3,0.36,0.40,-0.34),(-2.2,0.26,0.33,-0.22),(-3.2,0.16,0.27,-0.08),(-4.2,0.07,0.22,0.05)]
def itp(x):
    for a,b in zip(SEC,SEC[1:]):
        if b[0]<=x<=a[0]: q=(a[0]-x)/(a[0]-b[0]); return [a[i]+(b[i]-a[i])*q for i in range(4)]
FU=loft([itp(0.95-5.14*k/70) for k in range(71)],CANV); so=FU.modifiers.new('s','SOLIDIFY'); so.thickness=0.018; so.offset=-1
hole=cyl(1,0.6,(-0.02,0,0.45),v=72); hole.modifiers.clear(); hole.scale=(0.40,0.335,1); b=FU.modifiers.new('b','BOOLEAN'); b.object=hole; b.solver='EXACT'; hole.hide_render=True
rim=[(-0.02+0.40*math.cos(a),0.335*math.sin(a)) for a in [2*math.pi*k/28 for k in range(28)]]
def top(x,y,off=0): _,w,zt,zb=itp(min(0.94,x)); c=(zt+zb)/2; h=(zt-zb)/2; return c+h*(1-min(0.999,abs(y)/w)**2.5)**0.4+off
tube([(x,y,top(x,y,0.006)) for x,y in rim],0.030,LEA,None,cyc=True)
for k in range(56): a=2*math.pi*k/56; x,y=-0.02+0.445*math.cos(a),0.374*math.sin(a); ball(0.007,(x,y,top(x,y,0.001)),BRASS,sub=2)
for a in (-2.75,-2.45,-2.15,-0.25,0.0,0.25,0.55,2.6,2.9,math.pi): # stringers under the canvas
    tube([(x,w*math.copysign(abs(math.cos(a))**0.8,math.cos(a)),(zt+zb)/2+(zt-zb)/2*math.copysign(abs(math.sin(a))**0.8,math.sin(a))) for x,w,zt,zb in [itp(0.93-5.1*k/24) for k in range(25)]],0.007,CANV,res=3)
for x in (-0.62,-1.1,-1.7,-2.4,0.62): x_,w,zt,zb=itp(x); tube([(x,w*math.copysign(abs(math.cos(a))**0.8,math.cos(a)),(zt+zb)/2+(zt-zb)/2*math.copysign(abs(math.sin(a))**0.8,math.sin(a))) for a in [2*math.pi*k/40 for k in range(40)]],0.007,CREAM,cyc=True,res=3)
loft([(0.95,0.445,0.465,-0.455),(1.0,0.455,0.475,-0.465),(1.5,0.45,0.45,-0.46),(1.85,0.36,0.34,-0.38)],STEEL)
for k in range(7): box((0.02,0.10,0.012),(1.06+0.09*k,-0.452,0.10),DARK)
for k in range(5): tube([(1.1+k*0.14,-0.42,0.25),(1.08+k*0.14,-0.52,0.27),(1.0+k*0.14,-0.56,0.25)],0.03,BRASS)
# windscreen
WS=[(0.47,-0.24),(0.55,-0.12),(0.57,0),(0.55,0.12),(0.47,0.24)]; bm=bmesh.new(); lo=[bm.verts.new((x,y,top(x,y))) for x,y in WS]; hi=[bm.verts.new((x-0.09,y*0.86,top(x,y)+0.19-0.9*y*y)) for x,y in WS]
for i in range(4): bm.faces.new((lo[i],lo[i+1],hi[i+1],hi[i]))
hp=[tuple(v.co) for v in hi]; lp=[tuple(v.co) for v in lo]; me=bpy.data.meshes.new('ws'); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new('ws',me),GLASS); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=0.004
tube([lp[0]]+hp+[lp[4]],0.009,BRASS); tube(lp,0.010,BRASS)
# wings: airfoil slabs with rib lines, struts, wires
def wing(x0,x1,y0,y1,z,m,di=0.03):
    bm=bmesh.new(); ny,nx=60,20; rows=[]
    for i in range(ny+1):
        y=y0+(y1-y0)*i/ny; rib=0.006*(1 if i%4==0 else 0); zz=z+abs(y)*di; up=[(x1+(x0-x1)*k/nx,y,zz+(0.10+rib)*math.sqrt(k/nx+1e-4)*(1-k/nx)*1.7+0.012) for k in range(nx+1)]; dn=[(x1+(x0-x1)*k/nx,y,zz-0.012-rib) for k in range(nx,-1,-1)]; rows.append([bm.verts.new(q) for q in up+dn])
    n=len(rows[0])
    for i in range(ny):
        for k in range(n): bm.faces.new((rows[i][k],rows[i][(k+1)%n],rows[i+1][(k+1)%n],rows[i+1][k]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('w'); bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new('w',me),m)
for s in (-1,1): wing(-0.15,1.05,s*0.40,s*5.2,-0.36,CREAM)
wing(0.25,1.55,-5.4,5.4,1.72,CREAM)
for s in (-1,1):
    for y in (2.3,4.3):
        for xa,xb in ((0.05,0.45),(0.85,1.3)): o=tube([(xa,s*y,-0.25),((xa+xb)/2,s*y,0.7),(xb,s*y,1.86)],0.028,WOODM,None,[0.7,1.2,0.7])
    for a,b in () if s<0 else (((0.45,s*0.45,-0.3),(0.9,s*2.3,1.8)),((0.45,s*2.3,-0.25),(0.9,s*0.5,1.75)),((0.45,s*2.3,-0.2),(0.9,s*4.3,1.85)),((0.45,s*4.3,-0.2),(0.9,s*2.3,1.8))): tube([a,b],0.005,STEEL,res=2)
    s>0 and tube([(0.80,s*0.36,0.40),(1.15,s*0.42,1.76)],0.020,WOODM)
wing(-4.3,-3.6,-1.4,1.4,0.18,CREAM,0)
# ================= CITY OF LIGHTS
GZ=-260; CC=Vector((CAM.x,CAM.y))+Vector((math.cos(2.5-0.115),math.sin(2.5-0.115)))*1010; HAZ=(0.030,0.045,0.105)
def haze(M,D=3800,em=1.0):
    nt=M.node_tree; N=nt.nodes.new; L=nt.links.new; out=nt.nodes['Material Output']; src=out.inputs[0].links[0].from_socket; cd=N('ShaderNodeCameraData'); d=N('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=-D; L(cd.outputs['View Distance'],d.inputs[0]); ex=N('ShaderNodeMath'); ex.operation='EXPONENT'; L(d.outputs[0],ex.inputs[0])
    e=N('ShaderNodeEmission'); e.inputs[0].default_value=(*HAZ,1); e.inputs[1].default_value=em; mx=N('ShaderNodeMixShader'); L(ex.outputs[0],mx.inputs[0]); L(e.outputs[0],mx.inputs[1]); L(src,mx.inputs[2]); L(mx.outputs[0],out.inputs[0]); return M
def win_mat():
    M=mat('walls',(0.20,0.17,0.15),0.9); nt=M.node_tree; N=nt.nodes.new; L=nt.links.new; b=nt.nodes['Principled BSDF']
    uv=N('ShaderNodeUVMap'); sp=N('ShaderNodeSeparateXYZ'); L(uv.outputs[0],sp.inputs[0])
    def m(op,a,b_=0.0,c=None):
        q=N('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((a,b_,c)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: L(v,q.inputs[i])
        return q.outputs[0]
    u=m('DIVIDE',sp.outputs[0],3.4); v=m('DIVIDE',sp.outputs[1],3.6); cx=N('ShaderNodeCombineXYZ'); L(m('FLOOR',u),cx.inputs[0]); L(m('FLOOR',v),cx.inputs[1]); wn=N('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='2D'; L(cx.outputs[0],wn.inputs['Vector'])
    fu=m('FRACT',u); fv=m('FRACT',v); mk=m('MULTIPLY',m('MULTIPLY',m('GREATER_THAN',fu,0.28),m('LESS_THAN',fu,0.72)),m('MULTIPLY',m('GREATER_THAN',fv,0.18),m('LESS_THAN',fv,0.80))); on=m('GREATER_THAN',wn.outputs['Value'],0.50); st=m('MULTIPLY',m('MULTIPLY',mk,on),m('MULTIPLY',wn.outputs['Value'],9.0))
    b.inputs['Emission Color'].default_value=(1,0.50,0.15,1); L(st,b.inputs['Emission Strength']); return M
WALL=haze(win_mat()); ROOFM=haze(mat('zinc',(0.055,0.065,0.085),0.5)); ROAD=haze(emis('road',(1,0.42,0.12),0.35)); GRND=haze(mat('ground',(0.035,0.032,0.035),0.9)); LAMP=haze(emis('lamp',(1,0.62,0.25),60)); 
V=[];F=[];FM=[];UV=[]
def quad(ps,mi,uv=None):
    n=len(V); V.extend(ps); F.append((n,n+1,n+2,n+3)); FM.append(mi); UV.extend(uv or [(0,0)]*4)
def bld(x,y,w,d,h,a):
    ca,sa=math.cos(a),math.sin(a); P=lambda u,v,z:(x+u*ca-v*sa,y+u*sa+v*ca,GZ+z); c=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]; off=R.randint(0,4000)*3.4
    for i in range(4):
        p,q=c[i],c[(i+1)%4]; ln=math.hypot(p[0]-q[0],p[1]-q[1]); quad([P(*p,0),P(*q,0),P(*q,h),P(*p,h)],0,[(off,0),(off+ln,0),(off+ln,h),(off,h)]); k=0.86; quad([P(*p,h),P(*q,h),P(q[0]*k,q[1]*k,h+5),P(p[0]*k,p[1]*k,h+5)],1)
    k=0.86; quad([P(px*k,py*k,h+5) for px,py in c],1); [quad([P(u-1,v,h+5),P(u+1,v,h+5),P(u+1,v,h+8),P(u-1,v,h+8)],1) for u,v in ((w*0.2,0),(-w*0.25,2))]
D2=Vector((LOOK.x-CAM.x,LOOK.y-CAM.y)).normalized()
def vis(x,y,mg=0.36): v=Vector((x-CAM.x,y-CAM.y)); d=v.length; return 300<d<6500 and v.normalized().dot(D2)>math.cos(mg)
AV=[k*math.pi/6+0.13 for k in range(12)]; LP=[]
r=95
while r<5600:
    n=max(12,int(2*math.pi*r/(44+r*0.004)))
    for k in range(n):
        a=2*math.pi*(k+0.5)/n; x,y=CC.x+r*math.cos(a),CC.y+r*math.sin(a)
        if not vis(x,y): continue
        da=min(abs((a-b+math.pi)%(2*math.pi)-math.pi) for b in AV)
        if da*r<34 and r<3800: continue
        if R.random()<0.05: continue
        bld(x,y,31+R.uniform(-2,2),34+R.uniform(-3,3),R.uniform(17,25),a+H)
        if r<2600 and k%1==0: xr,yr=CC.x+(r+24)*math.cos(a),CC.y+(r+24)*math.sin(a); LP.append((xr,yr,1.0+r*0.0004))
    if vis(CC.x+r,CC.y,9): 
        for k in range(n*2): # ring street glow
            a0,a1=math.pi*k/n,math.pi*(k+1)/n; q=[(CC.x+(r+dr)*math.cos(a_),CC.y+(r+dr)*math.sin(a_),GZ+0.4) for a_,dr in ((a0,19),(a1,19),(a1,29),(a0,29))]
            if vis(q[0][0],q[0][1]): quad(q,2)
    r+=48
for a in AV:
    ca,sa=math.cos(a),math.sin(a)
    for s0 in range(50,3800,25):
        p=[(CC.x+(s0+ds)*ca-o_*sa,CC.y+(s0+ds)*sa+o_*ca,GZ+0.6) for ds,o_ in ((0,-15),(25,-15),(25,15),(0,15))]
        if vis(p[0][0],p[0][1]): quad(p,2); [LP.append((CC.x+s0*ca-o_*sa,CC.y+s0*sa+o_*ca,1.3+s0*0.0004)) for o_ in (-13,13)]
for k in range(48): a=k*2*math.pi/48; LP.append((CC.x+62*math.cos(a),CC.y+62*math.sin(a),1.3)); a1=a+2*math.pi/48; quad([(CC.x+q*math.cos(b),CC.y+q*math.sin(b),GZ+0.5) for q,b in ((26,a),(70,a),(70,a1),(26,a1))],2)
me=bpy.data.meshes.new('city'); me.from_pydata(V,[],F); [me.materials.append(m) for m in (WALL,ROOFM,ROAD)]; me.polygons.foreach_set('material_index',FM); ul=me.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv',[c for q in UV for c in q]); COL.objects.link(bpy.data.objects.new('city',me))
OV=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; OF=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]; v=[];f=[]
for x,y,s in LP: n=len(v); v+=[(x+s*a,y+s*b,GZ+7+s*c) for a,b,c in OV]; f+=[(i+n,j+n,k+n) for i,j,k in OF]
me=bpy.data.meshes.new('lamps'); me.from_pydata(v,[],f); me.materials.append(LAMP); COL.objects.link(bpy.data.objects.new('lamps',me)); print('CITY',len(F),'LAMPS',len(LP))
gp=box((14000,14000,1),(0,0,GZ-0.6),GRND,bev=0.001)
ARCM=haze(mat('arc',(0.8,0.66,0.45),0.8)); ARC=box((22,45,50),(CC.x,CC.y,GZ+25),ARCM,bev=0.3); ARC.rotation_euler[2]=AV[0]+math.pi*0+0.0
for sz,z in (((60,15,29),14),): c=box(sz,(0,0,z-25),bev=0.01); c.parent=ARC; c.hide_render=True; b=ARC.modifiers.new('b','BOOLEAN'); b.object=c; b.solver='EXACT'
c=cyl(7.5,60,(0,0,4),rot=(0,H,0)); c.parent=ARC; c.hide_render=True; b=ARC.modifiers.new('b2','BOOLEAN'); b.object=c; b.solver='EXACT'; box((25,48,3),(0,0,17),ARCM,ARC); box((24,47,2),(0,0,25),ARCM,ARC)
for a in range(6): l=bpy.data.lights.new('p','POINT'); l.energy=60000; l.color=(1,0.62,0.28); l.shadow_soft_size=2; o=bpy.data.objects.new('p',l); o.location=(CC.x+34*math.cos(a*1.047),CC.y+34*math.sin(a*1.047),GZ+6); COL.objects.link(o)
# ================= SKY, MOON, CLOUDS
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; nt=W.node_tree; N=nt.nodes.new; L=nt.links.new; bg=nt.nodes['Background']; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sp.inputs[0]); cr=N('ShaderNodeValToRGB'); L(sp.outputs[2],cr.inputs[0]); r_=cr.color_ramp
r_.elements[0].position=0.0; r_.elements[0].color=(0.060,0.085,0.17,1); r_.elements[1].position=0.55; r_.elements[1].color=(0.004,0.008,0.028,1); e=r_.elements.new(0.13); e.color=(0.018,0.034,0.095,1)
vo=N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=170; L(tc.outputs['Generated'],vo.inputs['Vector']); lt=N('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=0.055; L(vo.outputs['Distance'],lt.inputs[0]); mr=N('ShaderNodeMath'); mr.operation='MULTIPLY'; L(lt.outputs[0],mr.inputs[0]); sc_=N('ShaderNodeSeparateColor'); L(vo.outputs['Color'],sc_.inputs[0]); pw=N('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=4; L(sc_.outputs[0],pw.inputs[0]); L(pw.outputs[0],mr.inputs[1])
ad=N('ShaderNodeMix'); ad.data_type='RGBA'; ad.blend_type='ADD'; ad.inputs[0].default_value=1; L(cr.outputs[0],ad.inputs[6]); cb=N('ShaderNodeCombineColor'); [L(mr.outputs[0],cb.inputs[i]) for i in range(3)]; L(cb.outputs[0],ad.inputs[7]); L(ad.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=1.0
def dirv(az,el): # az>0 = right of view axis (radians)
    r2=Vector((-D2.y,D2.x))*-1; h=D2*math.cos(az)+r2*math.sin(az); return Vector((h.x*math.cos(el),h.y*math.cos(el),math.sin(el)))
MD_=dirv(-0.125,0.115); mm=emis('moon',(1.0,0.93,0.78),2.6); nt=mm.node_tree; n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=2.2; n1.inputs['Detail'].default_value=8; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n1.inputs['Vector']); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=0.38; cr.color_ramp.elements[1].position=0.60; cr.color_ramp.elements[0].color=(0.52,0.50,0.47,1); cr.color_ramp.elements[1].color=(1,0.94,0.80,1); nt.links.new(n1.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],[q for q in nt.nodes if q.type=='EMISSION'][0].inputs[0]); mo=ball(290,CAM+MD_*9000,mm,sub=5); mo.visible_shadow=False
def cloudm(dens):
    M=bpy.data.materials.new('cl'); M.use_nodes=True; nt=M.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; out=N('ShaderNodeOutputMaterial'); pv=N('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value=(0.93,0.95,1,1); pv.inputs['Anisotropy'].default_value=0.35; tc=N('ShaderNodeTexCoord'); ln=N('ShaderNodeVectorMath'); ln.operation='LENGTH'; L(tc.outputs['Object'],ln.inputs[0]); oi=N('ShaderNodeObjectInfo'); ge=N('ShaderNodeNewGeometry'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=0.011; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=0.58; L(ge.outputs['Position'],n.inputs['Vector'])
    m1=N('ShaderNodeMath'); m1.operation='MULTIPLY_ADD'; L(ln.outputs['Value'],m1.inputs[0]); m1.inputs[1].default_value=-0.62; m1.inputs[2].default_value=0.02; m2=N('ShaderNodeMath'); m2.operation='ADD'; L(m1.outputs[0],m2.inputs[0]); L(n.outputs[0],m2.inputs[1]); m3=N('ShaderNodeMath'); m3.operation='MULTIPLY'; m3.use_clamp=False; m3.inputs[1].default_value=dens; mx=N('ShaderNodeMath'); mx.operation='MAXIMUM'; mx.inputs[1].default_value=0; L(m2.outputs[0],mx.inputs[0]); L(mx.outputs[0],m3.inputs[0]); L(m3.outputs[0],pv.inputs['Density']); L(pv.outputs[0],out.inputs['Volume']); return M
if not os.environ.get('NOCLOUD'):
    CM=cloudm(0.25)
    for az,el,d,sx,sz in ((-0.21,0.012,3200,520,150),(-0.05,-0.004,3800,560,130),(0.10,0.02,3000,480,170),(0.23,0.0,2600,420,150),(-0.24,-0.33,420,120,34),(0.24,-0.50,380,90,26),(-0.26,-0.12,1100,200,55)):
        o=ball((sx,sx,sz),CAM+dirv(az,el)*d,CM,sub=3); o.rotation_euler[2]=az*9
def area(loc,to,size,en,col):
    l=bpy.data.lights.new('a','AREA'); l.energy=en; l.color=col; l.size=size; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); COL.objects.link(o); return o
sl=bpy.data.lights.new('s','SUN'); sl.energy=1.5; sl.angle=0.35; sl.color=(0.62,0.76,1.0); so=bpy.data.objects.new('s',sl); so.rotation_euler=(-dirv(-0.75,0.55)).to_track_quat('-Z','Y').to_euler(); COL.objects.link(so)
area((1.75,-1.2,1.0),(0.15,0,0.92),0.5,11,(1,0.62,0.33)); area((0.6,-1.9,-0.7),(0,-0.3,0.3),1.2,9,(1,0.48,0.18)); area((-1.3,-1.6,1.55),(0,0,0.9),0.5,55,(0.45,0.65,1.0)); area((-1.1,1.4,1.4),(0,0,0.9),0.6,40,(0.50,0.68,1.0)); area((2.6,0.2,1.6),(0,0,0.9),1.2,9,(0.75,0.80,1.0))
# ================= CAMERA + RENDER
cd=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',cd); COL.objects.link(C); S.camera=C; C.location=CAM; C.rotation_euler=(LOOK-CAM).to_track_quat('-Z','Y').to_euler(); cd.lens=40; cd.clip_end=30000; cd.clip_start=0.02; cd.dof.use_dof=True; cd.dof.focus_distance=(HD.location-CAM).length-0.2; cd.dof.aperture_fstop=4.0
S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=6; S.cycles.volume_bounces=1; S.cycles.sample_clamp_indirect=4; S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=int(100*Q); S.view_settings.view_transform='AgX'; S.view_settings.exposure=float(os.environ.get('EXP',0.25)); S.render.filepath=OUT; S.render.image_settings.file_format='PNG'
if os.environ.get('BORDER'): a=[float(q) for q in os.environ['BORDER'].split(',')]; S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_min_y,S.render.border_max_x,S.render.border_max_y=a
import time; t0=time.time(); bpy.ops.render.render(write_still=True); print('DONE',round(time.time()-t0))
