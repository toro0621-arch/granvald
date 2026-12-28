"""脚：脚の資料の px。u=まん中から外へ（右脚で作って左へ写す）、x=右横の図（右が前）、y=高さ"""
from lib import *
import tone
S=.616*FS
# 等身を上げるぶん、すねともものまっすぐな所だけを伸ばす（関節の丸や鋲は丸いまま）
_X=UP/.616/.9945;_kn=[(0,_X),(255,_X),(338,_X*.56),(462,_X*.56),(574,0),(720,0)]
def ex(y):
    for (a,p),(b,r) in zip(_kn,_kn[1:]):
        if y<=b:return p+(r-p)*max(0,y-a)/(b-a)
    return 0
def un(h):   # 高さから資料の y へ戻す
    lo,hi=-300,900
    for _ in range(26):
        m=(lo+hi)/2
        if 702-m+ex(m)>h:lo=m
        else:hi=m
    return m
q=lambda u,x,y:V((-u*S,-(x-497)*S,(702-y+ex(y))*S))
KN_=(0,497,410);AN_=(0,477,617);HP_=(0,522,249)
def inv(p):y=un(p.z/S);return (214+p.x/S,y),(497-p.y/S,y),(852-p.x/S,y)
sy=lambda L,m='yel',**k:hull([q(g*u,x,y) for g in(-1,1) for u,x,y in L],m,**k)
one=lambda g,L,m='yel',**k:hull([q(g*u,x,y) for u,x,y in L],m,**k)
def R_(o,L,ray,r=.021,m='rivet'):riv(o,[q(*p) for p in L],ray,r,m)
def lat(g,c,prof,m,n=56,smooth=32):
    us=[u for u,_ in prof];lo,hi=min(us),max(us);return lathe(q(g*lo,*c),q(g*hi,*c),[((u-lo)/(hi-lo),r*S) for u,r in prof],m,n=n,bev=0,smooth=smooth)
def ring8(y,uo,xb,xf,cf,cb,db,df):
    Y=y if callable(y) else (lambda u,x:y);return [q(u,x,Y(u,x)) for u,x in((-cf,xf),(cf,xf),(uo,xf-df),(uo,xb+db),(cb,xb),(-cb,xb),(-uo,xb+db),(-uo,xf-df))]
def ringR(y,uo,xb,xf,cf,cb,db,df):
    """すね用：前は面取り、うしろは丸い（8面図の斜め後ろ）"""
    Y=y if callable(y) else (lambda u,x:y);R=[(-cf,xf),(cf,xf),(uo,xf-df)];p0,c,p2=(uo,xb+db*1.45),(uo*.88,xb+db*.24),(cb*.5,xb);B=[tuple(p0[i]*(1-t)**2+2*c[i]*t*(1-t)+p2[i]*t*t for i in(0,1)) for t in [k/6 for k in range(7)]]
    return [q(u,x,Y(u,x)) for u,x in R+B+[(-u,x) for u,x in B[::-1]]+[(-uo,xf-df)]]
def joint(c,r,w,m1='gold',m2='yel'):
    for g in(-1,1):
        lat(g,c,[(w-34,r-4),(w-30,r-1),(w-14,r-1),(w-13,r-3),(w-10,r-3)],'met');lat(g,c,[(w-12,r-1),(w-9,r),(w-3,r),(w,r-3),(w,r-8),(w-3,r-9)],m1,64);lat(g,c,[(w-5,r-9),(w-4,r-9.5),(w-4,r-11),(w-6,r-12)],'met2');lat(g,c,[(w-5,r-11),(w-1,r-11),(w+.5,r-13),(w+.5,.5)],m2,56)
        n=V((-g,0,0));p=q(g*(w+.6),*c);d=V((0,.62,.78))*(r-13)*S;sweep([p+d,p-d],[n]*2,.018,.003,'dark',bev=0)
def thigh():
    BONE[0]='thigh_R';n0=len(PARTS)
    lo=lambda u,x:374 if abs(u)>40 else 347
    T=loft([ring8(186,22,492,562,13,13,22,22),ring8(228,34,480,582,20,20,30,30),ring8(272,46,464,600,28,28,38,36),ring8(300,48.5,461,602,29,29,40,34),ring8(338,47.5,465,599,27,27,38,32),ring8(lo,46,468,596,24,24,36,40)],'yel',bev=.010,seg=3,ang=12)
    for g in(-1,1):
        r=(g,0,0);line([T],[q(g*900,503,y) for y in(296,320,345,370)],r,.010);R_([T],[(g*900,x,y) for x in(494,515) for y in(305,358)],r,.018);R_(T,[(g*18,1500,331)],F,.018);R_(T,[(g*18,-500,335)],BK,.013)
    sy([(26,480,340),(26,580,340),(24,482,392),(24,540,392)],'met2',bev=.01)
    for g in(-1,1):lathe(q(g*13,478,345),q(g*13,462,440),[(0,6.5*S),(.52,6.5*S),(.54,5*S),(.9,5*S),(.92,6.5*S),(1,6.5*S)],'pipe',n=20,bev=0,smooth=32)
    tone.paint(PARTS[n0:],'leg',inv);return n0
def shin():
    BONE[0]='shin_R';n0=len(PARTS);c=KN_[1:]
    joint(c,34,57.5)
    lat(1,c,[(-34,26),(34,26)],'met2',40);[lat(1,c,[(u,28),(u+5,28)],'met',40) for u in(-9,-1,7)]
    # ひざ当て
    k=sy([(23,582,361),(22,604,366),(23,618,417),(20,613,424),(38,560,378),(44.5,543,394),(44.5,541,424),(43,590,398),(41,592,428),(29,560,452),(23,577,461),(20,600,452),(39,545,398)],'yel',bev=.012,seg=3)
    for g in(-1,1):R_(k,[(g*17,1500,370)],F,.020);R_(k,[(g*900,x,y) for x,y in((552,410),(567,440))],(g,0,0),.016)
    b=sy([(18,619,424),(18,596,424),(20,612,430),(18,604,461),(18,585,461)],'mount',bev=.009,seg=3);sy([(14,606,460),(14,588,460),(11,592,496),(11,576,496)],'mount',bev=.009,seg=3);sy([(8,622,433),(8,612,434),(8,614,456),(8,602,456)],'met',bev=.006);sy([(7,623.5,435),(7,618,435),(7,622.5,439),(7,617,439)],'pipe',bev=.004)
    # すね
    sy([(34,500,376),(34,556,376),(34,500,452),(34,560,452)],'met2',bev=.012)
    lo=lambda u,x:(597 if x>580 else 628 if x>500 else 612 if x>430 else 586)
    T=loft([ringR(440,54,448,536,26,40,24,30),ringR(468,60,436,572,31,44,26,40),ringR(502,64,427,584,33,46,28,46),ringR(550,68,414,587,33,48,30,46),ringR(576,70,406,594,34,49,34,48),ringR(lo,71,404,600,35,49,46,46)],'yel',cap=False,solid=.06,bev=.010,seg=3,ang=20,smooth=30)
    sy([(48,468,441),(50,535,441),(24,452,441),(46,468,452),(48,540,452),(22,454,452)],'met',bev=.01)
    for g in(-1,1):
        r=(g,0,0)
        line([T],[q(g*900,x,y) for x,y in((498,447),(493,490),(486,540),(480,588))],r,.012);R_(T,[(g*900,x,y) for x,y in((506,460),(503,493),(543,466),(494,560),(473,560),(558,582))],r,.021);R_(T,[(g*900,521,604)],r,.021)
        # ふくらはぎの横の、重なった板
        A=[(457,441),(489,447),(485,497),(461,512),(438,497)];h=lambda x,y:max((p.x*-g/S for p in[(bvh(T).ray_cast(q(g*900,x,y),V((g,0,0)))[0] or q(g*30,x,y))]))
        pl=hull([q(g*(max(h(x,y),34)+d),x,y) for x,y in A for d in(-8,6.5)],'yel',bev=.008,seg=3);R_(pl,[(g*900,x,y) for x,y in((481,456),(476,492),(448,500))],r,.017)
        R_(T,[(g*41,1500,576),(g*46,1500,465)],F,.020)
    # 前のまん中のうすい折れ目
    # 後ろのすその張り出し：外へ広がる帯
    W=[(72,478,600,620),(72,453,592,617),(56,430,576,601),(37,402,559,584),(18,401,557,582),(0,401,556.5,581.5)];W=W+[(-u,x,a,b) for u,x,a,b in W[-2::-1]];B_=[]
    for u,x,y0,y1 in W:
        n=V((u/72,(x-478)/78,0)).normalized();p=lambda k,y:q(u+n.x*k,x+n.y*k,y);B_.append([p(-6,y0),p(1,y0),p(3.5,y1-4),p(2.5,y1),p(-6,y1)])
    Ns=len(B_)-1;G=mesh([p for r_ in B_ for p in r_],[(i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j) for i in range(Ns) for j in range(5)]+[tuple(range(5)),tuple(range(Ns*5,Ns*5+5))],'yel',bev=.007,seg=2,ang=30,smooth=35)
    R_(G,[(g*41,-500,580) for g in(-1,1)],BK,.017);[R_(G,[(g*900,x,y) for x,y in((409,574),(434,594))],(g,0,0),.016) for g in(-1,1)]
    # 後ろの真ちゅうの板と放熱口
    T_=bvh(T);C4=[T_.ray_cast(q(u,-500,y),V((0,-1,0)))[0] for u,y in((-25,456),(25,456),(25,503),(-25,503))];n=(C4[1]-C4[0]).cross(C4[3]-C4[0]).normalized();n=n if n.y>0 else -n
    p=hull([p_+n*h for p_ in C4 for h in(-.03,.022)],'gold',bev=.010,seg=3);R_(p,[(g*18,-500,y) for g in(-1,1) for y in(463,495)],BK,.019)
    C5=[T_.ray_cast(q(u,-500,y),V((0,-1,0)))[0] for u,y in((-20,505),(20,505),(14,522),(-14,522))];hull([p_+n*h for p_ in C5 for h in(-.02,.012)],'yel2',bev=.006)
    for t in(.2,.42,.64,.86):a=C5[0].lerp(C5[3],t);b_=C5[1].lerp(C5[2],t);sweep([a.lerp(b_,.12)+n*.012,a.lerp(b_,.88)+n*.012],[n]*2,.012,.0012,'dark',bev=0)
    sy([(52,430,570),(52,570,570),(46,440,600),(46,555,600)],'met2',bev=.01)
    joint(AN_[1:],34,83);tone.paint(PARTS[n0:],'leg',inv);return n0
def foot():
    BONE[0]='foot_R';n0=len(PARTS)
    lat(1,AN_[1:],[(-46,27),(46,27)],'met2',40)
    for g in(-1,1):lat(g,(497,667),[(20,24),(50,24),(53,22),(53,18),(50,17),(50,13),(54,12),(54,.5)],'met2',48)
    sy([(42,440,640),(42,560,620),(46,430,690),(46,560,690)],'met2',bev=.012)
    # かかと
    sy([(34,412,620),(32,438,620),(36,406,648),(38,456,650)],'yel',bev=.012,seg=3)
    h=sy([(48,398,645),(50,462,650),(58,394,664),(58,468,664),(60,392,690),(60,470,697),(58,398,698)],'yel',bev=.014,seg=3);[R_(h,[(g*900,453,683)],(g,0,0),.018) for g in(-1,1)]
    # 足の甲：2枚
    sy([(50,540,626),(46,578,614),(44,588,611),(56,530,650),(56,566,656),(48,606,622),(54,586,650)],'yel2',bev=.012,seg=3)
    t=sy([(44,586,636),(42,610,622),(54,574,655),(48,640,656),(38,644,652),(55,600,660),(48,640,664)],'yel',bev=.012,seg=3)
    # つま先と、横の留め板
    a=sy([(62,523,659),(62,566,661),(64,517,692),(64,556,700),(64,517,700)],'yel',bev=.012,seg=3);[bolt(q(g*64,536,682),(-g,0,0),.052,'met',False,.022) for g in(-1,1)]
    t=sy([(60,566,661),(61,560,700),(54,644,658),(48,652,658),(60,636,664),(50,667,688),(54,655,700),(48,664,700),(61,630,700),(40,660,660)],'yel',bev=.014,seg=3)
    sy([(52,440,692),(52,560,692),(52,440,699),(52,560,699)],'met2',bev=0)
    tone.paint(PARTS[n0:],'leg',inv);return n0
def place(n0,piv,to,R):
    m=M.Translation(to)@R.to_4x4()@M.Translation(-piv)
    for p in PARTS[n0:]:p.data.transform(m)
Rx=lambda a:M.Rotation(math.radians(a),3,'X');Ry=lambda a:M.Rotation(math.radians(a),3,'Y');Rz=lambda a:M.Rotation(math.radians(a),3,'Z')
RT=Rz(-4)@Ry(6.4);RSH=Rz(-5)@Ry(6.1);RF=Rz(-7)
HP=Q(-62.5,527.5,421);KN=HP+RT@(q(*KN_)-q(*HP_));AN=KN+RSH@(q(*AN_)-q(*KN_));_dz=-(AN+RF@(q(0,497,702)-q(*AN_))).z
for _p in(HP,KN,AN):_p.z+=_dz
print('脚のずれ',_dz)
def leg():
    n=thigh();place(n,q(*HP_),HP,RT);n=shin();place(n,q(*KN_),KN,RSH);n=foot();place(n,q(*AN_),AN,RF)
def local():thigh();shin();foot()
def build():
    with both():leg()
