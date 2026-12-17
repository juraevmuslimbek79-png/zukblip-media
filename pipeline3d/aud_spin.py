import json; from sfxlib import *
n='spin_anim'; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.6)
M.bed(220,2200,0.05)
rum=lp(nz(2.4),130)*np.sin(np.linspace(0,np.pi,int(2.4*SR)))*2
for t in (0.1,21.2,23.2,26.1,31.1,40.8,42.2): M.add(t,rum,0.5)
for t in (2.65,4.35,8.55,11.4,13.0,14.8,18.1,21.0,26.0,29.0,31.0,33.35,35.5,37.4,40.6,44.6,49.1): M.add(t-0.1,whoosh(),0.13)
for t in (22.0,23.4,26.6,27.4,28.2): M.add(t,clang(),0.12)
for k in range(8): M.add(13.1+k*0.12,pop(),0.12)
for k in range(5): M.add(33.6+k*0.35,ding(),0.08)
M.add(12.6,thud(),0.4); M.add(17.5,ding(),0.15); M.add(43.4,ding(),0.2); M.add(49.25,pop(),0.3)
M.finish(n)
