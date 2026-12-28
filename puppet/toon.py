# python3 toon.py <in_dir> <out_dir>: redraws the 3D poses as flat 2D cartoon art (palette regions + smooth ink lines + one cel shadow). No AI, no credits.
import cv2,numpy as np,sys,glob,os,shutil
I,O=sys.argv[1:3]; FLAT=len(sys.argv)>3 and sys.argv[3]=='flat'   # flat = thin even lines, almost no shading (sci-fi sitcom look)
P=[('skin', [(235,165,120),(205,130,90),(250,195,155),(170,100,65),(225,140,100),(185,108,68),(150,86,56),(200,112,70)], (246,196,156),(222,154,122)),
   ('orng', [(215,95,25),(180,70,15),(235,120,40),(150,55,12),(200,60,15)],        (245,124,32),(208,86,26)),
   ('dark', [(35,22,18),(60,32,20),(20,16,16),(75,38,18)],                         (43,27,24),(43,27,24)),
   ('pant', [(62,58,56),(85,80,76),(48,46,46)],                                   (78,76,92),(56,53,70)),
   ('shoe', [(215,200,185),(180,165,150),(150,135,122),(235,222,208)],              (246,238,222),(204,194,190)),
   ('whit', [(250,248,245),(238,234,230),(208,194,180),(182,166,152)],                                        (255,255,252),(255,255,252)),
   ('red',  [(120,25,20),(90,15,15),(160,60,50),(190,85,75)],                       (196,62,70),(196,62,70))]
if FLAT:
    F={'skin':((243,205,176),(231,187,157)),'orng':((235,132,56),(220,115,44)),'dark':((52,38,40),(52,38,40)),'pant':((82,93,118),(71,80,104)),'shoe':((240,238,230),(222,220,214)),'whit':((255,255,253),(255,255,253)),'red':((205,92,98),(205,92,98))}
    P=[(n,src)+F[n] for n,src,_,_ in P]
lab=lambda c:cv2.cvtColor(np.uint8(c).reshape(-1,1,3),cv2.COLOR_RGB2LAB).astype(np.float32).reshape(-1,3)
for f in sorted(glob.glob(I+'/*.png')):
    nm=os.path.basename(f)
    if nm=='sheet.png': continue
    im=cv2.imread(f,-1); a=im[...,3]; b=im[...,:3].copy(); b[a<30]=(60,60,60); h,w=a.shape
    s=b
    for _ in range(5): s=cv2.bilateralFilter(s,9,34,7)
    L=cv2.cvtColor(s,cv2.COLOR_BGR2LAB).astype(np.float32); D=[]
    for n,src,_,_ in P: D.append(np.min([np.sqrt(((L-c)**2*np.float32([.35,1.3,1.3])).sum(2)) for c in lab(src)],0))
    D=np.stack(D); yy,xx=np.mgrid[0:h,0:w]; fy=yy/h
    D[4]+=np.where(fy<.70,200,0); D[3]+=np.where((fy<.60)|(fy>.86),200,0); D[1]+=np.where(fy>.80,90,0); D[5]+=np.where(fy>.52,200,0); D[6]+=np.where(fy>.40,200,0); D[2]+=np.where((fy>.65),60,0)
    D[0]+=np.where(fy>.86,60,0)
    C=np.stack([cv2.GaussianBlur((np.exp(-d/9)).astype(np.float32),(0,0),3.6) for d in D]); lb=C.argmax(0).astype(np.uint8); lb=cv2.medianBlur(cv2.medianBlur(lb,15),15)
    Cf=np.stack([cv2.GaussianBlur((np.exp(-d/9)).astype(np.float32),(0,0),2.2) for d in D]); lb=np.where((fy>.115)&(fy<.34),cv2.medianBlur(Cf.argmax(0).astype(np.uint8),7),lb).astype(np.uint8); lb[(lb==2)&(fy<.105)]=1
    sil=cv2.GaussianBlur((a>128).astype(np.float32),(0,0),3)>.5
    for k in range(len(P)):                                      # drop specks
        n,cc,st,_=cv2.connectedComponentsWithStats((lb==k).astype(np.uint8)); small=np.isin(cc,[i for i in range(1,n) if st[i,4]<({5:120,2:900,1:1100} if FLAT else {5:120,2:420,1:700}).get(k,260)])
        if small.any(): q=C.copy(); q[k]=-1; lb=np.where(small,q.argmax(0),lb).astype(np.uint8)
    K=np.ones((9,9),np.uint8)
    def fix(k,to,ok,mx):                                          # recolour small areas that sit in the wrong neighbourhood
        global lb
        n,cc,st,_=cv2.connectedComponentsWithStats((lb==k).astype(np.uint8))
        for i in range(1,n):
            if st[i,4]>mx: continue
            x0,y0,ww,hh=st[i,:4]; sl=np.s_[max(0,y0-9):y0+hh+9,max(0,x0-9):x0+ww+9]; c=cc[sl]==i; r=(cv2.dilate(c.astype(np.uint8),K)>0)&~c&(a[sl]>128); v=lb[sl][r]
            if len(v) and ok(v): lb[sl][c]=to
    sh=lambda v,*q: np.isin(v,q).mean()
    fix(6,2,lambda v:sh(v,1)>.08,1e9); fix(1,0,lambda v:sh(v,0)>.45,9000); fix(0,1,lambda v:sh(v,1,2)>.8,2500); fix(5,1,lambda v:sh(v,1)>.75,400); fix(6,2,lambda v:sh(v,1)>.08,1e9)
    n,cc,st,_=cv2.connectedComponentsWithStats((lb==2).astype(np.uint8))
    for i in range(1,n):
        if st[i,1]+st[i,3]<h*.125: lb[cc==i]=1
    fix(0,4,lambda v:sh(v,4)>.3 and not sh(v,3)>.05,5200)
    lb[(lb==5)&(fy>.355)&(fy<.42)]=2; lb[(lb==6)&(fy>.342)]=2; fix(6,2,lambda v:sh(v,1)>.01 or sh(v,0)<.02 and sh(v,5)<.02,1e9)
    l=L[...,0]; ll=cv2.GaussianBlur(l,(0,0),17); out=np.zeros((h,w,3),np.float32)
    for k,(n,_,c,sh) in enumerate(P):
        m=lb==k
        if not m.any(): continue
        thr=np.percentile(ll[m&sil],14 if FLAT else 27) if (m&sil).any() else 0; q=cv2.GaussianBlur((ll<thr).astype(np.float32),(0,0),6)>.5
        out[m]=np.where(q[m][:,None],np.float32(sh),np.float32(c))
    ed=np.zeros((h,w),np.float32)                                 # ink lines between colour areas (stripes stay line-free)
    g=lb.copy(); g[(g==2)&(fy>.28)&(fy<.66)]=1
    e=(cv2.morphologyEx(g,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))>0).astype(np.uint8); ed=np.maximum(ed,cv2.GaussianBlur(cv2.dilate(e,cv2.getStructuringElement(2,(3,3) if FLAT else (5,5))).astype(np.float32),(0,0),1.3))
    dg=cv2.GaussianBlur(l,(0,0),3.2)-cv2.GaussianBlur(l,(0,0),6.5); cr=(fy<.80)&(dg<-5.0)&~np.isin(lb,(1,2)); n,cc,st,_=cv2.connectedComponentsWithStats(cr.astype(np.uint8)); cr=np.isin(cc,[i for i in range(1,n) if st[i,4]>(420 if st[i,1]>h*.8 else 200) and max(st[i,2],st[i,3])>(52 if st[i,1]>h*.8 else 28)]); ed=np.maximum(ed,cv2.GaussianBlur(cr.astype(np.float32),(0,0),1.4))
    ed=np.clip((ed-.35)*3.2,0,1)[...,None]; ink=np.float32((29,20,18)); out=out*(1-ed)+ink*ed
    sm=((lb==4)&sil).astype(np.uint8); n,cc,st,_=cv2.connectedComponentsWithStats(sm); R=np.zeros((h,w),np.float32); T=lambda *p:cv2.polylines(R,[np.array(p,np.int32)],False,1.,6 if FLAT else 8,cv2.LINE_AA)
    for i in range(1,n):                                          # sneakers: rubber sole, tread, laces
        if st[i,4]<9000: continue
        x,y,ww,hh=st[i,:4]; c=cc==i; cols=np.arange(x+6,x+ww-6); top=np.array([np.where(c[:,q])[0][0] for q in cols]); bot=np.array([np.where(c[:,q])[0][-1] for q in cols]); bs=cv2.GaussianBlur(bot.astype(np.float32).reshape(1,-1),(0,0),14).ravel(); ln=bs-46
        z=c&(yy>np.interp(np.arange(w),cols,ln)[None,:]); out[z]=np.where(((xx-x)%46<23)[z][:,None]&(yy>np.interp(np.arange(w),cols,bs-20)[None,:])[z][:,None],np.float32((176,166,166)),np.float32((226,216,204)))
        T(*zip(cols,ln)); wide=ww>hh*1.25
        for f in ((.40,.50,.60) if wide else (.24,.36,.48)):
            if wide: k=int(f*len(cols)); X,Y=cols[k],top[k]; T((X-40,Y+52),(X-8,Y+22),(X+22,Y+16)); T((X-44,Y+30),(X-14,Y+44),(X+8,Y+46))
            else: X,Y=x+ww*.55,y+hh*f; T((X-ww*.2,Y-6),(X,Y+7),(X+ww*.2,Y-8))
        if wide: k=int(.80*len(cols)); T((cols[k]-34,ln[k]-4),(cols[k]-26,(top[k]+ln[k])/2-8),(cols[k],top[k]+8))
        else: T((x+ww*.22,ln[int(.2*len(cols))]-4),(x+ww*.5,y+hh*.60),(x+ww*.80,ln[int(.8*len(cols))]-4))
    R=np.clip(cv2.GaussianBlur(R,(0,0),.9),0,1)[...,None]*sm[...,None]; out=out*(1-R)+ink*R
    A=sil.astype(np.uint8); outer=cv2.dilate(A,cv2.getStructuringElement(2,(9,9) if FLAT else (15,15))); al=cv2.GaussianBlur(outer.astype(np.float32),(0,0),1.2); inn=cv2.GaussianBlur(A.astype(np.float32),(0,0),1.2)[...,None]; out=ink*(1-inn)+out*inn
    cv2.imwrite(f'{O}/{nm}',np.dstack([out[...,::-1],al*255]).astype(np.uint8))
    n,cc,st,_=cv2.connectedComponentsWithStats((lb==5).astype(np.uint8)); eyes=sorted([i for i in range(1,n) if st[i,4]>1500 and st[i,1]>h*.12],key=lambda i:st[i,1]+st[i,3]/2)[:2]; bl=out.copy()
    for i in eyes:
        hl=cv2.convexHull(cv2.findNonZero((cc==i).astype(np.uint8))); t=np.zeros((h,w),np.uint8); cv2.fillPoly(t,[hl],1); t=cv2.dilate(t,cv2.getStructuringElement(2,(13,13))); q=cv2.GaussianBlur(t.astype(np.float32),(0,0),1.3)[...,None]; bl=bl*(1-q)+np.float32((232,172,136))*q
        x,y,ww,hh=cv2.boundingRect(hl); xs=np.linspace(x-3,x+ww+3,24); u=(xs-x)/ww*2-1; pts=np.stack([xs,y+hh*.62+hh*.34*(1-u*u)],1).astype(np.int32); r=np.zeros((h,w),np.float32); cv2.polylines(r,[pts],False,1.,9,cv2.LINE_AA); r=cv2.GaussianBlur(r,(0,0),1)[...,None]; bl=bl*(1-r)+ink*r
    cv2.imwrite(f'{O}/{nm[:-4]}_b.png',np.dstack([bl[...,::-1],al*255]).astype(np.uint8))
shutil.copy(I+'/meta.json',O+'/meta.json')
