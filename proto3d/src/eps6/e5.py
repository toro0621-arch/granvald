# 第5話「城館の夜」：北に男爵の城館、西門の前。城下の家に明かり
TIME='night'
SRC=["FFPPPPPPFF","FPPPPPPPPF","FPPPPPPPPF","PPPPPPPPPP","PPPPPPPPPP","FPPPPPPPPF","FPPPPFPPPP","PPPPPPPPFF","PFPPPPPPPP","PPPPPFPPPP","PPPPPPPFFF","FPPPPPPFFF"]
MG=up(SRC,17); rect('P',7,17,0,6)
rect('Y',5,5,0,6); rect('Y',18,18,0,4); rect('E',9,14,0,4); rect('D',11,14,0,1); cells_('D',(10,0)); rect('P',4,4,0,8); rect('P',19,19,0,6)
HS=[(7,7),(9,8),(8,10),(14,7),(17,7),(16,9),(18,10),(7,15),(9,14)]; rect('C',7,9,7,10); rect('C',14,18,7,10); rect('C',7,9,14,15); cells_('H',*HS)
ROADS=[(.17,1,[(7.5,2.5),(7.6,6),(11.2,6.2)]),(.18,0,[(7.6,6),(10.8,8),(11,12),(10.6,16),(8.6,21),(6.4,25),(5.2,29),(3,50)]),(.14,1,[(9.3,9.05),(11.4,8.9),(15,8.1),(18.6,8.05)]),(.16,1,[(11.5,4.6),(11.45,6.2),(11.1,8.2)]),(.17,0,[(10.9,11),(18,12),(24,11.2),(45,12.5)])]
YARDS=[(9,14,1,4,1),(5,5,0,6,1),(18,18,0,4,1)]
HILLS=[(3,19,4,1.0),(20,19,4,.9),(30,18,6,1.3),(-7,14,6,1.3),(12,32,7,1.2)]
def outer(x,y):
    f=far(x,y)
    if f: return f
    if -4<y<0 and 4<=x<=19: return 'P'
    if min(rdist(x,y,p) for w,c,p in ROADS)<1.3: return 'P'
    return wood(x,y,.06,61)
def ground(x,y):
    if y<0 and -3<x<27: return max(0,min(2.7,(-y-3.6)*.55))
    return min(1.8,hill(x,y))
def CLEAR(x,y): return (MG[y][x] in 'CEX' or y<7) if 0<=x<NX and 0<=y<NY else False
def NOTREE(a,g): return 3.6<a<19.6 and -3.1<g<6.5
def lithouse(k,**kw): return swap(house(seed=40+k,**kw),{'dk':'lit'})
def build():
    # 城壁（上を歩ける）：胸壁を外がわに
    bt=Pk(); q=random.Random(4); bricks(bt,-3.1,3.1,-3.12,-2.7,-.05,ax=1,q=q); bricks(bt,-3.1,3.1,3.12,-2.7,-.05,ax=1,q=q)
    for c in range(4): bt.box('stn',(-2.85,-2.32+c*1.55,.45),(.5,.95,.95),None,.5+q.uniform(-.2,.2))
    lbox(bt,'stn',(-2.85,0,.1),(.56,6.2,.3),1); lbox(bt,'stn',(2.95,0,.08),(.35,6.2,.24),1)
    b2=Pk(); bricks(b2,-3.1,3.1,-3.12,-2.7,-.05,q=q); [b2.box('stn',(-2.32+c*1.55,-2.85,.45),(.95,.5,.95),None,.5) for c in range(4)]
    for y in range(0,7): put(bt,5,y)
    for y in range(0,5): put(bt,18,y)
    for y in(-1,-2): put(bt,5,y,z=2.7); put(bt,18,y,z=2.7)
    bw=stonewall(6.2,3.9,1.5,True,5); 
    for x in range(6,18): put(bw,x,-2.35,180,z=0)
    for x in(5,18): put(tower(2.1,6.2,win='lit',seed=3),x,-2.4,z=0); lamp(x,-2.0,3.5,200)
    put(b2,5,6); put(b2,18,4); tw=tower(2.1,6.2,win='lit'); put(tw,5,6.95,k='house'); put(tw,18,5.0); lamp(5,7.3,3.5,260); lamp(18,5.4,3.5,260)
    # 城館：石の広間・塔・玄関
    hl=stonehall(21,8.6,6.6,4.2); putbig(hl,12.4,.42,0,1.0)
    for x,y,h_ in((10.05,1.0,10.8),(14.7,1.0,10.8),(10.1,-.45,13.0),(14.7,-.45,13.0),(12.4,-.75,15.5)): put(tower(1.7 if h_<15 else 2.5,h_,'red',win='lit',seed=int(h_)),x,y); 
    for x,y in((10.05,1.0),(14.7,1.0)): put(flag(3.4),x,y,0,1.1,z=13.2)
    dr=Pk(); dr.box('stn',(0,0,1.9),(3.6,.7,3.8),None,.55); dr.box('dr',(0,-.4,1.5),(2.4,.12,3.0)); dr.box('ir',(0,-.47,1.5),(.1,.05,3.0)); [dr.box('ir',(0,-.47,z),(2.3,.05,.14)) for z in(.6,1.5,2.4)]
    for c in range(3): dr.box('stn',(0,-.9-c*.55,.45-c*.15),(4.2-0*c,.55,.9-c*.3),None,.6)
    put(dr,12.4,1.12); lamp(12.4,1.9,3.2,900); lamp(10.8,1.5,3.5,500); lamp(14.2,1.5,3.5,500)
    # 庭の低い塀・正門（南）と西門
    lw=stonewall(6.2,2.2,.8,True,2,True); 
    for x in(9,10,13,14): put(lw,x,4.5)
    for y in(1,3,4): put(lw,14.52,y,90)
    for y in(0,1,4): put(lw,8.5,y,90)
    for x,y in((10.55,4.5),(12.45,4.5),(8.5,1.55),(8.5,3.45)): put(tower(.95,4.4,win='lit',seed=8),x,y)
    lp=lampost(); 
    for x,y in((8.45,6.4),(11.6,5.4),(9.7,3.6),(13.7,3.6),(11.6,10.2),(9.9,16.4),(13.4,8.6)): put(lp,x,y); lamp(x,y,3.9,520)
    KW=[dict(w=3.5,d=2.4,hw=1.6,hr=1.6),dict(w=3.3,d=2.4,hw=1.8,hr=1.7,roof='gray'),dict(w=3.6,d=2.5,hw=1.9,hr=1.7,front='gable')]
    for k,(x,y) in enumerate(HS): put(lithouse(k,**KW[k%3]),x,y,0 if k%3 else -90,1.26); lamp(x-.05,y+.62,1.6,330)
    put(well(),8.45,8.75,0,1.1); put(cart(),15.4,9.9,20,1.15); put(barrels(),16.0,6.55,0,1.2); put(barrels(),8.1,14.55,40,1.2); put(cart(),12.2,12.6,70,1.2)
    for x,y,a in((13.5,3.9,0),(9.4,1.2,50)): put(barrels(),x,y,a,1.25)
    reeds()
