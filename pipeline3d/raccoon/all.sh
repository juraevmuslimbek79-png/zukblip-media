cd /home/claude/jobs
P=H:flat,H:straw,H:tudor,H:top,H:crown,H:night,H:hermit,H:kbeard,H:hbeard Q=1.6 SPP=40 python3 props.py > pr1.log 2>&1
P=pole,clock,window,sash,leech,jar,bucket,stool,jug,towel,mug,barrel,scissors,scroll,bag,coin,hut Q=1.0 SPP=40 python3 props.py > pr2.log 2>&1
B=tail,bare,coat,leech,tudor,hermit,king,gent,sleep Q=1.3 SPP=40 python3 body.py > b.log 2>&1
E=n0,n1,n2,sh0,sh2,an0,an2,sad0,sad2,sm0,sm2,ha2,bl,sl2,king:n0,king:n1,king:n2,king:an0,king:an2 Q=1.6 SPP=40 python3 head.py > h.log 2>&1
echo ALLDONE >> h.log
