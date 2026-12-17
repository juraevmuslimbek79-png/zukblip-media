# welder (mask down) character
src=open('/home/claude/bl/chars2.py').read().split("for nm,a in")[0]; exec(src)
for s in ('','_talk','_shock'):
    n='welder'+s; char(n,(200,110,40,255),'helmet',(245,190,40,255),(),'smile'); im=Image.open(f'ch/{n}.png'); d=ImageDraw.Draw(im)
    d.rounded_rectangle((165,215,435,425),45,fill=(70,74,84,255),outline=K,width=12); d.rounded_rectangle((200,250,400,325),14,fill=(30,60,50,255),outline=K,width=8); d.line([(220,310),(260,265)],fill=(170,255,200,255),width=9); im.save(f'ch/{n}.png')
