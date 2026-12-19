# soldiers for the Wojtek bear short: pol (beret), pol2 (mustache + wide-rim helmet), off (khaki officer), old1/old2 (veterans in civilian clothes)
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
KH=(176,150,96,255)
def deco(n,kind):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if kind=='pol': d.ellipse((135,55,440,185),fill=(98,74,44,255),outline=K,width=12); d.rounded_rectangle((165,150,435,185),14,fill=(60,44,28,255),outline=K,width=8); d.polygon([(330,95),(352,112),(345,140),(315,140),(308,112)],fill=(230,230,230,255),outline=K)
    if kind=='pol2': d.chord((165,60,435,290),180,360,fill=(112,108,66,255),outline=K,width=12); d.ellipse((85,145,515,205),fill=(112,108,66,255),outline=K,width=12)
    if kind=='off':
        for x in (195,405): d.ellipse((x-36,434,x+36,470),fill=(215,175,60,255),outline=K,width=7)
        d.ellipse((280,105,320,145),fill=(225,225,225,255),outline=K,width=5); d.line([(215,460),(385,640)],fill=(90,58,30,255),width=20)
    if kind in('old1','old2'):
        c=(95,100,110,255) if kind=='old1' else (110,72,44,255)
        if kind=='old1': d.chord((140,75,460,290),180,360,fill=c,outline=K,width=12); d.rounded_rectangle((110,165,400,200),16,fill=c,outline=K,width=10)
        else: d.rounded_rectangle((195,30,405,170),36,fill=c,outline=K,width=12); d.rectangle((201,125,399,160),fill=(40,28,22,255)); d.rounded_rectangle((95,158,505,196),18,fill=c,outline=K,width=10)
        d.chord((235,312,300,352),180,360,fill=(200,200,200,255),outline=K,width=4); d.chord((300,312,365,352),180,360,fill=(200,200,200,255),outline=K,width=4)
        d.polygon([(285,435),(315,435),(326,560),(300,590),(274,560)],fill=(170,40,45,255),outline=K)
    im.save(f'ch/{n}.png')
D={'pol':(KH,None,None,(),'pol'),'pol2':((150,132,84,255),None,None,('mustache',),'pol2'),'off':((128,116,70,255),'peaked',(118,104,60,255),('mustache',),'off'),'old1':((70,80,110,255),None,None,(),'old1'),'old2':((120,96,70,255),None,None,(),'old2')}
for n,(c,h,hc,ex,k) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,h,hc,ex,f); deco(n+s,k)
f=Image.new('RGB',(760,400),(245,245,245)); ImageDraw.Draw(f).rectangle((0,200,760,400),fill=(210,25,55)); f.save('ch/plflag.png')
ims=[Image.open(f'ch/{n}.png') for n in D]; s=Image.new('RGB',(200*len(ims),367),'#8ab')
for i,im in enumerate(ims): im=im.resize((200,367)); s.paste(im,(i*200,0),im)
s.save('chk.png')
