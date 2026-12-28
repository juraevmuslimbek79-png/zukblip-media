# python3 toonbg.py <in.jpg> <out.jpg>: flat painted-cartoon version of a background with ink lines (works on Blender stills too)
import cv2,numpy as np,sys
b=cv2.imread(sys.argv[1]); b=np.clip(255*(b/255.)**.72,0,255).astype(np.uint8)
s=cv2.pyrMeanShiftFiltering(b,14,26,maxLevel=2)
for _ in range(4): s=cv2.bilateralFilter(s,9,30,7)
H=cv2.cvtColor(s,cv2.COLOR_BGR2HSV).astype(np.float32); v=cv2.GaussianBlur(H[...,2],(0,0),1.6); H[...,2]=(np.floor(v/22)+np.clip((v/22%1-.5)*7+.5,0,1))*22+6; H[...,1]=np.clip(H[...,1]*.92,0,215); f=cv2.cvtColor(np.clip(H,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
g=np.log1p(cv2.cvtColor(s,cv2.COLOR_BGR2GRAY).astype(np.float32))*46; d=cv2.GaussianBlur(g,(0,0),1.8)-cv2.GaussianBlur(g,(0,0),4.2); m=(d<-3.4).astype(np.uint8); n,cc,st,_=cv2.connectedComponentsWithStats(m); keep=np.zeros(n,bool); keep[1:]=(st[1:,4]>70)&(np.maximum(st[1:,2],st[1:,3])>30); e=np.clip((cv2.GaussianBlur(keep[cc].astype(np.float32),(0,0),1.1)-.3)*2.6,0,1)[...,None]
cv2.imwrite(sys.argv[2],f*(1-e*.88)+np.float32((22,18,30))*e*.88,[1,94])
