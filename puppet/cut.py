# python3 cut.py <sheet.png> <outdir> name1,name2,...  : cuts a transparent pose sheet (2 rows) into upscaled, sharpened single poses + meta.json (feet centre, chest bone anchor)
import numpy as np,json,cv2,sys
from scipy import ndimage as nd
sh,out,names=sys.argv[1],sys.argv[2],sys.argv[3].split(','); im=cv2.imread(sh,-1); a=im[...,3]; lab,n=nd.label(a>40); ob=nd.find_objects(lab); sz=nd.sum(a>40,lab,range(1,n+1))
L=sorted([i for i in range(n) if sz[i]>20000],key=lambda i:(ob[i][0].start>im.shape[0]*.4,ob[i][1].start)); print(im.shape,len(L)); meta={}
for nm,i in zip(names,L):
    y,x=ob[i]; y0,y1,x0,x1=max(0,y.start-6),min(im.shape[0],y.stop+6),max(0,x.start-6),min(im.shape[1],x.stop+6)
    m=nd.binary_dilation(lab[y0:y1,x0:x1]==i+1,iterations=2); c=im[y0:y1,x0:x1].copy(); c[...,3]=np.where(m,c[...,3],0)
    b=c.astype(np.float32); b[...,:3]*=b[...,3:]/255; b=np.clip(cv2.resize(b,None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC),0,255); b=np.clip(b+.6*(b-cv2.GaussianBlur(b,(0,0),1.8)),0,255); b[...,:3]=np.clip(b[...,:3]/np.maximum(b[...,3:]/255,1e-3),0,255); cv2.imwrite(f'{out}/{nm}.png',b.astype(np.uint8))
    al=c[...,3]>128; fx=np.where(al[-40:].any(0))[0]; h=c.shape[0]; o=int(h*.4); ch=c[o:int(h*.6)]; lb,k=nd.label((ch[...,:3].min(2)>160)&(ch[...,3]>200)); s=nd.sum(lb>0,lb,range(1,k+1)); by,bx=nd.center_of_mass(lb==int(np.argmax(s))+1)
    meta[nm]={'w':b.shape[1],'h':b.shape[0],'fx':(fx[0]+fx[-1])*1.2,'bx':bx*2.4,'by':(by+o)*2.4}; print(nm,{k:round(v) for k,v in meta[nm].items()})
json.dump(meta,open(f'{out}/meta.json','w'))
