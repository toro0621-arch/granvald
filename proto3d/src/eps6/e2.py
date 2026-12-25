# 第2話「狼の巣」：山にはさまれた谷。北に丸太の砦、西に坑道
SRC=["MMMMPPMMMM","MMFMPPFMMM","MFPPPPPFMM","MMFPPPFFMM","MMMPPPMMMM","MMFPPPFMMM","MMMPPPMMMM","MFPPPPPFMM","MMPPPPPMMM","MFPPPPPFFM","MPPPPPPPFM","MMPPPPPPMM"]
MG=up(SRC,3)
rect('E',8,15,0,5); rect('X',7,16,6,6); rect('G',11,12,6,6); cells_('M',(7,0),(7,1),(7,2),(7,3),(7,4),(7,5),(16,0),(16,1),(16,2),(16,3),(16,4),(16,5)); rect('P',9,14,7,8)
cells_('M',(2,17),(3,17),(4,17),(2,18),(3,18),(4,18),(1,18),(1,19),(1,20)); cells_('K',(2,19),(3,19)); cells_('P',(2,20),(3,20),(4,19),(4,20),(5,19),(5,20),(2,21),(3,21),(4,21),(5,21))
ROADS=[(.2,0,[(11.5,5),(11.4,10),(11.0,14),(11.3,18),(11.0,22),(11.2,28),(11,48)]),(.14,0,[(11,20.6),(6,20.6),(3,20.4),(2.6,19)])]
YARDS=[(7.8,15.2,0,5.8,0)]
CX_=11.5
def side(x,y):       # 谷の中心からの離れぐあい（＋東、−西）
    return x-(CX_+.9*math.sin(y*.22))
def slope(x,y,k):       # 山肌：ふもとは岩、その上は森と草の斜面、ところどころに大きな峰
    n=nz_(x,y,.15,33)+.35*nz_(x,y,.4,12)
    if k<2.5 and n>-.35: return 'M'
    if n>.10: return 'M'
    return 'F' if nz_(x,y,.32,4)>-.22 else 'P'
def outer(x,y):
    d=side(x,y)
    if y<0: return slope(x,y,-y)
    w=6.5+max(0,y-27)*.45+1.8*nz_(x,y,.2,5)
    if abs(d)<w-1.6: return wood(x,y,.30)
    if abs(d)<w: return 'F'
    if d<0:       # 手前（西）は低い尾根から森の斜面へ下る。奥が見えるように
        return 'M' if d>-13+2*nz_(x,y,.3,2) else 'F' if nz_(x,y,.3,8)>-.35 else 'P'
    return slope(x,y,d-w)
def ground(x,y):
    d=side(x,y); inn=0<=x<NX and 0<=y<NY
    if y<0: return min(13,1.8-y*.8+1.5*nz_(x,y,.25,3))
    if d>0: return max(0,min(14,(d-8.5+1.2*nz_(x,y,.3,2))*.75))
    e=-d
    return max(0,min(1.8,(e-7.5)*.6)) if e<13 else max(-9,1.8-(e-13)*.9)
def cragk(x,y):
    d=side(x,y)
    n=max(0,nz_(x,y,.15,33)-.05)
    if y<0: return .7+3.0*n
    if d>0: return .7+(3.0*n if not(0<=x<NX and y<NY) else min(.6,max(0,d-6)*.07))
    if y>16: return .42
    return .55
def CLEAR(x,y): return 6<=y<=8 and 10<=x<=13
def NOTREE(a,g): return (1.3<a<5.4 and 18.35<g<21.6) or (7.6<a<15.6 and g<5.9)
def build():
    pa=palisade(seed=1); pb=palisade(seed=2); w=watch()
    for x in range(7,17):
        if x in(11,12): continue
        put(pa if x%2 else pb,x,6)
    for x in(10.45,12.55): put(w,x,6.05,0,1.0,k='house')
    ar=Pk(); 
    for s_ in(-1,1): ar.box('lg',(s_*4.6,0,2.6),(.42,.42,5.2))
    lbox(ar,'lg',(0,0,4.9),(10.6,.42,.46)); lbox(ar,'lg',(0,0,4.2),(9.6,.3,.3)); ar.box('fl',(0,-.3,4.2),(1.6,.08,1.5)); putbig(splitbox(ar),11.5,6.0)
    # 砦の中：天幕・見張り台・木箱
    t1=tent(); t2=tent(2.8,3.6,2.3)
    for x,y,a,t in((9.2,1.5,20,t2),(8.9,3.5,-60,t1),(14.5,1.3,-25,t2),(14.6,3.2,80,t1),(10.9,1.0,5,t2),(12.9,.9,-10,t1)): put(t,x,y,a,1.15)
    put(watch(5.4),15.3,5.0); br=barrels()
    for x,y,a in((9.4,5.2,0),(14.0,5.3,40),(8.4,5.0,70),(13.6,1.9,10),(10.1,2.1,60),(13.9,4.1,0)): put(br,x,y,a,1.25)
    fi=Pk(); [fi.box('lg',(0,0,.22),(1.5,.2,.2),M.Rotation(a,3,'Z')) for a in(0,1.05,2.1)]; [fi.box('fire',(Z.uniform(-.3,.3),Z.uniform(-.3,.3),.45),(.25,.25,.5),M.Rotation(Z.uniform(0,3),3,'Z')) for _ in range(5)]; X,Y=put(fi,11.4,2.6); SMOKE.append([round(X,2),round(Y,2),.4,.5])
    put(pile(3,.6),9.9,4.2,90,.62); put(flag(4.4),12.9,2.2,0,1.2); put(flag(3.8),10.0,5.5,0,1.1); put(cart(),12.6,4.6,35,1.2)
    for x,y in((10.2,3.1),(12.7,3.0),(11.0,3.7)): lg=Pk(); lg.box('lg',(0,0,.22),(1.9,.42,.42)); put(lg,x,y,30*x,1.0)
    # 坑道の入口：岩にはめた木の枠と、線路
    m=Pk(); m.box('dk',(0,.7,1.9),(3.6,1.2,3.8))
    for s_ in(-1,1): m.box('lg',(s_*2.05,0,2.1),(.5,.6,4.2),M.Rotation(s_*-.05,3,'Y')); m.box('lg',(s_*2.35,.5,1.9),(.4,.5,3.8))
    m.box('lg',(0,-.02,4.25),(5.3,.7,.6)); m.box('lg',(0,.3,4.7),(4.3,.6,.4)); m.box('wd',(0,-.35,3.7),(1.3,.1,.55)); put(m,2.5,18.62,0,1.35)
    rl=Pk()
    for c in range(16): rl.box('wd',(0,-c*.62,.05),(1.9,.24,.1))
    for s_ in(-1,1): lbox(rl,'ir',(s_*.62,-4.7,.14),(.10,9.8,.12),1)
    put(rl,2.5,18.8); ct=Pk(); ct.box('ir',(0,0,.85),(1.3,1.9,1.0)); ct.box('dk',(0,0,1.36),(1.1,1.7,.05)); [ct.box('wd',(sx*.62,sy*.6,.32),(.14,.5,.5)) for sx in(-1,1) for sy in(-1,1)]; [ct.box('st',(Z.uniform(-.4,.4),Z.uniform(-.7,.7),1.45),(.45,.4,.35),M.Rotation(Z.uniform(0,3),3,'Z')) for _ in range(8)]; put(ct,2.5,20.15)
    put(barrels(),4.35,19.6,20,1.3); put(cart(),4.4,21.3,30,1.2)
    for x,y,s in((3.4,18.7,1.5),(1.5,18.8,1.4),(1.2,19.3,1.2)): X,Y=at(x,y); n=rock(X,Y,gh(x,y)+(3.6 if y<18.5 else .3),s); rec('rock',Y,n)
    reeds()
