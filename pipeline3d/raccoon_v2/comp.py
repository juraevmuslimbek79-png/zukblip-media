import cv2,numpy as np,math,json,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import scipy.io.wavfile as wf
PMAP={'gm':'gar','gm2':'gar','pub2':'pub','pond2':'pond'}
W,H,FPS=1080,1920,30; cv2.setNumThreads(1)
SP='/home/claude/jobs2/sp/'; VO='/home/claude/zukblip-media/pipeline/v/jobs/'
sr,a=wf.read(VO+'assets/vo.wav'); a=a.astype(float)/32768; hop=sr//FPS; AMP=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(len(a)//hop)]); AMP/=np.percentile(AMP,95)
WD=[w for l in json.load(open(VO+'vo.json'))['lines'] for w in l['words']]
cl=lambda x:max(0.0,min(1.0,x)); ease=lambda x:(lambda q:q*q*(3-2*q))(cl(x)); mix=lambda a,b,u:a+(b-a)*u
def back(x): x=cl(x); return 1+2.70158*(x-1)**3+1.70158*(x-1)**2
# ---------- sprites: (premultiplied BGRA pyramid, ppu, cy)  units: y right, z up
CZ={'p_pole':0.1,'p_clock':0.05,'p_leech':0.1,'p_bucket':0.15,'p_stool':0.8,'p_scissors':0.2,'p_hut':0.2}; SZ={'p_pole':7.4,'p_clock':3.2,'p_window':4.2,'p_sash':4.2,'p_leech':2.4,'p_jar':2.2,'p_bucket':2.2,'p_stool':4.0,'p_jug':2.2,'p_towel':2.0,'p_mug':2.4,'p_barrel':2.8,'p_scissors':2.6,'p_scroll':2.8,'p_bag':2.2,'p_coin':2.0,'p_hut':5.4,'tail':3.6}
_S={}
def spr(n):
    if n not in _S:
        fn=SP+n+'.png'; fn=fn if os.path.exists(fn) else SP+'h_n0.png'; im=cv2.imread(fn,-1).astype(np.float32); im[...,:3]*=im[...,3:]/255; sz=SZ.get(n) or (4.2 if n[:2] in('h_','k_','ha') else 3.6 if n[0]=='b' else 1.8); cz=CZ.get(n) or {'t':0.5,'b':1.05,'a':-0.6}.get(n[0],0) if n not in CZ else CZ[n]
        im=np.clip(im+0.5,0,255).astype(np.uint8); P=[im]; 
        while min(P[-1].shape[:2])>90: P.append(cv2.resize(P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        _S[n]=(P,sz,cz)
    return _S[n]
def T(x,y): return np.array([[1,0,x],[0,1,y],[0,0,1.]])
def Rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def Sc(x,y=None): return np.diag([x,x if y is None else y,1.])
def blit(cv,im,M,al=1.0): # im premult BGRA; M: im px -> canvas px
    h,w=im.shape[:2]; c=M@np.array([[0,w,w,0],[0,0,h,h],[1,1,1,1.]]); x0,y0=max(0,int(c[0].min())),max(0,int(c[1].min())); x1,y1=min(W,int(c[0].max())+2),min(H,int(c[1].max())+2)
    if x1<=x0 or y1<=y0: return
    L=cv2.warpAffine(im,(T(-x0,-y0)@M)[:2].astype(np.float32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR).astype(np.float32); R=cv[y0:y1,x0:x1]
    if al!=1: L=L*al
    R[:]=R*(1-L[...,3:]/255)+L[...,:3]
def put(cv,n,M,al=1.0,tone=None): # M: units(y right,z up) -> canvas
    P,sz,cz=spr(n); s=math.sqrt(abs(np.linalg.det(M[:2,:2]))); k=0
    while k<len(P)-1 and s*sz<P[k].shape[0]*0.55: k+=1
    im=P[k]; h=im.shape[0]; 
    if tone is not None: im=np.clip(im*np.array([*tone[::-1],1],np.float32),0,255)
    blit(cv,im,M@T(0,cz)@Sc(sz/h,-sz/h)@T(-h/2,-h/2),al)
def shadow(cv,V,x,y,w,al=0.42):
    c=V@np.array([x,y,1]); s=V[0,0]; rw,rh=int(w*s),int(w*s*0.20); 
    if rw<4: return
    x0,y0=int(c[0]-rw*1.6),int(c[1]-rh*2.2); m=np.zeros((int(rh*4.4)+1,int(rw*3.2)+1),np.float32); cv2.ellipse(m,(m.shape[1]//2,m.shape[0]//2),(rw,rh),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),max(1,rh*0.5)); X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(W,x0+m.shape[1]),min(H,y0+m.shape[0])
    if X1>X0 and Y1>Y0: cv[Y0:Y1,X0:X1]*=(1-al*m[Y0-y0:Y1-y0,X0-x0:X1-x0])[...,None]
EXS={'n':('n0','n1','n2'),'sh':('sh0','sh2','sh2'),'an':('sad0','sad2','sad2'),'sad':('an0','an2','an2'),'sm':('sm0','sm2','sm2'),'ha':('sm0','ha2','ha2'),'sl':('bl','sl2','sl2')}
def char(cv,V,x,y,s,t,out='bare',ex='n',talk=True,hat=None,flip=False,aL=0.15,aR=0.15,hold=None,hold2=None,rot=0,hr=0,sq=0,hdz=0,king=False,sh=True,tail=True,phase=0.0,tone=None,front=None,hs=1.0,legs=None):
    """x,y feet in plate px; s plate-px per unit; aL/aR arm angles (0=down, pi/2=out, >pi/2 up); hold=(sprite,scale,angle,dy,dz) in right-screen hand"""
    f=int(t*FPS); am=AMP[min(f,len(AMP)-1)] if talk else 0; br=0.012*math.sin(t*4+phase); sx,sy=1+sq*0.5-br,1-sq+br
    if sh: shadow(cv,V,x,y,0.78*s*(1.35 if king else 1))
    B=V@T(x,y)@Sc(-1 if flip else 1,1)@Rz(rot)@Sc(sx,sy)@Sc(s,-s); w=1.42 if king else 1.0
    if tail and out not in('sleep','king'): put(cv,'tail',B@T(0.35,0.42)@Rz(0.10*math.sin(t*5+phase)),tone=tone)
    if front: front(B,0)
    put(cv,'b_'+out,B,tone=tone)
    def arms(late):
      for sd,ang,h_ in ((-1,aL,hold2),(1,aR,hold)):
        if (ang>1.7 or out=='hermit')!=late: continue
        A=B@T(sd*0.60*w,1.74)@Sc(sd,1)@Rz(ang+0.03*math.sin(t*4.4+phase+sd))
        if h_: nm,hs_,ha,dy,dz=h_; put(cv,nm,A@T(0,-1.05)@Rz(ha)@T(dy,dz)@Sc(hs_),tone=tone)
        put(cv,'a_'+out,A,tone=tone)
    arms(False)
    q_=min(4,int(am*4.3)); ex_=ex if not king else ('an' if ex=='an' else 'n'); k=f'{ex_}{q_}'
    if ex in('n','sm','sad') and ((t+phase*1.7)%2.6)<0.11 and q_==0 and not king: k='bl'
    HD=B@T(0,2.05)@Rz(hr+0.045*math.sin(t*3.3+phase)+0.03*am*math.sin(t*19))@T(0,0.72+hdz+0.05*am)@Sc(1.12*hs*(1.08 if king else 1)*(1-0.05*am),1.12*hs*(1.08 if king else 1)*(1+0.09*am))
    if hat=='crown': put(cv,'hat_kbeard',HD,tone=tone)
    if hat=='hermit': put(cv,'hat_hbeard',HD@T(0,-0.12),tone=tone)
    put(cv,('k_' if king else 'h_')+k,HD,tone=tone)
    if hat: put(cv,'hat_'+hat,HD,tone=tone)
    arms(True)
    if front: front(HD,1)
    return B,HD
# ---------- text
FT=lambda s:ImageFont.truetype('/home/claude/jobs/Lilita.ttf',s); _T={}
def txt(s,size,col=(255,255,255),st=(10,20,44),sw=None):
    k=(s,size,col)
    if k not in _T:
        f=FT(size); sw=sw or max(6,size//9); b=f.getbbox(s,stroke_width=sw); w,h=b[2]-b[0]+40,b[3]-b[1]+50; im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); o=(20-b[0],20-b[1]); d.text((o[0]+size*0.05,o[1]+size*0.09),s,font=f,fill=(0,0,0,150),stroke_width=sw,stroke_fill=(0,0,0,150)); im=im.filter(ImageFilter.GaussianBlur(size*0.03)); d=ImageDraw.Draw(im); d.text(o,s,font=f,fill=(*col,255),stroke_width=sw,stroke_fill=(*st,255)); a=np.array(im)[...,[2,1,0,3]].astype(np.float32); a[...,:3]*=a[...,3:]/255; _T[k]=a
    return _T[k]
KEEP=('TAP!','PSST','Z','.','£700!','AGAIN!','AND AGAIN!','WEEK 1','WEEK 2','WEEK 3','7 YEARS')
def word(cv,s,x,y,size,q,col=(255,255,255),r=-0.05,al=1.0,force=False):
    if q<=0 or not(force or s in KEEP): return
    a=txt(s,size,col); k=back(q/0.22) if q<0.22 else 1; k*=min(1,(W-70)/a.shape[1]); blit(cv,a,T(x,y)@Rz(r)@Sc(max(0.01,k))@T(-a.shape[1]/2,-a.shape[0]/2),al)
OR=(255,205,40); WH=(255,255,255); RD=(255,70,60)
def reveal(cv,n,lines,q,y=1330):
    word(cv,f'JOB {n}',W/2,y,92,q,OR,force=True); [word(cv,l,W/2,y+128+i*138,140,q-0.10-0.10*i,force=True) for i,l in enumerate(lines)]
def cross(cv,x,y,r,q): # red X stroke animation
    ov=np.zeros((H,W,4),np.float32); 
    for i,(dx,dy) in enumerate(((1,1),(-1,1))):
        u=ease((q-i*0.12)/0.12)
        if u>0: p0=(int(x-dx*r),int(y-dy*r)); p1=(int(x-dx*r+2*dx*r*u),int(y-dy*r+2*dy*r*u)); cv2.line(ov,p0,p1,(24,16,34,255),int(r*0.44),cv2.LINE_AA); cv2.line(ov,p0,p1,(48,52,235,255),int(r*0.28),cv2.LINE_AA)
    blit(cv,ov,np.eye(3))
ICO=[('coat','flat','n'),('leech','straw','sh'),('tudor','tudor','sm'),('hermit','hermit','n')]; _I={}
def bar(cv,t):
    st=[3.56,15.76,30.66,44.6]; cur=sum(t>=s for s in st)-1
    if cur<0 or t>59.4: return
    q=back((t-3.5)/0.35); y0=132; xs=[W/2+(i-1.5)*178 for i in range(4)]; k=('bar',cur)
    if k not in _I:
        im=Image.new('RGBA',(W*2,420),(0,0,0,0)); d=ImageDraw.Draw(im)
        for i in range(3): d.line([(xs[i]*2,210),(xs[i+1]*2,210)],fill=(255,150,20,255) if i<cur else (60,56,70,235),width=52)
        for i in range(4):
            r=136; x=xs[i]*2; d.ellipse([x-r,210-r,x+r,210+r],fill=(255,150,20,255) if i<=cur else (60,56,70,235))
            if i>cur: f=FT(170); b=f.getbbox(str(i+1),stroke_width=14); d.text((x-(b[0]+b[2])/2,210-(b[1]+b[3])/2),str(i+1),font=f,fill='white',stroke_width=14,stroke_fill=(24,16,34,255))
        im=im.resize((W,210),Image.LANCZOS); a=np.array(im)[...,[2,1,0,3]].astype(np.float32); a[...,:3]*=a[...,3:]/255
        gl=cv2.GaussianBlur(cv2.circle(np.zeros((210,W),np.float32),(int(xs[cur]),105),76,1,-1),(0,0),24); _I[k]=(a,gl)
    a,gl=_I[k]; Y=int(y0-105-(1-q)*260); p=0.55+0.25*math.sin(t*5); y1,y2=max(0,Y),max(0,Y+210)
    if y2>y1: cv[y1:y2]=np.minimum(255,cv[y1:y2]+gl[y1-Y:y2-Y,:,None]*np.array([20,120,255])*p)
    blit(cv,a,T(0,Y))
    for i in range(cur+1):
        nq=back((t-st[i])/0.3); sz_=44 if i==3 else 52; HDm=T(xs[i],y0+4-(1-q)*260)@Sc(sz_*max(0.01,nq)*(1+0.05*math.sin(t*6) if i==cur else 1),-sz_*max(0.01,nq)); h=ICO[i][1]; h=='hermit' and put(cv,'hat_hbeard',HDm); put(cv,'h_'+ICO[i][2]+'0',HDm); put(cv,'hat_'+h,HDm)
# ---------- plates
_B={}; PD={'hall':('old_hall',-90,-6,80,1350,2400,0.95),'st1':('cobblestone_street_night',-22,-1,82,1350,2400,1.35,0.75,(0.80,0.92,1.25)),'st2':('cobblestone_street_night',-44,-1,80,1350,2400,1.4,0.7,(0.78,0.92,1.28)),'wall':('cobblestone_street_night',-52,34,52,1350,2400,1.5,0.6,(0.74,0.90,1.3)),
'doc':('combination_room',-84,-9,80,1350,2400,1.15),'pond':('pond_bridge_night',12,-9,78,1350,2400,0.52,0.9,(1.05,1.04,0.95)),'pond2':('pond_bridge_night',12,-28,60,1350,2400,0.50,0.9,(1.05,1.04,0.95)),'ball':('ballroom',-92,-7,84,1350,2400,1.1),'ball2':('ballroom',62,-7,84,1350,2400,1.15),'loo':('old_hall',90,-6,74,1350,2400,1.05),
'gar':('symmetrical_garden',14,-7,80,1350,2400,0.85,1.1),'gm':('gothic_manor_01',44,-7,80,1350,2400,1.0,1.1),'gm2':('gothic_manor_01',-100,-6,80,1350,2400,1.0,1.1),'pub':('castle_zavelstein_cellar',35,-3,80,1350,2400,0.95,1.15,(1.18,0.98,0.72)),'pub2':('castle_zavelstein_cellar',-72,-1,78,1350,2400,0.9,1.15,(1.2,0.98,0.70))}
def plate(n):
    if n not in _B:
        _B[n]=cv2.imread(f'/home/claude/jobs2/pl_{PMAP.get(n,n)}.png')
    return _B[n]
def view(z=1.0,cx=675,cy=1200,r=0.0,sh=0.0,t=0): # plate px -> screen; z=1 shows 1350 wide
    s=W/1350*z; return T(W/2+sh*9*math.sin(t*61),H/2+sh*9*math.cos(t*53))@Rz(r)@Sc(s)@T(-cx,-cy)
def bgd(n,V,blur=0,dim=1.0,t=0):
    M=(V@T(0,{'loo':135,'pub':165}.get(n,0)))[:2].astype(np.float32); cv=cv2.warpAffine(plate(n),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if blur: k=cv2.resize(cv,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); cv=cv2.resize(cv2.GaussianBlur(k,(0,0),blur/4),(W,H))
    return cv.astype(np.float32)*dim
exec(open('/home/claude/jobs2/shots.py').read())
CAP=ImageFont.truetype('/home/claude/jobs2/Archivo.ttf',84); REV=((14.42,15.72),(29.0,30.62),(43.45,44.58),(58.02,59.45)); _C={}
def groups():
    G=[];c=[]
    for w in WD:
        c.append(w); n=len(' '.join(x['w'] for x in c))
        if len(c)>=3 or n>=13 or w['w'][-1] in '.,?!': G.append(c); c=[]
    return G+([c] if c else [])
GR=groups(); SMALL={'the','a','an','of','in','to','for','and','you','your','so','is','it','on','with','then','but','they','that\'s','this','who\'d','get','i','we','are','at','from','just...','would','can','one','him','his'}
def capimg(k):
    if k not in _C:
        ws=[x['w'].strip('.,').replace('...','').upper() for x in GR[k]]; sc=[(len(w) if w.lower() not in SMALL else 0) for w in ws]; hi=int(np.argmax(sc)) if max(sc)>0 else -1; sp_=26; L=[CAP.getlength(w) for w in ws]; Wd=int(sum(L)+sp_*(len(ws)-1))+80; im=Image.new('RGBA',(Wd,190),(0,0,0,0)); d=ImageDraw.Draw(im); x=40; 
        for w,l in zip(ws,L): d.text((x+3,48),w,font=CAP,fill=(8,16,38,255),stroke_width=17,stroke_fill=(8,16,38,255)); x+=l+sp_
        x=40
        for j,(w,l) in enumerate(zip(ws,L)): d.text((x,38),w,font=CAP,fill=(255,205,40,255) if j==hi else (255,255,255,255),stroke_width=2,stroke_fill=(255,205,40,255) if j==hi else (255,255,255,255)); x+=l+sp_
        a=np.array(im)[...,[2,1,0,3]].astype(np.float32); a[...,:3]*=a[...,3:]/255; _C[k]=a
    return _C[k]
def captions(cv,t):
    if any(a<=t<b for a,b in REV): return
    for k,g in enumerate(GR):
        e=min(g[-1]['end']+0.35,GR[k+1][0]['t'] if k+1<len(GR) else 99)
        if g[0]['t']<=t<e:
            a=capimg(k); q=(t-g[0]['t'])/0.12; z=min(1,(W-70)/a.shape[1])*(0.72+0.28*back(q)); blit(cv,a,T(W/2,1462)@Sc(z)@T(-a.shape[1]/2,-a.shape[0]/2)); return
def frame(i):
    t=i/FPS; cv=scene(t); bar(cv,t); captions(cv,t); 
    cv=cv*VIG; m=cv.mean(2,keepdims=True); cv=m+(cv-m)*1.10; b=cv2.GaussianBlur(cv,(0,0),1.6); cv=cv+(cv-b)*0.35; return np.clip((cv-128)*1.05+130,0,255).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W]; VIG=(1-0.16*np.clip(np.hypot((xx-W/2)/W,(yy-H/2)/H)-0.38,0,1)**1.2*1.6)[...,None].astype(np.float32)
if __name__=='__main__':
    DUR=62.6; N=int(DUR*FPS)
    if sys.argv[1]=='sheet':
        ts=[float(q) for q in sys.argv[2].split(',')]; n=8; im=np.zeros((480*((len(ts)+n-1)//n),270*n,3),np.uint8)
        for j,t in enumerate(ts): a=cv2.resize(frame(int(t*FPS)),(270,480),interpolation=cv2.INTER_AREA); cv2.putText(a,str(t),(5,470),0,.6,(0,0,255),2); im[j//n*480:j//n*480+480,j%n*270:j%n*270+270]=a
        cv2.imwrite('/home/claude/jobs2/v.jpg',im,[1,88])
    else:
        import subprocess; p,k=int(sys.argv[2]),int(sys.argv[3]); a,b=N*p//k,N*(p+1)//k; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',f'/home/claude/jobs2/part{p}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):
            ff.stdin.write(frame(i).tobytes())
            if i%100==0: print(i,flush=True)
        ff.stdin.close(); ff.wait(); print('PARTDONE',flush=True)
