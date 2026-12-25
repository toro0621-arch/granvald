# 第7話「兵站局の判」：石の塀で囲まれた、古い兵站倉庫（夕方）
TIME='evening'
SRC=["PPPPPPPPPP"]*8+["FPPPPPPPPF","PPPPPPPPPP","PPPPPPPPPP","FFPPPPPPFF"]
MG=up(SRC,31); rect('P',2,21,0,23)
XV=[(3,y) for y in range(0,22) if y not in(14,15)]+[(20,y) for y in range(0,22) if y not in(7,8)]; XH=[(x,22) for x in range(3,21) if x not in(10,11,12,13)]
cells_('X',*XV,*XH); cells_('V',(3,14),(3,15),(20,7),(20,8)); cells_('G',(11,22),(12,22)); cells_('X',(10,22),(13,22))
rect('D',9,14,0,1); rect('B',10,13,2,2); rect('D',5,7,0,1); rect('D',16,18,0,1)
rect('D',7,8,7,12); rect('D',15,16,7,12); rect('D',5,8,17,18); rect('D',15,18,17,18)
PL=[(5,4),(18,4),(5,14),(18,14),(9,20),(14,20)]; cells_('N',*PL)
ROADS=[(.24,0,[(11.5,2),(11.5,22),(11.6,26),(11.2,31),(12,50)]),(.18,0,[(-40,24),(-6,25.6),(11.5,25.4),(26,24.6),(48,26)]),(.10,0,[(2,14.5),(-1,15.5),(-5,19)])]
YARDS=[(3.6,19.4,-.5,21.4,0)]
HILLS=[(-9,8,6,1.3),(31,10,7,1.4),(28,31,6,1.2)]
WO=[(-6,-3,8,12),(24,27,4,7),(24,26,12,15),(4,8,29,31),(16,19,29,32),(30,33,16,19),(-12,-9,2,5),(30,32,28,30)]
HO=[(-2.2,18.3),(-5,21),(24,20),(26,22),(28,20.5),(25,-3),(-6,3)]
def outer(x,y):
    f=far(x,y)
    if f: return f
    if 1<=x<=22 and -3<y<0: return 'P'
    if min(rdist(x,y,p) for w,c,p in ROADS)<1.3 or any(abs(x-a)<1.4 and abs(y-b)<1.4 for a,b in HO): return 'P'
    if any(a<=x<=b and c<=y<=e for a,b,c,e in WO): return 'P'
    return wood(x,y,.15,71)
def ground(x,y): return 0 if -1<=x<=24 and -3<=y<=27 else min(1.8,hill(x,y))
def cragk(x,y): return 0 if 0<=x<NX and 0<=y<NY else .65+2.0*max(0,nz_(x,y,.15,33)-.02)
def hbase(i,j,_h=hbase):
    x,y=i,NY-1-j
    return 0 if 0<=x<NX and 0<=y<NY else _h(i,j)
SIDEST='Y'
def CLEAR(x,y): return 3<=x<=20 and y<=22
def build():
    ws=[stonewall(6.2,3.6,1.3,False,k,True) for k in(1,2,3)]
    for x,y in XV: put(ws[(x+y)%3],x,y,90)
    for x,y in XH:
        if x>3 and x<20: put(ws[(x+y)%3],x,y,0)
    for x,y in((3,22),(20,22),(3,0),(20,0)): put(tower(1.5,4.6,seed=x),x,y)
    # 崩れた塀の穴：両側の残りと、散った石
    q=random.Random(8)
    for x,ys in((3,(14,15)),(20,(7,8))):
        rb=Pk()
        for y0,s_ in((-1,1),(1,-1)):
            for r_ in range(6):
                l=1.9*(1-r_/6)*q.uniform(.8,1.1)
                for c in range(max(1,int(l/.7))): rb.box('stn',(q.uniform(-.35,.35),y0*5.9+s_*(c*.7+.3),.28+r_*.55),(.95,.66,.5),M.Rotation(q.uniform(-.15,.15),3,'Z'),.45+q.uniform(-.25,.25))
        putbig(rb,x,ys[0]+.5)
        for _ in range(34): X,Y=at(x+q.uniform(-.9,.9),ys[0]+.5+q.uniform(-.9,.9)); b=Pk(); b.box('stn',(0,0,.18),(q.uniform(.35,.95),q.uniform(.3,.6),q.uniform(.25,.5)),rx(q.uniform(-.4,.4)),q.random()); rec('rock',Y,inst(b,X,Y,0,q.uniform(0,180)))
    # 正門
    gp=Pk(); bricks(gp,-1.0,1.0,-1.0,0,5.4,q=q); bricks(gp,-1.0,1.0,1.0,0,5.4,q=q); bricks(gp,-1.0,1.0,-1.0,0,5.4,ax=1,q=q); bricks(gp,-1.0,1.0,1.0,0,5.4,ax=1,q=q); gp.box('dk',(0,0,2.7),(1.9,1.9,5.4)); gp.box('stn',(0,0,5.6),(2.6,2.6,.4),None,.65); gp.box('stn',(0,0,5.95),(1.8,1.8,.4),None,.6); gp.box('stn',(0,0,6.3),(1.0,1.0,.4),None,.6)
    for x in(10.42,12.58): put(gp,x,22)
    wf=stonewall(4.6,3.6,1.3,False,4,True)
    for x in(9.93,13.07): put(wf,x,22,0)
    fl_=flag(5.0); put(fl_,10.42,22,0,1.0,z=6.2); put(fl_,12.58,22,0,1.0,z=6.2)
    dl=Pk()
    for c in range(8): dl.box('dr',(.35+c*.62,0,2.0+.10*c),(.58,.2,4.0+.2*c))
    for z in(.9,2.1,3.3): dl.box('ir',(2.5,-.13,z),(4.9,.06,.2)); 
    X,Y=at(10.62,21.92); rec('house',Y,inst(dl,X,Y,0,45+38)); X,Y=at(12.38,21.92); rec('house',Y,inst(dl,X,Y,0,45+118))
    # 倉庫
    putbig(depot(17.4,9.0,3.4,3.2,seed=1),6,.45); putbig(depot(17.4,9.0,3.4,3.2,seed=2),17,.45)
    putbig(depot(33.5,9.2,3.1,3.0,seed=3),7.5,9.5,90); putbig(depot(33.5,9.2,3.1,3.0,seed=4),15.5,9.5,90)
    putbig(depot(22.6,8.6,3.0,2.9,seed=5),6.5,17.5); putbig(depot(22.6,8.6,3.0,2.9,seed=6),16.5,17.5)
    putbig(depot(35.5,10.2,4.8,4.2,'red',seed=7,wall='brick'),11.5,.35)
    pf=Pk()
    for a in range(20):
        for b in range(5): pf.box('stn',(-11.8+a*1.24,-2.4+b*1.2,.05),(1.2,1.16,.3),None,.45+q.uniform(-.2,.2))
    putbig(pf,11.5,1.98,k='house',z=-.12) 
    pp=[pile(k) for k in(3,4,5)]
    for k,(x,y) in enumerate(PL): put(pp[k%3],x,y,90*(k%4))
    for x,y,a in((9.7,3.2,0),(13.4,3.1,40),(4.3,6,10),(18.9,10.6,80),(10.0,14.4,20),(13.1,15.6,0),(4.4,20.6,30),(18.8,20.5,5),(9.6,8.2,60)): put(barrels(),x,y,a,1.4)
    for x,y,a in((13.2,5.0,20),(9.9,17.6,-40),(17.6,15.4,75),(13.6,24.2,10),(4.6,10.4,85)): put(cart(),x,y,a,1.35)
    sk=Pk(); [sk.box('sk',(q.uniform(-1.2,1.2),q.uniform(-.7,.7),.24+.42*(c//6)),(.95,.6,.44),M.Rotation(q.uniform(-.4,.4),3,'Z')) for c in range(14)]
    for x,y in((10.0,2.75),(13.1,2.7),(9.5,12.2),(14.3,16.3)): put(sk,x,y,0,1.15)
    KW=[dict(w=3.5,d=2.4,hw=1.6,hr=1.6),dict(w=3.3,d=2.4,hw=1.8,hr=1.7,roof='gray'),dict(w=3.6,d=2.5,hw=1.9,hr=1.7,front='gable')]
    for k,(x,y) in enumerate(HO): put(house(seed=70+k,**KW[k%3]),x,y,0 if k%2 else -90,1.26)
    wheat([],WO); reeds()
