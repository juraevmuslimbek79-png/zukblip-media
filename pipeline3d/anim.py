import time, os
exec(open('/home/claude/bl/animbase.py').read())
S.cycles.samples=8; S.render.use_persistent_data=True
FPS=12; OUT='/home/claude/bl/anim_kv'; os.makedirs(OUT,exist_ok=True)
T=[0.0,7.35,12.75,17.65,23.95,28.35,34.45,38.45,41.45,50.35]
bpy.ops.object.camera_add(location=(0,0,0)); C=bpy.context.object; S.camera=C; C.data.sensor_width=36; C.data.dof.use_dof=True; C.data.dof.aperture_fstop=2.8
IM={}
def img(n):
    if n not in IM: IM[n]=bpy.data.images.load(CH+n+'.png')
    return IM[n]
def setface(key,n):
    p=BB[key]; nt=p.data.materials[0].node_tree; [nd for nd in nt.nodes if nd.type=='TEX_IMAGE'][0].image=img(n)
base={k:tuple(p.location) for k,p in BB.items()}
EM=bpy.data.materials.new('shell'); EM.use_nodes=True; nt=EM.node_tree; e=nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value=(1,0.6,0.2,1); e.inputs['Strength'].default_value=30; nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs['Surface'])
shells=[]
for k in range(3):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.28,location=(0,0,-50)); o=bpy.context.object; o.data.materials.append(EM); shells.append(o)
bpy.ops.object.light_add(type='POINT',location=(0,0,-50)); FL=bpy.context.object; FL.data.color=(1,0.7,0.35); FL.data.shadow_soft_size=0.3
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def L(a,b,u): return tuple(a[i]+(b[i]-a[i])*u for i in range(3))
def cam(p,look,focus,lens,shake=0,t=0):
    import random as R; R.seed(int(t*FPS))
    p=tuple(p[i]+(R.uniform(-1,1)*shake) for i in range(3)); C.location=p; C.data.lens=lens
    C.rotation_euler=(Vector(look)-Vector(p)).to_track_quat('-Z','Y').to_euler(); C.data.dof.focus_distance=(Vector(focus)-Vector(p)).length
def show(*keys):
    for k,p in BB.items(): p.hide_render=k not in keys
def bob(key,t,amp=0.04,f=2.0,dx=(0,0,0)):
    b=base[key]; BB[key].location=(b[0]+dx[0],b[1]+dx[1],b[2]+dx[2]+abs(math.sin(t*f*math.pi))*amp)
def talk(key,n,t): setface(key, n+'_talk' if int(t*7)%2==0 else n)
def state(t):
    i=max(k for k in range(9) if T[k]<=t); u=(t-T[i])/(T[i+1]-T[i]); e_=ease(u)
    for s_ in shells: s_.location=(0,0,-50)
    FL.data.energy=0; FL.location=(0,0,-50)
    if i==0:
        mode('day'); show(); x=-14+14*ease(min(1,u*1.3)); KV.location=(x,-20,0)
        cam(L((14,-30,2.6),(9,-29,2.0),e_),(x+1,-20,1.8),(x,-20,1.5),35)
    else: KV.location=(0,-20,0)
    if i==1:
        mode('day'); show('officer'); talk('officer','officer',t); bob('officer',t,0.03,1.5)
        cam(L((4.6,12.5,1.3),(3.4,9.8,1.3),e_),(1.8,-10,2.4),(2.4,6,1.2),30)
    if i==2:
        mode('day'); show('officer2'); setface('officer2','officer'); bob('officer2',t,0.02,1.0)
        cam(L((1.6,21,1.6),(1.4,16.5,1.5),e_),(0,-20,1.8),(1.2,14,1.2),40)
    if i==3:
        mode('day'); show('tanker'); talk('tanker','tanker',t) if u>0.4 else setface('tanker','tanker'); bob('tanker',t,0.03,1.2)
        a=math.radians(40+60*e_); r=10; cam((r*math.cos(a)*0.9,-20+r*math.sin(a)*-1,0.8+0.6*e_),(0,-20,2.2),(0,-20,1.8),24)
    if i==4:
        mode('day'); show(); sh=0
        for k,t0 in enumerate((0.15,0.45,0.75)):
            v=(u-t0)/0.12
            if 0<=v<1: shells[k].location=L((9,-6+k*1.0,2.4),(1.2,-18.3+k*0.6,1.7),v)
            elif 1<=v<2.2: w=(v-1)/1.2; shells[k].location=(1.2+3*w,-18.3+k*0.6+3*w,1.7+4*w-2*w*w)
            if 1<=v<1.6: FL.location=(1.6,-17.8+k*0.6,1.8); FL.data.energy=12000*(1.6-v); sh=0.06*(1.6-v)
        cam(L((7,-9,1.1),(6,-10.5,1.0),e_),(0,-20,1.8),(0,-20,1.6),30,sh,t)
    if i==5:
        mode('night'); show('eng','eng2'); d=(3.2*e_,-4.5*e_,0)
        bob('eng',t,0.06,2.4,d); bob('eng2',t+0.2,0.06,2.4,d)
        cam(L((-10,-11,1.3),(-8,-13,1.2),e_),(-1.5,-19,1.4),(-3.5+d[0],-14+d[1],1.2),28)
    if i==6:
        SUN.data.color=(1,0.86-0.3*u,0.68-0.35*u); SUN.rotation_euler=(math.radians(52+24*u),0,math.radians(145-25*u)); SUN.data.energy=4.5-0.5*u; S.world.node_tree.nodes['Background'].inputs['Strength'].default_value=1.0-0.4*u; show()
        cam(L((20,-32,1.5),(20,-32,6.5),e_),(0,-20,1.6),(0,-20,1.5),35)
    if i==7:
        mode('sunset'); show('tanker'); setface('tanker','tanker_sad')
        cam(L((7,-26,1.5),(5.5,-24.5,1.3),e_),(0,-20,2.2),(0,-20,1.8),26)
    if i==8:
        mode('sunset'); show()
        cam(L((9,-30,1.6),(22,-44,6),e_),(0,-20,2.0),(0,-20,1.8),32)
N=int(T[-1]*FPS); START=int(os.environ.get('START',0)); STEP=int(os.environ.get('STEP',1))
for f in range(START,N,STEP):
    fn=f'{OUT}/f{f:04d}.png'
    if os.path.exists(fn): continue
    state(f/FPS); S.render.filepath=fn; bpy.ops.render.render(write_still=True)
print('ANIM DONE')
