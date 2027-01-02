import sys,numpy as np,scipy.signal as sg,wave
sys.path.insert(0,'/home/claude/zukblip-media/pipeline')
SR=44100;rng=np.random.default_rng(4)
T=[(10,.95,.62,.42),(100,.95,1.45,.45),(1000,1.1,3.5,.5),(10000,1.7,6.9,1.9)];N=int(20.44*SR);o=np.zeros((N,2))
def bp(x,a,b):s=sg.butter(2,[a/(SR/2),b/(SR/2)],'band',output='sos');return sg.sosfilt(s,x)
def lp(x,f):return sg.sosfilt(sg.butter(2,f/(SR/2),output='sos'),x)
def put(t,x,g=1,p=0):
    i=int(t*SR);x=np.asarray(x)[:max(0,N-i)];
    if x.ndim==1:x=np.stack([x*(1-max(0,p)),x*(1+min(0,p))],1)
    o[i:i+len(x)]+=x*g
nz=lambda d:rng.uniform(-1,1,int(d*SR));ex=lambda d,k:np.exp(-np.arange(int(d*SR))/SR*k)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def wind(d,prof):
    n=int(d*SR);u=np.linspace(0,1,n);r=[]
    for _ in range(2):
        w=nz(d+.01)[:n];a=bp(w,90,420)*2.2;b=bp(w,400,1500)*1.3;c=bp(w,1500,6500)*.9;p=prof(u);g=.8+.2*np.sin(2*np.pi*np.cumsum(5+6*lp(nz(d+.01)[:n],3)*8)/SR)
        r.append((a*p**.7+b*p**1.3+c*p**2.2)*g)
    return np.stack(r,1)
def splash(big):
    d=1.3;x=np.zeros((int(d*SR),2))
    for c in(0,1):x[:,c]=bp(nz(d),300,7000)*ex(d,7)*1.3+bp(nz(d),60,300)*ex(d,9)*2.2*big
    n=int(.5*SR);k=np.sin(2*np.pi*np.cumsum(np.linspace(110,38,n))/SR)*ex(.5,8)[:n];x[:n]+=(k*1.1*big)[:,None];return x
def under(d):
    x=lp(nz(d),170)*2.2*np.minimum(1,np.arange(int(d*SR))/SR*12);return x
def bub(t,d,m):
    for _ in range(m):
        s=t+rng.random()**1.6*d;l=rng.uniform(.03,.09);f=rng.uniform(260,900);n=int(l*SR);put(s,np.sin(2*np.pi*np.cumsum(np.linspace(f,f*1.9,n))/SR)*np.sin(np.linspace(0,np.pi,n))**2,.13*rng.random(),rng.uniform(-.7,.7))
t=0
for i,(h,b,f,w) in enumerate(T):
    # air on the board: pool ambience low, wind high
    a=[.10,.14,.26,.42][i];put(t,wind(b,lambda u:a*(.8+.2*np.sin(u*5))),.5)
    if i<2:
        for _ in range(14):put(t+rng.random()*b,bp(nz(.09),900,2600)*np.hanning(int(.09*SR)),.05,rng.uniform(-.8,.8))
    put(t,np.sin(2*np.pi*660*np.arange(int(.12*SR))/SR)*ex(.12,30),.20);put(t+.07,np.sin(2*np.pi*(880+i*110)*np.arange(int(.22*SR))/SR)*ex(.22,16),.24)
    # board spring
    n=int(.55*SR);k=np.arange(n)/SR;put(t+b-.07,(np.sin(2*np.pi*(74+30*np.exp(-k*9))*k)*np.exp(-k*6)*(1+.8*np.sign(np.sin(2*np.pi*17*k))*np.exp(-k*5))+bp(nz(.55),200,900)[:n]*np.exp(-k*45)*1.6),.55)
    top=[.25,.55,.95,1.15][i];put(t+b,wind(f,lambda u:top*(ss(0,.35 if i>1 else .8,u)*.8+.2*u**3+.02)),.62)
    if i==3: # cloud pass
        put(t+b+1.5,wind(1.3,lambda u:np.sin(np.pi*u)**2*.9),.35)
    if i>1:
        d=.9;n=int(d*SR);u=np.linspace(0,1,n);put(t+b+f-d,(bp(nz(d),500,5000)*u**3+np.sin(2*np.pi*np.cumsum(120+500*u**2)/SR)*u**3*.35),.55)
        hb=t+b+.6
    put(t+b+f-.02,splash([.5,.8,1.1,1.5][i]),[.5,.65,.8,1][i])
    put(t+b+f+.03,under(w),.55);bub(t+b+f+.05,w,int(40*w)+18)
    if i==3:
        for q,fq in((.45,523),(.57,784)):put(t+b+f+q,np.sin(2*np.pi*fq*np.arange(int(.5*SR))/SR)*ex(.5,7),.22)
    t+=b+f+w
o=np.tanh(o*1.15);o/=abs(o).max()/.93;e=int(.05*SR);o[-e:]*=np.linspace(1,0,e)[:,None]
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
r=[round(float(np.sqrt((o[int(a*SR/2):int((a+1)*SR/2)]**2).mean())),2) for a in range(40)];print(r)
