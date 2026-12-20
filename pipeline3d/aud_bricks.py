import json; from sfxlib import *
n='bricks'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.3)
M.bed(220,2200,0.04)
T=[1.8,4.45,6.2,8.0,9.5,11.05,13.2,15.7,17.45,19.75,21.5,24.05,26.7,29.6,30.65,33.7,35.1,37.2,38.9,41.0,42.15,43.95,47.6,51.1,53.15,55.2,56.45,58.45,61.0,63.95]
for t in T: M.add(t-0.1,whoosh(),0.12)
def toot(s=0.3): k=int(s*SR); tt=np.arange(k)/SR; e=np.minimum(1,np.minimum(tt/0.04,(s-tt)/0.06)); return (sum(np.sin(2*np.pi*f*tt+0.15*np.sin(2*np.pi*6*tt)) for f in (622,740,932))/3+bp(nz(s),1500,5000)[:k]*0.25)*e
def run(a,b,v=0.12,p=0.23,lo=150,hi=1400):
    t=a
    while t<b: M.add(t,bp(nz(0.16),lo,hi)*env(0.16,6)*1.6,v); t+=p
def clack(v=0.2): return lp(nz(0.08),1600)*env(0.08,9)*2
def rain(a,m,st,v=0.2):
    for k in range(m): M.add(a+k*st,thud() if k%3==0 else clack(),v)
P_=lambda t,v=0.3: M.add(t,pop(),v)
for k in range(4): M.add(0.2+k*0.42,clack(),0.12)
rain(2.2,20,0.085,0.24); P_(3.0); M.add(4.5,thud(),0.5); M.add(4.55,ding(1320),0.2); P_(6.45); P_(8.15); P_(10.1); M.add(11.4,thud(),0.4); M.add(11.5,sparkle(),0.22)
rain(13.4,16,0.06,0.16); run(13.2,15.7,0.06)
for k in range(5): M.add(15.8+k*0.33,thud(),0.16)
for k in range(16): M.add(17.6+k*0.06,ding(1500+50*k),0.07)
P_(17.6); M.add(20.35,ding(1760),0.3); M.add(20.4,sparkle(),0.25); M.add(22.1,thud(),0.45); M.add(22.15,clang(),0.08); P_(22.85)
M.add(24.1,swish(),0.15); M.add(24.54,thud(),0.6)
for k in range(5): M.add(24.8+k*0.09,ding(1900+70*k),0.1)
for k in range(6): M.add(26.9+k*0.45,bp(nz(0.18),2000,7000)*env(0.18,4),0.14); P_(27.0+k*0.45,0.14)
rain(29.75,10,0.05,0.22); P_(30.0); P_(31.2); run(30.7,33.6,0.05,0.16)
M.add(33.75,toot(0.9),0.14); run(33.7,35.1,0.13); run(35.1,38.0,0.10,0.07,60,400)
M.add(38.0,sweep(1500,500,0.8,1)*0.5+bp(nz(0.8),1500,5000)*0.4,0.12); P_(38.0); run(38.9,40.0,0.14,0.06,60,400)
M.add(39.9,riser(0.4),0.1); M.add(40.35,thud(),0.7); M.add(40.4,clang(),0.25); rain(40.4,10,0.06,0.25); M.add(41.1,boing(),0.2); P_(41.3); M.add(41.35,ding(1320),0.2); rain(42.3,22,0.05,0.18); M.add(43.15,thud(),0.35)
rain(44.0,28,0.06,0.22); P_(44.4)
for k in range(14): M.add(47.9+k*0.2,ding(1500-40*k),0.07)
M.add(48.4,sweep(700,160,0.5,2),0.2); P_(51.6); P_(53.6); M.add(53.65,thud(),0.4); P_(55.4); M.add(55.45,boing(),0.18); rain(55.3,22,0.07,0.2); M.add(57.1,thud(),0.5); M.add(57.3,sparkle(),0.25); M.add(57.35,ding(1320),0.2)
P_(59.75); M.add(59.8,ding(1568),0.2); P_(61.2); P_(61.6); M.add(61.65,toot(0.35)*0.7,0.12); P_(62.2); M.add(62.25,boing(),0.2); M.add(64.0,ding(1320),0.2); M.add(64.05,sparkle(),0.22); M.finish(n)
