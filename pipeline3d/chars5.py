src=open('/home/claude/bl/chars2.py').read().split("for nm,a in")[0]; exec(src)
def fix(n,hair=None,bun=False,headset=False,glasses=False,tie=None,fedora=None):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if tie: d.polygon([(285,435),(315,435),(325,590),(300,620),(275,590)],fill=tie,outline=K)
    if hair:
        d.chord((136,90,464,350),185,355,fill=hair,outline=K,width=10)
        if bun: d.ellipse((240,30,360,120),fill=hair,outline=K,width=10)
    if headset:
        d.arc((120,80,480,460),190,350,fill=(40,40,50,255),width=16); d.ellipse((105,230,165,320),fill=(40,40,50,255)); d.ellipse((435,230,495,320),fill=(40,40,50,255)); d.line([(140,310),(180,375),(240,380)],fill=(40,40,50,255),width=9)
    if glasses:
        for x in (205,320): d.ellipse((x,243,x+72,317),outline=K,width=7)
        d.line([(277,278),(320,278)],fill=K,width=7)
    if fedora: d.rounded_rectangle((170,50,430,180),45,fill=fedora,outline=K,width=12); d.rectangle((176,140,424,172),fill=K); d.rounded_rectangle((95,165,505,200),18,fill=fedora,outline=K,width=10)
    im.save(f'ch/{n}.png')
BR=(95,55,30,255); BK=(40,32,36,255)
D={'clerk':((240,240,235,255),(),dict(hair=BR,tie=(200,40,40,255))),'clerk2':((70,120,190,255),(),dict(hair=BK,tie=(240,200,60,255))),
 'oper':((215,90,120,255),(),dict(hair=(160,80,30,255),bun=True,headset=True)),'oper2':((90,160,120,255),(),dict(hair=BK,bun=True,headset=True)),
 'boss':((70,60,60,255),('mustache',),dict(fedora=(95,80,65,255),tie=(40,90,160,255))),'archi':((95,110,140,255),('mustache',),dict(hair=BK,glasses=True,tie=(210,150,40,255))),
 'kid':((230,170,50,255),(),dict(hair=BR))}
for n,(c,ex,kw) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,None,None,ex,f); fix(n+s,**kw)
ims=[Image.open(f'ch/{n}.png') for n in D]; s=Image.new('RGB',(600*len(ims)//3,367),'#8ab')
for i,im in enumerate(ims): im=im.resize((200,367)); s.paste(im,(i*200,0),im)
s.save('chk.png')
