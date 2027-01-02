import bpy,numpy as np,pickle
bpy.ops.wm.open_mainfile(filepath='/home/claude/real/an/z/Z-Anatomy/Startup.blend')
def under(c,S):
    for o in c.objects:S.add(o.name)
    for k in c.children:under(k,S)
def find(c,n):
    for k in c.children:
        if k.name.startswith(n):return k
        r=find(k,n)
        if r:return r
R=bpy.context.scene.collection;out={}
for k,n in dict(bone='1:',joint='3:',mus='4:',car='5:',vis='8:',skin='9:',lym='6:').items():
    S=set();under(find(R,n),S);L=[]
    for n in sorted(S):
        o=bpy.data.objects[n]
        if o.type!='MESH' or n[-2:] in('.g','.i','.j','.t','.s') or len(o.data.polygons)<6:continue
        m=o.data;v=np.empty(len(m.vertices)*3,'f4');m.vertices.foreach_get('co',v);v=v.reshape(-1,3);M=np.array(o.matrix_world);v=v@M[:3,:3].T+M[:3,3]
        L.append((n,v.astype('f4'),[tuple(p.vertices) for p in m.polygons]))
    out[k]=L;print('##',k,len(L),sum(len(x[2]) for x in L),[x[0] for x in L][:400 if k in('bone','vis','car','lym') else 12])
pickle.dump(out,open('an.pkl','wb'))
