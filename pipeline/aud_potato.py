from sfxlib import *
n='potato'; END=37.95; M=Mix(END); r=np.random.default_rng(3)
for t in [1.32,2.2,3.95,6.02,7.82,9.68,11.98,13.55,14.9,15.6,16.32,18.06,20.33,21.7,22.85,24.88,27.24,29.0,30.18,33.62,36.92]: M.add(max(0,t-.08),whoosh(.25),.09)
def crowd(a,b,v,lo=300,hi=2500):
    m=int((b-a)*SR); M.add(a,bp(nz(b-a),lo,hi)[:m]*np.minimum(1,np.minimum(np.linspace(0,(b-a)/.25,m),np.linspace((b-a)/.3,0,m))),v)
crowd(0,6.05,.045); crowd(0,2.3,.07); crowd(9.65,22.9,.035); crowd(16.3,20.4,.09); crowd(21.8,22.9,.08); crowd(22.85,27.2,.025); crowd(33.6,37,.13); crowd(36.8,37.95,.06)
def organ(t,ns,g=.05,s=.16):
    for k,f in enumerate(ns): M.add(t+k*s,sum(tone(f*h,.3,4)*a for h,a in((1,1),(2,.5),(3,.25))),g)
organ(2.3,[392,523,659,784],.045); M.add(2.33,ding(880),.05); organ(18.2,[523,587,659,698,784,784],.045,.15)
M.add(0,whoosh(1.2,200,2500),.22); M.add(.55,pop(),.08); M.add(1.3,whoosh(.8,300,3000),.2); M.add(1.34,boing(),.08)
for k in range(8): M.add(4.0+k*.24,lp(nz(.08),600)*env(.08,6),.10)
M.add(4.95,pop(),.12)
def scrape(t): M.add(t,bp(nz(.13),1800,6500)*np.sin(np.linspace(0,np.pi,int(.13*SR))),.16)
for k in range(11): scrape(6.1+k*.224)
for k in range(5): scrape(7.95+k*.2)
M.add(8.4,sparkle(),.12); M.add(8.45,pop(),.1)
M.add(11.0,pop(),.12); M.add(11.35,sweep(420,150,.4,2),.08); M.add(12.0,boing(),.09)
M.add(13.6,riser(.55),.08); M.add(14.12,sparkle(),.16); M.add(14.2,ding(1320),.12)
M.add(14.9,whoosh(.5,500,6000),.2); M.add(15.4,crack(),.22); M.add(15.4,thud(),.4)
M.add(15.62,riser(.35),.06); M.add(16.0,whoosh(.4,300,5000),.35); M.add(16.3,whoosh(1.7,250,2200),.25); M.add(16.9,pop(),.1); M.add(17.95,thud(),.3)
for k in range(10): M.add(18.1+k*.235,lp(nz(.1),500)*env(.1,5)*1.5,.14)
M.add(19.3,pop(),.12); M.add(20.38,ding(990),.09); M.add(21.72,bp(nz(.7),300,3500)*env(.7,3),.16); M.add(21.95,ding(2200),.12); M.add(21.95,thud(),.35)
for k in range(5): M.add(22.95+k*.13,bp(nz(.06),1500,5000)*env(.06,6),.08)
M.add(24.25,boing(),.12); M.add(24.9,bp(nz(2.2),2500,7000)*env(2.2,1.2),.04)
for k in range(5): M.add(24.95+k*.22,sweep(230+50*(k%2),140,.18,2),.05)
M.add(26.05,thud(),.5); M.add(26.05,crack(),.12)
M.add(27.6,ding(1760),.12); M.add(27.68,ding(2350),.1); M.add(29.32,thud(),.8); M.add(29.32,crack(),.18); M.add(29.4,bp(nz(.7),1500,6000)*env(.7,3),.07)
M.add(30.45,whoosh(.4,200,1500),.15)
for i in range(50):
    t=30.75+i*.034+.33; M.add(t+r.uniform(-.02,.03),(thud()*r.uniform(.6,1)+tone(r.uniform(140,260),.3,12)*.6),.13,r.uniform(-.4,.6))
M.add(33.66,whoosh(.6,150,2000),.25); M.add(34.3,thud(),.35)
for k in range(7):
    t=33.62-.5+k*.42
    if t>33.6: M.add(t,lp(nz(.6),160)*env(.6,5)*3,.35); M.add(t+.05,bp(nz(.9),2000,8000)*env(.9,3)*(r.uniform(0,1,int(.9*SR))>.93),.35)
for k in range(24): M.add(34.9+k*.075,thud(),.05,r.uniform(-.6,.6))
organ(33.75,[523,659,784,1047,784,1047],.05,.16)
M.add(37.2,ding(1175),.1); M.add(37.5,whoosh(.45,300,4000),.28)
# light rhythm bed
for a,b in((2.2,14.9),(18.1,22.8),(24.9,33.6)): M.pulse(.46,.16,a,b)
def bass(t,f): M.add(t,tone(f,.3,5)+.3*tone(2*f,.3,7),.09)
for a,b in((2.2,14.9),(18.1,22.8),(24.9,33.6)):
    k=0
    while a+k*.46<b: bass(a+k*.46,[98,98,131,147][(k//4)%4]); M.add(a+k*.46+.23,bp(nz(.05),5000,11000)*env(.05,7),.05); k+=1
M.finish(n)
