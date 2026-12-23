import json; from sfxlib import *
n='lighthouse'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.3)
M.bed(220,2200,0.04)
T=[5.737,10.899,17.661,22.242,26.394,30.446,35.878,38.649]
for t in T: M.add(t-0.1,whoosh(),0.12)
P_=lambda t,v=0.3: M.add(t,pop(),v)
def surf(a,b,v=0.08):
    t=a
    while t<b: M.add(t,lp(nz(1.6),900)*np.sin(np.linspace(0,np.pi,int(1.6*SR)))**2*1.6,v); t+=1.9
def push(a,b,step=1.33,v=0.12):
    t=a
    while t<b: M.add(t,thud(),v); M.add(t+0.05,clang(),0.04); t+=step
push(0.2,5.6); P_(0.7); M.add(0.75,ding(1320),0.16)
surf(5.8,10.8,0.05); P_(6.1); M.add(6.15,ding(990),0.15); P_(8.7); M.add(8.75,sparkle(),0.14)
surf(10.9,17.5,0.13); M.add(12.0,splash(),0.15); M.add(13.0,thud(),0.2); M.add(14.0,splash(),0.14); P_(13.4); M.add(13.45,boing(),0.12)
P_(18.0); M.add(18.05,ding(1320),0.15)
for k in range(8): M.add(18.4+0.4*k,clang(),0.05)
P_(19.6)
for k in range(8): M.add(22.4+0.25*k,clang(),0.06)
P_(22.9); M.add(22.95,sparkle(),0.18)
push(26.4,30.3,1.25,0.14); P_(26.9); M.add(26.95,ding(1568),0.16)
push(30.5,35.7,0.5,0.07); P_(30.8); M.add(30.85,ding(1320),0.16); P_(33.1); M.add(33.15,sparkle(),0.18)
surf(35.9,38.5,0.04); P_(36.4); M.add(36.45,sparkle(),0.2)
for k in range(4): M.add(39.0+1.0*k,ding(1320 if k%2==0 else 880),0.12)
M.finish(n)
