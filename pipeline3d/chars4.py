src=open('/home/claude/bl/chars2.py').read().split("for nm,a in")[0]; exec(src)
OL=(112,108,66,255)
D={'general':(OL,'peaked',(98,94,56,255),('mustache',)),'ohmer':((150,128,80,255),'peaked',(128,104,60,255),()),
 'worker':((60,98,170,255),'helmet',(240,190,50,255),()),'worker2':((190,90,50,255),'helmet',(240,190,50,255),()),
 'director':((70,80,140,255),'beret',(32,32,44,255),('scarf',)),'artist':((224,222,212,255),'beret',(205,60,60,255),())}
for n,a in D.items():
    for f,s in (('smile',''),('talk','_talk'),('shock','_shock')): char(n+s,*a,face=f)
