import numpy as np, scipy.io.wavfile as wf
from sfxlib import *
import sys
E=10.5; M=Mix(E); n=int(E*SR); tt=np.arange(n)/SR
wind=bp(nz(E),180,900)*(.6+.4*np.sin(tt*1.3)*np.sin(tt*.7+1))+bp(nz(E),900,2600)*.25*(.5+.5*np.sin(tt*2.1)); M.add(0,wind,.22)
M.add(0,lp(nz(E),90)*(.8+.2*np.sin(tt*9)),.9)
near=lambda t: 1 if t<1.5 else .75 if t<4.4 else .4 if t<7.5 else .9
t=0;k=0
while t<E:                                   # four exhaust beats per driver turn
    x=bp(nz(.24),120,1500)*env(.24,6); M.add(t,x*(1.25 if k%4==0 else .85),.34*near(t)); M.add(t,lp(nz(.2),130)*env(.2,5),.8*near(t)); t+=2*np.pi*.88/11/4; k+=1
t=.1
while t<E: M.add(t,tone(1500,.07,20)*.4+lp(nz(.07),900)*env(.07,8),.10*near(t)); M.add(t+.11,lp(nz(.07),700)*env(.07,8),.10*near(t)); t+=.42
def whistle(d):
    m=int(d*SR); a=np.arange(m)/SR; e=np.minimum(1,np.minimum(a/.12,(d-a)/.3)); b=1+.004*np.sin(a*30)-.03*np.exp(-a*8); return sum(np.sin(2*np.pi*f*np.cumsum(b)/SR)*g for f,g in((392,1),(466,.8),(588,.7),(784,.25)))*e*.3+bp(nz(d),900,4000)*e*.12
M.add(.5,whistle(1.1),.30); M.add(1.75,whistle(1.7),.28); M.add(8.0,whistle(2.0),.30)
rng2=np.random.default_rng(5)
for z in np.sort(rng2.uniform(3.4,8.2,46)):
    v=.10 if z<4.4 else .34 if z<7.5 else .14; f=rng2.uniform(140,420); M.add(z,(bp(nz(.16),300,3500)*env(.16,14)*1.4+tone(f,.16,12)*.8),v,rng2.uniform(-.5,.6)); M.add(z+.02,lp(nz(.3),160)*env(.3,6),v*1.4)
rum=lp(nz(3.6),75)*np.sin(np.linspace(0,np.pi,int(3.6*SR)))**.6; M.add(4.3,rum,2.0)
g=int(.9*SR); c=np.cumsum(np.linspace(320,130,g))/SR; M.add(4.95,(np.sin(2*np.pi*c)+.5*np.sign(np.sin(2*np.pi*c*1.51)))*env(.9,2)*.35,.28)
M.add(5.0,clang(),.25); M.add(5.35,clang(),.18); M.add(5.4,sweep(600,120,1.6,1)*.5,.10); M.add(7.05,lp(nz(1.2),200)*env(1.2,4)*3,.9); M.add(7.05,clang(),.22); M.add(7.45,whoosh(.3),.25)
m=M.b; m=np.tanh(m/np.percentile(np.abs(m),99.7)*.9); wf.write(sys.argv[1],SR,(m*.85*32767).astype(np.int16))
