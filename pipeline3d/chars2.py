from PIL import Image, ImageDraw
K=(23,18,28,255); W,H=600,1100
def char(name,coat,hat,hatc,extra=(),face='smile'):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.line([(270,760),(255,1060)],fill=K,width=16); d.line([(330,760),(345,1060)],fill=K,width=16)
    d.ellipse((220,1040,280,1075),fill=K); d.ellipse((320,1040,380,1075),fill=K)
    d.rounded_rectangle((200,430,400,800),60,fill=coat,outline=K,width=12); d.line([(300,450),(300,790)],fill=K,width=6)
    for y in (500,570,640,710): d.ellipse((312,y,330,y+18),fill=(220,190,90,255))
    d.rectangle((205,640,395,668),fill=(50,35,25,255))
    d.line([(215,470),(160,700)],fill=K,width=16); d.line([(385,470),(440,700)],fill=K,width=16)
    for x in (160,440): d.ellipse((x-20,690,x+20,730),fill='white',outline=K,width=6)
    d.ellipse((140,110,460,430),fill='white',outline=K,width=14)
    # eyes
    if face=='angry':
        d.line([(205,235),(270,262)],fill=K,width=10); d.line([(395,235),(330,262)],fill=K,width=10)
    d.ellipse((215,255,265,305),fill='white',outline=K,width=8); d.ellipse((233,272,250,289),fill=K)
    d.ellipse((330,255,380,305),fill='white',outline=K,width=8); d.ellipse((348,272,365,289),fill=K)
    if face=='talk': d.ellipse((272,325,328,385),fill=K); d.ellipse((285,360,315,382),fill=(200,60,70,255))
    elif face=='smile': d.arc((250,320,350,375),20,160,fill=K,width=9)
    elif face=='shock': d.ellipse((275,330,325,390),fill=K)
    elif face=='angry': d.arc((250,345,350,400),200,340,fill=K,width=9)
    if 'monocle' in extra: d.ellipse((322,247,388,313),outline=(210,170,60,255),width=7); d.line([(386,300),(410,420)],fill=(210,170,60,255),width=3)
    if 'mustache' in extra: d.chord((240,315,300,350),180,360,fill=(70,45,30,255)); d.chord((300,315,360,350),180,360,fill=(70,45,30,255))
    if 'scarf' in extra: d.polygon([(220,420),(380,420),(330,470),(270,470)],fill=(210,40,40,255),outline=K)
    if hat=='helmet':
        d.chord((120,70,480,330),180,360,fill=hatc,outline=K,width=14); d.rounded_rectangle((105,190,495,225),18,fill=hatc,outline=K,width=12)
    elif hat=='peaked':
        d.rounded_rectangle((150,95,450,190),40,fill=hatc,outline=K,width=12); d.chord((170,170,430,240),180,360,fill=K); d.rectangle((150,170,450,195),fill=(30,30,30,255))
    elif hat=='tanker':
        d.chord((135,80,465,330),180,360,fill=hatc,outline=K,width=12)
        for x in (180,300,420): d.line([(x,95),(x,200)],fill=K,width=6)
    elif hat=='beret':
        d.ellipse((150,80,430,190),fill=hatc,outline=K,width=12); d.ellipse((280,65,310,95),fill=hatc,outline=K,width=6)
    im.save(f'ch/{name}.png')
for nm,a in [('officer',((120,124,128,255),'peaked',(110,114,118,255),('monocle',))),('tanker',((60,62,58,255),'tanker',(80,60,40,255),())),('engineer',((95,100,96,255),'helmet',(90,96,92,255),()))]:
    char(nm+'_talk',*a,face='talk'); 
char('officer',(120,124,128,255),'peaked',(110,114,118,255),('monocle',),'shock')
char('tanker',(60,62,58,255),'tanker',(80,60,40,255),(),'smile')
char('engineer',(95,100,96,255),'helmet',(90,96,92,255),(),'angry')
char('tanker_sad',(60,62,58,255),'tanker',(80,60,40,255),(),'angry')
