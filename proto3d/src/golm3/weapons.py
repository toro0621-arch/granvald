"""ハンマーと拡散砲：武装詳細の px から"""
from lib import *
import tone
from skin import *
TAU=2*math.pi;SHM=.0064;GX=662
def hammer(c,W,B):
    BONE[0]='hammer';n0=len(PARTS);S=SHM;W=W.normalized();B=(B-W*B.dot(W)).normalized();N=W.cross(B).normalized();N=N if N.z>0 else -N
    h=lambda w,x,y:c+(W*(GX-x)+N*(208-y)+B*w)*S
    H=lambda L,m='met',**k:hull([h(*p) for p in L],m,**k)
    def blk(y0,y1,w,x0,x1,ch,m,**k):return H([(s*(w-a),x,y) for s in(-1,1) for a,b,e in((0,0,ch),(ch,0,0),(0,ch,0)) for x in(x0+b+(ch if 0 else 0),x1-b) for y in(y0+e,y1-e)],m,**k)
    for s in(-1,1):
        y0,y1=(124,176) if s<0 else (240,292)
        b=blk(y0,y1,47,438,527,9,'met',bev=.012,seg=3)
        for g in(-1,1):
            for x in(455,510):
                for y in((142,165) if s<0 else (251,274)):p=h(g*47,x,y);lathe(p-B*g*.01,p+B*g*.022,[(0,4.6*S),(.6,4.6*S),(1,3*S)],'pipe',n=16,bev=0)
            for w in(-30,30):
                for y in((142,165) if s<0 else (251,274)):x=438 if g>0 else 527;p=h(w,x,y);lathe(p-W*g*.01,p+W*g*.022,[(0,4.6*S),(.6,4.6*S),(1,3*S)],'pipe',n=16,bev=0)
            line(b,[h(g*300,447,y0+9),h(g*300,518,y0+9),h(g*300,518,y1-3),h(g*300,447,y1-3)],-B*g,.006,closed=True)
    md=blk(172,244,39,445,521,6,'yel',bev=.010)
    for g in(-1,1):
        sp=H([(g*w,x,y) for w,x0,x1,y0,y1 in((38,463,503,190,226),(43,463,503,194,222),(43,467,499,190,226)) for x in(x0,x1) for y in(y0,y1)],'met',bev=.008)
        for x in(469,495):
            for y in(197,218):p=h(g*43,x,y);lathe(p-B*g*.005,p+B*g*.016,[(0,3.6*S),(.6,3.6*S),(1,2.2*S)],'pipe',n=14,bev=0)
        for a,b_ in(((466,177),(474,192)),((500,177),(492,192)),((474,224),(466,240)),((492,224),(500,240))):sweep([h(g*39.2,*a),h(g*39.2,*b_)],[B*g]*2,.045,.016,'met',bev=.003)
    lathe(h(0,447,208),h(0,430,208),[(0,21*S),(.45,21*S),(.5,18*S),(.62,18*S),(.68,14*S),(.95,13*S),(1,11*S)],'met',n=44,bev=0)
    lathe(h(0,519,208),h(0,536,208),[(0,21*S),(.15,21.5*S),(.85,21.5*S),(1,20*S)],'met',n=40,bev=0)
    lathe(h(0,534,208),h(0,573,208),[(0,16.5*S),(.92,16.5*S),(1,14.5*S)],'met',n=40,bev=0)
    for g in(-1,1):
        o=H([(g*w,x,y) for w in(14,18) for x in(536,562) for y in(203,213)],'met2',bev=.006);rivet(o,h(0,558,208),-B*g,.014)
        tb=[h(0,522,208+g*28),h(0,538,208+g*28),h(0,550,208+g*21),h(0,556,208+g*17)];hose(tb,3*S,'pipe',n=12,k=4,rib=0);lathe(h(0,552,208+g*15),h(0,555,208+g*21),[(0,5*S),(1,4*S)],'met',n=16,bev=0)
    lathe(h(0,570,208),h(0,745,208),[(0,11.8*S),(1,11.8*S)],'pipe',n=32,bev=0)
    for x in(630,741):lathe(h(0,x-6.5,208),h(0,x+6.5,208),[(0,14*S),(.12,15.2*S),(.88,15.2*S),(1,14*S)],'met',n=36,bev=0);[rivet(PARTS[-1],h(g*300 if 0 else 0,x,208),-B*g,.014) for g in(-1,1)]
    for i in range(8):x=748+i*12;lathe(h(0,x,208),h(0,x+12,208),[(0,11.2*S),(.10,12.6*S),(.88,12.9*S),(1,11.2*S)],'rub',n=30,bev=0)
    lathe(h(0,842,208),h(0,852,208),[(0,14.5*S),(1,14.5*S)],'met',n=36,bev=0);lathe(h(0,850,208),h(0,878,208),[(0,17*S),(.15,21*S),(.85,21*S),(1,17*S)],'met',n=8,bev=.010,smooth=20);lathe(h(0,876,208),h(0,885,208),[(0,15*S),(.7,15*S),(1,12*S)],'met',n=32,bev=0)
    tone.paint(PARTS[n0:],'weapon',lambda p:((210-(p-c).dot(B)/S,208-(p-c).dot(N)/S),(GX-(p-c).dot(W)/S,208-(p-c).dot(N)/S),(210-(p-c).dot(B)/S,208-(p-c).dot(N)/S)))
# ---- 拡散砲：発射の形で作る。x=横の図（左が前）、w=外（機体の左）へ
SC=.0112;CX=1.08;CZ=6.44;REAR=1.62
k_=lambda w,x,y:V((CX+w*SC,REAR+(x-368)*SC,CZ-(y-466)*SC))
PV=k_(0,283,497);PX=CX+50*SC+.02;BASE=V((PX,.86,4.98));LK=.92
def elbow(p,b,L=LK):
    d=p-b;d.x=0;D_=min(d.length,2*L*.999);n=V((0,d.z,-d.y)).normalized();n=n if n.y>0 else -n;return V((b.x,b.y,b.z))+d/2+n*math.sqrt(max(0,L*L-D_*D_/4))
def cannon():
    BONE[0]='cannon';n0=len(PARTS);k=k_;S=SC;f=V((0,-1,0))
    H=lambda L,m='yel',**kk:hull([k(*p) for p in L],m,**kk)
    sy=lambda L,m='yel',**kk:hull([k(g*w,x,y) for g in(-1,1) for w,x,y in L],m,**kk)
    b=sy([(20,197,427),(20,281,427),(35,196,440),(35,284,440),(36,196,494),(36,282,482),(30,196,505),(30,284,505),(26,299,452),(34,297,456),(34,297,480)],'yel',bev=.012,seg=3)
    fb=sy([(22,172,434),(22,200,434),(31,172,444),(31,200,444),(31,172,492),(31,200,492),(22,172,502),(22,200,502)],'yel',bev=.012)
    rb=sy([(20,288,437),(20,350,437),(28,288,445),(28,350,445),(28,288,484),(28,350,484),(20,288,493),(20,350,493),(20,357,446),(20,357,484)],'yel',bev=.012,seg=3)
    lathe(k(0,352,466),k(0,369,466),[(0,23*S),(.10,23*S),(.40,22*S),(.42,19*S),(.70,19*S),(.72,16.5*S),(1,16*S),(1,11*S),(.6,10*S)],'met',n=52,bev=0,smooth=35);c=k(0,363,466);mesh([c+V((math.cos(t),0,math.sin(t)))*11*S for t in [TAU*i/28 for i in range(28)]],[tuple(range(28))],'dark',out=lambda p:V((0,1,0)),bev=0)
    for y in(459,466,473):hull([k(w,x,y+h) for w in(-9,9) for h in(-1,1) for x in(362,366)],'met',bev=.002)
    # 上の放熱板と照準器
    v=sy([(17,297,429),(17,336,429),(20,291,438),(20,343,438)],'met',bev=.006);[hull([k(s*w,x+h,y) for s in(-1,1) for w in(12,) for h in(-1.5,1.5) for y in(428.2,430)],'dark',bev=0) for x in range(303,334,6)]
    sy([(11,214,420),(11,245,420),(11,214,430),(11,245,430)],'met2',bev=.005);s_=sy([(13,211,404),(13,232,404),(14,211,422),(14,240,414),(12,243,422),(10,235,402),(10,211,402)],'yel',bev=.008);sy([(15,200,402),(13,212,404),(15,204,423),(14,212,423)],'met',bev=.006);sy([(12,199.6,405),(12,202.5,419)],'dark',bev=0) if 0 else None
    lathe(k(0,212,413),k(0,199,413),[(0,9*S),(.8,9*S),(1,8*S)],'met2',n=28,bev=0);lathe(k(0,236,412),k(0,250,412),[(0,10*S),(.6,10*S),(.62,8*S),(1,7.5*S),(1,6*S)],'met',n=36,bev=0);lathe(k(0,246,412),k(0,250.5,412),[(0,6.2*S),(.7,5.8*S),(1,3.5*S)],'lensb',n=28,bev=0)
    # 砲身
    for w,y in((-22,444),(22,444),(-22,489),(22,489)):lathe(k(w,174,y),k(w,103,y),[(0,8.8*S),(.13,8.8*S),(.14,6.6*S),(.86,6.6*S),(.87,8.8*S),(1,8.8*S)],'pipe',n=28,bev=0,smooth=35)
    lathe(k(0,174,466.5),k(0,103,466.5),[(0,11.5*S),(.12,11.5*S),(.13,9.4*S),(.87,9.4*S),(.88,11.5*S),(1,11.5*S)],'pipe',n=36,bev=0,smooth=35)
    # 砲口：四すみの赤い板と、穴の開いた筒
    lathe(k(0,107,466.5),k(0,62,466.5),[(0,29*S),(.08,30*S),(.95,30*S),(1,29*S),(1,25*S),(.2,24*S)],'met',n=56,bev=0,smooth=35);c=k(0,97,466.5);mesh([c+V((math.cos(t),0,math.sin(t)))*25*S for t in [TAU*i/32 for i in range(32)]],[tuple(range(32))],'dark',out=lambda p:V((0,-1,0)),bev=0)
    for i in range(7):
        t=TAU*i/6;w,y=(math.cos(t)*14,math.sin(t)*14) if i<6 else (0,0);lathe(k(w,99,466.5+y),k(w,90,466.5+y),[(0,5.4*S),(1,5.4*S),(1,3.6*S),(.3,3.4*S)],'pipe',n=20,bev=0)
    for r,m in((RS_,(-1,0)) for RS_ in(0,1,2,3)):
        a=r*math.pi/2;c_,s=math.cos(a),math.sin(a)
        for x in(70,78,86,94):
            for h in(1,):p=k(c_*30.2,x,466.5+s*30.2);t=V((-s,0,-c_));nn=V((c_,0,-s));sweep([p-t*8*S,p+t*8*S],[nn]*2,3.4*S,.002,'dark',bev=0)
    for sw in(-1,1):
        for sy_ in(-1,1):
            z=lambda w,x,d:k(sw*w,x,466.5+sy_*d)
            for L in(((11,33),(31,33),(34,30),(11,26),(27,26)),((33,11),(33,31),(30,34),(26,11),(26,27))):
                hull([z(w,107,d) for w,d in L]+[z(w*1.20,57,d*1.20) for w,d in L]+[z(w*1.18,52,d*1.18) for w,d in L[2:]],'yel',bev=.010)
            for x in(69,):p=z(12+14,x,39);lathe(p+V((0,0,sy_*.02)),p-V((0,0,sy_*.012)),[(0,3.4*S),(1,3*S)],'pipe',n=14,bev=0);p=z(39,x,26);nn=V((sw,0,0));lathe(p-nn*.02,p+nn*.012,[(0,3.4*S),(1,3*S)],'pipe',n=14,bev=0)
    # 下の台と、弾の箱（外は弾が見える、内はふた付き）
    sy([(18,197,503),(18,292,503),(16,208,522),(16,276,522)],'met2',bev=.010)
    for g in(-1,1):
        u=lambda w,x,y:k(g*w,x,y)
        lathe(u(36,218,482),u(36,228,482),[(0,25*S),(.1,26*S),(.9,26*S),(1,25*S)],'met',n=44,bev=0);lathe(u(36,253,482),u(36,263,482),[(0,25*S),(.1,26*S),(.9,26*S),(1,25*S)],'met',n=44,bev=0)
        lathe(u(36,226,482),u(36,255,482),[(0,18*S),(1,18*S)] if g>0 else [(0,24*S),(1,24*S)],'dark' if g>0 else 'met',n=36,bev=0)
        if g>0:
            for i in range(11):t=math.radians(-100+18*i);c=u(36+21*math.cos(t),240,482+21*math.sin(t));lathe(c-V((0,11*S,0)),c+V((0,11*S,0)),[(0,2*S),(.25,3*S),(.8,3*S),(1,2.8*S)],'gold',n=12,bev=0)
        bx=hull([u(w,x,y) for w,x,y in((34,220,490),(62,220,490),(34,262,490),(62,262,490),(34,220,524),(62,220,518),(34,262,524),(62,262,518),(38,222,530),(56,222,530),(38,260,530),(56,260,530))],'met',bev=.010)
        r=V((-g,0,0));riv=lambda L,o=bx:[rivet(o,u(300,*p),r,.018) for p in L];riv(((226,494),(256,494),(226,518),(256,518)));line(bx,[u(300,229,490),u(300,232,498),u(300,250,498),u(300,253,490)],r,.006)
        pl=hull([u(w,x,y) for w in(33,38) for x in(182,202) for y in(460,477)],'met',bev=.006);[rivet(pl,u(300,x,y),r,.013) for x in(186,198) for y in(464,473)]
        [rivet(fb,u(300,176,y),r,.016) for y in(442,454,482)];[rivet(b,u(300,x,y),r,.018) for x,y in((289,448),(270,468),(289,468),(270,448))];[rivet(rb,u(300,x,y),r,.020) for x,y in((307,448),(346,450),(346,480))]
        line(b,[u(300,266,440),u(300,267,472),u(300,293,472)],r,.007);line(b,[u(300,212,440),u(300,212,503)],r,.007)
        lathe(u(26,322,466),u(33,322,466),[(0,11*S),(.4,11*S),(.5,9*S),(1,7.5*S)],'met',n=32,bev=0);P=[u(33,322,466),u(37,314,472),u(38,304,480),u(38,297,487)];hose(P,4.4*S,'rub',n=14,k=4,rib=0)
    [rivet(b,k(0,x,300),V((0,0,-1)),.02) for x in()]
    hose([k(-8,303,494),k(-8,312,503),k(-8,325,508),k(-8,338,504),k(-8,344,494),k(-8,342,488)],4*S,'met2',n=14,k=4,rib=0)
    # 腕につながる軸
    lathe(k(20,283,497),V((PX+.075,PV.y,PV.z)),[(0,13*S),(1,13*S)],'met2',n=32,bev=0)
    sideY=lambda p:466-(p.z-CZ)/SC
    tone.paint(PARTS[n0:],'weapon',lambda p:((min(238,235+0*p.x),440+(p.x-CX)/SC*.2),(368+(p.y-REAR)/SC,466-(p.z-CZ)/SC),(330,460-(p.z-CZ)/SC*.6)))
def bar(a,b,bone,r=.155):
    """両はしが丸い腕"""
    BONE[0]=bone;n0=len(PARTS);d=(b-a).normalized();s=V((0,-d.z,d.y));L=[]
    for c,sg in((a,-1),(b,1)):
        for i in range(13):t=math.radians(-90+15*i);L.append(c+(d*sg*math.cos(t)+s*math.sin(t))*r)
    hull([p+V((w,0,0)) for p in L for w in(-.065,.065)],'met',bev=.012,seg=3)
    m=(a+b)/2;l=(b-a).length/2-r*1.35
    for g in(-1,1):
        hull([m+d*x+s*y+V((g*w,0,0)) for x,y in((-l,.07),(l,.07),(l,-.07),(-l,-.07)) for w in(.05,.072)],'met2',bev=.008)
        for c in(a,b):e=V((g,0,0));lathe(c+e*.06,c+e*.105,[(0,.115),(.6,.115),(.75,.09),(1,.085)],'met',n=36,bev=0)
def mount():
    p=V((PX,PV.y,PV.z));e=elbow(p,BASE);off=V((.0,0,0))
    n0=len(PARTS);bar(BASE,e,'mt1');n1=len(PARTS)
    for o in PARTS[n0:n1]:o.data.transform(M.Translation(V((.15,0,0))))
    bar(e,p,'mt2')
    BONE[0]='mt1';lathe(e+V((-.07,0,0)),e+V((.22,0,0)),[(0,.10),(1,.10)],'met2',n=28,bev=0)
    BONE[0]='pack';lathe(V((.62,BASE.y,BASE.z)),V((PX+.22,BASE.y,BASE.z)),[(0,.20),(.10,.20),(.11,.155),(.55,.155),(.56,.18),(.70,.18),(.71,.12),(1,.12)],'met',n=36,bev=0,smooth=35)
    tone.paint(PARTS[n0:],'weapon',lambda p:((210,150),(300,520),(210,150)))
    return dict(base=tuple(BASE),elbow=tuple(e),pivot=tuple(p),L=LK)
