exec(open('/home/claude/jobs2/head.py').read().split("if __name__=='__main__'")[0])
def cloth(n,c,**k): return mat(n,c,k.pop('r',0.62),sheen=0*k.pop('sh',0.3),bump=k.pop('b',('weave',60,0.25)),var=k.pop('v',(2.2,0.88,1.08)),**k)
def bodyfur(p,z0=0.0,z1=9,n=150000,belly=True,pal='rac',w=1.0):
    A=PAL[pal]; bd=fuse([ball((0.58,0.66*w,0.80),(0,0,0.95)),ball((0.46,0.50*w,0.62),(0,0,1.65))]+[ball((0.26,0.27,0.42),(0.02,s*0.33*w,0.30)) for s in (-1,1)]+[ball((0.36,0.23,0.13),(0.16,s*0.34*w,0.08)) for s in (-1,1)],0.035,DARK,p,8)
    def c(P): s=rs.random(len(P)); c=np.where((s<0.0)[:,None],np.array(A['lite'])*0.7,np.array(A['base'])*rs.uniform(0.5,1.2,len(P))[:,None]); w_=np.clip(g(P[:,1],0.34)*(P[:,0]>0.1)*(P[:,2]>0.35)*1.5+rs.normal(0,0.1,len(P)),0,1)[:,None]; c=c*(1-w_*0.85)+np.array(A['lite'])*0.85*w_*0.85; f=np.clip((0.42-P[:,2])*4,0,1)[:,None]; return c*(1-f)+np.array(A['dark'])*1.5*f
    return fur(bd,n,lambda P:np.stack([0.1*P[:,0],0.25*P[:,1],-np.ones(len(P))],1),lambda P:np.where(P[:,2]<0.2,0.06,0.15),c,p,keep=lambda P:(P[:,2]>z0)&(P[:,2]<z1),faces=1300,tufts=60 if z1>5 else 0,cut=True)
def torso(m,z0=0.45,z1=2.12,flare=0.0,p=None,w=1.0): # smooth garment loft, open bottom
    rows=[]; bm=bmesh.new()
    for i in range(41):
        u=i/40; z=z0+(z1-z0)*u; h=(z-0.9)/1.2; r=0.80*math.sqrt(max(0.05,1-(max(0,z-0.9)/1.52)**2)) if z>0.9 else 0.80-0.10*(0.9-z)+flare*(0.9-z); row=[]
        for k in range(72): a=2*math.pi*k/72; f=1+(0.035*math.sin(a*9+1)+0.02*math.sin(a*14))*(1-u)*(1 if flare else 0.4)+0.008*math.sin(a*5+z*9); row.append(bm.verts.new((0.88*r*f*math.cos(a),r*w*f*math.sin(a),z)))
        rows.append(row)
    for i in range(40):
        for k in range(72): bm.faces.new((rows[i][k],rows[i][(k+1)%72],rows[i+1][(k+1)%72],rows[i+1][k]))
    me=bpy.data.meshes.new('t'); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new('t',me),m,p); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=0.05; d=o.modifiers.new('fd','DECIMATE'); d.ratio=0.16; fl=o.modifiers.new('wn','EDGE_SPLIT'); fl.split_angle=0.10; o['w']=w; return o
def onf(y,z,w=1.0,off=0.03): # front surface x
    r=0.80*math.sqrt(max(0.05,1-(max(0,z-0.9)/1.52)**2)); return 0.88*r*math.sqrt(max(0.02,1-(y/(r*w))**2))+off
def buttons(ys,zs,m,r=0.05,w=1.0): [ball((0.025,r,r),(onf(y,z,w,0.035),y,z),m,sub=3) for y in ys for z in zs]
def trousers(m,z0=0.10,w=1.0):
    for s in (-1,1): bm=cyl(0.34,0.62-z0,(0,s*0.34*w,z0+(0.62-z0)/2),m,r2=0.38); ring_(0.345,0.03,m,(0,s*0.34*w,z0))
def ring_(R1,r,m,loc,rot=(0,H,0),sc=(1,1,1)): return tube([(loc[0]+R1*sc[0]*math.cos(a),loc[1]+R1*sc[1]*math.sin(a),loc[2]) for a in [2*math.pi*k/24 for k in range(24)]],r,m,cyc=True)
def shoes(m,w=1.0): [fuse([ball((0.42,0.24,0.15),(0.18,s*0.36*w,0.13)),ball((0.22,0.22,0.2),(0,s*0.36*w,0.2))],0.03,m,None,6) for s in (-1,1)]
def lapels(m,w=1.0):
    for s in (-1,1): tube([(onf(s*0.05,1.0,w),s*0.05,1.0),(onf(s*0.16,1.45,w),s*0.16,1.45),(onf(s*0.30,1.85,w),s*0.32,1.88)],0.055,m,radii=[0.3,1.6,1.0])
def seam(y,m,w=1.0): tube([(onf(y,z,w,0.02),y,z) for z in (0.5,0.8,1.1,1.4,1.7,1.95)],0.012,m)
def arm(m,cuff=None,fur_=False,pal='rac'): # hangs from (0,0,0) down, slight bend; paw at z~-1.05
    pts=[(0,0,0.02),(0.02,0,-0.38),(0.10,0,-0.80)]
    if fur_: a=fuse([tube(pts,0.17,DARK,None,[1.1,1,0.85])],0.03,DARK,None,4); fur(a,40000,lambda P:np.tile([0,0,-1.0],(len(P),1)),lambda P:np.full(len(P),0.12),lambda P:np.array(PAL[pal]['base'])*rs.uniform(0.5,1.5,(len(P),1)),faces=260)
    else: tube(pts,0.20,m,None,[1.12,1.0,1.0]); tube([(0.10-0.01,0,-0.74),(0.11,0,-0.84)],0.225,cuff or m)
    ball((0.2,0.225,0.2),(0,0,0.0),m or DARK) if not fur_ else None
    pw=fuse([ball((0.13,0.15,0.16),(0.14,0,-0.96))]+[tube([(0.17,-0.10+0.066*k,-1.02),(0.20,-0.115+0.076*k,-1.16),(0.18,-0.115+0.076*k,-1.25)],0.036,DARK,None,[1.1,1,0.7]) for k in range(4)]+[tube([(0.18,-0.12,-0.94),(0.24,-0.21,-1.01),(0.25,-0.22,-1.08)],0.036,DARK,None,[1.1,1,0.7])],0.012,PAWM,None,4); fur(pw,9000,lambda P:np.tile([0.1,0,-1.0],(len(P),1)),lambda P:np.full(len(P),0.05),lambda P:np.array([0.045,0.034,0.05])*rs.uniform(0.6,1.8,(len(P),1)),faces=700)
PAWM=mat('pawm',(0.035,0.028,0.026),0.5,bump=('n',40,0.3))
BL=cloth('bl',(0.62,0.25,0.035)); BRN=cloth('brn',(0.20,0.075,0.03)); GREY=cloth('grey',(0.05,0.075,0.16)); WHT=cloth('wht',(0.88,0.86,0.80)); SAIL=WHT; RED_=cloth('red_',(0.80,0.03,0.035)); VEL=cloth('vel',(0.55,0.02,0.22)); ROY=cloth('roy',(0.75,0.02,0.03)); BUR=cloth('bur',(0.50,0.27,0.09),b=('weave',34,0.6)); GRN_=cloth('grn_',(0.02,0.42,0.17)); CRMV=cloth('crmv',(0.95,0.70,0.22)); GOLD_=mat('gold_',(1.0,0.62,0.08),0.28,0.75); STRP_=cloth('strp',(0.55,0.75,0.98)); LEAT=mat('leat',(0.16,0.055,0.025),0.4,coat=0.3); ROPE=cloth('rope',(0.90,0.70,0.36),b=('weave',25,1)); BLACKH=mat('blackh',(0.018,0.022,0.045),0.4,coat=0.2)
def tail(pal='rac'):
    a=[(0,0,0),(-0.1,0.45,-0.05),(-0.1,0.95,0.18),(-0.1,1.25,0.62),(-0.1,1.28,1.08)]; o=fuse([tube(a,0.24,DARK,None,[0.7,1,1.1,1.0,0.5])],0.03,DARK,None,4); A=np.array(a); 
    def par(P): d=np.linalg.norm(P[:,None]-CEN[None],axis=2); return d.argmin(1)/(len(CEN)-1),CEN[d.argmin(1)]
    CEN=np.array([tuple(sum(math.comb(4,i)*u**i*(1-u)**(4-i)*A[i] for i in range(5))) for u in np.linspace(0,1,60)]); TAN=np.gradient(CEN,axis=0)
    def comb(P): i=(par(P)[0]*59).astype(int); T_=TAN[i]; return T_/np.linalg.norm(T_,axis=1,keepdims=True)
    fur(o,110000,comb,lambda P:np.full(len(P),0.24),lambda P:np.where(((par(P)[0]*5.5+0.25)%1>0.5)[:,None],np.array(PAL[pal]['dark'])*1.4,np.array(PAL[pal]['lite'])*0.55)*rs.uniform(0.6,1.3,(len(P),1)),lift=0.8,faces=900,tufts=60)
def B_bare(): bodyfur(None)
def B_coat(): shoes(LEAT); trousers(GREY,0.18); torso(BL,0.42,2.12,0.20); lapels(BRN); buttons((-0.13,0.13),(0.8,1.05,1.3),GOLD_); seam(0,DARK); [tube([(0.45*math.cos(a)*1.0,0.50*math.sin(a),1.98+0.05*math.sin(a*3+k)-0.10*k) for a in [2*math.pi*j/16 for j in range(16)]],0.13,RED_,cyc=True) for k in range(2)]; tube([(0.50,0.12,1.85),(0.70,0.18,1.5),(0.78,0.20,1.15)],0.12,RED_,radii=[1,1.1,1.0])
def B_leech(): bodyfur(None,-1,0.75,90000); [cyl(0.36,0.24,(0,s*0.34,0.62),BRN) and ring_(0.37,0.055,BRN,(0,s*0.34,0.52)) for s in (-1,1)]; torso(WHT,0.62,2.12); buttons((0,),(1.05,1.35,1.65),BRN,0.035); [tube([(onf(s*0.30,z),s*0.30,z) for z in (0.72,1.0,1.3,1.6,1.85)],0.05,BRN) for s in (-1,1)]; ring_(0.735,0.05,BRN,(0,0,0.74),sc=(0.92,1.06))
def ruff(z=2.02,R1=0.62):
    bm=bmesh.new(); n=240; rows=[]
    for j in range(6):
        u=j/5; rows.append([bm.verts.new(((0.30+(R1-0.30)*u)*math.cos(a)*1.0,(0.32+(R1+0.04-0.32)*u)*math.sin(a),z+u*0.085*math.sin(a*22)+0.03*u)) for a in [2*math.pi*k/n for k in range(n)]])
    for j in range(5):
        for k in range(n): bm.faces.new((rows[j][k],rows[j][(k+1)%n],rows[j+1][(k+1)%n],rows[j+1][k]))
    me=bpy.data.meshes.new('rf'); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new('rf',me),WHT); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=0.018
def B_tudor(): shoes(LEAT); [cyl(0.17,0.5,(0,s*0.34,0.42),WHT) for s in (-1,1)]; [ball((0.40,0.38,0.30),(0,s*0.34,0.72),CRMV) for s in (-1,1)]; [tube([(0.41*math.cos(a)*1.0,s*0.34+0.385*math.sin(a),0.72+h) for h in (-0.2,0,0.2)],0.03,VEL) for s in (-1,1) for a in [k*0.5-1.2 for k in range(6)]]; torso(VEL,0.80,2.05,0.5); seam(0,GOLD_); [tube([(onf(y,z),y,z) for z in (0.95,1.3,1.65,1.9)],0.014,GOLD_) for y in (-0.36,-0.18,0.18,0.36)]; buttons((0,),(0.95,1.15,1.35,1.55,1.75),GOLD_,0.035); ring_(0.80,0.05,LEAT,(0,0,0.98),sc=(0.92,1.02)); ruff()
def B_hermit(): bodyfur(None,-1,0.35,40000); torso(BUR,0.14,2.12,0.30); ring_(0.80,0.045,ROPE,(0,0,0.95),sc=(0.92,1.02)); tube([(0.76,0.12,0.95),(0.84,0.15,0.6),(0.85,0.13,0.35)],0.04,ROPE); [tube([(0.46*math.cos(a),0.54*math.sin(a),1.98-0.08*k) for a in [2*math.pi*j/16 for j in range(16)]],0.13,BUR,cyc=True) for k in range(2)]
def B_king():
    w=1.45; shoes(LEAT,1.25); [cyl(0.20,0.5,(0,s*0.42,0.42),WHT) for s in (-1,1)]; torso(ROY,0.34,2.10,0.25,w=w); torso(CRMV,0.60,2.0,0.1,w=0.62).location.x=0.09; [tube([(onf(y,z,w,0.10),y,z) for z in (0.7,1.1,1.5,1.85)],0.016,GOLD_) for y in (-0.22,0,0.22)]
    er=fuse([tube([(onf(s*0.52,0.42,w),s*0.55,0.42),(onf(s*0.5,1.0,w),s*0.50,1.0),(onf(s*0.42,1.5,w),s*0.42,1.5),(0.52,s*0.30,1.95)],0.15,WHT) for s in (-1,1)]+[tube([(0.46*math.cos(a),0.66*math.sin(a),1.98) for a in [2*math.pi*j/16 for j in range(16)]],0.19,WHT,cyc=True)],0.035,WHT,None,4)
    fur(er,90000,lambda P:np.tile([0.2,0,-1.0],(len(P),1)),lambda P:np.full(len(P),0.10),lambda P:np.where((((P[:,1]*4)%1-0.5)**2*3+((P[:,2]*3.2+np.floor(P[:,1]*4)*0.5)%1-0.5)**2<0.045)[:,None],0.015,0.80)*np.ones((len(P),3)),lift=0.8,faces=2600,tufts=0)
    tube([(onf(y,1.75-0.55*(1-(y/0.62)**2),w,0.20),y,1.75-0.55*(1-(y/0.62)**2)) for y in (-0.60,-0.4,-0.2,0,0.2,0.4,0.6)],0.05,GOLD_); ball((0.06,0.14,0.14),(1.0,0,1.13),GOLD_); ball((0.05,0.08,0.08),(1.06,0,1.13),mat('ruby',(0.5,0.0,0.02),0.05,coat=1))
def B_gent(): shoes(BLACKH); trousers(GREY,0.18); torso(GRN_,0.40,2.12,0.25); t=torso(CRMV,0.72,2.02,w=0.50); t.location.x=0.075; lapels(GRN_); buttons((0,),(0.95,1.2,1.45),GOLD_,0.04); [ball((0.10,0.17,0.10),(0.62,s*0.15,1.93),WHT) for s in (-1,1)]; ball(0.08,(0.70,0,1.92),WHT); tube([(0.80,0.05,1.2),(0.80,0.2,1.08),(0.76,0.34,1.18)],0.012,GOLD_)
def B_sleep(): torso(STRP_,0.40,2.12); [tube([(onf(y,z,1,0.028),y,z) for z in (0.42,0.8,1.2,1.6,1.95)],0.03,WHT) for y in (-0.60,-0.36,-0.12,0.12,0.36,0.60)]
ARMS={'bare':(None,None,True),'coat':(BL,BRN),'leech':(WHT,WHT),'tudor':(VEL,GOLD_),'hermit':(BUR,BUR),'king':(ROY,WHT),'gent':(GRN_,GRN_),'sleep':(STRP_,WHT)}
if os.environ.get('B'):
    for k in os.environ['B'].split(','):
        wipe()
        if k=='tail': setup(0.5,3.6,3.6); tail(); shot('/home/claude/jobs2/sp/tail.png'); continue
        setup(1.05,3.6,3.6); globals()['B_'+k](); shot(f'/home/claude/jobs2/sp/b_{k}.png'); wipe(); setup(-0.6,1.8,1.8); arm(*ARMS[k]); shot(f'/home/claude/jobs2/sp/a_{k}.png')
