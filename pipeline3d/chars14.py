# Octopus short: hock (red jersey hockey player, stick), hockw (white/blue away player), pete/jerry (store brothers, white aprons), crew (ice crew, grey overalls, cap)
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
WH_=(245,245,240,255)
def deco(n,kind):
    im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    if kind in('hock','hockw'):
        st=WH_ if kind=='hock' else (30,60,150,255)
        d.rectangle((204,600,396,630),fill=st); d.rectangle((204,520,396,540),fill=st)
        d.line([(440,700),(470,1010)],fill=(150,100,50,255),width=18); d.line([(470,1010),(560,1030)],fill=(150,100,50,255),width=22)
        for x in (160,440): d.ellipse((x-34,670,x+34,740),fill=(40,30,30,255),outline=K,width=6)
        d.ellipse((268,480,332,544),fill=st,outline=K,width=5)
    if kind in('pete','jerry'):
        d.rounded_rectangle((225,470,375,800),30,fill=WH_,outline=K,width=8); d.line([(240,470),(300,420)],fill=K,width=6); d.line([(360,470),(300,420)],fill=K,width=6)
        if kind=='jerry': d.rectangle((140,95,460,120),fill=(60,60,70,255))
    if kind=='crew':
        d.rectangle((215,470,385,520),fill=(250,200,40,255)); d.text((252,478),'ICE',fill=K)
    im.save(f'ch/{n}.png')
D={'hock':((200,20,30,255),None,None,(),'hock'),'hockw':((240,240,235,255),None,None,(),'hockw'),'pete':((120,80,50,255),'peaked',(70,60,50,255),('mustache',),'pete'),
   'jerry':((60,90,130,255),'beret',(40,40,50,255),(),'jerry'),'crew':((110,115,125,255),'peaked',(200,30,40,255),(),'crew')}
for n,(c,h,hc,ex,k) in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,c,h,hc,ex,f); deco(n+s,k)
ims=[Image.open(f'ch/{n}.png') for n in ('hock','hock_shock','hockw','pete_talk','jerry','crew')]; s=Image.new('RGB',(200*len(ims),367),'#8ab')
for i,im in enumerate(ims): im=im.resize((200,367)); s.paste(im,(i*200,0),im)
s.save('chk.png')
