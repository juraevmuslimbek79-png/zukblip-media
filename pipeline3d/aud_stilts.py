import json; from sfxlib import *
n='stilts'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.6)
M.bed(220,2200,0.05)
rum=lp(nz(2.4),130)*np.sin(np.linspace(0,np.pi,int(2.4*SR)))*2
wind=lambda s:bp(nz(s),300,1600)*np.sin(np.linspace(0,np.pi,int(s*SR)))
thn=lambda:lp(nz(1.6),180)*env(1.6,4)*3
for t in (0.1,13.4,22.8,41.2,47.0): M.add(t,rum,0.4)
for t,s in ((0,3),(22.7,3.5),(41,2.4),(47,2.2)): M.add(t,wind(s),0.16)
for t in (0.5,2.0,22.95,24.1,25.1): M.add(t,thn(),0.35)
for t in (2.9,5.45,10.3,12.8,17.2,20.6,26.15,28.6,30.5,32.65,35.0,36.9,40.95,43.3,47.0,49.2,50.5,53.5): M.add(t-0.1,whoosh(),0.13)
M.add(14.75,thud(),0.6); M.add(22.0,thud(),0.3)
for k in range(5): M.add(19.55+k*0.12,clang(),0.1)
for k in range(8): M.add(26.6+k*0.22,pop(),0.12)
for t in np.arange(30.8,34.9,0.11): M.add(float(t),nz(0.06)*env(0.06,6),0.035+0.03*rng.random())
for k in range(3): M.add(43.6+k*1.1,ding(880),0.1)
for k in range(12): M.add(50.6+k*0.125,pop(),0.1)
M.add(52.2,ding(),0.2); M.add(56.2,pop(),0.3)
M.finish(n)
