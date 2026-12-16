import json, sys; from sfxlib import *
n=sys.argv[1]; d=json.load(open(f'v/{n}/vo.json')); M=Mix(d['duration']+0.6)
M.bed(220, 2200, 0.06)
for l in d['lines'][1:]: M.add(l['t']-0.2, whoosh(), 0.12)
M.finish(n)
