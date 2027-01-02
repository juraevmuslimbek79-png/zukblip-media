import sys,os,json,subprocess
B='https://dl.polyhaven.org/file/ph-assets/'
def dl(u,o):
    if os.path.exists(o) and os.path.getsize(o)>500:return True
    os.makedirs(os.path.dirname(o) or '.',exist_ok=True)
    r=subprocess.run(['curl','-sf','-m','120','-o',o,u]);return r.returncode==0
for a in sys.argv[1:]:
    s,res=(a.split(':')+['1k'])[:2]
    if not dl(f'{B}Models/gltf/{res}/{s}/{s}_{res}.gltf',f'm/{s}/{s}.gltf'):print('NO',s);continue
    g=json.load(open(f'm/{s}/{s}.gltf'));ok=1
    for b in g['buffers']:
        n=b['uri'];k=any(dl(u,f'm/{s}/{n}') for u in(f'{B}Models/gltf/{res}/{s}/{n}',f'{B}Models/gltf/8k/{s}/{n}',f'{B}Models/gltf/4k/{s}/{n}'));ok&=k
    for i in g.get('images',[]):
        n=os.path.basename(i['uri']);ok&=dl(f'{B}Models/jpg/{res}/{s}/{n}',f'm/{s}/{i["uri"]}') or dl(f'{B}Models/png/{res}/{s}/{n}',f'm/{s}/{i["uri"]}')
    print('OK' if ok else 'PART',s,sum(x['count'] for x in g['accessors'] if x['type']=='SCALAR')//3)
