# python3 toon.py <in_dir> <out_dir>: redraws the 3D poses as flat 2D cartoon art (palette regions + smooth ink lines + one cel shadow). No AI, no credits.
import cv2,numpy as np,sys,glob,os,shutil
I,O=sys.argv[1:3]
P=[('skin', [(235,165,120),(205,130,90),(250,195,155),(170,100,65),(225,140,100),(185,108,68),(150,86,56),(200,112,70)], (238,184,146),(214,150,116)),
   ('orng', [(215,95,25),(180,70,15),(235,120,40),(150,55,12),(200,60,15)],        (236,116,30),(196,84,20)),
   ('dark', [(35,22,18),(60,32,20),(20,16,16),(75,38,18)],                         (43,27,24),(43,27,24)),
   ('pant', [(62,58,56),(85,80,76),(48,46,46)],                                   (72,69,76),(54,51,60)),
   ('shoe', [(215,200,185),(180,165,150),(150,135,122),(235,222,208)],              (239,229,212),(205,190,172)),
   ('whit', [(250,248,245),(238,234,230),(208,194,180),(182,166,152)],                                        (255,255,252),(255,255,252)),
   ('red',  [(120,25,20),(90,15,15),(160,60,50),(190,85,75)],                       (122,28,36),(122,28,36))]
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
    C=np.stack([cv2.GaussianBlur((np.exp(-d/9)).astype(np.float32),(0,0),2.6) for d in D]); lb=C.argmax(0).astype(np.uint8); lb=cv2.medianBlur(lb,9)
    sil=cv2.GaussianBlur((a>128).astype(np.float32),(0,0),3)>.5
    for k in range(len(P)):                                      # drop specks
        n,cc,st,_=cv2.connectedComponentsWithStats((lb==k).astype(np.uint8)); small=np.isin(cc,[i for i in range(1,n) if st[i,4]<(260 if k!=5 else 120)])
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
    l=L[...,0]; ll=cv2.GaussianBlur(l,(0,0),9); out=np.zeros((h,w,3),np.float32)
    for k,(n,_,c,sh) in enumerate(P):
        m=lb==k
        if not m.any(): continue
        thr=np.percentile(ll[m&sil],30) if (m&sil).any() else 0; q=cv2.GaussianBlur((ll<thr).astype(np.float32),(0,0),3)>.5
        out[m]=np.where(q[m][:,None],np.float32(sh),np.float32(c))
    ed=np.zeros((h,w),np.float32)                                 # ink lines between colour areas (stripes stay line-free)
    g=lb.copy(); g[(g==2)&(fy>.28)&(fy<.66)]=1
    e=(cv2.morphologyEx(g,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))>0).astype(np.uint8); ed=np.maximum(ed,cv2.GaussianBlur(cv2.dilate(e,cv2.getStructuringElement(2,(5,5))).astype(np.float32),(0,0),1.3))
    dg=cv2.GaussianBlur(l,(0,0),3.2)-cv2.GaussianBlur(l,(0,0),6.5); cr=(dg<-5.2)&~np.isin(lb,(1,2)); n,cc,st,_=cv2.connectedComponentsWithStats(cr.astype(np.uint8)); cr=np.isin(cc,[i for i in range(1,n) if st[i,4]>170 and max(st[i,2],st[i,3])>26]); ed=np.maximum(ed,cv2.GaussianBlur(cr.astype(np.float32),(0,0),1.4))
    ed=np.clip((ed-.35)*3.2,0,1)[...,None]; ink=np.float32((29,20,18)); out=out*(1-ed)+ink*ed
    A=sil.astype(np.uint8); outer=cv2.dilate(A,cv2.getStructuringElement(2,(15,15))); al=cv2.GaussianBlur(outer.astype(np.float32),(0,0),1.2); inn=cv2.GaussianBlur(A.astype(np.float32),(0,0),1.2)[...,None]; out=ink*(1-inn)+out*inn
    cv2.imwrite(f'{O}/{nm}',np.dstack([out[...,::-1],al*255]).astype(np.uint8))
shutil.copy(I+'/meta.json',O+'/meta.json')
