import json; from sfxlib import *
n='fakeparis'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.3)
M.bed(220,2200,0.04)
T=[5.019,9.501,15.036,20.208,25.86,31.347,35.84,40.119]
for t in T: M.add(t-0.1,whoosh(),0.12)
P_=lambda t,v=0.3: M.add(t,pop(),v)
def drone(a,b,v=0.06):
    t=a
    while t<b: M.add(t,lp(nz(0.5),180)*env(0.5,2)*1.5,v); t+=0.4
drone(0,5.0); P_(0.6); M.add(0.65,ding(1320),0.15); P_(2.1)
for k in range(3): M.add(5.9+0.7*k,thud(),0.18)
P_(6.0); M.add(6.05,ding(660),0.15)
drone(9.5,15.0,0.05); P_(9.9); P_(12.3); M.add(12.35,sparkle(),0.2)
for k in range(6): M.add(15.5+0.6*k,clang(),0.06)
P_(15.3); P_(17.6); M.add(17.65,ding(1320),0.15)
P_(20.4); M.add(20.45,ding(990),0.15); P_(23.2)
for k in range(14): M.add(26.0+0.38*k,ding(1760 if k%2 else 1320),0.05)
P_(26.3); M.add(26.35,sparkle(),0.2)
drone(31.3,35.8,0.07); M.add(32.2,sweep(900,300,1.2,1),0.12); P_(32.3)
P_(36.0); M.add(36.05,sparkle(),0.22); P_(38.0); M.add(38.05,thud(),0.25)
M.add(40.6,thud(),0.3); M.add(41.4,thud(),0.3); P_(40.5); M.add(43.0,sparkle(),0.22); M.add(44.2,ding(1320),0.2); M.finish(n)
