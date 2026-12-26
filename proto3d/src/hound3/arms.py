"""腕：腕部単体詳細の px から。左腕の図（u=外へ、x=横の図・左が前、y=高さ）を両腕に使い、右はドリル、左は手と機銃"""
from lib import *
import tone
from skin import *
import hand as HN
S=.0126;SC=(843,165);SH=V((1.055,.02,4.84));EL=SH+V((.055,.055,-(235-165)*S));K=.0049
F=(0,1,0);BK=(0,-1,0);TAU=2*math.pi;CXO={'L':{0:.06,1:-.02,2:0,3:0},'R':{0:-.0,1:.0,2:0,3:0}}
def tube(P,r,m='pipe',k=5,n=14,rib=0):return hose([V(p) for p in P],r,m,n=n,k=k,rib=rib)
def shoulder(g):
    """肩の箱と上腕。g=+1 が機体の左"""
    BONE[0]='arm_L' if g>0 else 'arm_R';n0=len(PARTS)
    sh=lambda y:max(0,(y-190)/45)     # 下へいくほど外・後ろへずれる
    q=lambda u,x,y:SH+V((g*(u*S+sh(y)*.055),(x-843)*S+sh(y)*(.055-.063),(165-y)*S))
    q.inv=lambda p:((257+(p.x-SH.x*g)*g/S,165-(p.z-SH.z)/S),(843+(p.y-SH.y)/S,165-(p.z-SH.z)/S),(511-(p.x-SH.x*g)*g/S,165-(p.z-SH.z)/S))
    SHx=SH.x;off=V(((g-1)*SHx,0,0));q0=q;q=lambda u,x,y:q0(u,x,y)+off
    q.inv=q0.inv
    E=lambda us,L,m,**k:hull([q(u,x,y) for u in us for x,y in L],m,**k);o=(-g,0,0)
    lathe(q(-46,843,165),q(-20,843,165),[(0,17*S),(.42,17*S),(.44,24*S),(.80,24*S),(.82,21*S),(1,21*S)],'met',n=52);[lathe(q(-35.3,843+20.6*math.cos(t),165+20.6*math.sin(t)),q(-34.6,843+20.6*math.cos(t),165+20.6*math.sin(t)),[(0,.02),(1,.018)],'met2',n=8,bev=0) for t in ()]
    b=hull([q(u,843+s*x,y) for s in(-1,1) for u,x,y in((-20,24,139),(-21,27,146),(-21,27,176),(-18,24,181),(6,22,134),(19,20,138),(24,24,148),(25,25,174),(15,25,181),(-10,22,136))],'yel',bev=.014,seg=3)
    for s in(-1,1):   # 前後の垂れ
        hull([q(u,843+s*x,y) for x in(20.5,28) for u,y in((13,180),(25,171),(27,177),(32,190),(24,197.5),(13,183))],'yel',bev=.008)
        rivet(b,q(18,843,146),(0,-s,0),.030)
    E((22,27),((822,176),(864,176),(866,186),(820,186)),'met2',bev=.006)
    tab=hull([q(u,x,y) for u,x,y in((22,826,178),(22,860,178),(28,827,178),(28,859,178),(24,828,191),(24,858,191),(29,829,190),(29,857,190))],'yel',bev=.008)
    # 外側の×の板
    pl=E((24,27.2),((827,144),(855,144),(858,147),(858,168),(855,171),(827,171),(824,168),(824,147)),'met',bev=.006);fr=[q(27.3,x,y) for x,y in((828,148),(854,148),(854,167),(828,167))];sweep(fr,[V((g,0,0))]*4,.020,.012,'pipe',closed=True,bev=.002)
    for a,c in(((830,150),(852,165)),((852,150),(830,165))):sweep([q(27.2,*a),q(27.2,*c)],[V((g,0,0))]*2,.022,.012,'pipe',bev=.002)
    tube([q(9,821,140),q(11,821,130),q(13.5,823,124),q(14.5,828,122),q(14.5,858,122),q(13.5,863,124),q(11,865,130),q(9,865,140)],3.0*S)
    if g>0:   # しましま（前と後ろ）
        for d,y0 in((F,0),(BK,0)):
            for a,c in(((-17,164),(-3,146)),((-10,177),(16,146)),((6,177),(24,157))):draw(b,[q(a[0],843,a[1]),q(c[0],843,c[1])],d,.085,.0022,'met2',step=.02,bev=0)
            line(b,[q(-19,843,144.5),q(20,843,144.5)],d,.005)
    else:
        p=q(-3,816,154);lathe(p+V((0,.03,0)),p-V((0,.030,0)),[(0,.085),(.6,.085),(1,.072),(1,.055),(.7,.052)],'met',n=32,bev=0);lathe(p,p-V((0,.012,0)),[(0,.052),(1,.052)],'met2',n=28,bev=0)
        tube([q(8,828,136),q(18,826,137),q(27,826,139),q(31,827,146),q(31,828,166),q(28,828,172)],2.2*S)
        for a,c in(((-12,170),(-7,166)),((8,176),(12,168))):line(b,[q(a[0],843,a[1]),q(c[0],843,c[1])],F,.010)
    # 二の腕
    lathe(q(0,822,182),q(0,864,182),[(0,12*S),(.03,13*S),(.97,13*S),(1,12*S)],'met2',n=36)
    for s in(-1,1):hull([q(s*u,x,y) for u,L in((8.5,((829,192),(863,192),(864,212),(857,226),(838,226),(830,213))),(15.5,((830,194),(862,194),(862,211),(856,223),(839,223),(832,212)))) for x,y in L],'yel',bev=.010)
    E((-9,9),((829,190),(864,190),(863,214),(856,224),(838,224),(831,214)),'met2',bev=.010);E((-7,7),((826.5,196),(832,195),(834,216),(829,214)),'met',bev=.006)
    lathe(q(0,860,192),q(0,863,222),[(0,6*S),(.3,6*S),(.32,5*S),(.6,5*S),(.62,6*S),(1,5.5*S)],'pipe',n=24);[rivet(PARTS[-2],q(a,843,y),F,.012) for a in(-5,5) for y in(200,212)]
    a_=EL if g>0 else V((-EL.x,EL.y,EL.z))
    for s in(-1,1):hull([q(s*u,x,y) for u in(4,8) for x,y in((840,218),(858,218),(860,236),(850,246),(838,236))],'met',bev=.006)
    tone.paint(PARTS[n0:],'arm',q.inv);return q
def axes(d,g):
    d=V(d).normalized();o=V((g,0,0));o=(o-d*o.dot(d)).normalized();f=d.cross(o);return d,o,(f if f.y<0 else -f)
DR=V((-.24,-.42,-1)).normalized();DL=V((.23,-.25,-1)).normalized()
def elbow(P,g):
    for s in(-1,1):lathe(P(s*9,0,0),P(s*18.5,0,0),[(0,14*S),(.1,15*S),(.8,15*S),(1,13*S)],'met',n=40);lathe(P(s*18,0,0),P(s*19.3,0,0),[(0,9.5*S),(1,8.5*S)],'pipe',n=32,bev=0)
    lathe(P(-5,0,0),P(5,0,0),[(0,12*S),(1,12*S)],'met',n=32)
    for s in(-1,1):hull([P(s*u,v,t) for u in(5,9) for v,t in((-9,-6),(9,-6),(10,14),(-10,14))],'met2',bev=.006)
def outer(P,red=True):
    """外側の細いシリンダーと赤い箱"""
    hull([P(u,v,t) for u,v,t in((17,-14,8),(17,14,8),(26,-12,10),(26,12,10),(17,-14,16),(17,14,16),(27,-10,16),(27,10,16),(20,-10,5),(20,10,5))],'yel',bev=.008)
    hull([P(u,v,t) for u in(17,21) for v,t in((-15,12),(15,12),(14,60),(-14,60))],'yel',bev=.008)
    for v in(-5.5,5.5):lathe(P(25,v,12),P(25,v,46),[(0,3.2*S),(.12,3.2*S),(.14,2.4*S),(.9,2.4*S)],'pipe',n=16,bev=0)
    lathe(P(24.5,0,14),P(24.5,0,46),[(0,3.4*S),(1,3.4*S)],'met',n=16,bev=0)
    hull([P(u,v,t) for u,v,t in((20,-9,42),(20,9,42),(29,-8,43),(29,8,43),(20,-9,58),(20,9,58),(31,-8,48),(31,8,48),(30,-7,57),(30,7,57))],'redp',bev=.010)
    hull([P(u,v,t) for u in(29,32) for v,t in((-5,47),(5,47),(5,54),(-5,54))],'redp',bev=.006)
def back(P):hull([P(u,v,t) for u in(-9,9) for v,t in((-15,8),(-30,10),(-32,16),(-31,30),(-24,40),(-15,42))],'yel',bev=.010)
def foreL():
    BONE[0]='fore_L';n0=len(PARTS);d,o,f=axes(DL,1);P=lambda u,v,t:EL+(o*u+f*v+d*t)*S
    inv=lambda p:((lambda e:((264+e.dot(o),235+e.dot(d)),(848-e.dot(f)*.97-e.dot(d)*.26,235+e.dot(d)*.96),(504-e.dot(o),235+e.dot(d))))((p-EL)/S))
    elbow(P,1);sec=lambda t,u,v,c=.28:[P(p.x,p.y,t) for p in octo(-u,u,-v,v,0,c)]
    m=loft([sec(12,17,17),sec(18,19,19),sec(36,17.5,19),sec(60,15.5,18)],'yel',bev=.010)
    for s in(-1,1):hull([P(s*u,v,t) for u in(9.5,18) for v,t in((-13,6),(13,6),(15,20),(-15,20))],'yel',bev=.008)
    hull([P(u,v,t) for u,t in((-9,16),(9,16),(10,26),(-10,26)) for v in(15,21.5)],'yel',bev=.006);p1=PARTS[-1]
    r=-f
    for s in(-1,1):rivet(p1,P(s*7.5,99,24),r,.012);line(m,[P(s*11,99,28),P(s*9,99,34),P(s*9,99,48)],r,.006)
    line(m,[P(-5,99,34),P(5,99,34),P(5,99,48),P(-5,99,48)],r,.006,closed=True);hull([P(u,v,t) for u in(-3,3) for v in(17,20) for t in(37,43)],'met',bev=.005)
    hull([P(u,v,t) for u,t in((-9,49),(9,49),(10,59),(-10,59)) for v in(12,19.3)],'redp',bev=.006)
    line(m,[P(-10,-99,24),P(10,-99,24)],f,.006);sweep([P(u,-19.0,t) for u,t in((-4,42),(4,42),(4,54),(-4,54))],[-f]*4,.05,.01,'yel2',closed=True,bev=.002);hull([P(u,v,t) for u in(-3,3) for v in(-19.4,-17) for t in(43,53)],'met2',bev=0)
    hull([P(u,v,t) for u in(-9,9) for v,t in((-13,6),(-19.5,8),(-21,24),(-15,26))],'met',bev=.008)
    lathe(P(0,0,59),P(0,0,76),[(0,17*S),(.05,18*S),(.45,18*S),(.5,16.5*S),(.52,17*S),(.75,16.5*S),(.77,14.5*S),(1,13*S)],'redp',n=48);lathe(P(0,0,70),P(0,0,78),[(0,16*S),(.4,16*S),(.45,14*S),(1,13*S)],'met2',n=44)
    outer(P);back(P)
    tube([EL+V((.02,.16,.34)),EL+V((.03,.33,.26)),EL+V((.03,.40,.10)),P(0,-28,2),P(0,-25,12)],3.4*S,'rub')
    # 手（軽く曲げた開き手）。甲は外
    BONE[0]='hand_L';W=f;U=d;B=o;O=P(0,0,78+2)
    HN.hand(O+(d*85-B*57)*HN.HS,W,U,B,'rest','hand_L')
    # 機銃（外の前がわに、前腕と平行）
    BONE[0]='gun';G=lambda u,v,t:P(34+u,12+v,t);n1=len(PARTS)
    hull([G(u,v,t) for u in(-9,9.5) for v,t in((-8,20),(8,20),(9,24),(9,42),(8,46),(-8,46),(-9,42),(-9,24))],'met',bev=.010);b=PARTS[-1];hull([G(u,v,t) for u in(-14,-7) for v in(-6,6) for t in(24,42)],'met2',bev=.008)
    line(b,[G(-3,99,25),G(3,99,25),G(3,99,40),G(-3,99,40)],-f,.008,closed=True);line(b,[G(0,99,26),G(0,99,39)],-f,.020)
    lathe(G(0,0,6),G(0,0,21),[(0,4.5*S),(.3,4.5*S),(.35,6*S),(1,6*S)],'pipe',n=20);hull([G(u,v,t) for u in(5,9) for v in(-3,3) for t in(8,22)],'met2',bev=.006)
    rc=loft([[G(p.x,p.y,t) for p in octo(-u,u,-u,u,0,.25)] for t,u in((45,7.2),(47,7.8),(84,7.6),(87,7))],'met',bev=.006)
    for s in(-2.6,2.6):line(rc,[G(s,99,50),G(s,99,72)],-f,.007)
    hull([G(u,v,t) for u in(-2.4,2.4) for v in(6,9.2) for t in(74,83)],'met2',bev=.006)
    lathe(G(0,0,86),G(0,0,93),[(0,6*S),(.1,7*S),(.8,7*S),(1,6*S)],'pipe',n=32);lathe(G(0,0,92),G(0,0,130),[(0,6*S),(.74,6*S),(.75,7*S),(.80,7*S),(.81,6*S),(.88,6*S),(.89,7*S),(1,6.8*S),(1,5*S),(.93,4.6*S)],'pipe',n=36,bev=0,smooth=35);k=[G(4.6*math.cos(t),4.6*math.sin(t),127.5) for t in [TAU*i/24 for i in range(24)]];mesh(k,[tuple(range(24))],'dark',out=lambda p:d,bev=0)
    for i in range(5):
        for j in range(8):t=TAU*(j+.5*(i%2))/8;c=G(6.05*math.cos(t),6.05*math.sin(t),96+i*5.2);nn=(o*math.cos(t)+f*math.sin(t)).normalized();s_=d.cross(nn);mesh([c+(d*math.cos(a)*1.6+s_*math.sin(a)*1.0)*S+nn*.002 for a in [TAU*z/10 for z in range(10)]],[tuple(range(10))],'dark',out=lambda p,nn=nn:nn,bev=0)
    H=lambda t:P(33+16,8,t);lathe(H(30),H(105),[(0,3*S),(.02,6*S),(.06,7*S),(.36,7*S),(.37,7.4*S),(.42,7.4*S),(.43,5.6*S),(.70,5.6*S),(.71,6.6*S),(.86,6.6*S),(.87,7*S),(.90,7*S),(.91,3.6*S),(1,3.6*S)],'pipe',n=32,bev=0,smooth=30)
    for t in(38,58):hull([P(u,v,t+h) for u in(37,46) for v in(6,14) for h in(-2.5,2.5)],'met2',bev=.005)
    tube([EL+V((.16,.02,.22)),EL+V((.36,-.02,.20)),P(33,12,-6),G(0,0,8)],3.2*S,'rub')
    tone.paint(PARTS[n0:],'arm',inv)
def foreR():
    BONE[0]='fore_R';n0=len(PARTS);A=V((-EL.x,EL.y,EL.z));d,o,f=axes(DR,-1);P=lambda u,v,t:A+(o*u+f*v+d*t)*S
    t0=30;T=lambda x:(x-75)*K;AX=lambda x:A+d*(T(x)-.10);rad=lambda r:r*K
    inv=lambda p:((lambda e:((195-e.dot(o)*.83,562+e.dot(d)*.83),(840-e.dot(f)*.83,562+e.dot(d)*.83),(575+e.dot(o)*.83,562+e.dot(d)*.83)))((p-A)/S))
    elbow(P,-1);q=lambda u,v,x:A+o*u+f*v+d*(T(x)-.10);sec=lambda x,r,c=.29:[q(p.x,p.y,x) for p in octo(-r*K,r*K,-r*K,r*K,0,c)]
    m=loft([sec(112,42),sec(120,46),sec(255,46),sec(266,43)],'yel',bev=.010)
    for s in(-1,1):hull([P(s*u,v,t) for u in(9.5,18) for v,t in((-13,4),(13,4),(15,14),(-15,14))],'yel',bev=.008)
    # 四方のレール：両はしの箱とシリンダー
    for i,(a,b_) in enumerate(((o,f),(f,o),(-f,o),(-o,f))):
        R=lambda w,r,x:A+a*(r*K)+b_*(w*K)+d*(T(x)-.10);red=i==0
        if i==0:   # 外：長いシリンダー（腕の図の赤い箱）
            hull([R(w,r,x) for w in(-26,26) for r,x in((42,112),(68,120),(68,150),(42,156))],'yel',bev=.010);hull([R(w,r,x) for w in(-26,26) for r,x in((42,210),(66,212),(70,222),(70,250),(62,262),(42,262))],'redp',bev=.012);hull([R(w,r,x) for w in(-14,14) for r in(66,75) for x in(222,246)],'redp',bev=.008)
            for w in(-15,15):lathe(R(w,58,146),R(w,58,216),[(0,6*K),(1,6*K)],'pipe',n=16,bev=0)
            lathe(R(0,60,140),R(0,60,216),[(0,10*K),(.25,10*K),(.27,8*K),(.55,8*K),(.57,9.5*K),(1,9.5*K)],'met',n=20,bev=0)
        elif i<3:
            hull([R(w,r,x) for w in(-22,22) for r,x in((42,112),(56,114),(60,122),(60,150),(42,158))],'yel',bev=.010);hull([R(w,r,x) for w in(-22,22) for r,x in((42,216),(56,212),(60,222),(60,252),(42,262))],'met',bev=.010)
            lathe(R(0,52,145),R(0,52,220),[(0,9*K),(1,9*K)],'pipe',n=18,bev=0)
    r=-f
    back(P);tube([A+V((-.02,.16,.34)),A+V((-.03,.34,.24)),A+V((-.03,.40,.06)),P(0,-28,2),P(0,-25,12)],3.4*S,'rub')
    lathe(AX(262),AX(316),[(0,50*K),(.05,53*K),(.52,53*K),(.55,56*K),(.80,56*K),(.83,50*K),(1,46*K)],'met',n=56)
    hull([q(w*K,v*K,x) for w in(-14,14) for v in(50,59) for x in(236,276)],'pipe',bev=.008);hull([q(w*K,v*K,x) for w in(-13,13) for v in(50,58) for x in(284,302)],'met2',bev=.008)
    BONE[0]='drill';tone.paint(PARTS[n0:],'arm',inv);n1=len(PARTS)
    lathe(AX(314),AX(363),[(0,50*K),(.08,57*K),(.92,57*K),(1,50*K)],'met2',n=56)
    for i in range(16):
        t=TAU*i/16;e=o*math.cos(t)+f*math.sin(t);s_=o*-math.sin(t)+f*math.cos(t);hull([AX(x)+(e*r_+s_*w)*K for x,r_,w in((317,52,7.5),(317,52,-7.5),(361,50,7.5),(361,50,-7.5),(322,63,6),(322,63,-6),(355,63,6),(355,63,-6))],'pipe',bev=.004)
    cr=lambda x:(50*(1-((x-362)/203))**.95 if x<565 else 0);lathe(AX(360),AX(564),[(i/20,max(.002,cr(360+204*i/20.0+.0)*K if i<20 else .002)) for i in range(21)],'met',n=48,bev=0,smooth=60) if 0 else lathe(AX(360),AX(564),[(i/24,max(.004,50*(1-i/24)**.92*K)) for i in range(25)],'met',n=48,bev=0,smooth=60)
    N=260;tn=6.6;vs=[];fs=[]
    for i in range(N+1):
        u=i/N;x=366+186*u;b=50*max(.001,1-(x-360)/204)**.92;t=TAU*tn*(u**.86);e=o*math.cos(t)+f*math.sin(t);k=min(1,u*14,(1-u)*10);h=(4+7.5*(1-u)**.6)*k;w=(6.5-3.0*u)*(.4+.6*k)
        vs+=[AX(x-w)+e*(b*.94*K),AX(x+.6*w)+e*((b+h)*K),AX(x+1.35*w)+e*((b+h*.92)*K),AX(x+1.7*w)+e*(b*.86*K)]
    for i in range(N):
        for j in range(4):a,b=i*4+j,i*4+(j+1)%4;fs.append((a,b,b+4,a+4))
    mesh(vs,fs+[(0,1,2,3),(4*N+3,4*N+2,4*N+1,4*N)],'pipe',bev=0,smooth=35)
    tone.paint(PARTS[n1:],'arm',inv);return A+d*(T(316)-.10),d
def build_local(k):
    g=1 if k=='L' else -1;shoulder(g);foreL() if k=='L' else foreR()
    for p in PARTS:p.data.transform(M.Translation(V((-EL.x*g,-EL.y,-EL.z))))
