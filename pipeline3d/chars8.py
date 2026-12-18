# sailors for the island-ship short
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
def deco(n,kind):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if kind in('sailor','navy'):
        d.polygon([(205,440),(395,440),(330,560),(270,560)],fill=(45,80,170,255) if kind=='sailor' else (240,240,240,255),outline=K); d.polygon([(285,540),(315,540),(325,640),(275,640)],fill=(25,25,35,255))
        d.chord((175,45,425,235),180,360,fill=(250,250,250,255),outline=K,width=12); d.rounded_rectangle((165,135,435,180),16,fill=(30,40,90,255),outline=K,width=9); d.ellipse((283,30,317,64),fill=(45,80,170,255),outline=K,width=5)
    if kind=='cap':
        d.rounded_rectangle((135,70,465,165),44,fill=(250,250,250,255),outline=K,width=12); d.rectangle((160,150,440,182),fill=(25,30,60,255)); d.chord((160,150,440,232),0,180,fill=(20,20,28,255)); d.ellipse((278,95,322,139),fill=(215,175,60,255),outline=K,width=5)
        for x in (195,405): d.ellipse((x-38,432,x+38,472),fill=(215,175,60,255),outline=K,width=7)
    im.save(f'ch/{n}.png')
D={'sailor':((235,238,245,255),(),'sailor'),'navy':((40,60,120,255),(),'navy'),'cap':((245,245,245,255),('mustache',),'cap')}
for n,(c,ex,k) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,None,None,ex,f); deco(n+s,k)
f=Image.new('RGB',(760,400),(245,245,245)); d=ImageDraw.Draw(f); d.rectangle((0,0,760,133),fill=(185,25,40)); d.rectangle((0,267,760,400),fill=(30,65,140)); f.save('ch/nlflag.png')
