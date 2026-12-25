# 第4話「後方の狙撃手」：森にかこまれた平原。南の街道沿いに小さな補給基地
SRC=["FFPPPPPPFF","FPPPPPPPPF","FPPFPPPPPP","PPPPPPFPPP","FFPPPPPPPP","FFPPPPPPFF","FFPPPPPPFF","PPPPPPPPPP","FPPPPPPPPP","FPPPPPPPPF","FFPPPPPPFF","FFFPPPPFFF"]
MG=up(SRC,11); rect('P',9,15,19,26); rect('B',9,14,21,24)
X0=[(x,20) for x in(8,9,10,13,14,15)]+[(x,25) for x in(8,9,10,13,14,15)]+[(8,y) for y in(21,22,23,24)]+[(15,y) for y in(21,24)]
cells_('X',*X0); cells_('G',(11,20),(12,20),(11,25),(12,25)); cells_('D',(9,21),(10,21)); cells_('P',(15,22),(15,23),(16,22),(16,23))
ROADS=[(.2,0,[(12.5,-40),(11,-6),(11.3,2),(10.7,7),(11.4,12),(11.2,17),(11.5,20),(11.5,26),(11.2,31),(12,50)]),(.17,0,[(-40,14),(-8,17.6),(2,17.2),(7,17.5),(11.2,17.2)])]
YARDS=[(8.2,14.8,20.2,24.8,0),(14.5,16.2,22,23,0)]
HILLS=[(4,8,4.5,1.0),(19,5,4,1.0),(20,17,3.8,.9),(-8,8,6,1.3),(31,12,7,1.4),(30,-4,6,1.2),(-7,28,6,1.2)]
WO=[(27,30,18,21),(32,34,17,20),(16,19,31,34),(-6,-3,20,22),(-12,-9,21,24),(16,18,-8,-6)]
def outer(x,y):
    f=far(x,y)
    if f: return f
    if rdist(x,y,ROADS[0][2])<1.3 or rdist(x,y,ROADS[1][2])<1.3: return 'P'
    if any(a<=x<=b and c<=y<=e for a,b,c,e in WO): return 'P'
    return wood(x,y,.0 if x<0 or x>NX else .08,52)
def CLEAR(x,y): return MG[y][x] in 'BXG' if 0<=x<NX and 0<=y<NY else False
def build():
    L_=[palisade(seed=k,Hh=2.9) for k in(1,2,3)]
    for x,y in X0:
        a=0 if y in(20,25) else 90
        put(L_[(x+y)%3],x,y,a)
        if (x,y) in((8,20),(15,20),(8,25),(15,25)): put(L_[0],x+(.25 if x==8 else -.25),y+(.25 if y==20 else -.25),90,.5)
    for x,y in((10.55,20.1),(12.45,20.1),(10.55,25.1),(12.45,25.1)): put(Pk_post(),x,y)
    put(watch(6.4),14.35,20.75); put(watch(6.0),8.7,24.3)
    putbig(depot(9.2,4.3,2.6,2.3,'gray',seed=4),9.5,21.0,0,1.0)
    for x,y,a in((9.3,23.4,10),(9.4,24.3,-8),(13.6,24.2,85)): put(tent(2.8,3.6,2.3),x,y,a,1.15)
    pl=[pile(1,.8),pile(2,.8)]; put(pl[0],13.9,21.9,0,.95); put(pl[1],10.9,22.4,180,.6)
    for x,y,a in((12.9,21.4,0),(9.9,22.4,30),(14.3,23.6,60),(16.4,21.6,0)): put(barrels(),x,y,a,1.3)
    for x,y,a in((13.0,24.35,15),(16.6,23.6,-30),(12.6,18.3,75)): put(cart(),x,y,a,1.25)
    put(flag(5.4),12.6,21.0,0,1.25); put(well(),10.3,23.9,0,1.1)
    wheat([],WO); reeds()
def Pk_post():
    p=Pk(); p.box('lg',(0,0,2.4),(.5,.5,4.8)); p.box('lg',(0,0,4.95),(.66,.66,.3)); p.box('fl',(0,-.3,3.9),(.5,.06,1.0)); return p
