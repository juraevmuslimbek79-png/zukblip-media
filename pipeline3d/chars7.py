src=open('/home/claude/bl/chars4.py').read().split("BR=(95")[0]; exec(src)
import math
G=(215,175,60,255)
def deco(n,kind):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if kind=='straw': d.rounded_rectangle((190,40,410,175),45,fill=(235,195,95,255),outline=K,width=12); d.rectangle((196,140,404,168),fill=(170,50,40,255)); d.rounded_rectangle((70,160,530,202),20,fill=(235,195,95,255),outline=K,width=10); d.line([(235,440),(235,650)],fill=(60,80,140,255),width=26); d.line([(365,440),(365,650)],fill=(60,80,140,255),width=26)
    if kind in('yank','red'):
        c=(40,60,125,255) if kind=='yank' else (35,32,40,255)
        d.polygon([(165,190),(185,70),(420,60),(440,190)],fill=c,outline=K,width=10); d.rounded_rectangle((150,170,460,205),16,fill=(20,18,24,255)); d.ellipse((280,95,325,140),fill=G,outline=K,width=5)
        d.line([(225,445),(375,640)],fill=(245,245,240,255),width=20); d.line([(375,445),(225,640)],fill=(245,245,240,255),width=20)
    if kind=='admiral':
        d.polygon([(90,205),(150,110),(300,50),(450,110),(510,205),(300,165)],fill=(30,34,62,255),outline=K,width=10); d.line([(100,200),(300,160),(500,200)],fill=G,width=12); d.ellipse((278,85,322,129),fill=G,outline=K,width=5)
        for x in (195,405): d.ellipse((x-38,432,x+38,472),fill=G,outline=K,width=7)
    if kind=='gov': d.rounded_rectangle((185,5,415,180),18,fill=(36,32,40,255),outline=K,width=12); d.rectangle((192,135,408,168),fill=(140,40,50,255)); d.rounded_rectangle((115,165,485,202),18,fill=(36,32,40,255),outline=K,width=10); d.polygon([(285,435),(315,435),(330,560),(300,590),(270,560)],fill=(150,40,50,255),outline=K)
    if kind=='kaiser':
        d.polygon([(285,80),(300,5),(315,80)],fill=G,outline=K); d.chord((140,60,460,340),180,360,fill=(45,42,52,255),outline=K,width=12); d.rounded_rectangle((125,185,475,212),12,fill=G,outline=K,width=8); d.polygon([(300,95),(340,130),(325,175),(275,175),(260,130)],fill=G,outline=K)
        d.arc((190,300,410,430),30,150,fill=(225,225,225,255),width=26)
        for x in (195,405): d.ellipse((x-38,432,x+38,472),fill=G,outline=K,width=7)
    im.save(f'ch/{n}.png')
D={'farmer':((175,75,55,255),(),'straw'),'yank':((50,75,150,255),(),'yank'),'redcoat':((200,35,35,255),('mustache',),'red'),'admiral':((35,42,80,255),('mustache',),'admiral'),'gov':((75,95,70,255),('monocle',),'gov'),'kaiser':((235,235,230,255),('mustache',),'kaiser')}
for n,(c,ex,k) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,None,None,ex,f); deco(n+s,k)
ims=[Image.open(f'ch/{n}.png') for n in D]; s=Image.new('RGB',(200*len(ims),367),'#8ab')
for i,im in enumerate(ims): im=im.resize((200,367)); s.paste(im,(i*200,0),im)
s.save('chk.png')
# flags
w,h=760,400; f=Image.new('RGB',(w,h),'white'); d=ImageDraw.Draw(f)
for i in range(0,13,2): d.rectangle((0,i*h/13,w,(i+1)*h/13),fill=(185,20,40))
d.rectangle((0,0,304,h*7/13),fill=(30,40,105))
def star(x,y,r): d.polygon([(x+(r if k%2==0 else r*0.4)*math.sin(k*math.pi/5),y-(r if k%2==0 else r*0.4)*math.cos(k*math.pi/5)) for k in range(10)],fill='white')
rows=[7,7,5,7,7]
for j,nn in enumerate(rows):
    for i in range(nn): star(304*(i+0.5)/nn,h*7/13*(j+0.5)/5,15)
f.save('ch/usflag.png')
f=Image.new('RGB',(w*2,h*2),(10,30,110)); d=ImageDraw.Draw(f); W2,H2=w*2,h*2
for a,b in (((0,0),(W2,H2)),((0,H2),(W2,0))): d.line((a,b),fill='white',width=170)
for a,b in (((0,0),(W2,H2)),((0,H2),(W2,0))): d.line((a,b),fill=(200,20,40),width=56)
d.rectangle((W2/2-130,0,W2/2+130,H2),fill='white'); d.rectangle((0,H2/2-130,W2,H2/2+130),fill='white'); d.rectangle((W2/2-80,0,W2/2+80,H2),fill=(200,20,40)); d.rectangle((0,H2/2-80,W2,H2/2+80),fill=(200,20,40)); f.resize((w,h)).save('ch/ukflag.png')
