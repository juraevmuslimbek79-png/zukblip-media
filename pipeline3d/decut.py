# python3 decut.py <name> <framesdir> : removes blended ghost frames at scene cuts in low24.mp4 (reads T=[...] from anim_<name>.py; EXTRA env = extra cut times)
import sys,re,os,math,cv2,subprocess,numpy as np
n,fd=sys.argv[1:3]; T=eval(re.findall(r'^T=(\[[^\]]*\])',open(f'anim_{n}.py').read(),re.M)[-1])+[float(x) for x in os.environ.get('EXTRA','').split(',') if x]
c=cv2.VideoCapture('low24.mp4'); F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
src=lambda k:cv2.imread(f'{fd}/f{k:04d}.png'); k=100
off=min(range(-3,4),key=lambda o:np.abs(F[2*k+o].astype(int)-src(k)).mean()); print('offset',off)
for t in T[1:]:
    k=math.ceil(round(t*12,4))
    if os.path.exists(f'{fd}/f{k:04d}.png') and 2*k+off-1<len(F): F[2*k+off-1]=src(k)
h,w=F[0].shape[:2]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-crf','13','-pix_fmt','yuv420p','l2.mp4'],stdin=subprocess.PIPE)
for f in F: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); os.replace('l2.mp4','low24.mp4')
