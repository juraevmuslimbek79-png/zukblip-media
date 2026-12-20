# railway characters for the baboon signalman short: james (railway cap, mustache, wooden peg legs)
src=open('/home/claude/bl/chars4.py').read().split("OL=(112")[0]; exec(src)
for f,s in (('smile',''),('talk','_talk'),('shock','_shock')):
    char('james'+s,(44,62,104,255),'peaked',(30,34,50,255),('mustache',),f); im=Image.open(f'ch/james{s}.png'); im.paste((0,0,0,0),(225,803,375,1100)); d=ImageDraw.Draw(im)
    for x,a in ((268,-6),(332,6)):
        d.line([(x,790),(x+a,900)],fill=K,width=34); d.polygon([(x+a-20,890),(x+a+20,890),(x+a*2+9,1068),(x+a*2-9,1068)],fill=(186,124,62,255),outline=K,width=7); d.rectangle((x+a-22,885,x+a+22,905),fill=(120,74,36,255),outline=K,width=4)
    d.ellipse((280,108,320,146),fill=(215,175,60,255),outline=K,width=5); im.save(f'ch/james{s}.png')
