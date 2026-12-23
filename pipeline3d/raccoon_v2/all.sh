cd /home/claude/jobs2
X=$(python3 -c "print(','.join([f'{k}{q}' for k in('n','sh','an','sad','sm','ha','sl') for q in range(5)]+['bl']+[f'king:{k}{q}' for k in('n','an') for q in range(5)]))")
E=$X Q=1.6 SPP=32 python3 head.py > h.log 2>&1
B=tail,bare,coat,leech,tudor,hermit,king,gent,sleep Q=1.3 SPP=32 python3 body.py > b.log 2>&1
P=H:flat,H:straw,H:tudor,H:top,H:crown,H:night,H:hermit,H:kbeard,H:hbeard Q=1.6 SPP=32 python3 props.py > pr1.log 2>&1
P=pole,clock,window,leech,jar,bucket,stool,jug,towel,mug,barrel,scissors,scroll,bag,coin,hut Q=1.0 SPP=32 python3 props.py > pr2.log 2>&1
SET=hall,st1,st2,wall,doc,pond,ball,ball2,loo,gar,pub Q=1 SPP=40 python3 sets.py > s.log 2>&1
echo ALLDONE > done.txt
