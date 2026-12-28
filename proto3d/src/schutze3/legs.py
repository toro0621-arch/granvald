"""脚：脚の資料の px。u=まん中から外へ（右脚で作って左へ写す）、x=右横の図（右が前）、y=高さ"""
from lib import *
import tone
S=.61*FS;q=lambda u,x,y:V((-u*S,-(x-497)*S,(702-y)*S))
HP_=(0,520,240);KN_=(0,497,390);AN_=(0,470,617)
def inv(p):y=702-p.z/S;return (209+p.x/S,y),(497-p.y/S,y),(843-p.x/S,y)
sy=lambda L,m='yel',**k:hull([q(g*u,x,y) for g in(-1,1) for u,x,y in L],m,**k)
one=lambda g,L,m='yel',**k:hull([q(g*u,x,y) for u,x,y in L],m,**k)
def R_(o,L,ray,r=.021,m='rivet'):riv(o,[q(*p) for p in L],ray,r,m)
def lat(g,c,prof,m,n=56,smooth=32):
    us=[u for u,_ in prof];lo,hi=min(us),max(us);return lathe(q(g*lo,*c),q(g*hi,*c),[((u-lo)/(hi-lo),r*S) for u,r in prof],m,n=n,bev=0,smooth=smooth)
def ring8(y,uo,xb,xf,cf,cb,db,df):
    Y=y if callable(y) else (lambda u,x:y);return [q(u,x,Y(u,x)) for u,x in((-cf,xf),(cf,xf),(uo,xf-df),(uo,xb+db),(cb,xb),(-cb,xb),(-uo,xb+db),(-uo,xf-df))]
def joint(c,r,w):
    """外を向いた、みぞつきの丸い軸"""
    for g in(-1,1):
        lat(g,c,[(w-34,r-4),(w-30,r-1),(w-14,r-1),(w-13,r-4),(w-10,r-4)],'met');lat(g,c,[(w-11,r-1),(w-8,r),(w-3,r),(w,r-2.5),(w,r-9),(w-3,r-10)],'met',64);lat(g,c,[(w-5,r-9.5),(w+1.5,r-9.5),(w+2.5,r-10.5),(w+2.5,r-12.5),(w+1,r-13),(w+1,.5)],'yel2',56)
        n=V((-g,0,0));p=q(g*(w+1.1),*c);d=V((0,.70,.72))*(r-14)*S;sweep([p+d,p-d],[n]*2,.022,.003,'dark',bev=0)
def thigh():
    BONE[0]='thigh_R';n0=len(PARTS)
    lat(1,(520,240),[(-50,46),(-46,52),(46,52),(50,46)],'met2',48)
    lo=lambda u,x:(338 if abs(u)<45 else 372 if x>510 else 357)
    T=loft([ring8(214,50,470,572,30,32,18,34),ring8(246,57,452,584,34,33,26,40),ring8(285,58,451,590,34,33,28,40),ring8(330,57,453,583,33,33,30,40),ring8(lo,52,460,574,31,32,20,38)],'yel',bev=.011,seg=3,ang=11)
    for g in(-1,1):
        r=(g,0,0);line([T],[q(g*900,x,y) for x,y in((482,262),(482,300),(504,316),(528,300),(528,262))],r,.010);line([T],[q(g*900,504,y) for y in(316,330,345,360)],r,.013)
        R_(T,[(g*900,x,y) for x,y in((494,342),(513,343))],r,.020);R_(T,[(g*22,1500,y) for y in(256,326)],F,.021);R_(T,[(g*48,1500,342)],F,.017)
        p=one(g,[(u,x,y) for u in(50,61) for x,y in((474,200),(539,200),(537,258),(507,270),(476,260))],'yel',bev=.010,seg=3);R_(p,[(g*900,x,y) for x,y in((480,248),(525,248))],r,.014)
    line([T],[q(u,-500,y) for u,y in((-15,334),(-15,317),(16,317),(16,334))],BK,.007)
    sy([(26,470,330),(26,560,330),(24,478,388),(24,520,388)],'met2',bev=.01)
    for g in(-1,1):one(g,[(u,x,y) for u in(14,22) for x,y in((464,344),(478,344),(464,440),(478,440))],'met',bev=.008)
    tone.paint(PARTS[n0:],'leg',inv);return n0
def shin():
    BONE[0]='shin_R';n0=len(PARTS);c=KN_[1:]
    joint(c,34.5,60);lat(1,c,[(-34,27),(34,27)],'met2',40);[lat(1,c,[(u,30),(u+6,30)],'met',44) for u in(-24,-10,4,18)];[sy([(u,x,y) for u in(7,) for x in(462,478) for y in(a,b)],'met2',bev=.006) for a,b in((346,356),(410,420))]
    # ひざ当て
    k=sy([(30,597,355),(30,572,350),(31,606,402),(30,583,457),(28,560,456),(46,578,372),(47,583,400),(46,545,392),(46,540,400),(42,566,446),(33,556,364),(30,552,448)],'yel',bev=.012,seg=3)
    for g in(-1,1):R_(k,[(g*20,1500,y) for y in(363,441)],F,.023)
    # すね：前のまん中と横に折れ目のある、すそ広がりの筒
    sy([(40,480,400),(40,556,400),(40,470,452),(40,560,452)],'met2',bev=.012)
    lo=lambda u,x:(574 if x>580 else 602 if x>520 else 605 if x>420 else 581);up=lambda u,x:(448 if abs(u)<40 and x<470 else 460 if abs(u)<40 else 414)
    T=loft([ring8(up,57,450,560,33,30,14,34),ring8(470,64,421,579,33,32,28,52),ring8(502,71,411,578,34,34,34,54),ring8(532,75,404,581,35,35,38,54),ring8(566,78,399,590,36,36,42,50),ring8(lo,78,411,590,36,34,34,50)],'yel',cap=False,solid=.055,bev=.011,seg=3,ang=8)
    sy([(44,440,452),(44,545,470),(50,428,520),(50,545,520),(52,430,585),(52,540,585),(40,440,640),(40,515,640)],'met2',bev=.01)
    for g in(-1,1):
        r=(g,0,0);one(g,[(u,x,y) for u in(66,79.5) for x,y in((497,586),(549,592),(521,621),(506,619))],'yel',bev=.010,seg=3)
        line([T],[q(g*900,x,y) for x,y in((493,424),(487,470),(481,530),(475,580))],r,.015)
        R_(T,[(g*900,x,y) for x,y in((481,435),(501,436),(531,428),(551,469),(486,571),(558,566),(465,568))],r,.021);R_(T,[(g*21,1500,467),(g*22,1500,560),(g*43,1500,466),(g*45,1500,562)],F,.021);R_(T,[(g*24,-500,466)],BK,.021)
        # ふくらはぎの横の小物入れ
        h=lambda x,y:max((p.x*-g/S for p in[(bvh(T).ray_cast(q(g*900,x,y),V((g,0,0)))[0] or q(g*60,x,y))]))
        A=[(446,472),(483,475),(478,533),(438,530)];p=hull([q(g*(h(x,y)+d),x,y) for x,y in A for d in(-8,5)],'yel',bev=.009,seg=3);A=[(436,530),(478,533),(477,542),(438,541),(433,537)];b=hull([q(g*(h(x,y)+d),x,y) for x,y in A for d in(-8,8)],'yel2',bev=.007);R_(b,[(g*900,x,536.5) for x in(445,468)],r,.012);R_(p,[(g*900,455,480)],r,.012)
    line([T],[q(u,-500,y) for u,y in((-26,578),(-25,558),(25,558),(26,578))],BK,.010)
    joint(AN_[1:],31,81);tone.paint(PARTS[n0:],'leg',inv);return n0
def foot():
    BONE[0]='foot_R';n0=len(PARTS);lat(1,AN_[1:],[(-52,25),(52,25)],'met2',40);[lat(1,AN_[1:],[(u,28),(u+7,28)],'met',40) for u in(-21,14)]
    sy([(46,430,640),(46,530,630),(52,430,690),(52,590,690)],'met2',bev=.012)
    sy([(42,424,614),(42,442,616),(47,418,640),(47,446,642)],'yel',bev=.010,seg=3)
    # かかと
    sy([(56,412,638),(56,440,640),(60,444,652),(62,466,660),(70,466,688),(68,462,699),(70,402,697),(72,395,684),(62,400,650)],'yel',bev=.014,seg=3)
    # 足の甲：2段
    a=sy([(30,562,595),(33,572,600),(50,522,640),(31,618,628),(48,606,634),(33,618,640),(50,600,652),(44,540,618)],'yel',bev=.013,seg=3);R_(a,[(g*22,1500,626) for g in(-1,1)],F,.013)
    sy([(38,600,640),(34,622,633),(38,640,642),(42,640,655),(42,600,655)],'yel2',bev=.010)
    # つま先
    t=sy([(60,520,645),(61,600,654),(62,614,647),(42,640,643),(40,614,645),(70,500,684),(68,504,701),(70,646,688),(56,660,692),(42,667,685),(42,660,696),(56,640,702),(66,600,702)],'yel',bev=.015,seg=3)
    for g in(-1,1):hull([q(g*u,x,y) for u in(18,31) for x,y in((640,683),(667.5,683),(664,703),(640,703))],'met2',bev=.006)
    sy([(58,404,699),(58,462,699),(58,404,702),(58,462,702)],'met2',bev=0);sy([(60,506,699),(60,636,699),(60,506,702),(60,636,702)],'met2',bev=0)
    tone.paint(PARTS[n0:],'leg',inv);return n0
def place(n0,piv,to,R):
    m=M.Translation(to)@R.to_4x4()@M.Translation(-piv)
    for p in PARTS[n0:]:p.data.transform(m)
Rx=lambda a:M.Rotation(math.radians(a),3,'X');Ry=lambda a:M.Rotation(math.radians(a),3,'Y');Rz=lambda a:M.Rotation(math.radians(a),3,'Z')
RT=Rz(-4)@Ry(8.2);RSH=Rz(-6)@Ry(8.6);RF=Rz(-8)
HP=Q(-52,535,420);KN=HP+RT@(q(*KN_)-q(*HP_));AN=KN+RSH@(q(*AN_)-q(*KN_));_dz=-(AN+RF@(q(0,497,702)-q(*AN_))).z
for _p in(HP,KN,AN):_p.z+=_dz
print('脚のずれ',_dz)
def leg():
    n=thigh();place(n,q(*HP_),HP,RT);n=shin();place(n,q(*KN_),KN,RSH);n=foot();place(n,q(*AN_),AN,RF)
def build():
    with both():leg()
