import numpy as np,json,scipy.io.wavfile as wf,scipy.signal as sg,sys
sys.path.insert(0,'../pipeline')
D='/tmp/claude-0/pu/e/'; X=[wf.read(f'{D}l{i}.wav')[1]/32768 for i in range(8)]
TXT=["BLIP!|GET OVER HERE!|I BOUGHT US|A WHOLE PLANET!","A PLANET?!|HOW MUCH?!","$9.99!|WITH FREE|SHIPPING!","UH, ZUK?|DID YOU READ|THE REVIEWS?","REVIEWS ARE|FOR COWARDS!","I READ|YOURS.|ONE STAR.","RUN! RUN!|AAAAAH!","MMM.|TOO CHEWY."]
from faster_whisper import WhisperModel
m=WhisperModel('base.en',compute_type='int8')
FIX={5:lambda d:[0,0.89,2.12],7:lambda d:[0,1.26]}
gap=[-.12,.02,.06,.03,1.15,.1,.95,0]; t=.15; L=[]
for i,x in enumerate(X):
    d=len(x)/48000; e=np.array([np.sqrt((x[k:k+2000]**2).mean()) for k in range(0,len(x),2000)]); e=np.minimum(1,e/np.percentile(e,92)).round(3).tolist()
    W=[w for s in m.transcribe(sg.resample_poly(x,1,3).astype(np.float32),word_timestamps=True)[0] for w in s.words]; print(i,round(t,2),round(d,2),[(w.word,round(float(w.start),2)) for w in W])
    P=TXT[i].split('|'); n=[len(p.split()) for p in P]; tot=sum(n); c=0; S=[]
    for k in n: S.append(float(W[min(len(W)-1,round(c*len(W)/tot))].start) if c and W else 0.); c+=k
    if i in FIX: S=FIX[i](d)
    S.append(d+.1); L.append(dict(t=round(t,3),d=round(d,3),e=e,w=[[p,t+S[k],t+max(S[k+1],S[k]+.2)] for k,p in enumerate(P)])); t+=d+gap[i]
END=round(t+.9,2); print('END',END); from sfxlib import *
v=np.zeros(int((END+.1)*48000))
for l,x in zip(L,X): k=int(l['t']*48000); v[k:k+len(x)]+=x*.95
wf.write('v/z/assets/vo.wav',48000,(np.clip(v,-1,1)*32767).astype(np.int16)); M=Mix(END); M.bed(180,1300,.016)
step=lambda t,g: M.add(t,lp(nz(.09),500)*env(.09,7)*2,g)
for k in range(6): step(.05+k*.24,.09)
for k in range(9): step(L[1]['t']-.75+k*.13,.12)
r=L[4]['t']+L[4]['d']+.05; M.add(r,lp(nz(1.2),130)*np.linspace(.4,1,int(1.2*SR))*2.6,.5); M.add(r+.30,pop(),.18); M.add(r+.46,pop(),.2)
q=L[6]['t']; e6=q+L[6]['d']
for k in range(int((e6-q)/.11)): step(q+k*.11,.14)
M.add(q-.02,whoosh(.3),.2); M.add(e6,sweep(900,180,.38,1.2),.16); M.add(e6+.38,crack(),.15); M.add(e6+.42,thud(),.6); M.add(e6+.62,splash()*.5,.12); M.add(e6+.85,splash()*.5,.1)
M.add(L[7]['t']+L[7]['d']+.12,boing(),.14); M.add(L[7]['t']+L[7]['d']+.3,ding(1200),.1)
M.finish('z'); open(D+'tl.js','w').write('const TL='+json.dumps(dict(L=L,END=END)))
