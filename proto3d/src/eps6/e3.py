# 第3話「末席の男爵」：東西に流れる川と、2か所の浅瀬。南に渡し場の村
SRC=["FFPPPPPPFF","FPPPPPPPPF","PPFPPPPFPP","PPPPPPPPPP","PPPPPPPPPP","PPPPPPPPPP","PFPPPPPPFP","PPPPPPPPPP","PPPPPPPPPP","FPPPPPPPPF","FFPPPPPPFF","FFPPPPPPFF"]
MG=up(SRC,5); REEDT='R'
def bank(x): return 10.2+.9*math.sin(x*.33+.6)+.5*math.sin(x*.13)+.6*math.sin(x*.21)*min(1,max(0,-x,x-24)/7)
def isriver(x,y): return abs(y-bank(x))<1.55
for y in range(NY):
    for x in range(NX):
        if isriver(x,y): MG[y][x]='S' if x in(7,8,15,16) else 'R'
        elif abs(y-bank(x))<2.6 and MG[y][x]=='F' and (x*7+y)%3: MG[y][x]='P'
rect('C',9,14,17,21); HS=[(9,17),(12,17),(14,18),(10,19),(13,20),(9,21),(12,22)]; cells_('H',*HS); cells_('C',(11,22),(10,22))
ROADS=[(.2,0,[(9,-30),(8.2,-4),(7.6,3),(7.5,9),(7.5,13),(9,15),(11,16.5),(11,24),(11.3,29),(10.5,50)]),(.15,0,[(7.5,6.5),(12,6),(15.5,7.5),(15.5,13.5),(13,15.4),(11,16.6)]),(.17,1,[(11,16.3),(11,22.4)]),(.12,1,[(8.9,18.02),(13.3,18.12)])]
HILLS=[(19.5,3,4,1.0),(3,4,3.6,1.0),(20,22,4,1.1),(-7,16,6,1.2),(30,6,6,1.3),(30,24,6,1.2),(-6,-2,6,1.3)]
WO=[(16,18,18,20),(3,4,16,19),(28,30,14,15),(34,36,17,19),(-5,-3,21,23),(5,7,32,33),(15,18,32,34),(27,29,-2,-1),(-9,-7,3,6),(39,41,22,25),(-12,-10,16,17)]
def outer(x,y):
    if isriver(x,y): return 'R'
    if abs(y-bank(x))<2.6: return 'P'
    f=far(x,y)
    if f: return f
    if any(a<=x<=b and c<=y<=e for a,b,c,e in WO): return 'P'
    return wood(x,y,.16,44)
def CLEAR(x,y): return MG[y][x]=='C' if 0<=x<NX and 0<=y<NY else False
def build():
    KW=[dict(w=3.5,d=2.4,hw=1.6,hr=1.6),dict(w=3.3,d=2.4,hw=1.8,hr=1.7,roof='gray'),dict(w=3.6,d=2.5,hw=1.9,hr=1.7,front='gable'),dict(w=3.4,d=2.3,hw=1.6,hr=1.5),dict(w=3.4,d=2.4,hw=1.6,hr=1.6,roof='gray'),dict(w=3.5,d=2.4,hw=1.7,hr=1.6),dict(w=3.3,d=2.4,hw=1.6,hr=1.5)]
    for k,((x,y),kw) in enumerate(zip(HS,KW)): put(house(seed=20+k,**kw),x,y,0 if k%3 else -90,1.26)
    put(well(),11.45,19.6,0,1.15); put(cart(),10.4,21.4,30,1.1); put(barrels(),12.9,19.0,10,1.1); put(cart(),8.6,14.4,80,1.1)
    for x,y,a,l in((8.45,17,90,5),(9,16.5,0,5),(14.5,18,90,5),(13,20.5,0,5),(8.45,21,90,5),(12,22.5,0,5)): put(fence(l),x,y,a)
    # 渡し：目印の杭と、川底の石
    st=stake(); 
    for x0 in(7.5,15.5):
        for s_ in(-1,1):
            for k in range(6): y=bank(x0)-2.0+k*.8; put(st,x0+s_*1.04,y,0,1.0,z=-.75 if abs(y-bank(x0))<1.5 else 0)
        for _ in range(90):
            x=x0+Z.uniform(-.98,.98); y=bank(x0)+Z.uniform(-1.7,1.7); X,Y=at(x,y); i,j=cellof(X,Y)
            if ty.get((round(i),round(j)))=='S': n=rock(X,Y,-1.05,Z.uniform(.15,.5)); rec('rock',Y,n)
    # 渡し舟と桟橋
    j_=Pk(); [j_.box('dr',(0,-c*.42,.1),(1.8,.38,.12)) for c in range(9)]; [j_.box('lg',(s_*.8,-c*1.6,-.4),(.2,.2,1.5)) for s_ in(-1,1) for c in range(3)]; put(j_,11.6,bank(11.6)+1.75,180,1.1,z=-.15); put(boat(),12.35,bank(12)+.7,25,1.3,z=-.95); put(boat(),4.3,bank(4)+.9,-15,1.3,z=-.95)
    # 封鎖の柵（男爵の兵が北岸に立てたもの）と旗
    ch_v=Pk()
    for c in range(7):
        for s_ in(-1,1): ch_v.box('lg',(-2.4+c*.8,0,.75),(.16,.16,2.1),rx(s_*.7))
    lbox(ch_v,'lg',(0,0,.8),(5.4,.18,.18))
    for x,y,a in((5.6,6.2,10),(10.2,6.6,-8),(13.6,6.4,6),(17.8,6.6,-10)): put(ch_v,x,y,a,1.1)
    for x,y in((6.3,6.0),(17.0,6.3)): put(flag(4.6),x,y,0,1.2)
    wheat([(x,y) for a,b,c,e in WO[:2] for x in range(a,b+1) for y in range(c,e+1) if MG[y][x]=='P'],WO[2:]); reeds()
