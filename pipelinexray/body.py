# X-ray man: loads an.pkl, builds skeleton segments, weights, and posing by numpy
import bpy,numpy as np,pickle,math,os,re
from scipy.spatial import cKDTree
D=pickle.load(open('/home/claude/real/an/an.pkl','rb'));BN={n:v for n,v,f in D['bone']}
def cen(n):return (BN[n].min(0)+BN[n].max(0))/2
def end(n,top):v=BN[n];z=v[:,2];k=z>z.max()-.03 if top else z<z.min()+.025;return v[k].mean(0)
J={};P={}
def jt(s,x):
    J['th'+s]=(lambda v:v[(v[:,2]>v[:,2].max()-.05)&(abs(v[:,0])<abs(v[:,0]).min()+.045)].mean(0))(BN['Femur.'+s]);J['sh'+s]=(end('Femur.'+s,0)+end('Tibia.'+s,1))/2;J['ft'+s]=(end('Tibia.'+s,0)+cen('Talus.'+s))/2
    h=BN['Humerus.'+s];J['ua'+s]=h[h[:,2]>h[:,2].max()-.04].mean(0);e=h[h[:,2]<h[:,2].min()+.025].mean(0);J['fa'+s]=e;r=BN['Radius.'+s];J['ha'+s]=r[r[:,2]<r[:,2].min()+.02].mean(0)
for s in'lr':jt(s,0)
vt=lambda k:cen('Vertebra '+k)
J['pe']=(J['thl']+J['thr'])/2+np.array([0,0,.06]);J['ab']=vt('L4');J['ch']=vt('T10');J['nk']=vt('C6') if 'Vertebra C6' in BN else cen('Axis (C2)')-np.array([0,0,.06]);J['hd']=cen('Atlas (C1)')
PA={'pe':None,'ab':'pe','ch':'ab','nk':'ch','hd':'nk'};
for s in'lr':PA.update({'th'+s:'pe','sh'+s:'th'+s,'ft'+s:'sh'+s,'ua'+s:'ch','fa'+s:'ua'+s,'ha'+s:'fa'+s})
SG=list(PA);IX={k:i for i,k in enumerate(SG)}
def seg(n):
    s=n[-1] if n[-2:] in('.l','.r') else '';l=n.lower()
    if 'femur' in l:return'th'+s
    if any(k in l for k in('tibia','fibula','patella')):return'sh'+s
    if any(k in l for k in('foot','metatars','calcan','talus','cuboid','cuneif','navicular')):return'ft'+s
    if 'humerus' in l:return'ua'+s
    if l[:6] in('radius','ulna.l','ulna.r'):return'fa'+s
    if any(k in l for k in('hand','metacarp','scaph','lunate','triquet','pisif','trapez','capitate','hamate','sesamoid bones of hand')):return'ha'+s
    if any(k in l for k in('hip bone','sacrum','coccyx','sesamoid')):return'pe' if 'sesa' not in l else 'ft'+s
    m=re.match(r'vertebra ([ctl])(\d+)',l)
    if m:
        a,b=m[1],int(m[2]);return'nk' if a=='c' else('ab' if a=='l' or b>10 else'ch')
    if 'axis (' in l:return'nk'
    if any(k in l for k in('rib','stern','clav','scap','xiph')):return'ch'
    return'hd'
BL=[(n,v,f,seg(n)) for n,v,f in D['bone']]
AP=np.concatenate([v[::3] for n,v,f,s in BL]);AS=np.concatenate([np.full(len(v[::3]),IX[s]) for n,v,f,s in BL]);KD=cKDTree(AP)
def weights(v,faces,it=12,k=10):
    d,i=KD.query(v,k=k);w=1/(d+.004)**2;W=np.zeros((len(v),len(SG)),'f4')
    for c in range(k):np.add.at(W,(np.arange(len(v)),AS[i[:,c]]),w[:,c])
    arm=(v[:,2]<1.13)&(abs(v[:,0])>.19+.0*v[:,2])
    A_=[IX[k] for k in('fal','far','hal','har')];B_=[IX[k] for k in('pe','thl','thr','shl','shr','ab')]
    W[np.ix_(~arm,A_)]=0;W[np.ix_(arm,B_)]=0;z0=W.sum(1)<1e-6;W[z0&arm&(v[:,0]>0),IX['fal']]=1;W[z0&arm&(v[:,0]<=0),IX['far']]=1;W[z0&~arm,IX['pe']]=1
    W/=W.sum(1,keepdims=True);e=np.array(sorted({(min(a,b),max(a,b)) for q in faces for a,b in zip(q,q[1:]+q[:1])}));dg=np.bincount(e.ravel(),minlength=len(v))[:,None]+1e-6
    import scipy.sparse as sp
    A=sp.coo_matrix((np.ones(2*len(e),'f4'),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(len(v),len(v))).tocsr()
    for _ in range(it):W=.5*W+.5*(A@W)/dg
    return W/np.maximum(W.sum(1,keepdims=True),1e-6)
def rot(rx=0,ry=0,rz=0):
    rx,ry,rz=map(math.radians,(rx,ry,rz));X=np.array([[1,0,0],[0,math.cos(rx),-math.sin(rx)],[0,math.sin(rx),math.cos(rx)]]);Y=np.array([[math.cos(ry),0,math.sin(ry)],[0,1,0],[-math.sin(ry),0,math.cos(ry)]]);Z=np.array([[math.cos(rz),-math.sin(rz),0],[math.sin(rz),math.cos(rz),0],[0,0,1]]);return Z@Y@X
def fk(pose,loc=(0,0,0)): # pose: seg -> (rx,ry,rz) deg in world axes of the rest pose; man faces -y
    T={}
    for s in SG:
        r=rot(*pose.get(s,(0,0,0)));p=PA[s]
        if p is None:T[s]=(r,J[s]-r@J[s]+np.array(loc))
        else:
            R,t=T[p];T[s]=(R@r,R@(J[s]-r@J[s])+t)
    return np.stack([np.hstack([T[s][0],T[s][1][:,None]]) for s in SG]).astype('f4')
def mesh(name,v,f,mat,smooth=True,col=None):
    m=bpy.data.meshes.new(name);m.from_pydata(v.tolist() if len(v)<5 else v,[],f);m.validate();
    if smooth:m.shade_smooth()
    o=bpy.data.objects.new(name,m);(col or bpy.context.scene.collection).objects.link(o);m.materials.append(mat);return o
class Skinned:
    def __init__(s,name,v,f,W,mat):s.v=np.c_[v,np.ones(len(v))].astype('f4');s.W=W;s.o=mesh(name,v,f,mat)
    def put(s,T,off=None):
        v=s.v if off is None else s.v+np.c_[off,np.zeros(len(off))].astype('f4')
        o=np.zeros((len(v),3),'f4')
        for i in range(len(SG)):
            w=s.W[:,i]
            if w.max()<1e-4:continue
            k=w>1e-4;o[k]+=w[k,None]*(v[k]@T[i].T)
        s.o.data.vertices.foreach_set('co',o.ravel());s.o.data.update()
def cat(L):
    V=[];F=[];n=0
    for v,f in L:V.append(v);F+=[tuple(a+n for a in q) for q in f];n+=len(v)
    return np.concatenate(V),F
def weld(v,f,e=.0012):
    t=cKDTree(v);p=np.arange(len(v))
    def rt(a):
        while p[a]!=a:p[a]=p[p[a]];a=p[a]
        return a
    for a,b in t.query_pairs(e):
        a,b=rt(a),rt(b)
        if a!=b:p[max(a,b)]=min(a,b)
    r=np.array([rt(i) for i in range(len(v))]);u,ix=np.unique(r,return_inverse=True);S=set();G=[]
    for q in f:
        q=tuple(dict.fromkeys(ix[list(q)].tolist()))
        if len(q)>2 and frozenset(q) not in S:S.add(frozenset(q));G.append(q)
    return v[u],G
