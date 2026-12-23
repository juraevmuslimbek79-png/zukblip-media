# Tsar Tank short: tsar (olive tunic, peaked cap, short beard, epaulettes), inv (inventor: brown suit, bowler, goggles), rsol (soldier: khaki tunic, cap)
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
G=(215,175,60,255); BRN=(92,60,36,255)
def deco(n,kind):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if kind=='tsar':
        d.chord((205,300,395,470),0,180,fill=BRN); d.ellipse((268,330,332,392),fill=(255,255,255,255) if 'shock' not in n and 'talk' not in n else K) if False else None
        for x in (195,405): d.rounded_rectangle((x-42,430,x+42,462),10,fill=G,outline=K,width=6)
        d.line([(215,470),(385,640)],fill=(230,230,225,255),width=14); d.ellipse((282,108,318,144),fill=G,outline=K,width=5)
    if kind=='inv':
        d.rounded_rectangle((200,40,400,180),60,fill=(40,32,30,255),outline=K,width=12); d.rounded_rectangle((120,160,480,200),18,fill=(40,32,30,255),outline=K,width=10)
        for x in (240,360): d.ellipse((x-34,222,x+34,290),outline=(150,110,40,255),width=10)
        d.line([(274,256),(326,256)],fill=(150,110,40,255),width=8); d.polygon([(285,435),(315,435),(330,520),(300,545),(270,520)],fill=(40,70,140,255),outline=K)
    if kind=='rsol': d.line([(385,450),(215,650)],fill=(90,58,30,255),width=20); d.rectangle((300,140,310,150),fill=(200,40,40,255))
    im.save(f'ch/{n}.png')
D={'tsar':((92,100,62,255),'peaked',(70,76,48,255),('mustache',),'tsar'),'inv':((120,82,52,255),None,None,('mustache',),'inv'),'rsol':((150,136,92,255),'peaked',(110,112,74,255),(),'rsol')}
for n,(c,h,hc,ex,k) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,h,hc,ex,f); deco(n+s,k)
ims=[Image.open(f'ch/{n}.png') for n in ('tsar','tsar_talk','inv','inv_shock','rsol')]; s=Image.new('RGB',(200*len(ims),367),'#8ab')
for i,im in enumerate(ims): im=im.resize((200,367)); s.paste(im,(i*200,0),im)
s.save('chk.png')
