# python3 pack_tl.py <name> <END>: vo.json + vo.wav -> ../pipeline/v/<name>/tl.js (TL={lines,env per 1/24 s,END}) for vector duo pages
import json,sys,numpy as np,scipy.io.wavfile as wf
n,E=sys.argv[1],float(sys.argv[2]); P=f'../pipeline/v/{n}/'; sr,x=wf.read(P+'assets/vo.wav'); x=x/32768; h=sr//24
e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x),h)]); e=np.minimum(1,e/np.percentile(e,92)).round(3).tolist()
open(P+'tl.js','w').write('const TL='+json.dumps(dict(lines=json.load(open(P+'vo.json'))['lines'],env=e,END=E)))
