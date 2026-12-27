# Mud short: ump (umpire, navy shirt, black cap, chest protector), lena (Lena Blackburne, 1930s coach, cream uniform, navy cap), pit (pitcher, grey uniform, red cap)
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
def cap(d,c):
    d.chord((165,70,435,250),180,360,fill=c,outline=K,width=12); d.rounded_rectangle((250,150,480,192),18,fill=c,outline=K,width=10); d.ellipse((288,62,312,86),fill=c,outline=K,width=5)
def deco(n,kind):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if kind=='ump':
        cap(d,(22,22,26,255)); d.rounded_rectangle((225,450,375,640),30,fill=(40,40,48,255),outline=K,width=8)
        for y in (480,530,580): d.line((235,y,365,y),fill=(90,90,100,255),width=6)
    if kind=='lena':
        cap(d,(25,35,80,255)); d.rectangle((292,440,308,780),fill=(25,35,80,255)); d.rectangle((210,780,390,800),fill=(25,35,80,255))
    if kind=='pit':
        cap(d,(190,30,35,255)); d.text((272,520),'7',fill=(190,30,35,255))
        d.rounded_rectangle((262,500,338,600),12,outline=(190,30,35,255),width=8)
    im.save(f'ch/{n}.png')
D={'ump':((32,40,70,255),None,None,(),'ump'),'lena':((236,230,212,255),None,None,('mustache',),'lena'),'pit':((175,178,186,255),None,None,(),'pit')}
for n,(c,h,hc,ex,k) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,h,hc,ex,f); deco(n+s,k)
ims=[Image.open(f'ch/{n}.png') for n in ('ump','ump_talk','lena','lena_shock','pit','pit_shock')]; s=Image.new('RGB',(200*len(ims),367),'#8ab')
for i,im in enumerate(ims): im=im.resize((200,367)); s.paste(im,(i*200,0),im)
s.save('chk.png')
