X0=675
def hop(t,f=3.2,h=60): return -abs(math.sin(t*f*math.pi))*h, 0.09*math.sin(t*f*math.pi)
def zzz(cv,x,y,t,s=1):
    for k in range(3): q=((t*0.8+k/3)%1); word(cv,'Z',x+90*q*s+18*math.sin(q*9),y-230*q*s,int(60+20*k),1,(190,220,255),0.2,al=math.sin(q*math.pi))
def lwater(cv,bg,V,x,y,w,t): # sink everything under plate-y inside column into the pond
    p=V@np.array([x,y,1]); s=V[0,0]; Y=int(p[1]); x0,x1=max(0,int(p[0]-w*s)),min(W,int(p[0]+w*s))
    if Y<H and x1>x0:
        yy_=np.arange(Y,H); a=np.clip(0.62+(yy_-Y)/(260*s),0,1)[:,None,None]; R=cv[Y:H,x0:x1]; sh=np.stack([np.roll(R[i],int(7*math.sin((Y+i)*0.09+t*6)),0) for i in range(R.shape[0])]) if R.shape[0] else R; cv[Y:H,x0:x1]=sh*(1-a)+bg[Y:H,x0:x1]*a
    for k in range(3):
        q=(t*0.5+k/3)%1; ov=cv.copy(); cv2.ellipse(ov,(int(p[0]),Y+4),(int(w*s*(0.55+0.75*q)),int(w*s*(0.10+0.15*q))),0,0,360,(225,235,235),max(1,int(5*(1-q))),cv2.LINE_AA); a=0.55*(1-q); cv[:]=cv*(1-a)+ov*a
def flash(cv,q): 
    if 0<=q<0.12: cv[:]=cv+(255-cv)*0.7*(1-q/0.12)
def group(cv,V,t,send=False):
    q=back(t/0.35); 
    for x,o,h,e,k in ((255,'hermit','hermit','n',2.0),(1105,'tudor','tudor','sm',1.0)): char(cv,V,x+(-1 if x<675 else 1)*500*(1-q),1800,205,t,o,e,True,h,flip=x>675,aL=0.2,aR=1.35+0.12*math.sin(t*9+k),rot=0.03*math.sin(t*4+k),phase=k)
    char(cv,V,675,2010+700*(1-back((t-0.08)/0.35)),225,t,'coat','sh' if not send else 'ha',True,'flat',aL=1.45+0.12*math.sin(t*8),aR=0.3,rot=0.03*math.sin(t*5),phase=0.4)
def winscene(cv,V,t,ex,y=930,s=330,wob=0.0,hat='night',light=1.0,al=0.2,talk=False):
    # lit bedroom window in the wall; sleeper inside
    c=[V@np.array([675+dx*1.42*s,y+dy*1.72*s,1]) for dx,dy in ((-1,-1),(1,1))]; x0,y0,x1,y1=[int(v) for v in (c[0][0],c[0][1],c[1][0],c[1][1])]; tmp=cv.copy(); X0_,Y0_,X1_,Y1_=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if X1_>X0_ and Y1_>Y0_:
        in_=cv2.GaussianBlur(cv2.resize(plate('doc')[300:1700,100:1200],(max(2,x1-x0),max(2,y1-y0))),(0,0),4).astype(np.float32)*np.array([0.50,0.95,1.75])*light; tmp[Y0_:Y1_,X0_:X1_]=in_[Y0_-y0:Y1_-y0,X0_-x0:X1_-x0]
        char(tmp,V,675,y+2.75*s,s*0.88,t,'sleep',ex,talk,hat,aL=al,aR=al,rot=wob,sh=False,phase=1); cv[Y0_:Y1_,X0_:X1_]=tmp[Y0_:Y1_,X0_:X1_]
    M=V@T(675,y)@Sc(s,-s); put(cv,'p_window',M@Sc(1.0),tone=(0.75,0.72,0.72))
def tone_n(): return (0.95,0.97,1.05)
def scene(t):
    if t<3.5: # hook
        V=view(1.0+0.05*t/3.5,X0,1240,0.01*math.sin(t*2)); cv=bgd('hall',V,0); group(cv,V,t+0.25); word(cv,'WEIRDEST JOBS',W/2,300,150,t+0.3,WH); word(cv,'IN HISTORY',W/2,455,165,t+0.2,OR)
        if t>2.15: word(cv,'WHICH ONE WOULD YOU SURVIVE?',W/2,1790,84,t-2.15,WH,0)
    elif t<5.0:
        u=t-3.5; V=view(1.08-0.05*u,X0,1300); cv=bgd('st1',V,0); dy,r=hop(u,2.6); x=mix(-250,640,ease(u/1.0)); char(cv,V,x,1960+(dy if u<1 else 0),250,t,'coat','n',True,'flat',aR=0.75+0.05*math.sin(t*6),rot=r if u<1 else 0,hold=('p_pole',1.0,-0.72,0,0.2),tone=tone_n()); word(cv,'NUMBER ONE',W/2,330,110,u-0.05,OR)
    elif t<6.6: # can't afford a clock
        u=t-5.0; V=view(1.35+0.06*u,X0,1420); cv=bgd('st1',V,2.2); char(cv,V,560,2080,262,t,'coat','sad',True,'flat',aL=0.5,aR=0.5,rot=-0.04,tone=tone_n()); k=back(u/0.3); put(cv,'p_clock',V@T(1010,1230+14*math.sin(t*5))@Rz(0.12*math.sin(t*23)*(u<0.7))@Sc(118*k,-118*k)); word(cv,'TOO EXPENSIVE!',W/2,360,104,u-0.55,RD); p=V@np.array([1010,1230,1]); cross(cv,p[0],p[1],150,u-0.75)
    elif t<8.45: # dark streets, giant stick
        u=t-6.6; x=mix(330,900,u/1.85); V=view(1.0,mix(610,740,u/1.85),1200,0.012*math.sin(t*9)); cv=bgd('st2',V,0,0.92); dy,r=hop(t,3.0,46); char(cv,V,x,1950+dy,225,t,'coat','n',True,'flat',aR=2.2+0.08*math.sin(t*9),aL=0.4,rot=r,hold=('p_pole',1.35,-2.15,0,0.9),tone=tone_n()); word(cv,'GIANT STICK',W/2,350,120,u-1.3,WH)
    elif t<10.25: # tap on the window
        u=t-8.45; V=view(1.0+0.04*u,X0,1200,0,0.5*(math.sin(t*22)>0.6),t); cv=bgd('wall',V,0); winscene(cv,V,t,'sl',800,265,0.03*math.sin(t*2)); tp=0.5+0.5*math.sin(t*22); char(cv,V,300,2290,205,t,'coat','n',True,'flat',aR=2.55,aL=0.3,rot=0.03*math.sin(t*22),hold=('p_pole',1.0,-2.80-0.05*tp,0,1.0+0.12*tp),tone=tone_n()); p=V@np.array([675,800,1]); zzz(cv,p[0]+150,p[1]-60,t); 
        for k,q in enumerate((0.45,0.9,1.35)): u>q and u<q+0.45 and word(cv,'TAP!',(330,760,400)[k],(420,520,620)[k],96,u-q,OR,(-0.2,0.18,-0.12)[k])
    elif t<11.85: # still snoring
        u=t-10.25; V=view(1.75+0.10*u,690,800,0.01*math.sin(t*3)); cv=bgd('wall',V,2.2); winscene(cv,V,t,'sl',800,265,0.05*math.sin(t*3),talk=False); zzz(cv,760,820,t,1.8); u>0.9 and put(cv,'p_pole',V@T(1010-40*abs(math.sin(t*20)),1180)@Rz(-0.55)@Sc(150,-150)); word(cv,'STILL SNORING?',W/2,330,104,u-0.1,WH)
    elif t<13.25: # every morning
        u=t-11.85; V=view(1.55,X0,850,0,1.3,t); cv=bgd('wall',V,2.2); winscene(cv,V,t,'an' if u>0.35 else 'sh',800,265,0.06*math.sin(t*30)*(u<0.5),talk=u>0.35,al=0.4); put(cv,'p_pole',V@T(1000-60*abs(math.sin(t*28)),1180)@Rz(-0.55)@Sc(150,-150)); word(cv,'EVERY. SINGLE. MORNING.',W/2,330,100,u-0.05,RD); flash(cv,u)
    elif t<14.42: # pennies
        u=t-13.25; V=view(1.4+0.05*u,X0,1500); cv=bgd('st1',V,2.2); char(cv,V,640,2080,262,t,'coat','sm' if u<0.75 else 'sad',True,'flat',aL=1.25,aR=1.25,tone=tone_n())
        for k in range(3): q=(u-0.12*k)/0.45; q>0 and put(cv,'p_coin',V@T(420+230*k,mix(700,1610,min(1,q)**2)-(abs(math.sin(q*6))*50*(q>1)*max(0,2-q)))@Rz(q*5*(q<1))@Sc(68,-68))
        word(cv,'A FEW PENNIES A WEEK',W/2,340,100,u-0.1,OR)
    elif t<15.72: u=t-14.42; V=view(1.02+0.05*u,X0,1230); cv=bgd('st1',V,0,0.85); char(cv,V,X0,1780,235,t,'coat','ha',True,'flat',aR=2.4,aL=0.6,rot=0.03*math.sin(t*6),hold=('p_pole',1.0,-2.4,0,1.2),tone=tone_n()); reveal(cv,1,['KNOCKER-UPPER'],u-0.05,1480); flash(cv,u)
    # ---------------- 2
    elif t<17.95:
        u=t-15.72; V=view(1.04+0.04*u,X0,1290); cv=bgd('doc',V,2.2); char(cv,V,600,1980+600*(1-back(u/0.3)),262,t,'gent','n' if u<1.2 else 'sh',True,'top',aR=1.5+0.06*math.sin(t*8),aL=0.3+0.9*(u>1.2),rot=0.03*math.sin(t*5),hold=('p_jar',0.85,-1.5,0,0.25)); word(cv,'NUMBER TWO',W/2,330,110,u-0.05,OR) if u<1.15 else word(cv,'LEECHES!',W/2,340,150,u-1.2,RD)
    elif t<18.85: # millions
        u=t-17.95; V=view(1.3,X0,1300,0,0.8,t); cv=bgd('doc',V,2.2); char(cv,V,X0,2080,262,t,'gent','ha',True,'top',aL=2.5,aR=2.5)
        for k in range(34): x=(k*397)%1350; y=-300+((k*631)%1500)+2100*u-((k*7)%5)*60; put(cv,'p_leech',V@T(x,y+300)@Rz(t*(3+k%4)*(1 if k%2 else -1))@Sc(62+k%3*14,-(62+k%3*14)))
        word(cv,'MILLIONS!',W/2,340,150,u-0.02,OR)
    elif t<20.85: # walks into the pond
        u=t-18.85; V=view(1.0+0.05*u,X0,1290); cv=bgd('pond',V,0); bg=cv.copy(); x=mix(-150,700,ease(u/1.7)); dy,r=hop(t,2.4,34); y=1960; char(cv,V,x,y+dy,235,t,'leech','n' if u<1.0 else 'sh',True,'straw',aR=0.35+0.1*math.sin(t*6),aL=0.5,rot=r,hold=('p_bucket',0.62,0,0,-0.75),sh=False); lwater(cv,bg,V,x,y-95*ease(u/1.2)-20,300,t); word(cv,'COLD + MUDDY',W/2,340,120,u-0.75,WH)
    elif t<23.15: # just stand there
        u=t-20.85; V=view(1.0+0.22*ease(u/2.3),X0,1290); cv=bgd('pond',V,0); bg=cv.copy(); char(cv,V,700,1960,235,t,'leech','sm' if u<1.7 else 'n',u>0.4 and u<1.7,'straw',aR=0.1,aL=0.1,hold=('p_bucket',0.62,0,0,-0.75),sh=False); lwater(cv,bg,V,700,1845,300,t); u>0.35 and [word(cv,'.',W/2-80+80*k,300,190,u-0.4-0.3*k,WH) for k in range(3)]
    elif t<25.05: # bait = your legs
        u=t-23.15; z=mix(1.5,1.95,ease((u-0.6)/0.5)); V=view(z,700,mix(1360,1800,ease((u-0.6)/0.5)),0,0.5*(u>0.9),t); cv=bgd('pond',V,0); bg=cv.copy(); char(cv,V,700,1960,235,t,'leech','sh',True,'straw',aR=0.9,aL=0.9,sh=False,rot=0.02*math.sin(t*30)*(u>0.8)); lwater(cv,bg,V,700,1925,300,t)
        for k in range(5): d=(-1)**k; q=ease((u-0.45-0.08*k)/1.1); put(cv,'p_leech',V@T(700+d*mix(620,150+38*k,q),1950+22*(k%3)-8+8*math.sin(t*9+k))@Sc(-d*78,-78))
        word(cv,'THE BAIT:',W/2,340,110,u-0.05,WH) if u<0.8 else word(cv,'YOUR LEGS!',W/2,1560,160,u-0.85,RD)
    elif t<27.0: # 20 minutes
        u=t-25.05; V=view(1.35,X0,1440,0.01*math.sin(t*4)); cv=bgd('pond',V,2.2); bg=cv.copy(); B,_=char(cv,V,560,1980,235,t,'leech','sad',True,'straw',aR=0.3,aL=0.3,sh=False,rot=0.03*math.sin(t*3)); [put(cv,'p_leech',B@T((-0.42,-0.22,0.25,0.42,0.05)[k],(0.40,0.72,0.55,0.86,1.25)[k])@Rz(1.3+0.25*math.sin(t*8+k))@Sc(0.21+0.05*math.sin(t*6+k)+0.05*u)) for k in range(5)]; lwater(cv,bg,V,560,1915,300,t); put(cv,'p_clock',V@T(1000,1180)@Rz(0.05*math.sin(t*9))@Sc(110*back(u/0.3),-110*back(u/0.3))); word(cv,'20 MINUTES',W/2,340,140,u-0.75,OR)
    elif t<29.0: # again and again
        u=t-27.0; k=int(u/0.42); w_=u%0.42/0.42; V=view(1.1+0.08*k,X0,1330,0,0.6,t); cv=bgd('pond',V,0); bg=cv.copy(); y=1960-330*math.sin(w_*math.pi); char(cv,V,X0,y,235,t,'leech','an' if k%2 else 'sh',True,'straw',aR=1.2+math.sin(w_*6),aL=1.2+math.sin(w_*6),rot=0.12*(-1)**k*math.sin(w_*math.pi),hold=('p_bucket',0.62,-1.2,0,-0.2),sh=False); lwater(cv,bg,V,X0,1870,300,t); word(cv,'AGAIN!'if k<4 else 'AND AGAIN!',W/2+(-1)**k*90,360,140,w_*0.42+0.05,(WH,OR)[k%2],(-1)**k*0.10)
    elif t<30.62: u=t-29.0; V=view(1.02+0.05*u,X0,1180); cv=bgd('pond',V,0,0.92); bg=cv.copy(); B,_=char(cv,V,X0,1760,235,t,'leech','sm',True,'straw',aR=1.9,aL=0.3,rot=0.03*math.sin(t*6),hold=('p_jar',0.62,-1.9,0,0.1),sh=False); [put(cv,'p_leech',B@T((-0.42,0.40,0.05)[k],(0.45,0.80,1.25)[k])@Rz(1.3+0.25*math.sin(t*8+k))@Sc(0.26)) for k in range(3)]; lwater(cv,bg,V,X0,1700,300,t); reveal(cv,2,['LEECH','COLLECTOR'],u-0.05,1420); flash(cv,u)
    # ---------------- 3
    elif t<33.3:
        u=t-30.62; V=view(1.0+0.04*u,X0,1270); cv=bgd('ball',V,0); q=ease((u-0.7)/0.6); dy,r=hop(t,2.6,30) if u<1.4 else (0,0); char(cv,V,mix(1750,895,q),1890+dy*0.6,290,t+3,'king','n',False,'crown',flip=True,aL=0.25,aR=0.3,king=True,rot=r*0.6,phase=2); char(cv,V,350,2030+500*(1-back(u/0.3)),225,t,'tudor','n',True,'tudor',aR=0.4+0.8*(u>1.4),rot=-0.28*ease((u-1.5)/0.25)*(1-ease((u-2.3)/0.2)),phase=1); word(cv,'NUMBER THREE',W/2,330,110,u-0.05,OR) if u<1.35 else word(cv,'KING HENRY VIII',W/2,340,120,u-1.4,WH)
    elif t<34.34: u=t-33.3; V=view(1.62+0.06*u,X0,1420); cv=bgd('ball',V,2.2); char(cv,V,X0,2020,262,t,'tudor','sm',True,'tudor',aR=0.6,aL=0.6,rot=0.04*math.sin(t*4)); word(cv,'FANCY, RIGHT?',W/2,340,120,u-0.02,WH)
    elif t<35.9: # king heads to the toilet
        u=t-34.34; V=view(1.0+0.05*u,X0,1300); cv=bgd('loo',V,0); put(cv,'p_stool',V@T(900,1930)@Sc(330,-330)); q=ease(u/1.15); dy,r=hop(t,3.0,30) if u<1.1 else (0,0); char(cv,V,mix(-300,900,q),1930+dy-(60*ease((u-1.1)/0.2)),265,t+5,'king','an',u>1.2,'crown',aL=0.3,aR=0.3,king=True,rot=r*0.6); word(cv,'THE ROYAL TOILET',W/2,340,110,u-0.35,OR)
    elif t<37.18: # and you go with him
        u=t-35.9; z=mix(1.3,2.15,ease((u-0.55)/0.25)); V=view(z,X0,mix(1450,1370,ease((u-0.55)/0.25))); cv=bgd('loo',V,2.2); char(cv,V,X0,2020,262,t,'tudor','n' if u<0.5 else 'sh',True,'tudor',aR=0.15,aL=0.15); word(cv,'WITH HIM.',W/2,350,140,u-0.30,RD)
    elif t<38.9: # water, towel
        u=t-37.18; V=view(1.06+0.03*u,X0,1310); cv=bgd('loo',V,0); put(cv,'p_stool',V@T(940,1860)@Sc(300,-300)); char(cv,V,940,1815,245,t+5,'king','sm',False,'crown',aL=0.5,aR=0.5,king=True,sh=False); char(cv,V,370,2040,240,t,'tudor','sad',True,'tudor',aL=1.25,aR=1.45,hold=('p_towel',0.75*back((u-0.8)/0.25) if u>0.8 else 0.001,-1.45,0,-0.35),hold2=('p_jug',0.72*back(u/0.25),-1.25,0,0.15)); word(cv,'WATER',W/2,340,130,u-0.1,WH) if u<0.8 else word(cv,'TOWEL',W/2,340,130,u-0.82,WH)
    elif t<41.45: # secrets
        u=t-38.9; V=view(1.42+0.05*u,X0,1290); cv=bgd('loo',V@T(0,190),2.2); char(cv,V,960,1960,275,t,'king','n',u>0.4,'crown',flip=True,aL=0.2,aR=1.5,king=True,rot=0.07,hr=0.10); char(cv,V,370,2060,250,t,'tudor','sm' if u<1.5 else 'sh',False,'tudor',aR=0.2,aL=0.2,rot=-0.04,hr=-0.10); [word(cv,'PSST',(470,600,520)[k],(560,480,400)[k],72,(u-0.3-0.55*k) if u<0.3+0.55*k+0.6 else 0,WH,(-0.2,0.1,-0.1)[k]) for k in range(3)]; word(cv,'EVERY ROYAL SECRET',W/2,340,100,u-0.95,OR)
    elif t<43.45: # whole palace is scared
        u=t-41.45; V=view(1.02+0.06*u,X0,1270); cv=bgd('ball2',V,0); 
        for k,(x,o,h) in enumerate(((230,'gent','top'),(1120,'coat','flat'),(675,'gent','top'))): char(cv,V,x+6*math.sin(t*70+k*2),1700+70*(k<2),165,t+k,o,'sh',False,h,flip=x>675,aL=1.9,aR=1.9,phase=k)
        char(cv,V,X0,2120+700*(1-back((u-0.1)/0.35)),275,t,'tudor','an' if u<1.2 else 'ha',True,'tudor',aL=0.75,aR=0.75,rot=0.02*math.sin(t*5)); word(cv,'EVERYONE FEARS YOU',W/2,340,100,u-0.7,RD)
    elif t<44.58: u=t-43.45; V=view(1.02+0.05*u,X0,1210); cv=bgd('loo',V,0,0.92); put(cv,'p_stool',V@T(X0,1780)@Sc(260,-260)); char(cv,V,X0,1790,235,t,'tudor','sm',True,'tudor',aR=2.2,aL=0.5,rot=0.03*math.sin(t*6),hold=('p_towel',0.6,-2.2+0.2*math.sin(t*12),0,-0.1)); reveal(cv,3,['GROOM OF','THE STOOL'],u-0.02,1420); flash(cv,u)
    # ---------------- 4
    elif t<48.15:
        u=t-44.58; V=view(1.0+0.035*u,X0,1290); cv=bgd('gar',V,0); put(cv,'p_hut',V@T(960,1660)@Sc(190,-190)); u>1.55 and char(cv,V,960,1900-60*math.sin(math.pi*cl((u-1.55)/0.3)),190,t+2,'hermit','sh' if u<2.4 else 'n',False,'hermit',aL=0.2,aR=0.2,sq=0.25*(1-back((u-1.55)/0.3)),phase=2); char(cv,V,370,2010+500*(1-back(u/0.3)),240,t,'gent','n' if u<2.6 else 'ha',True,'top',aR=1.35+0.1*math.sin(t*7) if u>0.8 else 0.4,aL=0.4,rot=0.03*math.sin(t*5)); word(cv,'NUMBER FOUR',W/2,330,110,u-0.05,OR) if u<1.2 else word(cv,'HERMIT FOR HIRE',W/2,340,110,u-1.65,WH)
    elif t<49.55: u=t-48.15; V=view(1.15,X0,1310); cv=bgd('gar',V,2.2); k=back(u/0.3); put(cv,'p_scroll',V@T(X0,1330)@Rz(0.04*math.sin(t*3))@Sc(430*k,-430*k)); word(cv,'7 YEARS',W/2,1150,170,u-0.62,OR,-0.08)
    elif t<50.42: u=t-49.55; V=view(1.5,X0,1360); cv=bgd('gm2',V,2.2); char(cv,V,X0,2030,250,t,'hermit','sh',False,'hermit',aL=0.2,aR=0.2); k=back(u/0.2); a=0.05*math.sin(t*30); p=V@np.array([960,1080,1]); put(cv,'p_scissors',V@T(960,1080)@Rz(0.6+a)@Sc(150*k,-150*k)); cross(cv,p[0],p[1],150,u-0.25); word(cv,'NO HAIRCUTS',W/2,350,120,u-0.05,RD)
    elif t<51.45:
        u=t-50.42; V=view(1.22,X0,1370); cv=bgd('gm2',V,2.2)
        B,_=char(cv,V,X0,2030,250,t,'hermit','sad',False,'hermit',aL=2.35,aR=2.35)
        for sd in (-1,1): # long nails
            A=B@T(sd*0.60,1.74)@Sc(sd,1)@Rz(2.38); ov=np.zeros((H,W,4),np.float32)
            for k in range(4): x=-0.10+0.068*k; g_=0.55*ease(u/0.6); pts=(A@np.array([[x-0.025,x+0.03,x+0.05*k-0.05],[-1.24,-1.24,-1.26-g_],[1,1,1]]))[:2].T; cv2.fillPoly(ov,[np.int32(pts*16)],(150,190,215,255),cv2.LINE_AA,4); cv2.polylines(ov,[np.int32(pts*16)],True,(50,70,90,255),2,cv2.LINE_AA,4)
            blit(cv,ov,np.eye(3))
        word(cv,'NO CUTTING NAILS',W/2,350,110,u-0.05,RD)
    elif t<52.4: u=t-51.45; V=view(1.75+0.08*u,X0,1330); cv=bgd('gm2',V,2.2); _,HD=char(cv,V,X0,2030,250,t,'hermit','sad' if u<0.3 else 'sh',False,'hermit',aL=0.2,aR=0.2); k=back((u-0.15)/0.2); p=HD@np.array([0.42,-0.42,1]); [blit(cv,TAPE,T(p[0],p[1])@Rz(r_)@Sc(k)@T(-190,-45)) for r_ in (0.45,-0.45)] if u>0.15 else None; word(cv,'NO TALKING',W/2,350,130,u-0.05,RD)
    elif t<54.25: u=t-52.4; V=view(1.2+0.05*u,X0,1350); cv=bgd('gar',V,2.2); char(cv,V,400,2030,245,t,'gent','sm',True,'top',aR=1.45,aL=0.4,hold=('p_bag',1.15*back(u/0.3),-1.45,0.1,0.15)); char(cv,V,1010,2050,225,t+3,'hermit','sh',False,'hermit',flip=True,aL=1.3,aR=1.3,phase=2); word(cv,'£700!',W/2,350,190,u-0.35,OR)
    elif t<56.7: # three weeks
        u=t-54.25; k=0 if u<0.95 else 1 if u<1.35 else 2; V=view(1.12+0.05*u,X0,1300); cv=bgd('gar',V,0); put(cv,'p_hut',V@T(X0,1650)@Sc(250,-250)); char(cv,V,X0,2000,235,t*(1+0.6*k),'hermit',('n','sad','an')[k],False,'hermit',aL=0.2+0.3*k,aR=0.2+0.3*k,rot=(0,0.10*math.sin(t*3),0.05*math.sin(t*26))[k],hr=0.05*k*math.sin(t*5)); word(cv,f'WEEK {k+1}',W/2,350,160,(u-0.3) if k==0 else u-(0.95,0.95,1.35)[k]+0.02,(WH,OR,RD)[k])
    elif t<58.02: # the pub!
        u=t-56.7; V=view(1.05+0.12*ease((u-0.5)/0.2),X0,1290,0,0.8*(u<0.9 and u>0.5),t); cv=bgd('pub',V,0); [put(cv,'p_barrel',V@T(x,y)@Sc(s,-s)) for x,y,s in ((200,1720,165),(1170,1720,165),(1180,1370,150))]; dy,r=hop(t,3.4,40); char(cv,V,560,2020+dy,225,t,'hermit','ha',True,'hermit',aL=2.3+0.25*math.sin(t*11),aR=2.3+0.25*math.cos(t*11),rot=r,hold=('p_mug',0.95,-2.3,0.1,0.35),hold2=('p_mug',0.95,-2.3,0.1,0.35)); u>0.5 and char(cv,V,mix(1750,1190,back((u-0.5)/0.25)),2090,190,t+2,'gent','sh',False,'top',flip=True,aR=1.5,aL=0.3); word(cv,'IN THE PUB!',W/2,350,150,u-0.48,OR)
    elif t<59.45: u=t-58.02; V=view(1.02+0.05*u,X0,1190); cv=bgd('pub',V,0); put(cv,'p_barrel',V@T(250,1560)@Sc(165,-165)); put(cv,'p_barrel',V@T(1110,1560)@Sc(165,-165)); char(cv,V,X0,1780,235,t,'hermit','ha',True,'hermit',aR=2.3,aL=0.4,rot=0.05*math.sin(t*5),hold=('p_mug',0.75,-2.3,0,0.1)); reveal(cv,4,['GARDEN','HERMIT'],u-0.05,1420); flash(cv,u)
    else: u=t-59.45; V=view(1.06-0.02*u,X0,1240); cv=bgd('hall',V,0); group(cv,V,u+0.0 if u<1 else u,True); word(cv,'SEND THIS TO A FRIEND',W/2,300,130,u-0.1,WH); word(cv,"WHO'D GET FIRED FIRST",W/2,440,110,u-0.75,OR)
    return cv
_t=Image.new('RGBA',(380,90),(0,0,0,0)); _d=ImageDraw.Draw(_t); _d.rounded_rectangle([2,8,378,82],10,fill=(196,186,160,250),outline=(90,80,60,255),width=4); [_d.line([(k,12),(k,78)],fill=(170,160,134,255),width=2) for k in range(20,370,14)]
TAPE=np.array(_t)[...,[2,1,0,3]].astype(np.float32); TAPE[...,:3]*=TAPE[...,3:]/255
