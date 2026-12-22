import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]).astype(np.float32)/255; h,w=a.shape[:2]; s=w/1080
l=np.clip(a.max(2)-0.72,0,1)[...,None]*a*2.2
bl=sum(cv2.GaussianBlur(l,(0,0),q*s)*k for q,k in ((5,0.5),(18,0.45),(60,0.5)))
a=1-(1-a)*(1-np.clip(bl*np.array([0.55,0.8,1.0]),0,1))
Y=a.mean(2,keepdims=True); a=Y+(a-Y)*1.12; a=np.clip(a,0,1); a=a*0.72+(a*a*(3-2*a))*0.28
Y=a.mean(2,keepdims=True); a+=np.array([0.022,0.004,-0.012])*(1-Y)**3
y,x=np.mgrid[0:h,0:w]; d=np.hypot((x-w*.5)/w,(y-h*.5)/h); a*=(1-0.62*np.clip(d-0.30,0,1)**1.4)[...,None]
a+=np.random.default_rng(1).normal(0,0.010,(h,w,1)); cv2.imwrite(sys.argv[2],np.clip(a*255,0,255).astype(np.uint8))
