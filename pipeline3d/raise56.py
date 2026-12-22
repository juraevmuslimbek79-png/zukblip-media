# Upgraded look for the Chicago short: real brick block with recessed windows, wet mud with ruts and puddles, neighbours, golden light. Stills only.
import os,sys
os.environ['OUT']='/home/claude/bl/still56'; os.makedirs(os.environ['OUT'],exist_ok=True)
S0=open('/home/claude/bl/anim_raise.py').read(); exec(S0[:S0.rindex("exec(SP[SP.index(")])
exec(open('/home/claude/bl/look56.py').read())
LZ=2.25
B5=empty(); [building(B5,(1-j)*6.0,j,s) for j,s in enumerate(('DRY GOODS','CAFE','HARDWARE'))]
par(mbox([(18.1,4.9,0.42,0,-2.5,0.2)],STN),B5)
for q in (-0.35,-2.3,-4.3): par(mbox([(18.8,0.42,0.42,0,q,-0.21)],TIM),B5)
par(mbox([(0.36,5.6,0.36,-8.7+k*1.45,-2.4,-0.6) for k in range(13)],TIMD),B5)
N5=[]
for k,(x,y) in enumerate(((21,-3.2),(-21,-3.2),(39.5,-3.2),(-39.5,-3.2))): e=empty((x,y,-0.1)); [building(e,(1-j)*6.0,j+k+1,s,8.6+0.5*((j+k)%3)) for j,s in enumerate(('BAKERY','HATS & BOOTS','TAILOR'))]; N5.append(e)
for r in range(3):
    for k in range(19): x=-8.6+k*0.956; inst(JP5,(x,-3.0+(0.1,-2.3,-4.2)[r],0),R.uniform(0,6)); 
    for k in range(19): x=-8.6+k*0.956; r==0 and inst(JB5,(x,-2.9,1.33),R.uniform(-0.9,0.9))
B5.location=(0,-3,LZ)
for k in range(5): # timber cribs
    for z in range(5): mbox([((1.5,0.22,0.24)[0] if z%2 else 0.22,0.22 if z%2 else 1.5,0.24,-7.2+k*3.6+(0 if z%2 else s*0.55),-6.3+(s*0.55 if z%2 else 0),0.12+0.24*z) for s in (-1,1)],TIM)
mudstreet()
ST5=[box(1.7,0.36,0.1,(0,-2.35+0.34*k,LZ+0.35-0.235*k),TIM) for k in range(11)]; [mbox([(0.1,0.1,1.0,s*0.85,-2.35+0.34*k,LZ+0.85-0.235*k)],TIMD) for k in (0,5,10) for s in (-1,1)]
for s,dz5,m5 in ((-1,0.17,TIMD),(1,0.17,TIMD),(-1,-0.95,TIM),(1,-0.95,TIM)): o=box(0.09,4.25,0.1 if dz5>0 else 0.3,(0,0,0),m5); o.location=(s*0.85,-0.65,LZ+dz5); o.rotation_euler=(-math.atan(0.235/0.34),0,0)
SG5=empty((5.7,-0.9,0)); par(mbox([(0.14,0.14,2.5,s*1.1,-0.1,1.1) for s in (-1,1)],TIMD),SG5); par(mbox([(2.7,0.1,1.25,0,0,1.95)],CRM5),SG5); text('LIFTING',(0,0.08,2.27),0.42,DKR,SG5); text('SHOPS OPEN',(0,0.08,1.68),0.34,DKB,SG5)
endset('n56')
for k in range(10): key='x%d'%k; WHO[key]=('worker','worker2','farmer','driver','worker2')[k%5]; person(key,WHO[key],(0,0,-60),0,1.9)
endset('ppl2'); PEOPLE=list(BB)
quality(os.environ.get('Q','video'))
def shot(n):
    clr(); mode('day'); use('people','ppl2','n56'); VIS.clear(); C.data.dof.use_dof=True
    light('gold')
    if n==0:
        cam((-6.8,12.2,2.1),(0.35,-3,4.75),(0,-1,2),23,9)
        P('bk',-4.3,4.6,0.02,0.03,2.4,s='_talk',amp=0); P('lady',0.0,-1.33,LZ-0.3,0,1.9,amp=0); P('kid',2.6,2.4,0,0,1.5,s='_shock',amp=0)
        for k,x in enumerate((-8.2,-6.6,-5.0,-2.4,2.2,3.7,7.6,9.0)): P('x%d'%k,x,-1.9+0.15*(k%2),0.02,0,2.0,s='' if k%3 else '_talk',amp=0)
    else:
        cam((-6.6,4.2,1.25),(-1.9,-3.0,1.95),(-3.4,-0.9,1.2),24,6)
        for k,x in enumerate((-6.3,-4.9,-1.7,2.0,3.6,5.2)): P('x%d'%k,x,-1.75+0.1*(k%2),0.02,0,2.0,s='' if k%2 else '_talk',amp=0)
        P('lady',0.0,-1.33,LZ-0.3,0,1.9,amp=0); P('bk',-3.3,-0.5,0.02,0,2.3,s='_talk',amp=0)
    for k in PEOPLE:
        if k not in VIS: BB[k].location=(0,0,-60)
    S.render.filepath=f"{os.environ['OUT']}/s{n}_{os.environ.get('PCT','100')}.png"; bpy.ops.render.render(write_still=True)
import time
for n in [int(q) for q in os.environ.get('SH','0,1').split(',')]: t0=time.time(); shot(n); print('SHOT',n,round(time.time()-t0,1),flush=True)

