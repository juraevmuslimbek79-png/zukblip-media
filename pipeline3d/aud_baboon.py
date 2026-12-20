import json; from sfxlib import *
n='baboon'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.3)
M.bed(220,2200,0.045)
T=[1.85,3.2,5.0,7.35,8.95,10.65,12.35,13.5,15.8,17.2,19.0,22.6,24.1,25.85,27.3,29.2,31.95,33.65,36.5,39.5,41.3,43.25,45.45,46.85,47.95,50.6,52.1,54.1,56.5,58.65,62.0,63.4]
for t in T: M.add(t-0.1,whoosh(),0.12)
def toot(s=0.3): k=int(s*SR); tt=np.arange(k)/SR; e=np.minimum(1,np.minimum(tt/0.04,(s-tt)/0.06)); return (sum(np.sin(2*np.pi*f*tt+0.15*np.sin(2*np.pi*6*tt)) for f in (622,740,932))/3+bp(nz(s),1500,5000)[:k]*0.25)*e
def chug(a,b,v=0.12,p=0.23):
    t=a
    while t<b: M.add(t,bp(nz(0.16),150,1400)*env(0.16,6)*1.6,v); t+=p
def ooh(f=300): return lp(sweep(f,f*1.7,0.16,2)+0.4*sweep(f*2,f*3.2,0.16,2),1800)
def lev(): return thud()*0.8+0
chug(0,5.0); M.add(0.15,toot(0.9),0.14); chug(5.0,7.3,0.06); M.add(1.95,ooh(),0.22); M.add(2.15,ooh(340),0.22)
for t in (2.3,2.8): M.add(t,lev(),0.3); M.add(t,clang(),0.06)
M.add(3.5,pop(),0.25); M.add(5.1,thud(),0.4); M.add(5.8,pop(),0.3); M.add(7.9,pop(),0.3)
for k in range(4): M.add(9.1+k*0.4,thud(),0.14)
M.add(10.9,pop(),0.3); M.add(10.7,toot(0.5),0.08)
for k in range(7): M.add(13.6+k*0.32,thud(),0.16)
M.add(14.6,ooh(),0.2); M.add(14.8,ooh(350),0.2); M.add(16.0,sparkle(),0.18); M.add(17.85,pop(),0.35); M.add(17.95,ding(1320),0.2); M.add(18.2,ooh(),0.2)
for k in range(14): M.add(19.1+k*0.25,clang(),0.035)
for k in range(3): M.add(22.7+k*0.5,bp(nz(0.3),1500,6000)*np.sin(np.linspace(0,np.pi,int(0.3*SR))),0.12)
M.add(24.3,thud(),0.25); M.add(25.0,thud(),0.25)
for k in range(3): M.add(27.45+k*0.5,toot(0.34),0.16); M.add(27.5+k*0.5,pop(),0.2); M.add(29.55+k*0.5,lev(),0.35); M.add(29.55+k*0.5,clang(),0.1)
M.add(31.05,clang(),0.08); M.add(32.1,toot(0.35),0.16); M.add(32.7,toot(0.35),0.16)
M.add(33.95,lev(),0.5); M.add(33.95,clang(),0.16); M.add(34.3,clang(),0.12); M.add(34.6,ooh(),0.22); M.add(34.8,ooh(360),0.22); M.add(35.2,sparkle(),0.18); chug(33.7,36.5,0.07)
chug(36.5,41.3,0.06); M.add(38.45,boing(),0.2); M.add(39.8,ooh(),0.22); M.add(40.0,ooh(350),0.22); M.add(41.45,pop(),0.3); M.add(41.5,thud(),0.4); M.add(44.2,pop(),0.3)
for k in range(4): M.add(45.5+k*0.36,toot(0.22),0.16)
for k in range(4): M.add(46.9+k*0.275,lev(),0.4); M.add(46.9+k*0.275,clang(),0.1)
for k in range(4): M.add(48.1+k*0.42,ding(1100+k*170),0.22)
M.add(51.05,thud(),0.4); M.add(51.1,ding(1320),0.22); M.add(51.2,sparkle(),0.22)
for k in range(8): M.add(52.85+k*0.11,ding(1900+60*k),0.08)
M.add(54.5,pop(),0.35); M.add(55.4,ooh(),0.2); chug(56.5,62,0.06); M.add(57.3,pop(),0.3); M.add(59.5,pop(),0.3); M.add(59.6,ding(1568),0.2); M.add(59.8,sparkle(),0.18)
M.add(62.05,toot(0.8),0.12); chug(62,66,0.09); M.add(63.55,pop(),0.3); M.add(65.0,ooh(),0.18); M.add(65.2,ooh(350),0.18); M.finish(n)
