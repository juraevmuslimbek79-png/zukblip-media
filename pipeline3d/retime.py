# usage (in pipeline/): python3 retime.py <name>  -> snaps vo.json word times to real speech with whisper
import sys,json,difflib,re,subprocess,numpy as np
from faster_whisper import WhisperModel
n=sys.argv[1]; raw=subprocess.run(['ffmpeg','-v','error','-i',f'v/{n}/assets/vo.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout
m=WhisperModel('base.en',compute_type='int8'); H=[w for s in m.transcribe(np.frombuffer(raw,np.float32),word_timestamps=True)[0] for w in s.words]
c=lambda s:re.sub('[^a-z0-9]','',s.lower()); d=json.load(open(f'v/{n}/vo.json')); W=[w for l in d['lines'] for w in l['words']]
k=0
for a,b,s in difflib.SequenceMatcher(None,[c(w['w']) for w in W],[c(h.word) for h in H],autojunk=False).get_matching_blocks():
    for i in range(s): W[a+i]['t']=round(float(H[b+i].start),3); W[a+i]['end']=round(float(H[b+i].end),3); k+=1
for a,b in zip(W,W[1:]): b['t']=max(b['t'],a['t']+0.05); a['end']=min(max(a['end'],a['t']+0.05),b['t'])
json.dump(d,open(f'v/{n}/vo.json','w'),indent=1); print(k,len(W)); print([(w['w'],w['t']) for w in W])
