# python3 pack.py <pose_dir> <vo.wav> <assets.js> [name=background.jpg ...]: poses + meta + voice loudness for puppet pages
import base64,json,glob,os,sys,numpy as np,scipy.io.wavfile as wf
d,v,o=sys.argv[1:4]; b=lambda f:'data:image/'+('png' if f.endswith('png') else 'jpeg')+';base64,'+base64.b64encode(open(f,'rb').read()).decode()
A={os.path.basename(f)[:-4]:b(f) for f in glob.glob(d+'/*.png') if 'sheet' not in f}; A.update({a.split('=')[0]:b(a.split('=')[1]) for a in sys.argv[4:]})
sr,x=wf.read(v); x=(x if x.ndim==1 else x.mean(1))/32768; h=sr//24; e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x),h)]); e=np.minimum(1,e/np.percentile(e,92)).round(3).tolist()
open(o,'w').write('const SRC='+json.dumps(A)+',META='+open(d+'/meta.json').read()+',ENV='+json.dumps(e))
