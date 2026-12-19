# warden (wide-brim hat + badge) and pilot for the beaver-drop short
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
def deco(n,kind):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if kind=='warden':
        d.rounded_rectangle((185,25,415,170),50,fill=(150,108,62,255),outline=K,width=12); d.rectangle((192,130,408,162),fill=(70,42,24,255)); d.rounded_rectangle((60,155,540,198),20,fill=(150,108,62,255),outline=K,width=10)
        d.polygon([(285,435),(315,435),(326,560),(300,590),(274,560)],fill=(60,90,50,255),outline=K); d.polygon([(235,500),(262,500),(262,530),(248,545),(235,530)],fill=(235,190,50,255),outline=K)
    if kind=='pilot':
        d.chord((132,70,468,360),180,360,fill=(105,65,35,255),outline=K,width=12); d.rounded_rectangle((125,190,165,330),18,fill=(105,65,35,255),outline=K,width=8); d.rounded_rectangle((435,190,475,330),18,fill=(105,65,35,255),outline=K,width=8)
        for x in (205,310): d.ellipse((x,120,x+85,195),fill=(170,215,240,255),outline=K,width=9)
    im.save(f'ch/{n}.png')
D={'warden':((176,158,110,255),('mustache',),'warden'),'pilot':((125,80,45,255),('scarf',),'pilot')}
for n,(c,ex,k) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,None,None,ex,f); deco(n+s,k)
