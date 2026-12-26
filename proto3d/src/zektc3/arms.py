"""腕と手：腕部詳細・手部詳細の px から"""
from lib import *
import tone
from skin import *
S=.0042;C0,S0=math.cos(math.radians(16)),math.sin(math.radians(16))
SH_O=V((-.955,-.01,4.945));SH_R=M.Rotation(math.radians(13.5),3,'Y');EL=V((-1.055,.03,4.02));RL=.955
def shp(u,y,h):return SH_O+SH_R@V((-u,0,h))+V((0,y,0))
def grow(L,k,c):return [(c[0]+(x-c[0])*k,c[1]+(y-c[1])*k) for x,y in L]
def armour(eagle):
    """今の肩アーマー（形はそのまま）"""
    F=(0,1,0);BK=(0,-1,0);BONE[0]='shoulder_R'
    sec=lambda k:[(-.30*k,.315*k),(.15*k,.365*k),(.315*k,.24*k),(.345*k,-.24*k),(.27*k,-.325*k),(-.27*k,-.35*k),(-.32*k,-.25*k),(-.32*k,.25*k)]
    sh=loft([[shp(u,y,h) for u,h in sec(k)] for y,k in((-.385,.83),(-.375,.86),(-.255,1),(.255,1),(.365,.86),(.375,.83))],'gray',bev=.022,seg=3)
    for g in(-1,1):
        for u,h in((-.205,.215),(.185,.245),(.235,-.185),(-.195,-.235)):rivet(sh,shp(u,0,h),(0,-g,0),.026,'gray2')
    line(sh,[shp(u,0,h) for u,h in sec(.80)],F,.006,closed=True);eagle(lambda u,v,h:shp(-u+.015,-.385-h,v+.015),.40);cap_(sh,shp(-.05,0,-.25),BK,.13,2,11)
    N=SH_R@V((1,0,0));line(sh,[shp(1,-.17,.235),shp(1,-.15,.12),shp(1,.13,.12),shp(1,.15,.235)],N);line(sh,[shp(1,-.22,-.14),shp(1,.22,-.14)],N,.014)
    for y in(-.15,.15):slot(sh,shp(1,y,-.06),shp(1,y,-.11),N,.010)
def upper(R=SH_R,E_=EL,g=-1,block=True):
    """肩の青い箱と上腕。u=外、x=横の図、y=高さ"""
    BONE[0]='arm_R';n0=len(PARTS);up=R@V((0,0,1));o=R@V((g,0,0))
    q=lambda u,x,y:E_+o*(u*S)+V((0,(x-837)*S,0))+up*((425-y)*S)
    q.inv=lambda p:((lambda d:((230-d.dot(o)/S,425-d.dot(up)/S),(837+d.y/S,425-d.dot(up)/S),(525+d.dot(o)/S,425-d.dot(up)/S)))(p-E_))
    F=V((0,1,0));BK=-F;OI=-o
    if block:
        O=[(-52,154),(46,150),(60,164),(63,258),(49,274),(-48,280),(-61,268),(-64,170)];c=(0,215)
        loft([[q(u,x,y) for u,y in grow(O,k,c)] for x,k in((764,.80),(767,.83),(780,1),(888,1),(901,.83),(904,.80))],'navy',bev=.012)
        hull([q(u,x,y) for u in(-46,46) for x in(792,880) for y in(270,293)],'gray2',bev=.010)
    lathe(q(0,837,300),q(0,837,275),[(0,34*S),(1,34*S)],'inner')
    def oc(y,k,c=12):return [q(p.x*k,837+p.y*k,y) for p in octo(-49,49,-50,51,0,.25)]
    b=loft([oc(287,.92),oc(293,.985),oc(345,.985),oc(361,.985)],'navy',bev=.010)
    W=[]
    for s in(-1,1):   # 両わきの板が下まで伸びて、関節をはさむ
        w=hull([q(s*u,x,y) for u,L in((29,((787,300),(787,360),(807,386),(815,391),(862,391),(869,388),(886,360),(886,300))),(44,((790,297),(790,360),(808,384),(816,388),(861,388),(867,385),(883,359),(883,297))),(49.5,((800,294),(800,357),(814,380),(858,380),(873,357),(873,294)))) for x,y in L],'navy',bev=.010);W.append(w)
        r=-o*s;X=lambda x,y:q(s*300,x,y)
        line([b,w],[X(844,288),X(845.5,326),X(830,341),X(831,389)],r,.012);line([b,w],[X(836,300),X(835,310),X(844,310)],r,.005);line([b,w],[X(833,347),X(840,347),X(840,351),X(833,351)],r,.005)
        hull([q(s*u,x,361) for u in(20,40) for x in(792,882)]+[q(s*u,x,375) for u in(26,34) for x in(805,870)],'inner',bev=0)
    for d,l in((F,(343,349)),(BK,(339,352))):
        line(b,[q(-20,0,280),q(-19,0,301),q(-17,0,304),q(17,0,304),q(19,0,301),q(20,0,280)],d,.009)
        for s in(-1,1):slot(b,q(s*24,0,l[0]),q(s*24,0,l[1]),d,.015)
        line(b,[q(-32,0,354),q(32,0,354)],d,.006)
    hull([q(u,x,y) for u in(-32,32) for x,y in((796,350),(878,350),(806,376),(866,376))],'inner',bev=0);tone.paint(PARTS[n0:],'arm',q.inv);return q
def elbow(E_,g,R,bone):
    """ひじ：2枚の板と、まん中のブロック"""
    BONE[0]=bone;up=R@V((0,0,1));o=R@V((g,0,0));q=lambda u,x,y:E_+o*(u*S)+V((0,(x-837)*S,0))+up*((425-y)*S)
    P=[(812,362),(800,378),(786,418),(790,440),(812,462),(846,466),(872,446),(893,404),(886,368),(864,358)]
    for s in(-1,1):
        hull([q(s*u,x,y) for u in(14.5,25.5) for x,y in P]+[q(s*20,x,y) for x,y in grow(P,1.02,(838,412))],'gun',bev=.008)
        e=hull([q(s*u,x,y) for u in(25,27.5) for x,y in grow(P,.88,(838,412))],'gray2',bev=.006)
        rivet(e,q(s*300,807,397),-o*s,.012);rivet(e,q(s*300,877,402),-o*s,.020)
    hull([q(u,x,y) for u in(-16,16) for x,y in((812,372),(800,420),(818,452),(868,440),(876,372))],'inner',bev=.004)
    for y0,y1,x0 in((364,391,800),(397,436,788),(438,462,790)):hull([q(u,x,y) for u in(-10.5,10.5) for x,y in((x0+3,y0),(x0,y0+3),(x0,y1-3),(x0+3,y1),(884-abs(y0-397)*.3,y0+3),(884-abs(y0-397)*.3,y1-3))],'gun',bev=.007)
def axes(E_,wr,out,g):
    d=(wr-E_).normalized();o=V(out);o=(o-d*o.dot(d)).normalized();f=d.cross(o);return d,o,(f if g>0 else -f)
def fore(E_,wr,out,g,bone):
    """前腕：前と内は平ら、外に盾の板と舌、後ろにひじ当て"""
    BONE[0]=bone;n0=len(PARTS);d,o,f=axes(E_,wr,out,g)
    vt=lambda x,y:((838-x)*C0-(y-425)*S0,-(x-838)*S0+(y-425)*C0)
    P=lambda u,v,t:E_+(o*u+f*v+d*t)*S
    def q(u,x,y):v,t=vt(x,y);return P(u,v,t)
    def inv(p):
        e=(p-E_)/S;u,v,t=e.dot(o),e.dot(f),e.dot(d);x=838-(v*C0+t*S0);y=425+t*C0-v*S0;return((226-u,425+t*1.02),(x,y),(531+u,425+t*1.02))
    # ひじの円盤
    for s in(-1,1):
        lathe(P(s*29,0,0),P(s*58,0,0),[(0,27*S),(.12,31*S),(.45,33*S),(.47,31.5*S),(.52,31.5*S),(.54,33*S),(.80,32.5*S),(1,28*S)],'gun',n=52,bev=.004)
        lathe(P(s*57,0,0),P(s*59.6,0,0),[(0,23.5*S),(.8,23.5*S),(1,22.5*S)],'gray2',n=44,bev=0);c=P(s*59.8,0,0);sweep([c+f*12*S-d*12*S,c-f*12*S+d*12*S] if 0 else [c-f*11*S-d*11*S,c+f*11*S+d*11*S],[o*s]*2,.030,.003,'dark',bev=0)
    def sec(t,u0,u1,v0,v1,cu,cv):return [P(u,v,t) for u,v in((-u0+cu,v1),(u1-cu,v1),(u1,v1-cv),(u1,v0+cv),(u1-cu,v0),(-u0+cu,v0),(-u0,v0+cv),(-u0,v1-cv))]
    m=loft([sec(46,55,55,-52,42,12,13),sec(55,55,55,-54,48,12,13),sec(80,55,55,-60,49,12,14),sec(109,55,55,-68,38,12,13),sec(166,52,52,-70,38,14,14)],'navy',bev=.010)
    for s in(-1,1):   # 関節をはさむ壁
        hull([P(s*u,v,t) for u,v,t in((29,40,14),(47,42,14),(30,46,50),(47,48,50),(55,36,30),(55,33,52),(29,34,20),(29,20,50),(55,18,50))],'navy',bev=.010)
        hull([P(s*u,v,t) for u,v,t in((29,-34,12),(46,-36,12),(29,-52,54),(45,-54,54),(55,-34,30),(55,-42,56),(29,-22,46),(55,-20,50))],'navy',bev=.010)
    ray=-f;X=lambda u,t:P(u,300,t)
    line(m,[X(-53,109),X(53,109)],ray,.004);line(m,[X(-50,81),X(50,81)],ray,.004)
    for s in(-1,1):
        slot(m,X(s*26,49),X(s*26,56),ray,.016);slot(m,X(s*32,87),X(s*27,98),ray,.018);slot(m,X(s*27,142),X(s*27,166),ray,.026);slot(m,X(s*27,143.5),X(s*27,166),ray,.016) if 0 else None
    # 外の板（円盤に沿ってくぼむ）
    A=[(839+36*math.cos(a),425+36*math.sin(a)) for a in [math.radians(t) for t in(2,24,46,68,90,112,134)]]
    O=A+[(802,455),(792,490),(805,522),(847,536),(878,517),(898,444),(889,427)];c=(845,482)
    def ins(k):return [(x,y) if i<7 else (c[0]+(x-c[0])*k,c[1]+(y-c[1])*k) for i,(x,y) in enumerate(O)]
    pl=loft([[q(u,x,y) for x,y in L] for u,L in((52,O),(74,O),(82,ins(.84)))],'navy',bev=.009,out=None);I=-o
    for a,b in(((808,491),(816,487.5)),((878,446),(886,443)),((861,500),(865,508))):slot(pl,q(300,*a),q(300,*b),I,.020)
    line(pl,[q(300,817,513),q(300,821,498),q(300,849,504),q(300,846,524)],I,.006)
    tg=hull([q(u,x,y) for u,L in((54,((813,514),(848,522),(828,600),(817,611),(787,602),(789,592))),(74,((813,514),(848,522),(828,600),(817,610),(787,602),(789,592))),(81,((818,518),(843,524),(823,596),(796,589)))) for x,y in L],'navy',bev=.010)
    line(tg,[q(300,800,594),q(300,808,565),q(300,824,570),q(300,817,598)],I,.009)
    # 内の板はうすく
    ip=hull([q(-u,x,y) for u,k in((53,1),(60,.95),(62.5,.86)) for x,y in grow([(806,462),(794,490),(806,520),(846,532),(874,514),(888,462),(874,452),(838,466)],k,(840,490))],'navy',bev=.008)
    # 後ろのひじ当て
    eg=hull([q(s*u,x,y) for s in(-1,1) for u,L in((44,((893,424),(910,410),(915,450),(900,517),(876,548),(858,520),(876,442))),(34,((900,408),(910,403),(926,412),(928.5,447),(911,522),(878,554)))) for x,y in L],'navy',bev=.012,seg=3)
    r=f
    for s in(-1,1):
        for (u0,t0),(u1,t1) in(((28,22),(20,32)),((21,72),(28,82))):slot(eg,P(s*u0,-300,t0),P(s*u1,-300,t1),r,.016)
        slot(m,P(s*24,-300,128),P(s*24,-300,140),r,.026);slot(m,P(s*26,-300,155),P(s*26,-300,168),r,.026)
    line(eg,[P(-36,-300,92),P(36,-300,92)],r,.004)
    # 手首の太い輪
    cu=loft([sec(167,54,54,-70,39,16,16),sec(173,58,58,-75,44,16,16),sec(209,58,58,-73,43,16,16),sec(217,54,54,-68,38,16,16)],'navy',bev=.010)
    line(cu,[q(300,752,574),q(300,785,585),q(300,784,605),q(300,817,615),q(300,832,598),q(300,862,607)],I,.013)
    slot(cu,q(300,757,620),q(300,766,616),I,.018);slot(cu,q(300,830,636),q(300,835,644),I,.018)
    for s in(-1,1):
        slot(cu,X(s*38,178),X(s*31,184),ray,.015);slot(cu,X(s*32,207),X(s*39,201),ray,.015);slot(cu,P(s*37,-300,206),P(s*31,-300,200),r,.015)
    hull(sec(210,46,46,-60,31,14,14)+sec(217.6,46,46,-60,31,14,14),'dark',bev=0);lathe(P(0,-15,205),P(0,-15,232),[(0,40*S),(.7,40*S),(.72,38*S),(1,37*S),(1,28*S),(.8,27*S)],'gun',n=44)
    tone.paint(PARTS[n0:],'arm',inv);return P
# ---- 手
HS=.0031;KN=((50,120,-9),(12,124,-8),(-28,120,-9),(-58,111,-11));LN=((45,42,38),(48,44,42),(45,42,37),(38,34,32));WD=(13.5,14,13,11);SP=(4,0,-3,-9)
SHAPE={'open':(((22,30,22),(26,34,24),(30,38,26),(36,42,28)),((80,72,-38),(94,112,-52),(98,150,-62))),
 'grip':(((84,32,64),(84,32,64),(84,32,64),(82,34,62)),((70,42,-48),(66,50,-92),(44,72,-121))),
 'gun':(((38,34,20),(84,34,62),(84,34,62),(82,36,60)),((72,44,-44),(74,62,-86),(58,92,-112)))}
def hand(Gc,W,U,B,shape,bone,cuffd=None,axis=(85,-57)):
    """Gc=にぎる棒の中心、W=親指の側、U=指先の向き、B=手の甲"""
    BONE[0]=bone;n0=len(PARTS);W,U,B=[V(q).normalized() for q in(W,U,B)];U=(U-W*U.dot(W)).normalized();B=(B-W*B.dot(W)-U*B.dot(U)).normalized()
    O=V(Gc)-(U*axis[0]+B*axis[1])*HS;P=lambda w,u,b:O+(W*w+U*u+B*b)*HS;H=lambda L,m='navy',bev=.008,**k:hull([P(*p) for p in L],m,bev=bev,**k)
    H([(w,u,b) for w,u in((62,122),(-66,114),(60,40),(44,6),(-42,6),(-60,40)) for b in(6,-18)],'inner',.006)
    for w0,w1,u0,u1 in((32,64,92,117),(-7,30,96,120),(-46,-9,92,117),(-70,-48,86,108)):H([(w,u,b) for w,u in((w0,u1),(w1,u1),(w0,u0),(w1,u0)) for b in(-14,-26)],'gray2',.005)
    H([(w,u,b) for w,u in((62,78),(44,86),(18,64),(12,40),(14,12),(40,8),(62,30)) for b in(-14,-30)],'gray2',.007);H([(w,u,b) for w,u in((-20,74),(-62,78),(-66,60),(-56,14),(-16,12),(-10,50)) for b in(-14,-28)],'gray2',.007);H([(w,u,b) for w,u in((24,90),(-14,86),(0,56),(10,56)) for b in(-14,-26)],'gray2',.005)
    # 手の甲：1枚の青い板
    OL=[(66,112),(60,120),(10,125),(-30,122),(-62,112),(-70,104),(-70,72),(-58,8),(-52,2),(-28,2),(-20,16),(28,16),(34,2),(50,2),(56,8),(69,72),(70,104)]
    rg=lambda k,b:[P(-1+(w+1)*k,62+(u-62)*k,b) for w,u in OL]
    bk=loft([rg(1,2),rg(1,18),rg(.90,27)],'navy',bev=.007,ang=20,smooth=30)
    for (w,u) in((50,96),(12,100),(-27,96),(-57,90)):H([(w+a,u+c,b) for a,c in((-8,13),(8,13),(-6,-12),(6,-12)) for b in(20,30)],'navy',.005)
    for g in(-1,1):slot(bk,P(g*48,64,300),P(g*34,55,300),-B,.013);rivet(bk,P(g*42,16,300),-B,.017)
    H([(w,u,b) for w,u in((26,20),(-18,20),(26,2),(-18,2)) for b in(0,20)],'gray2',.005)
    lathe(P(0,14,-4),P(0,-14,-4),[(0,36*HS),(.2,40*HS),(.45,40*HS),(.48,37*HS),(.55,37*HS),(.58,40*HS),(.9,40*HS),(1,36*HS)],'gun',n=36,bev=.003)
    def seg(a,d,up,L,w,last=False):
        s=d.cross(up).normalized();q=lambda x,y,z:a+(s*x+d*y+up*z)*HS
        lathe(a-s*w*.86*HS,a+s*w*.86*HS,[(0,6.5*HS),(.10,8.2*HS),(.28,8.2*HS),(.31,7*HS),(.69,7*HS),(.72,8.2*HS),(.90,8.2*HS),(1,6.5*HS)],'gun',n=18,bev=0,smooth=40)
        if last:hull([q(x*w,y,z) for x in(-1,1) for y,z in((7,-6),(8,7),(L*.6,7),(L*.6,-7))]+[q(x*w*.68,y,z) for x in(-1,1) for y,z in((8,11),(L*.6,11),(L*.9,7),(L*.9,-6))]+[q(x*w*.3,L*1.02,z) for x in(-1,1) for z in(-3,3)],'navy',bev=.007)
        else:
            hull([q(x*w,y,z) for x in(-1,1) for y,z in((7,-5),(7,7),(L-7,-5),(L-7,7))]+[q(x*w*.68,y,z) for x in(-1,1) for y,z in((7,11.5),(L-7,11.5))],'navy',bev=.007);hull([q(x*w*.80,y,z) for x in(-1,1) for y,z in((8,-4),(L-8,-4),(10,-11),(L-10,-11))],'gray2',bev=.004)
        hull([q(x*w*.5,y,z) for x in(-1,1) for y in(0,L*(.6 if last else 1)) for z in(-5,5)],'inner',bev=0);return a+d*L*HS
    fi,th=SHAPE[shape]
    for k,l,w,sp,cv in zip(KN,LN,WD,SP,fi):
        a=P(*k);t=0;sp=math.radians(sp if shape=='open' else 0)
        for i,(L,c) in enumerate(zip(l,cv)):t+=math.radians(c);u_=(U*math.cos(sp)+W*math.sin(sp)).normalized();d=u_*math.cos(t)-B*math.sin(t);up=u_*math.sin(t)+B*math.cos(t);a=seg(a,d,up,L,w,i==2)
    A,J1,J2,TP=[P(*q) for q in((48,16,-18),)+th];d=(J1-A).normalized();up=W*.8+B*.3;up=(up-d*up.dot(d)).normalized();s=d.cross(up).normalized();L=(J1-A).length/HS;q=lambda x,y,z:A+(s*x+d*y+up*z)*HS
    hull([q(x*w,y,z) for x in(-1,1) for w,y,z in((14,-8,0),(17,10,-8),(16,L-6,-7),(11,-6,12),(13,10,17),(12,L-7,13))],'navy',bev=.008)
    for a,b,last in((J1,J2,False),(J2,TP,True)):d=(b-a).normalized();u2=(up-d*up.dot(d)).normalized();seg(a,d,u2,(b-a).length/HS,14.5,last)
    tone.paint(PARTS[n0:],'hand',lambda p:((225,300),(840,300),(540,300)));return O,U
def cuff(p,d,fw,bone):
    """手のほうの手首の輪"""
    BONE[0]=bone;d=V(d).normalized();fw=V(fw);fw=(fw-d*fw.dot(d)).normalized();s=d.cross(fw)
    R=lambda k,u:[p+(s*x*k+fw*y*k-d*u)*HS for x,y in((-38,-44),(38,-44),(56,-28),(56,28),(38,44),(-38,44),(-56,28),(-56,-28))]
    c=loft([R(.92,8),R(.99,14),R(1.03,46),R(1.0,50)],'navy',bev=.008);lathe(p-d*12*HS,p-d*2*HS,[(0,38*HS),(1,38*HS)],'dark',n=30,bev=0)
    for g in(-1,1):
        for x in(-24,24):rivet(c,p+s*x*HS-d*26*HS+fw*g*2,-fw*g,.015)
def build_local():
    q=upper(M.Identity(3),V((0,0,(427-425)*S)));E_=V((0,0,(427-425)*S));elbow(E_,-1,M.Identity(3),'arm_R')
    d=V((0,-S0,-C0));fore(E_,E_+d,(-1,0,0),-1,'fore_R')
