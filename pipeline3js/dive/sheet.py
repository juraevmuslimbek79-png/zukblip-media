import sys,os,cv2,numpy as np
d,o,n,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);F=sorted([f for f in os.listdir(d) if f.endswith('.jpg')],key=lambda f:float(f[1:-4]))
I=[cv2.resize(cv2.imread(d+'/'+f),(w,w*16//9),interpolation=cv2.INTER_AREA) for f in F];I+=[I[0]*0]*(-len(I)%n);cv2.imwrite(o,np.vstack([np.hstack(I[k:k+n]) for k in range(0,len(I),n)]))
