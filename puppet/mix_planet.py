import numpy as np,json,scipy.io.wavfile as wf,scipy.signal as sg,sys
sys.path.insert(0,'../pipeline')
D='/tmp/claude-0/pu/d/'; X=[wf.read(f'{D}l{i}.wav')[1]/32768 for i in range(4)]
CAP=[[['I BOUGHT',0,.2],['US A',.2,.27],['PLANET!',.27,.52],['$9.99!',.54,1]],[['WHOA!',0,.34],['DID YOU',.36,.52],['READ THE',.52,.70],['REVIEWS?',.70,1]],[['REVIEWS?',0,.27],["IT'S A",.28,.38],['ROCK,',.38,.47],['BLIP!',.47,.68],['WHAT COULD',.72,.82],['GO WRONG?',.82,1]],[['I READ',0,.14],['YOUR',.14,.26],['REVIEWS...',.26,.52],['ONE',.55,.76],['STAR.',.76,1]]]
t=.12; L=[]; gaps=[.12,.12,1.5,0]
for i,x in enumerate(X):
    d=len(x)/48000; e=np.array([np.sqrt((x[k:k+2000]**2).mean()) for k in range(0,len(x),2000)]); e=np.minimum(1,e/np.percentile(e,92)).round(3).tolist()
    L.append(dict(t=round(t,3),d=round(d,3),e=e,w=[[w,t+a*d,t+b*d] for w,a,b in CAP[i]])); t+=d+gaps[i]
END=round(t+1.9,2); print('END',END,[(l['t'],l['d']) for l in L])
from sfxlib import *
v=np.zeros(int((END+.1)*48000))
for l,x in zip(L,X): k=int(l['t']*48000); v[k:k+len(x)]+=x*.95
wf.write('v/z/assets/vo.wav',48000,(np.clip(v,-1,1)*32767).astype(np.int16))
M=Mix(END); M.bed(180,1300,.018); a=L[3]['t']; b=a+L[3]['d']; r=a-1.4
for z in(L[1]['t'],L[2]['t'],r-.05): M.add(max(0,z-.08),whoosh(.25),.10)
for z in(.9,3.1,5.2): M.add(z,sweep(520,920,.12,3),.05)
M.add(.05,ding(1320),.10); M.add(r,lp(nz(1.5),130)*np.linspace(.4,1,int(1.5*SR))*2.6,.5); M.add(r+.35,pop(),.18); M.add(r+.55,pop(),.2); M.add(r+.95,boing(),.12)
M.add(b+.05,crack(),.14); M.add(b+.15,sweep(900,160,.5,1.2),.2); M.add(b+.72,thud(),.55); M.add(b+1.12,lp(sweep(150,70,.4,1)+nz(.4)*.35*env(.4,3),700),.5); M.add(b+1.3,boing(),.12)
M.finish('z'); open(D+'tl.js','w').write('const TL='+json.dumps(dict(L=L,END=END)))
