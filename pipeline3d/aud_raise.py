import json; from sfxlib import *
n='raise'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.3)
M.bed(220,2200,0.04)
T=[5.936,11.176,16.956,22.422,27.259,33.415,39.887,44.926]
for t in T: M.add(t-0.1,whoosh(),0.12)
P_=lambda t,v=0.3: M.add(t,pop(),v)
def slosh(a,b,v=0.08):
    t=a
    while t<b: M.add(t,lp(nz(0.3),300)*env(0.3,4)*1.5,v); t+=0.55
slosh(0.0,5.9); P_(0.6); P_(1.4); M.add(1.45,ding(1320),0.18)
slosh(6,11,0.05); P_(7.0); M.add(7.05,ding(990),0.15)
slosh(11.2,16.9,0.09); P_(12.4); M.add(12.45,ding(1320),0.18); P_(14.2); M.add(14.25,thud(),0.3)
for k in range(4): M.add(17.8+0.2*k,boing(),0.12)
M.add(17.2,sweep(300,900,1.2,1),0.12); P_(17.2)
P_(22.7); M.add(22.75,sparkle(),0.2); P_(24.8)
for k in range(19): M.add(27.5+k*0.07,clang(),0.05)
P_(27.9); M.add(27.95,ding(1568),0.2); P_(30.7); M.add(30.75,sparkle(),0.2)
M.add(34.0,ding(2600),0.2)
for k in range(6):
    t=34.3+0.9*k
    for j in range(4): M.add(t+0.03*j,clang(),0.05)
    M.add(t+0.05,thud(),0.15)
P_(40.1); M.add(40.15,sparkle(),0.2)
for k in range(4): M.add(40.0+1.1*k,ding(1320 if k%2==0 else 880),0.12)
P_(45.2); M.add(45.25,sparkle(),0.22); M.add(47.0,ding(1320),0.2); M.finish(n)
