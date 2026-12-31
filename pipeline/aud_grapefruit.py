from sfxlib import *
n='grapefruit'; END=38.35; M=Mix(END); r=np.random.default_rng(5)
for t in [1.72,2.58,3.95,5.45,6.75,8.65,10.9,12.9,14.3,15.75,16.8,18.95,19.65,21.95,23.75,24.9,27.3,28.65,29.75,31.35,32.3,33.9,35.75,37.6]: M.add(max(0,t-.08),whoosh(.25),.09)
def seg(x,a,b,v,f=.2):
    m=min(len(x),int((b-a)*SR)); x=x[:m]; M.add(a,x*np.minimum(1,np.minimum(np.linspace(0,(b-a)/f,m),np.linspace((b-a)/f,0,m))),v)
def crowd(a,b,v): seg(bp(nz(b-a),300,2500),a,b,v)
crowd(0,8.6,.035); crowd(16.8,38.3,.035); crowd(19.6,21.9,.08); crowd(29.7,31.3,.08); crowd(33.9,37.6,.12)
def eng(a,b,v,f0=31,f1=31):  # old four-cylinder putter
    m=int((b-a)*SR); f=np.linspace(f0,f1,m); ph=np.cumsum(f)/SR; x=np.exp(-(ph%1)*7)*r.uniform(-1,1,m)+.7*np.sin(2*np.pi*ph*2)*np.exp(-(ph%1)*3); seg(lp(x,1400),a,b,v)
eng(0,1.75,.10); eng(6.75,8.65,.10,20,22); eng(8.65,10.95,.30,24,40); eng(10.9,16.85,.12,33,33); eng(16.8,18.9,.05); eng(28.65,29.75,.05); eng(37.6,38.35,.08)
seg(bp(nz(6),200,900),10.9,16.8,.10)
def fall(a,b,f0,f1,v): d=b-a; x=sweep(f0,f1,d,0); seg(x,a,b,v,.12)
fall(0,2.55,1500,700,.05); M.add(1.7,whoosh(.85,300,4000),.25); fall(18.95,20.95,1700,480,.07); M.add(18.95,whoosh(1.0,250,3500),.28); fall(37.7,38.35,1900,1500,.04)
M.add(.1,pop(),.08); M.add(2.72,ding(880),.08); M.add(4.0,pop(),.08); M.add(4.45,boing(),.08); M.add(5.5,thud(),.22); M.add(7.5,ding(1180),.07)
M.add(10.2,whoosh(.9,120,1800),.35); M.add(11.65,sweep(700,320,.35,2),.07); M.add(11.95,sweep(600,260,.35,2),.07); M.add(13.1,thud(),.5); M.add(13.1,sweep(500,140,.6,2),.12)
for k in range(5): M.add(14.35+k*.12,bp(nz(.07),1500,6000)*env(.07,5),.08)
M.add(14.9,riser(.8),.07); M.add(15.8,sparkle(),.18); M.add(15.95,ding(1320),.14); M.add(16.55,whoosh(.35),.15)
for k in range(8): M.add(19.68+k*.15,lp(nz(.09),700)*env(.09,6),.13)
M.add(20.94,crack(),.12); M.add(20.95,thud(),.9); M.add(20.95,splash(),.55); M.add(21.0,bp(nz(.5),250,1400)*env(.5,6),.35); M.add(21.15,splash(),.18)
for k in range(22): M.add(21.35+k*.11+r.uniform(0,.05),sweep(r.uniform(500,1100),r.uniform(250,450),.06,4),.055,r.uniform(-.6,.6))
M.add(23.75,splash(),.14)
for k in range(12): M.add(23.8+k*.09,sweep(r.uniform(500,900),300,.05,4),.05,r.uniform(-.6,.6))
M.add(25.66,thud(),.4); M.add(26.32,thud(),.45); M.add(26.9,sweep(420,120,.4,2),.1); M.add(27.28,thud(),.6)
for k in range(12): M.add(27.35+k*.11,lp(nz(.09),500)*env(.09,5)*1.4,.15+.01*k,(-.4 if k%2 else .4))
M.add(28.7,boing(),.08)
def ha(t,f,v,p):
    for k in range(6): M.add(t+k*.17,(sweep(f*(1.1-.05*k),f*.75,.11,3)+.5*sweep(2.1*f,1.5*f,.11,4)+bp(nz(.11),700,2200)*env(.11,4)*.5),v,p)
ha(30.0,190,.05,-.5); ha(30.08,240,.045,.5); ha(30.45,165,.05,.2)
M.add(31.4,sweep(300,180,.3,3),.06); M.add(32.35,boing(),.09); M.add(32.98,sparkle(),.14); M.add(33.0,ding(1568),.12)
def organ(t,ns,g=.05,s=.16):
    for k,f in enumerate(ns): M.add(t+k*s,sum(tone(f*h,.3,4)*a for h,a in((1,1),(2,.5),(3,.25))),g)
organ(2.6,[392,523,659,784],.045); organ(33.95,[523,659,784,1047,784,1047],.055,.16); M.add(33.9,whoosh(.6,150,2000),.25)
for k in range(34): M.add(34.85+k*.075,thud(),.05,r.uniform(-.6,.6))
M.add(37.72,ding(1175),.1)
B=((2.58,20.6),(27.3,33.8))
for a,b in B:
    M.pulse(.46,.15,a,b); k=0
    while a+k*.46<b:
        f=[98,98,131,147][(k//4)%4]; M.add(a+k*.46,tone(f,.3,5)+.3*tone(2*f,.3,7),.085); M.add(a+k*.46+.23,bp(nz(.05),5000,11000)*env(.05,7),.05); k+=1
M.finish(n)
