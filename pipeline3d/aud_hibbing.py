import json; from sfxlib import *
n='hibbing'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.3)
M.bed(220,2200,0.04)
T=[4.3,7.3,11.3,15.2,17.5,21.8,24.0,27.0,28.3,34.4,36.6,38.3,40.8,44.6,46.7,50.8]
for t in T: M.add(t-0.1,whoosh(),0.12)
def run(a,b,v=0.12,p=0.23,lo=60,hi=500):
    t=a
    while t<b: M.add(t,bp(nz(0.16),lo,hi)*env(0.16,6)*1.6,v); t+=p
def chug(a,b,v=0.1): run(a,b,v,0.18,80,700)
P_=lambda t,v=0.3: M.add(t,pop(),v)
chug(0.0,4.3,0.12); run(0.0,4.3,0.06,0.11,40,250)
P_(4.6); P_(6.0); M.add(6.05,ding(1320),0.2)
M.add(8.9,sweep(400,900,0.6,1),0.15); P_(8.7); M.add(8.75,sparkle(),0.22)
for k in range(18): M.add(11.7+k*0.07,ding(1700+40*k),0.06)
P_(15.3); for_=[M.add(15.6+k*0.15,boing(),0.12) for k in range(4)]
for k in range(3): M.add(17.9+0.9*k,thud(),0.35); run(17.9+0.9*k,18.6+0.9*k,0.08,0.12)
for k in range(8): M.add(21.9+k*0.12,clang(),0.06)
chug(24.0,28.3,0.14); M.add(25.6,sweep(900,500,0.6,1),0.08); P_(27.1); M.add(27.15,ding(1320),0.2)
run(28.3,34.4,0.05,0.2,40,250); [M.add(29.5+k*0.9,ding(2600),0.04) for k in range(5)]
chug(34.4,36.9,0.12); M.add(36.9,sweep(600,150,0.7,2),0.15); M.add(37.6,thud(),0.7); M.add(37.65,clang(),0.2)
for k in range(14): M.add(37.7+k*0.07,lp(nz(0.08),1600)*env(0.08,9)*2,0.2)
P_(37.7); P_(38.6); M.add(38.65,ding(1320),0.18)
chug(40.8,44.6,0.08); P_(41.2); P_(42.3); M.add(42.35,ding(1568),0.22); M.add(42.4,sparkle(),0.2)
for k in range(4): M.add(44.7+k*0.2,thud(),0.2)
M.add(45.6,sparkle(),0.22); run(46.7,50.8,0.08,0.15,80,600); P_(47.0); M.add(48.0,ding(990),0.15); M.add(48.3,ding(990),0.15)
P_(51.0); M.add(51.05,sparkle(),0.22); M.add(53.0,ding(1320),0.2); M.finish(n)
