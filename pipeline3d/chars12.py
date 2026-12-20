# postman (blue uniform, badge, mail bag) and truck driver (tan cap, scarf) for the mailed-bank short
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
for f,s in (('smile',''),('talk','_talk'),('shock','_shock')):
    char('postman'+s,(66,104,176,255),'peaked',(38,62,118,255),(),f); im=Image.open(f'ch/postman{s}.png'); d=ImageDraw.Draw(im)
    d.line([(215,440),(400,690)],fill=(120,74,36,255),width=20); d.rounded_rectangle((345,640,495,780),18,fill=(150,94,46,255),outline=K,width=9); d.rectangle((345,640,495,690),fill=(120,74,36,255),outline=K,width=7); d.rectangle((392,655,460,735),fill=(250,248,240,255),outline=K,width=5)
    d.ellipse((280,108,320,146),fill=(235,190,60,255),outline=K,width=5); d.ellipse((350,470,384,504),fill=(235,190,60,255),outline=K,width=5); im.save(f'ch/postman{s}.png')
    char('driver'+s,(150,110,70,255),'beret',(170,136,84,255),('scarf',),f)
ims=[Image.open(f'ch/{n}.png') for n in ('postman','postman_shock','driver','boss','gov','farmer','clerk')]; s=Image.new('RGB',(200*len(ims),367),'#8ab')
for i,im in enumerate(ims): im=im.resize((200,367)); s.paste(im,(i*200,0),im)
s.save('chk.png')
