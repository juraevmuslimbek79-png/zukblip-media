# python3 trace.py <out.js>: turns the bodies (below the head) of the approved poses into smooth vector shapes. Colours are palette names, so any character can wear the body.
import cv2,numpy as np,json,re
src=open('toon.py').read(); i=src.index('for f in sorted'); 
import sys; out=sys.argv[1]; sys.argv=['x','zuk3d','/tmp/none','flat']; exec(src[:i])
body=src[i:]; body=body[:body.index("    l=L[...,0]; ll=")]
meta=json.load(open('zuk3d/meta.json')); R={}
def ring(c,sm,step):                                              # smooth a closed contour with a gaussian along its length
    p=c[:,0,:].astype(np.float32); n=len(p)
    if n<12: return None
    k=int(sm*3); w=np.exp(-.5*(np.arange(-k,k+1)/sm)**2); w/=w.sum(); q=np.stack([np.convolve(np.pad(p[:,j],k,mode='wrap'),w,'valid') for j in(0,1)],1); return q[::step].round(1)
CUT={'point':330,'shrug':440}
code=body.replace("for f in sorted(glob.glob(I+'/*.png')):","def lab_of(f):\n  global lb,a,L,fy,sil\n  for f in [f]:").replace("\n    ","\n      ")
exec(code+"\n  return lb,sil,L,h,w")
for nm in meta:
    lb,sil,L,h,w=lab_of(f'zuk3d/{nm}.png'); M=meta[nm]; cy={'shock':330,'laugh':330,'angry':325}.get(nm,M.get('cy',312)); cx=M.get('cx') or {'shock':446,'laugh':368,'angry':418}[nm]
    yy,xx=np.mgrid[0:h,0:w]; hood=cy+100; head=(yy<hood-60)&(np.abs(xx-cx)<285)|(((xx-cx)/214)**2+((yy-cy)/212)**2<1)
    if nm in('calm','talk','oh'): head|=yy<cy+20
    m=sil&~head; S=[]
    def add(mask,name,amin,sm,step=5):
        cs,hi=cv2.findContours(mask.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
        P=[]
        for c,hh in zip(cs,(hi[0] if hi is not None else [])):
            if cv2.contourArea(c)<amin: continue
            q=ring(c,sm,step); 
            if q is not None: P.append(q.ravel().tolist())
        if P: S.append([name,P])
    mm=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); add(mm,'sil',1500,7)
    grow=lambda k:cv2.dilate(((lb==k)&(mm>0)).astype(np.uint8),np.ones((5,5),np.uint8))&mm
    top=((lb==1)|(lb==2))&(mm>0)&(yy<h*.66); top=cv2.morphologyEx(top.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)); add(top,'top',2500,7)
    add(((lb==2)&(mm>0)&(yy<h*.655)).astype(np.uint8),'mark',900,8)
    add(((lb==3)&(mm>0)).astype(np.uint8),'pants',3000,8); sk=((lb==0)&(mm>0)); add(sk.astype(np.uint8),'skin',1500,6); add(((lb==4)&(mm>0)).astype(np.uint8),'shoe',6000,9)
    # creases of the hands as soft shapes
    l=L[...,0]; dg=cv2.GaussianBlur(l,(0,0),3.2)-cv2.GaussianBlur(l,(0,0),7); cr=((dg<-4.6)&cv2.erode(sk.astype(np.uint8),np.ones((11,11),np.uint8)).astype(bool)&(yy<h*.8)); n,cc,st,_=cv2.connectedComponentsWithStats(cr.astype(np.uint8)); S.append(['crease',[]]); 
    for k in range(1,n):
        if st[k,4]>150 and max(st[k,2],st[k,3])>26:
            pts=np.argwhere(cc==k)[:,::-1].astype(np.float32); c0=pts.mean(0); u,s,v=np.linalg.svd(pts-c0,full_matrices=False); t=(pts-c0)@v[0]; b=np.linspace(np.percentile(t,4),np.percentile(t,96),5); q=[pts[np.abs(t-z)<(b[1]-b[0])*.7].mean(0) for z in b]; S[-1][1].append(np.array(q).round(1).ravel().tolist())
    R[nm]=dict(shapes=S,w=w,h=h,fx=M['fx'],cx=cx,cy=cy,foot=M['foot'],bx=M['bx'],by=M['by']); print(nm,[(s[0],len(s[1])) for s in S])
open(out,'w').write('const BODY='+json.dumps(R)+';')
