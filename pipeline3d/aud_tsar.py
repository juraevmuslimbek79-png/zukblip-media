import json; from sfxlib import *
n='tsar'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.3)
M.bed(220,2200,0.04)
T=[4.65,9.644,14.766,18.571,25.296,29.63,34.019,39.13]
for t in T: M.add(t-0.1,whoosh(),0.12)
P_=lambda t,v=0.3: M.add(t,pop(),v)
def rumble(a,b,v=0.1,f=140):
    x=lp(nz(b-a),f)*(1+0.4*np.sin(np.linspace(0,(b-a)*2*np.pi*9,int((b-a)*SR)))); x[:2400]*=np.linspace(0,1,2400); x[-2400:]*=np.linspace(1,0,2400); M.add(a,x*3,v)
def tick(a,b,step=0.12,v=0.05):
    t=a
    while t<b: M.add(t,tone(2400,0.03,40),v); t+=step
rumble(0.1,4.6,0.12); P_(0.7); M.add(0.75,ding(1320),0.15); M.add(2.0,thud(),0.15); M.add(3.3,thud(),0.15)
P_(4.9); M.add(4.95,ding(990),0.15); P_(6.4); P_(7.7); M.add(7.75,sparkle(),0.14)
tick(9.7,14.6); M.add(11.3,thud(),0.06); M.add(12.6,thud(),0.06); M.add(13.6,boing(),0.1)
P_(15.4); M.add(15.45,sparkle(),0.18)
for k in range(10): M.add(15.2+0.12*k,ding(2600+150*k),0.05)
rumble(18.6,25.2,0.13); P_(18.9); M.add(18.95,ding(1320),0.15); P_(21.2); M.add(21.25,ding(1568),0.15); P_(23.2); M.add(23.25,ding(1760),0.15)
rumble(25.3,29.6,0.14); P_(25.6); M.add(25.65,ding(1320),0.15); P_(27.6)
rumble(29.6,34.0,0.12); M.add(30.2,splash(),0.2); M.add(31.0,splash(),0.18); M.add(31.4,thud(),0.25); P_(31.5); M.add(31.55,boing(),0.14)
rumble(34.0,38.0,0.2,200); M.add(34.6,splash(),0.15); M.add(35.6,splash(),0.15); M.add(37.0,sweep(300,90,0.8,2),0.12)
P_(39.5); M.add(39.55,ding(880),0.14); P_(42.2); M.add(42.25,ding(1320),0.15)
for k in range(6): M.add(44.4+0.25*k,clang(),0.06)
P_(44.6); M.add(44.65,sparkle(),0.18)
M.finish(n)
