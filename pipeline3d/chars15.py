# Basket short: nai (gym teacher, brown suit, mustache), ply (1891 player, white shirt), ply2 (grey-striped player), jan (janitor, blue overalls, cap)
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
WH_=(245,245,240,255)
def deco(n,kind):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if kind=='nai': d.polygon([(260,440),(300,520),(340,440)],fill=WH_,outline=K); d.polygon([(285,450),(315,450),(300,480)],fill=(120,20,20,255))
    if kind=='ply': d.rectangle((210,600,390,625),fill=(150,30,30,255))
    if kind=='ply2':
        for y in (500,560,620,700): d.rectangle((208,y,392,y+18),fill=(40,60,120,255))
    if kind=='jan': d.rectangle((235,470,365,800),fill=(50,80,150,255),outline=K,width=6); d.line([(250,470),(240,430)],fill=K,width=8); d.line([(350,470),(360,430)],fill=K,width=8)
    im.save(f'ch/{n}.png')
D={'nai':((110,75,45,255),None,None,('mustache',),'nai'),'ply':((240,240,232,255),None,None,(),'ply'),'ply2':((200,200,195,255),None,None,('mustache',),'ply2'),
   'jan':((120,120,125,255),'peaked',(60,70,110,255),('mustache',),'jan')}
for n,(c,h,hc,ex,k) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,h,hc,ex,f); deco(n+s,k)
ims=[Image.open(f'ch/{n}.png') for n in ('nai','nai_talk','ply','ply2_shock','jan','jan_talk')]; s=Image.new('RGB',(200*len(ims),367),'#8ab')
for i,im in enumerate(ims): im=im.resize((200,367)); s.paste(im,(i*200,0),im)
s.save('chk.png')
