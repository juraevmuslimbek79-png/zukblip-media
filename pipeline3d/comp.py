import sys, json, subprocess, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/home/claude/zukblip-media/pipeline')
V,PDIR,PFX=sys.argv[1],sys.argv[2],sys.argv[3]   # vo proj name, plates dir, plate prefix
P='/home/claude/zukblip-media/pipeline/'; FPS=30; W,H=1080,1920
vo=json.load(open(f'{P}v/{V}/vo.json')); lines=vo['lines']; END=vo['duration']+0.6
F=ImageFont.truetype(P+'Poppins-Bold.ttf',84); FS=ImageFont.truetype(P+'Poppins-Bold.ttf',58)
def grade(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
    k=np.clip((s-12)/45,0,1); blue=((h>90)&(h<130)).astype(np.float32)*k; hsv[...,1]=np.clip(s*(1.1+0.65*k+0.45*blue),0,255); hsv[...,2]=np.clip(v*(1.0-0.10*blue),0,255)
    f=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)/255; L=f.mean(axis=2,keepdims=True)
    f=f+(L>0.55)*np.array([-0.03,0.0,0.05])+(L<0.35)*np.array([0.05,0.01,-0.03]); f=np.clip((f-0.5)*1.12+0.52,0,1)
    return (f*255).astype(np.uint8)
plates=[grade(cv2.resize(cv2.imread(f'{PDIR}/{PFX}{i}.png'),(W,H))) for i in range(len(lines))]
starts=[0.0]+[l['t']-0.15 for l in lines[1:]]
words=[(w['w'].strip('.,!?…"').strip(),w['t'],w['end']) for l in lines for w in l['words']]
cache={}
def cap(txt):
    if txt not in cache:
        im=Image.new('RGBA',(W,200),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((W//2,100),txt,font=F,fill='white',anchor='mm',stroke_width=10,stroke_fill=(20,16,26)); cache[txt]=np.array(im)
    return cache[txt]
def over(fr,rgba,x,y):
    h,w=rgba.shape[:2]; a=rgba[...,3:4]/255.0; roi=fr[y:y+h,x:x+w]; roi[:]=(roi*(1-a)+rgba[...,[2,1,0]]*a).astype(np.uint8)
subT=lines[-1]['words'][-3]['t'] if len(lines[-1]['words'])>3 else lines[-1]['t']
def sub_btn(s):
    im=Image.new('RGBA',(W,300),(0,0,0,0)); d=ImageDraw.Draw(im); w2=int(250*s); h2=int(70*s)
    d.rounded_rectangle((W//2-w2,150-h2,W//2+w2,150+h2),h2,fill=(230,30,30,255),outline='white',width=6); d.text((W//2,150),'SUBSCRIBE',font=FS,fill='white',anchor='mm'); return np.array(im)
cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{P}v/{V}/out/mix.wav','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',f'{P}v/{V}/out/{V}_raw.mp4']
pr=subprocess.Popen(cmd,stdin=subprocess.PIPE)
N=int(END*FPS)
for n in range(N):
    t=n/FPS; i=max(k for k in range(len(starts)) if starts[k]<=t); t0=starts[i]; t1=starts[i+1] if i+1<len(starts) else END
    u=(t-t0)/max(0.1,t1-t0); z=1.0+0.08*u; dx=(i%2*2-1)*25*u
    M=cv2.getRotationMatrix2D((W/2,H/2),0,z); M[0,2]+=dx; fr=cv2.warpAffine(plates[i],M,(W,H),borderMode=cv2.BORDER_REFLECT)
    if i>0 and t-t0<0.15:
        pj=plates[i-1]; M2=cv2.getRotationMatrix2D((W/2,H/2),0,1.08); fr=cv2.addWeighted(cv2.warpAffine(pj,M2,(W,H),borderMode=cv2.BORDER_REFLECT),1-(t-t0)/0.15,fr,(t-t0)/0.15,0)
    cw=[w for w in words if w[1]-0.03<=t<w[2]+0.12]
    if cw and cw[-1][0]: over(fr,cap(cw[-1][0].lower()),0,1230)
    if t>=subT: s=min(1,(t-subT)/0.2); s=s+0.15*np.sin(min(1,(t-subT)/0.3)*np.pi); over(fr,sub_btn(max(0.05,s)),0,1400)
    pr.stdin.write(fr.tobytes())
pr.stdin.close(); pr.wait(); print('done',V)
