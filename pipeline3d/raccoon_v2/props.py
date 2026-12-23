exec(open('/home/claude/jobs2/body.py').read().split("if os.environ.get('B')")[0])
def holdhead():
    H0=emp((0,0,0),(0,0,0.30)); o=fuse([ball((0.97,1.03,0.91),(0,0,0.08)),ball((0.62,0.54,0.52),(0.12,0.56,-0.26)),ball((0.62,0.54,0.52),(0.12,-0.56,-0.26)),ball((0.62,0.40,0.31),(0.72,0,-0.22)),ball((0.36,0.30,0.215),(1.17,0,-0.23))],0.04,DARK,H0,6); o.is_holdout=True; return H0
def disc(R1,h,loc,m,p,rot=(0,0,0),r2=None): return cyl(R1,h,loc,m,p,rot,r2,64)
def par_all(p,before): 
    for o in bpy.data.objects:
        if o not in before and o.parent is None and o is not p: o.parent=p
FELT=GREY; STRAW=cloth('straw',(0.95,0.66,0.16),b=('weave',30,1)); BEARDG=mat('bg',(0.55,0.52,0.47),0.6); PAPER=mat('paper',(0.95,0.82,0.55),0.85,var=(3,0.85,1.1)); WOODD=mat('woodd',(0.16,0.075,0.03),0.45,var=(6,0.5,1.5),coat=0.2); WOODL=mat('woodl',(0.62,0.27,0.075),0.6,var=(6,0.6,1.3)); PEW=mat('pew',(0.60,0.72,0.85),0.3,0.7); WATR=mat('watr',(0.25,0.42,0.45),0.05); BEER=mat('beer',(0.55,0.22,0.02),0.08,coat=1); FOAM=mat('foam',(0.9,0.85,0.72),0.9,bump=('n',30,0.6)); LEECH=mat('leech',(0.13,0.02,0.16),0.2,coat=0.8,var=(7,0.6,1.8)); PORC=mat('porc',(0.75,0.76,0.80),0.12,coat=1)
def hats(k):
    H0=holdhead(); bf=set(bpy.data.objects); e=emp((-0.02,0,0.80),(0,-0.06,0),1.14); 
    if k=='flat': fuse([ball((0.72,0.62,0.20),(0.05,0,0.10)),ball((0.55,0.58,0.14),(0.10,0,0.0))],0.03,GREY,e,8); fuse([ball((0.34,0.40,0.045),(0.62,0,-0.02))],0.02,GREY,e,4); ball((0.05,0.05,0.03),(0.05,0,0.30),GREY,e)
    if k=='straw': disc(0.98,0.05,(0,0,0.02),STRAW,e); disc(0.55,0.42,(0,0,0.22),STRAW,e,r2=0.46); disc(0.565,0.12,(0,0,0.09),RED_,e,r2=0.55)
    if k=='tudor': fuse([ball((0.70,0.66,0.15),(0,0,0.16)),ball((0.56,0.56,0.12),(0,0,0.02))],0.03,VEL,e,6); [ball(0.05,(0.60*math.cos(a),0.60*math.sin(a),0.03),GOLD_,e,sub=2) for a in [2*math.pi*j/18 for j in range(18)]]; strands([[ (0.2+0.0*u,-0.35-0.75*u+R.uniform(-.0,.0),0.22+0.55*math.sin(u*2.4)),(0.22+R.uniform(-.1,.1),-0.35-0.75*u-0.16*(1-u*0.5),0.22+0.55*math.sin(u*2.4)+s*0.14*(1.1-u)),(0.2+R.uniform(-.1,.1),-0.35-0.75*u-0.30*(1-u*0.5),0.22+0.55*math.sin(u*2.4)+s*0.20*(1.1-u)-0.04)] for u in [j/160 for j in range(160)] for s in (-1,1)],0.012,WHT,e)
    if k=='top': disc(0.78,0.05,(0,0,0.02),BLACKH,e); disc(0.52,0.85,(0,0,0.45),BLACKH,e,r2=0.58); disc(0.545,0.16,(0,0,0.13),GRN_,e,r2=0.55); m_=emp((1.0,0.38,-0.80),(0,0.0,0.35),1,e); tube([(0,0.25*math.cos(a),0.25*math.sin(a)) for a in [2*math.pi*j/24 for j in range(24)]],0.022,GOLD_,m_,cyc=True); tube([(0,0.22,-0.12),(-0.1,0.42,-0.5),(-0.3,0.45,-0.95)],0.010,GOLD_,m_)
    if k=='crown':
        disc(0.56,0.20,(0,0,0.10),GOLD_,e,r2=0.60)
        for j in range(8): a=2*math.pi*j/8; ball((0.10,0.10,0.17),(0.60*math.cos(a),0.60*math.sin(a),0.30),GOLD_,e,sub=3); ball(0.055,(0.62*math.cos(a),0.62*math.sin(a),0.49),WHT,e,sub=3); ball(0.055,(0.60*math.cos(a+0.39),0.60*math.sin(a+0.39),0.10),mat('rb%d'%j,((0.5,0,0.02),(0.0,0.08,0.5))[j%2],0.08,coat=1),e,sub=3)
        ball((0.52,0.52,0.32),(0,0,0.20),ROY,e)
    if k=='night': 
        tube([(0,0,0.02),(0,0,0.35),(-0.05,0.30,0.72),(-0.05,0.85,0.62),(0,1.15,0.12)],0.56,STRP_,e,[1.08,0.95,0.62,0.30,0.12]); tube([(0.60*math.cos(a),0.60*math.sin(a),0.02) for a in [2*math.pi*j/20 for j in range(20)]],0.095,WHT,e,cyc=True); p=ball(0.17,(0,1.16,0.02),WHT,e); 
    par_all(H0,bf)
    if k in('hermit','kbeard','hbeard'):
        A=np.array((0.74,0.74,0.78)) if k=='hermit' else np.array((0.85,0.22,0.03)) if k=='kbeard' else np.array((0.74,0.74,0.78))
    if k in('kbeard','hbeard'):
        for o in bpy.data.objects: o.is_holdout=False; o.hide_render=o.type=='MESH'
        src=fuse([ball((0.35,0.62,0.30),(0.52,0,-0.52)),ball((0.3,0.5,0.25),(0.72,0,-0.42))],0.04,DARK,H0,4); src.hide_render=True; fur(src,34000 if k=='hbeard' else 20000,lambda P:np.stack([0.35-0*P[:,0],P[:,1]*0.25,-np.ones(len(P))],1),lambda P:np.full(len(P),0.80 if k=='hbeard' else 0.40),lambda P:A*rs.uniform(0.5,1.35,(len(P),1)),H0,keep=lambda P:(P[:,2]<-0.36)&(P[:,2]>-0.70)&(P[:,0]>0.30),lift=0.35,messy=0.16,tufts=230,faces=500,cut=True)
    if k=='hermit': s2=fuse([ball((0.95,1.02,0.90),(-0.04,0,0.12))],0.05,DARK,H0,2); fur(s2,42000,lambda P:np.stack([-0.25*np.ones(len(P)),P[:,1]*1.0,-0.75*np.ones(len(P))],1),lambda P:np.full(len(P),0.50),lambda P:A*rs.uniform(0.45,1.3,(len(P),1)),H0,keep=lambda P:(P[:,2]>0.42)&(P[:,0]<0.62)|((np.abs(P[:,1])>0.72)&(P[:,0]<0.25)&(P[:,2]>-0.2)),lift=0.5,messy=0.30,tufts=420,faces=900,cut=True); s2.hide_render=True
def P_pole(): tube([(0,0,-3.3),(0,0.03,0),(0,0,3.3)],0.045,WOODL); tube([(0,0,3.2),(0,0.02,3.5)],0.03,STEEL)
def P_clock():
    ball((0.42,0.95,0.95),(0,0,0),BRASS); disc(0.80,0.1,(0.38,0,0),PORC,None,(0,H,0)); [box((0.03,0.05,0.16),(0.45,0.64*math.sin(a),0.64*math.cos(a)),DARK,rot=(-a,0,0)) for a in [math.pi*j/6 for j in range(12)]]; box((0.03,0.07,0.52),(0.47,0.12,0.2),DARK,rot=(-0.5,0,0)); box((0.03,0.05,0.62),(0.48,-0.24,0.12),DARK,rot=(1.0,0,0)); [ball((0.32,0.36,0.26),(0,s*0.55,0.98),BRASS,rot=(-s*0.55,0,0)) for s in (-1,1)]; tube([(0,-0.05,1.0),(0,0,1.35),(0,0.05,1.0)],0.05,BRASS); [tube([(0,s*0.5,-0.8),(0,s*0.75,-1.15)],0.08,BRASS) for s in (-1,1)]
def P_window():
    [box(s,l,WOODL,bev=0.03) for s,l in (((0.35,0.28,3.7),(0,-1.5,0)),((0.35,0.28,3.7),(0,1.5,0)),((0.40,3.28,0.26),(0,0,1.75)),((0.5,3.7,0.26),(0.1,0,-1.85)))]
def P_sash(): [box(s,l,WHT,bev=0.02) for s,l in (((0.14,0.13,3.3),(0,0,0)),((0.14,2.8,0.13),(0,0,0.05)),((0.14,0.13,3.3),(0,-1.33,0)),((0.14,0.13,3.3),(0,1.33,0)))]
def P_leech(): fuse([tube([(0,-0.85,0),(0,-0.4,0.16),(0,0.1,0.02),(0,0.55,0.18),(0,0.9,0.02)],0.17,DARK,None,[0.5,1.0,1.25,1.0,0.35])]+[],0.02,LEECH,None,5); [ball(0.10,(0.20,0.66+s*0.10,0.32),WHT) and ball(0.055,(0.28,0.66+s*0.10,0.32),DARK) for s in (-1,1)]
def P_jar():
    o=disc(0.62,1.5,(0,0,0),GLASS,None); disc(0.56,1.1,(0,0,-0.15),mat('jw',(0.30,0.42,0.30),0.2),None); disc(0.66,0.14,(0,0,0.82),WOODD,None); [tube([(0.55,-0.35+0.35*j,-0.55+0.3*((j*7)%3)),(0.62,-0.25+0.35*j,-0.35+0.3*((j*7)%3)),(0.56,-0.15+0.35*j,-0.5+0.3*((j*7)%3))],0.07,LEECH,radii=[0.5,1.2,0.5]) for j in range(3)]; box((0.04,0.8,0.34),(0.64,0,0.42),PAPER)
def P_bucket(): disc(0.55,1.0,(0,0,0),WOODL,None,r2=0.68); [disc(r,0.10,(0,0,z),STEEL,None,r2=r+0.012) for r,z in ((0.585,-0.3),(0.655,0.3))]; [box((0.02,0.02,1.0),(0.62*math.cos(a),0.62*math.sin(a),0),DARK,rot=(0,0,0)) for a in ()]; tube([(0,-0.66,0.42),(0,-0.45,0.95),(0,0.45,0.95),(0,0.66,0.42)],0.03,STEEL)
def P_stool():
    box((1.3,2.1,1.15),(-0.2,0,-0.35),ROY,bev=0.08); box((1.4,2.2,0.14),(-0.2,0,0.28),WOODD,bev=0.05); box((0.25,2.2,2.3),(-0.85,0,1.2),ROY,bev=0.15); [ball(0.05,(0.48,-0.95+0.19*j,z),GOLD_,sub=2) for j in range(11) for z in (0.13,-0.82)]; [ball(0.20,(-0.85,s*1.0,2.42),GOLD_) for s in (-1,1)]
def P_jug(): fuse([ball((0.42,0.42,0.5),(0,0,-0.15)),cyl(0.22,0.7,(0,0,0.4),r2=0.28)],0.03,PEW,None,5); tube([(0,0.25,0.65),(0,0.72,0.45),(0,0.42,-0.05)],0.055,PEW); disc(0.24,0.05,(0,0,0.74),PEW,None)
def P_towel():
    bm=bmesh.new(); g_=[[bm.verts.new((0.07*math.sin(y*14+z)+0.05*math.sin(y*6+z*2),y*(1+0.04*z),z)) for y in [-0.7+1.4*k/60 for k in range(61)]] for z in [0.8-1.6*j/40 for j in range(41)]]; [bm.faces.new((g_[j][k],g_[j][k+1],g_[j+1][k+1],g_[j+1][k])) for j in range(40) for k in range(60)]; me=bpy.data.meshes.new('tw'); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new('tw',me),WHT); sd=o.modifiers.new('s','SOLIDIFY'); sd.thickness=0.04
    [box((0.03,1.35,0.06),(0.13,0,z),ROY,bev=0.01) for z in (-0.55,-0.42)]
def P_mug(): disc(0.52,1.2,(0,0,0),WOODL,None,r2=0.46); [disc(r,0.12,(0,0,z),PEW,None) for r,z in ((0.535,-0.42),(0.50,0.40))]; fuse([ball(0.2,(0.2*math.cos(a),0.33*math.sin(a),0.64+0.05*math.sin(a*3))) for a in [j*0.8 for j in range(8)]]+[ball((0.4,0.42,0.18),(0,0,0.62)),ball((0.1,0.12,0.25),(0.44,-0.2,0.45))],0.03,FOAM,None,4); tube([(0,0.45,0.35),(0,0.95,0.25),(0,0.92,-0.3),(0,0.48,-0.35)],0.08,WOODL)
def P_barrel(): loft_=[disc(0.80+0.28*math.cos((j-4)*0.33),0.27,(0,0,-1.05+0.262*j),WOODL,None,r2=0.80+0.28*math.cos((j-3)*0.33)) for j in range(8)]; [disc(r,0.12,(0,0,z),STEEL,None) for r,z in ((1.0,-0.85),(1.095,-0.35),(1.095,0.25),(1.0,0.78))]
def P_scissors():
    for s in (-1,1): box((0.05,0.16,1.35),(0.03*s,s*0.17,0.5),STEEL,rot=(-s*0.26,0,0)); tube([(0.03*s,s*-0.30+0.22*math.cos(a),-0.55+0.27*math.sin(a)) for a in [2*math.pi*j/16 for j in range(16)]],0.06,BLACKH,cyc=True)
    ball(0.07,(0.1,0,0.02),BRASS)
def P_scroll(): box((0.05,1.5,2.0),(0,0,0),PAPER,bev=0.01); [cyl(0.13,1.75,(0.03,0,z),PAPER,None,(H,0,0)) for z in (1.0,-1.0)]; [box((0.02,1.05-0.35*(j%3==2),0.045),(0.04,-0.0,0.40-0.17*j),DARK) for j in range(5)]; ball((0.06,0.17,0.17),(0.06,0.45,-0.68),mat('wax',(0.4,0.01,0.01),0.25,coat=1))
def P_bag(): fuse([ball((0.6,0.72,0.62),(0,0,-0.15)),ball((0.3,0.32,0.3),(0,0,0.42)),ball((0.35,0.42,0.12),(0,0,0.72))],0.04,BUR,None,6); tube([(0.33*math.cos(a),0.36*math.sin(a),0.50) for a in [2*math.pi*j/16 for j in range(16)]],0.05,ROPE,cyc=True); [disc(0.17,0.05,(0.55+0.05*(j%2),-0.7+0.28*j,-0.72),GOLD_,None,(0.3*j,H*0.6,0)) for j in range(6)]
def P_coin(): disc(0.8,0.13,(0,0,0),mat('cop',(0.70,0.30,0.13),0.25,1),None,(0,H,0)); disc(0.66,0.16,(0,0,0),mat('cop2',(0.55,0.22,0.09),0.35,1),None,(0,H,0)); text_('1',0.95)
def text_(s,sz): c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=sz; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=0.03; c.font=bpy.data.fonts.load('/home/claude/zukblip-media/pipeline/Poppins-Bold.ttf',check_existing=True); o=bpy.data.objects.new('t',c); COL.objects.link(o); o.location=(0.09,0,-0.03); o.rotation_euler=(H,0,H); c.materials.append(BRASS)
def P_hut():
    ST=mat('hst',(0.24,0.22,0.19),0.9,bump=('leather',5,1),var=(4,0.5,1.4)); fuse([ball((0.35,0.42+0.12*R.random(),0.34),(R.uniform(-.1,.1),1.55*math.cos(a)*(1+0.03*k),-1.2+0.62*k+0.0*a)) for k in range(4) for a in (0,math.pi)]+[ball((0.4,0.45,0.40),(R.uniform(-.1,.1),1.65*math.cos(a),0.95+1.1*math.sin(a))) for a in [math.pi*j/8 for j in range(9)]],0.05,ST,None,2)
    ball((0.3,1.45,1.55),(-0.6,0,0.05),DARK); strands([[(0.1,1.9*math.cos(a)*(q:=R.uniform(0.75,1.05)),1.05+1.35*math.sin(a)*q),(0.45,2.0*math.cos(a)*q,0.95+1.3*math.sin(a)*q-0.2),(0.55,2.15*math.cos(a)*q+R.uniform(-.1,.1),0.75+1.2*math.sin(a)*q-0.55)] for a in [math.pi*R.random() for _ in range(2600)]],0.022,STRAW)
PR={'pole':(0.1,7.4),'clock':(0.05,3.2),'window':(0,4.2),'sash':(0,4.2),'leech':(0.1,2.4),'jar':(0,2.2),'bucket':(0.15,2.2),'stool':(0.8,4.0),'jug':(0,2.2),'towel':(0,2.0),'mug':(0,2.4),'barrel':(0,2.8),'scissors':(0.2,2.6),'scroll':(0,2.8),'bag':(0,2.2),'coin':(0,2.0),'hut':(0.2,5.4)}
for k in os.environ.get('P','').split(','):
    if not k: continue
    wipe()
    if k.startswith('H:'): setup(0.0,4.2,4.2); hats(k[2:]); shot(f'/home/claude/jobs2/sp/hat_{k[2:]}.png')
    else: cz,sz=PR[k]; setup(cz,sz,sz); globals()['P_'+k](); shot(f'/home/claude/jobs2/sp/p_{k}.png')
