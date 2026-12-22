import cv2,numpy as np,math
def persp(n,yaw,pitch,fov,w=1350,h=2400,g=1.0,sat=1.0,tint=(1,1,1)):
    im=cv2.imread(f'pano/{n}.jpg'); H,W=im.shape[:2]; f=h/2/math.tan(math.radians(fov)/2); x,y=np.meshgrid(np.arange(w)-w/2,np.arange(h)-h/2); X=x/f; Y=-y/f; Z=np.ones_like(X); p=math.radians(pitch); Y2=Y*math.cos(p)+Z*math.sin(p); Z2=-Y*math.sin(p)+Z*math.cos(p); a=np.arctan2(X,Z2)+math.radians(yaw); e=np.arctan2(Y2,np.hypot(X,Z2)); mx=((a/(2*math.pi)+0.5)%1*W).astype(np.float32); my=((0.5-e/math.pi)*H).astype(np.float32)
    o=cv2.remap(im,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP).astype(np.float32)/255; o=o**g; m=o.mean(2,keepdims=True); o=(m+(o-m)*sat)*np.array(tint[::-1]); return np.clip(o*255,0,255).astype(np.uint8)
V={'hall':('old_hall',-90,-6,80),'hall2':('old_hall',90,-6,80),'st1':('cobblestone_street_night',5,-2,85),'st2':('cobblestone_street_night',-60,0,85),'st3':('cobblestone_street_night',45,2,85),'st4':('blaubeuren_church_square',-120,0,85),
'comb1':('combination_room',0,-4,85),'comb2':('combination_room',-75,-4,85),'comb3':('combination_room',80,-4,85),'ball1':('ballroom',-100,-4,85),'ball2':('ballroom',60,-4,85),'read':('reading_room',30,-4,85),
'gar1':('symmetrical_garden',10,-4,85),'gar2':('symmetrical_garden',-60,-4,85),'gar3':('garden_nook',-30,-3,85),'gm1':('gothic_manor_01',40,-4,85),'gm2':('gothic_manor_01',-100,-4,85),'mos':('mossy_forest',0,-4,85),'mist':('misty_pines',10,2,80),'mist2':('misty_pines',120,2,80),
'cel1':('castle_zavelstein_cellar',35,0,85),'cel2':('castle_zavelstein_cellar',-80,0,85),'pond':('pond_bridge_night',10,-4,85),'lau':('lauter_waterfall',60,-3,85)}
if __name__=='__main__':
    im=np.zeros((480*3,270*8,3),np.uint8)
    for i,(k,v) in enumerate(V.items()): a=cv2.resize(persp(*v,w=540,h=960),(270,480)); cv2.putText(a,k,(5,20),0,.7,(0,0,255),2); im[i//8*480:i//8*480+480,i%8*270:i%8*270+270]=a
    cv2.imwrite('v.jpg',im)
