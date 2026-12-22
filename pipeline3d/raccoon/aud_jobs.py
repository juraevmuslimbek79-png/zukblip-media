from sfxlib import *
n='jobs'; M=Mix(62.6)
# ---- playful plucked music (original, synthesized)
def pl(f,d=0.32,b=1.0): 
    N=int(SR*d); p=int(SR/f); x=np.zeros(N); e=lp(nz(p/SR+0.001),3500)[:p]; x[:p]=e
    for i in range(p,N,p): m=min(p,N-i); q=x[i-p:i-p+m]; x[i:i+m]=0.5*(q+np.roll(q,1))*0.985
    return x*b
nt=lambda s:220*2**(s/12); S8=60/132/2
PRG=[(0,3,7),(5,8,12),(-2,2,5),(3,7,10)]; k=0; t=0.0; mus=Mix(62.6)
while t<61.8:
    ch=PRG[(k//8)%4]; j=k%8
    if j in(0,3,6): mus.add(t,pl(nt(ch[0]-12),0.45),0.9)
    if j in(2,4,5,7): [mus.add(t+0.008*i,pl(nt(c+12),0.22),0.38,0.3*(-1)**i) for i,c in enumerate(ch)]
    if (k//16)%2 and j in(0,1,3,4,6): mus.add(t,pl(nt(ch[(j*2)%3]+24),0.2),0.35,0.4)
    if j%4==0: mus.add(t,tone(62,0.16,8),0.55)
    if j%4==2: mus.add(t,bp(nz(0.06),2500,8000)*env(0.06,6),0.30)
    mus.add(t,bp(nz(0.03),6000,12000)*env(0.03,5),0.12,0.4); k+=1; t+=S8*(1.08 if k%2 else 0.92)
g=np.ones(mus.N)
for a,b in ((21.35,23.1),(36.4,37.1),(30.5,30.62)): g[int(a*SR):int(b*SR)]=0.0  # comic silences
g=np.convolve(g,np.ones(900)/900,'same'); M.b+=mus.b*g[:,None]*0.20
A=M.add
for c in (3.5,5.0,6.6,8.45,10.25,13.25,15.72,18.85,23.15,25.05,27.0,30.62,33.3,34.34,37.18,38.9,41.45,44.58,48.15,49.55,50.42,51.45,52.4,54.25,56.7,59.45): A(c-0.08,swish(),0.32)
for c in (0.12,0.8,2.2,3.55,5.55,7.9,10.35,16.9,19.6,23.2,25.8,32.05,33.35,34.7,36.2,37.28,38.0,39.85,42.15,46.25,48.8,52.75,54.55,55.2,55.6,57.2,59.55,60.2): A(c,pop(),0.34)
for c in (14.44,29.02,43.47,58.04): A(c,ding(1046),0.32); A(c+0.1,sparkle(),0.35); A(c,thud(),0.45)          # reveals
tap=lambda:tone(2100,0.06,9)+tone(900,0.06,10)*0.8
for c in np.arange(8.6,10.2,0.285): A(c,tap(),0.45); A(c+0.09,tap(),0.40)
for c in np.arange(10.35,11.8,0.32): A(c,tap(),0.28)
for c in np.arange(11.85,13.2,0.112): A(c,tap(),0.42)
for c in (8.7,10.4): A(c,lp(nz(0.9),260)*np.sin(np.linspace(0,np.pi,int(0.9*SR)))**2*np.sign(np.sin(2*np.pi*34*np.arange(int(0.9*SR))/SR)),0.9) # snore
A(11.87,sweep(500,1300,0.25,2),0.2)
for k in range(3): A(13.7+0.12*k,ding(2300+200*k),0.22,0.2*k-0.2)
for c in np.arange(6.7,8.4,1/3.0): A(c,thud(),0.22)
A(5.0,ding(2093),0.2); A(5.75,crack(),0.35); A(17.95,riser(0.5),0.12)
for c in np.arange(18.0,18.8,0.09): A(c,sweep(500+rng.uniform(-200,300),200,0.07,4),0.20)
A(19.9,splash(),0.35); A(20.4,splash(),0.22)
for c in np.arange(21.4,23.0,0.42): [A(c+0.045*j,tone(4300,0.035,5),0.10,0.5) for j in range(3)]   # crickets
A(23.95,riser(0.7),0.16); A(24.05,sweep(500,1500,0.3,2),0.22)
for c in np.arange(25.1,26.9,0.25): A(c,tap(),0.16)
for k in range(5): A(27.0+0.42*k,boing(),0.35); A(27.38+0.42*k,splash(),0.28)
def horn(f,d): N=int(SR*d); q=np.arange(N)/SR; return sum(np.sin(2*np.pi*f*h*q)/h for h in range(1,8))*np.minimum(1,q*30)*np.minimum(1,(d-q)*20)
for c,f,d in ((31.35,392,0.11),(31.5,392,0.11),(31.65,523,0.42)): A(c,horn(f,d),0.075)
A(33.4,sparkle(),0.45)
for c in np.arange(34.4,35.5,1/3.0): A(c,thud(),0.38)
A(36.42,sweep(300,1100,0.2,1),0.18); A(36.45,thud(),0.6)
A(37.9,splash(),0.10)
for c in (39.2,39.75,40.3): A(c,bp(nz(0.22),3000,9000)*env(0.22,3),0.16)
for c in np.arange(41.6,43.3,0.085): A(c,tone(1500+rng.uniform(-200,200),0.03,6),0.06)
A(41.55,horn(98,0.8),0.07); A(46.15,boing(),0.4)
for c in (49.8,50.0): A(c,bp(nz(0.09),3000,10000)*env(0.09,4),0.4)
A(49.85,crack(),0.3); A(50.5,sweep(300,1200,0.6,0.5),0.10); A(51.6,crack(),0.4); A(51.6,thud(),0.4)
for k in range(5): A(52.7+0.07*k,ding(1900+150*k),0.16)
A(57.2,crack(),0.25); A(57.2,sweep(900,300,0.35,2),0.2)
for c in (56.75,57.05,57.6): A(c,clang(),0.14)
A(61.0,ding(1318),0.25); A(61.0,sparkle(),0.3)
M.finish(n)
