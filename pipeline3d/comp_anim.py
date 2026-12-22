import os, sys, json, subprocess, cv2, numpy as np
exec(open('/home/claude/bl/comp.py').read().split("plates=[")[0].replace("V,PDIR,PFX=sys.argv[1],sys.argv[2],sys.argv[3]","V,SRC=sys.argv[1],sys.argv[2]; PFX=''"))
FPS=24
_af=f'/home/claude/bl/anim_{V}.py'; LOOK56=os.path.exists(_af) and 'look56.py' in open(_af).read()
if LOOK56: # new look is already lit and coloured: only a light touch, the old grade turns it orange
    def grade(fr):
        f=fr.astype(np.float32)/255; g=f.mean(2,keepdims=True); f=g+(f-g)*1.12; f=f+0.10*(f-0.5)*(1-np.abs(2*f-1)); return (np.clip(f*1.04,0,1)*255).astype(np.uint8)
words=[(w['w'].strip('.,!?…"').strip(),w['t'],w['end']) for l in lines for w in l['words']]
cache={}
def cap(txt):
    if txt not in cache:
        im=Image.new('RGBA',(W,200),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((W//2,100),txt,font=F,fill='white',anchor='mm',stroke_width=10,stroke_fill=(20,16,26)); cache[txt]=np.array(im)
    return cache[txt]
def over(fr,rgba,x,y):
    h,w=rgba.shape[:2]; a=rgba[...,3:4]/255.0; roi=fr[y:y+h,x:x+w]; roi[:]=(roi*(1-a)+rgba[...,[2,1,0]]*a).astype(np.uint8)
subT=next((w['t'] for w in lines[-1]['words'] if w['w'].lower().startswith('subscribe')),lines[-1]['words'][-3]['t'])
def sub_btn(s):
    im=Image.new('RGBA',(W,300),(0,0,0,0)); d=ImageDraw.Draw(im); w2=int(250*s); h2=int(70*s)
    d.rounded_rectangle((W//2-w2,150-h2,W//2+w2,150+h2),h2,fill=(230,30,30,255),outline='white',width=6); d.text((W//2,150),'SUBSCRIBE',font=FS,fill='white',anchor='mm'); return np.array(im)
cap_in=cv2.VideoCapture(SRC)
out=f'{P}v/{V}/out/{V}_raw.mp4'
pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{P}v/{V}/out/mix.wav','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',out],stdin=subprocess.PIPE)
n=0; K=np.array([[0,-0.5,0],[-0.5,3,-0.5],[0,-0.5,0]],np.float32)
while True:
    ok,fr=cap_in.read()
    if not ok: break
    t=n/FPS; fr=cv2.resize(fr,(W,H),interpolation=cv2.INTER_CUBIC); fr=cv2.filter2D(fr,-1,K); fr=grade(fr)
    cw=[w for w in words if w[1]-0.03<=t<w[2]+0.12]
    if cw and cw[-1][0]: over(fr,cap(cw[-1][0].lower()),0,1230)
    if t>=subT: s=min(1,(t-subT)/0.2); s=s+0.15*np.sin(min(1,(t-subT)/0.3)*np.pi); over(fr,sub_btn(max(0.05,s)),0,1400)
    pr.stdin.write(fr.tobytes()); n+=1
pr.stdin.close(); pr.wait(); print('done',n)
