from sfxlib import *
n='stealfirst'; END=35.75; M=Mix(END); r=np.random.default_rng(6)
for t in [1.3,2.43,3.75,5.15,6.42,7.98,9.02,11.4,13.2,14.22,14.98,15.62,17.42,18.57,20.3,21.1,23.55,25.68,27.12,28.5,30.38,32.28,33.88,34.83]: M.add(max(0,t-.08),whoosh(.25),.09)
def seg(x,a,b,v,f=.2):
    m=min(len(x),int((b-a)*SR)); x=x[:m]; M.add(a,x*np.minimum(1,np.minimum(np.linspace(0,(b-a)/f,m),np.linspace((b-a)/f,0,m))),v)
def crowd(a,b,v): seg(bp(nz(b-a),300,2500),a,b,v)
crowd(0,35.7,.032); crowd(0,2.4,.07); crowd(6.4,9,.07); crowd(15.6,18.6,.08); crowd(22.5,25.7,.07); crowd(25.6,28.6,.10); crowd(29.95,31.2,.08); crowd(34.8,35.75,.07)
def steps(a,b,v,d=.165):
    k=0
    while a+k*d<b: M.add(a+k*d,lp(nz(.09),600)*env(.09,5)*1.4,v,(-.3 if k%2 else .3)); k+=1
steps(0,2.4,.15,.19); steps(6.45,8.0,.2); steps(15.65,17.45,.2,.16); steps(18.6,20.3,.22,.25); steps(23.6,25.65,.2,.16); steps(25.7,27.1,.16,.15); steps(27.15,28.5,.22,.15); steps(34.85,35.75,.15,.19)
M.add(.02,pop(),.1); M.add(.03,thud(),.35); M.add(2.5,ding(880),.08); M.add(4.5,pop(),.08); M.add(5.4,pop(),.08)
M.add(8.0,splash(),.16); M.add(8.02,thud(),.5); M.add(8.35,boing(),.08)
M.add(9.4,whoosh(.8,300,4000),.22); M.add(10.05,pop(),.1); M.add(10.1,sweep(420,820,.35,2),.06); M.add(11.3,ding(1180),.08)
for k in range(5): M.add(11.55+k*.52,tone(1900 if k%2 else 1500,.05,7),.045)
M.add(13.72,sweep(420,160,.45,2),.10); M.add(14.3,thud(),.45); M.add(14.35,bp(nz(.5),2500,9000)*env(.5,4),.06)
M.add(15.3,whoosh(.3,600,7000),.25); M.add(16.1,sweep(700,300,.3,2),.07)
M.add(17.45,sweep(300,700,.25,2),.07); M.add(17.76,thud(),.8); M.add(17.76,splash(),.2); M.add(17.85,ding(1320),.12)
for k in range(4): M.add(20.35+k*.17,(sweep(230,170,.14,2)+.6*bp(nz(.14),600,2200)*env(.14,3)),.06,.3); M.add(20.4+k*.2,bp(nz(.15),2500,9000)*env(.15,4),.05,.3)
M.add(21.15,tone(330,.25,4),.05); M.add(21.55,tone(311,.25,4),.05); M.add(21.95,riser(.55),.08); M.add(22.53,thud(),.7); M.add(22.53,ding(1568),.14); M.add(22.6,sparkle(),.14)
for k in range(3): M.add(25.75+k*.67,crack(),.07); M.add(26.4+k*.5,thud(),.15)
M.add(28.75,splash(),.35); M.add(28.8,thud(),.7); M.add(29.9,thud(),.9); M.add(29.9,sweep(330,110,.6,2),.13)
M.add(30.45,whoosh(.5,150,2000),.22); M.add(30.9,thud(),.3); M.add(31.7,thud(),.6); M.add(31.7,clang(),.06)
M.add(33.95,pop(),.08); M.add(34.3,whoosh(.35,300,3000),.15); M.add(34.5,boing(),.09)
def organ(t,ns,g=.05,s=.16):
    for k,f in enumerate(ns): M.add(t+k*s,sum(tone(f*h,.3,4)*a for h,a in((1,1),(2,.5),(3,.25))),g)
organ(2.55,[392,523,659,784],.045); organ(17.85,[523,659,784,1047],.045,.13); organ(29.0,[392,370,349,330],.035,.2)
for a,b in((0,2.4),(2.5,11.3),(14.9,20.3),(22.6,28.7),(30.4,35.75)):
    M.pulse(.46,.15,a,b); k=0
    while a+k*.46<b:
        f=[98,98,131,147][(k//4)%4]; M.add(a+k*.46,tone(f,.3,5)+.3*tone(2*f,.3,7),.085); M.add(a+k*.46+.23,bp(nz(.05),5000,11000)*env(.05,7),.05); k+=1
M.finish(n)
