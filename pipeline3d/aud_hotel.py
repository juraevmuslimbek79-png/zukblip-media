import json; from sfxlib import *
n='hotel'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.3)
M.bed(220,2200,0.04)
T=[4.977,10.693,14.203,18.417,22.814,26.481,31.338,35.89]
for t in T: M.add(t-0.1,whoosh(),0.12)
P_=lambda t,v=0.3: M.add(t,pop(),v)
def surf(a,b,v=0.08):
    t=a
    while t<b: M.add(t,lp(nz(1.6),900)*np.sin(np.linspace(0,np.pi,int(1.6*SR)))**2*1.6,v); t+=1.9
def chug(a,b,step=0.32,v=0.07):
    t=a
    while t<b: M.add(t,bp(nz(0.18),200,2500)*env(0.18,10),v); t+=step
chug(0.0,4.9); M.add(0.4,sweep(700,690,1.2,1),0.1); P_(1.5); M.add(1.55,ding(1320),0.16)
surf(5,10.6,0.06); P_(5.4); M.add(5.45,ding(990),0.15); P_(7.6)
surf(10.7,14.1,0.12); M.add(11.6,splash(),0.15); M.add(12.6,thud(),0.25); M.add(13.2,splash(),0.12)
P_(14.9); M.add(14.95,ding(1320),0.15); M.add(16.8,boing(),0.12)
for k in range(8): M.add(18.6+0.45*k,clang(),0.05)
P_(20.0); M.add(20.05,sparkle(),0.18)
for k in range(10): M.add(23.0+0.28*k,thud(),0.09)
P_(23.5); M.add(23.55,ding(1568),0.18)
for k in range(6): M.add(26.5+0.12*k,sweep(720,700,1.0,1),0.06)
chug(27.0,35.8,0.25,0.08); P_(27.0); M.add(27.05,sparkle(),0.18)
surf(31.4,35.8,0.04); P_(32.9); M.add(32.95,ding(1320),0.16)
P_(36.8); M.add(36.85,sparkle(),0.2)
for k in range(4): M.add(38.9+1.0*k,ding(1320 if k%2==0 else 880),0.12)
M.finish(n)
