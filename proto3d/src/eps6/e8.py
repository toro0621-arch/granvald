# 第8話「夜明けの印」：帝都の東、運河沿いの穀物倉庫（新月の夜）
TIME='night'
SRC=["PPPPPPPPPP"]*8+["PPFPPPPFPP","PPPPPPPPPP","PFPPFPPPFF","PFFPPPPFFF"]
MG=up(SRC,41); REEDT=''; QUAYT='WR'
rect('W',0,23,0,2); rect('Q',14,15,0,2); rect('R',2,23,14,15); rect('Q',5,6,14,15); rect('Q',17,18,14,15); rect('X',1,1,0,27); rect('P',0,0,0,27); rect('P',2,23,3,13); rect('P',2,23,16,19); cells_('G',(1,8)); rect('W',0,1,0,2)
rect('D',10,13,5,6); rect('B',10,13,7,7); HS=[(5,5),(8,5),(5,8),(8,8),(15,5),(18,5),(16,8),(19,8)]; rect('C',5,8,4,8); rect('C',15,19,4,8); cells_('H',*HS)
ROADS=[(.19,1,[(-9,8.1),(4,8.1),(4,10.6),(20,10.6),(26,10.9),(46,12)]),(.19,1,[(5.5,10.6),(5.5,20),(6.5,25),(6,30),(8,50)]),(.19,1,[(17.5,10.6),(17.5,21),(16,26),(15.4,31),(16,50)]),(.19,1,[(14.5,3.4),(4.2,3.6),(3.9,8)]),(.16,1,[(14.5,3),(14.3,10.6)]),(.19,1,[(14.5,-40),(14.5,-1)])]
YARDS=[(-60,0.1,3.1,70,1),(-60,0.1,-40,-1.1,1),(5,8.4,4,8.4,1),(14.8,19.4,4,8.4,1),(9.6,13.6,7,8.6,1)]
HILLS=[(30,24,6,1.2),(12,32,6,1.1)]
def cy(x): return 1.0+.9*math.sin(max(0,x-24)*.16)*min(1,max(0,x-24)/8)*2.2
def ry(x): return 14.5+1.1*math.sin(max(0,x-24)*.2)*min(1,max(0,x-24)/8)*1.6
CITY=[]
def outer(x,y):
    if x>=2 and y<8 and 1.55<=abs(y-cy(x))<3.4 and x not in(14,15): return 'P'
    if abs(y-cy(x))<1.55: return 'Q' if x in(14,15) else 'W'
    if x>=24 and abs(y-ry(x))<1.05: return 'R'
    if x==1: return 'X'
    if x<1: return 'P'
    f=far(x,y)
    if f: return f
    if y<3: return 'P' if y>-4 or abs(x-14.5)<2 else wood(x,y,.12,81)
    if min(rdist(x,y,p) for w,c,p in ROADS)<1.5: return 'P'
    return wood(x,y,.06 if y>18 else .2,83)
def ground(x,y): return 0 if (x<=25 and y<30) or y<20 else min(1.8,hill(x,y))
def CLEAR(x,y): return y<=11 or x<=3
def road0(x,y): pass
def build():
    q=random.Random(12); ws=[stonewall(6.2,4.3,1.8,True,k) for k in(1,2,3)]; tw=[tower(2.3,6.8,'gray',win='lit',seed=k) for k in(1,2)]
    for y in range(-26,46):
        if y in(8,) or abs(y-1)<=1: continue
        if ty.get((1,NY-1-y))!='X': continue
        put(ws[y%3],1,y,90)
        if y%8==4: put(tw[y//8%2],1,y+.5); lamp(1,y+.5,5,220)
    # 運河の上の水門アーチと、城門
    for y in(-.62,2.62): put(tower(1.8,5.6,seed=6,win='lit'),1,y,z=0)
    wg=Pk(); lbox(wg,'stn',(0,0,3.6),(1.6,19,1.7),1); bricks(wg,-9.5,9.5,-.85,2.8,4.6,ax=1,q=q); bricks(wg,-9.5,9.5,.85,2.8,4.6,ax=1,q=q); putbig(splitbox(wg),1,1,z=0)
    for s_ in(-1,1): put(tower(1.9,7.4,'gray',win='lit',seed=9),1,8+s_*.72)
    la=Pk(); bricks(la,-3.4,3.4,-.9,4.3,6.0,ax=1,q=q); bricks(la,-3.4,3.4,.9,4.3,6.0,ax=1,q=q); lbox(la,'dk',(0,0,5.1),(1.6,6.8,1.6),1); [la.box('stn',(e*.7,-2.3+c*1.5,6.4),(.4,.85,.8),None,.5) for c in range(4) for e in(-1,1)]; put(la,1,8); lamp(1.9,8,3.2,420); lamp(.1,8,3.2,420)
    # 帝都の家なみ（塀の西がわ）
    KW=[dict(w=3.5,d=2.4,hw=2.2,hr=1.6),dict(w=3.3,d=2.4,hw=2.6,hr=1.7,roof='gray'),dict(w=3.6,d=2.5,hw=2.4,hr=1.7,front='gable'),dict(w=3.0,d=2.3,hw=3.0,hr=1.8,roof='gray',front='gable'),dict(w=4.2,d=2.6,hw=2.0,hr=1.6,roof='brown')]
    LH=[swap(house(seed=90+k,**KW[k%5]),{'dk':'lit'} if k%5!=1 else {}) for k in range(10)]
    for x in range(-34,0):
        for y in range(-16,52):
            if abs(y-cy(x))<2.1 or abs(y-8.1)<.75 or (x-3*(y//7))%9==0 or y%6==0: continue
            if q.random()<.10 or not (x,NY-1-y) in hs: continue
            put(LH[q.randrange(10)],x+q.uniform(-.08,.08),y+q.uniform(-.08,.08),q.choice([0,0,-90]),1.22)
    for _ in range(34): x,y=q.randint(-22,-1),q.randint(-6,36); lamp(x,y,2.4,300) if (x,NY-1-y) in hs else 0
    # 穀物倉庫・倉庫街
    putbig(depot(23.6,10.2,4.6,4.0,'red',seed=7,lit=True,wall='brick'),11.5,5.5)
    for x in(10.4,11.5,12.7): lamp(x,6.75,2.6,560)
    pf=Pk()
    for a in range(19):
        for b in range(5): pf.box('stn',(-11.2+a*1.24,-2.4+b*1.2,.05),(1.2,1.16,.3),None,.45+q.uniform(-.2,.2))
    putbig(pf,11.5,6.98,z=-.12)
    for k,(x,y) in enumerate(HS): put(LH[k],x,y,0 if k%2 else -90,1.34); lamp(x-.05,y+.64,1.8,330)
    # 橋・石段・杭・舟
    b2=bridge(2); b3=bridge(3)
    putbig(b2,5.5,14.5,z=0); putbig(b2,17.5,14.5,z=0); putbig(b3,14.5,1,z=0)
    st=Pk()
    for c in range(6): st.box('stn',(0,-1.6+c*.55,-.95+c*.16+.05),(5.6,.56,.34),None,.5+q.uniform(-.15,.2))
    for x in(10.5,19.5): put(st,x,2.62,0,z=0)
    for x,y in((9.4,2.2),(11.7,2.2),(18.4,2.2),(20.7,2.2),(9.0,14.2),(13.2,15.3),(21.2,14.2)): put(stake(2.6,False),x,y,0,1.2,z=-.8)
    for x,y,a in((9.9,1.6,8),(20.3,1.4,-12),(11.6,14.7,5),(6.4,.9,170)): put(boat(),x,y,a,1.5,z=-.95)
    lp=lampost()
    for x,y in((4.5,9.9),(9.2,9.9),(13.9,9.9),(20.3,9.9),(4.4,13.35),(6.6,13.35),(16.4,13.35),(18.6,13.35),(4.4,16.65),(6.6,16.65),(16.4,16.65),(18.6,16.65),(13.4,3.35),(15.6,3.35),(9.2,3.4),(2.3,7.3),(2.3,8.9),(19.6,3.4)): put(lp,x,y); lamp(x,y,3.9,560)
    sk=Pk(); [sk.box('sk',(q.uniform(-1.2,1.2),q.uniform(-.7,.7),.24+.42*(c//6)),(.95,.6,.44),M.Rotation(q.uniform(-.4,.4),3,'Z')) for c in range(14)]
    for x,y in((9.7,7.7),(13.4,7.8),(11.2,3.4),(12.1,3.5)): put(sk,x,y,0,1.2)
    for x,y,a in((9.3,6.2,0),(14.0,6.1,30),(16.9,6.7,0),(6.6,6.9,60),(12.6,11.6,0)): put(barrels(),x,y,a,1.35)
    for x,y,a in((10.2,8.6,20),(17.9,7.1,80),(7.0,9.6,-20),(12.3,17.3,40)): put(cart(),x,y,a,1.35)
    quay()
