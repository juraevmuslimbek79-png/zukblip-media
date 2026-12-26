# Pickles short: dave (David Corbett, brown jacket, flat cap), bob (London bobby, custodian helmet), grd (exhibition official, grey suit), fan/fan2 (1966 England fans)
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
def deco(n,kind):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if kind=='dave': d.chord((150,95,450,260),180,360,fill=(95,80,60,255),outline=K,width=12); d.rounded_rectangle((240,150,470,190),18,fill=(95,80,60,255),outline=K,width=10)
    if kind=='bob':
        d.rounded_rectangle((185,10,415,200),90,fill=(20,24,48,255),outline=K,width=12); d.rounded_rectangle((150,170,450,205),14,fill=(20,24,48,255),outline=K,width=10)
        d.ellipse((280,0,320,30),fill=(20,24,48,255),outline=K,width=6); d.regular_polygon((300,110,32),6,fill=(225,200,110,255),outline=K)
        for y in (500,570,640,710): d.ellipse((312,y,330,y+18),fill=(200,200,210,255))
    if kind=='grd': d.polygon([(260,440),(300,520),(340,440)],fill=(245,245,240,255),outline=K); d.polygon([(288,452),(312,452),(300,500)],fill=(30,60,130,255))
    if kind=='fan': d.polygon([(230,440),(300,470),(370,440)],fill=(245,245,240,255),outline=K)
    if kind=='fan2': d.rectangle((285,440,315,800),fill=(200,30,35,255)); d.rectangle((205,560,395,590),fill=(200,30,35,255))
    im.save(f'ch/{n}.png')
D={'dave':((120,80,50,255),None,None,(),'dave'),'bob':((22,26,52,255),None,None,('mustache',),'bob'),'grd':((120,122,128,255),None,None,('mustache',),'grd'),
   'fan':((200,30,35,255),None,None,(),'fan'),'fan2':((240,240,236,255),None,None,('mustache',),'fan2')}
for n,(c,h,hc,ex,k) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,h,hc,ex,f); deco(n+s,k)
ims=[Image.open(f'ch/{n}.png') for n in ('dave','dave_talk','bob','bob_shock','grd','fan','fan2_talk')]; s=Image.new('RGB',(200*len(ims),367),'#8ab')
for i,im in enumerate(ims): im=im.resize((200,367)); s.paste(im,(i*200,0),im)
s.save('chk.png')
