"""腕と武器：ガトリング＝機体の右、大剣＝機体の左（大剣の腕の資料は左右が逆なので、うら返して使う）"""
from lib import *
import tone,hand as HN
F=(0,1,0);BK=(0,-1,0);RS=(1,0,0);LS=(-1,0,0)
SG=.0028;GX,GSX,GY=470,418,415        # 資料：正面の中心、横の中心、肩の軸の高さ（3倍px）
SR=V((-2.12,.129,0));SL=V((1.80,.129,0))   # z は model で入れる
g_=lambda u,x,y:V((-u*SG,-(x-GSX)*SG,(GY-y)*SG))     # u=外へ x=横の図（右が前）
ginv=lambda p:((40+(GX+p.x/SG)/3,70+(GY-p.z/SG)/3),(660+(GSX-p.y/SG)/3,70+(GY-p.z/SG)/3),(40+(1340-p.x/SG)/3,70+(GY-p.z/SG)/3))
def tools(q):
    H=lambda L,m='yel',**k:hull([q(*p) for p in L],m,**k)
    def riv(o,L,ray,r=.024,m='pipe'):
        for p in L:rivet(o,q(*p),ray,r,m)
    bx=lambda us,xs,ys,m='yel',**k:H([(u,x,y) for u in us for x in xs for y in ys],m,**k)
    return H,riv,bx
GP={}
def gun():
    """右腕：丸い肩＋ひじ＋ガトリング"""
    q=g_;H,riv,bx=tools(q);BONE[0]='arm_R';n0=len(PARTS);U=lambda x:GX-x
    # 肩：かぶさる丸い装甲（ふちは外と前へ下がる）
    hem=lambda u,x:348+u*.62+(x-418)*.24
    d,rim=dome(q,(0,418,376),(313,325,362),hem,U(700));tubel(rim[::1],15*SG,'yel',n=12,rib=.06)
    GP['dome']=d
    # 肩の下の丸い装甲
    P=[]
    for i in range(48):
        for j in range(22):
            a=TAU*i/48;t=math.pi*(j+.5)/22;u=20+222*math.sin(t)*math.sin(a);x=405+282*math.sin(t)*math.cos(a);y=412-226*math.cos(t)
            if y>348+u*.62+(x-418)*.24+4 and u>-84-(y-380)*.20:P.append((u,x,y))
    H(P,'yel',bev=0,smooth=40)
    bx((U(520),U(703)),(290,530),(262,600),'met',bev=.014);bx((U(500),U(690)),(270,550),(330,520),'met2',bev=.012)
    for g in(-1,1):
        c=lambda h:q(U(605),410+g*h,447);lathe(c(130),c(152),[(0,58*SG),(.5,58*SG),(.7,50*SG),(1,46*SG)],'met',n=40,bev=0);lathe(c(140),c(162),[(0,30*SG),(.7,30*SG),(1,24*SG)],'pipe',n=28,bev=0)
    lathe(q(U(690),418,415),q(U(802),418,415),[(0,170*SG),(.12,170*SG),(.14,140*SG),(.52,138*SG),(.54,160*SG),(.60,164*SG),(.94,164*SG),(1,158*SG)],'met',n=60,bev=0,smooth=32)
    H([(u,x,y) for u in(U(500),U(655)) for x,y in((300,560),(520,560),(500,668),(320,668))],'met',bev=.012);H([(U(490),330,600),(U(660),330,600),(U(560),330,680),(U(640),330,640),(U(490),500,600),(U(660),500,600),(U(560),500,680),(U(640),500,640)],'yel2',bev=.010)
    # ひじの軸（横むきの筒）
    c=lambda x,h=0:q(U(x),410,735);lathe(c(334),c(664),[(0,78*SG),(.02,90*SG),(.13,92*SG),(.14,84*SG),(.86,84*SG),(.87,92*SG),(.98,90*SG),(1,80*SG)],'met',n=48,bev=0,smooth=32)
    lathe(c(664),c(692),[(0,50*SG),(.6,50*SG),(.7,42*SG),(1,40*SG)],'pipe',n=36,bev=0)
    bx((U(447),U(560)),(480,505),(662,735),'dark',bev=0)
    for i in range(7):x=457+i*15.5;lathe(q(U(x),500,666),q(U(x),500,735),[(0,6.5*SG),(1,6.5*SG)],'pipe',n=12,bev=0)
    # ここからひじの先
    BONE[0]='fore_R'
    c=lambda h:q(U(480),410-h,800);lathe(c(118),c(172),[(0,128*SG),(.45,130*SG),(.5,124*SG),(.58,124*SG),(.60,98*SG),(.70,96*SG),(.72,66*SG),(.84,64*SG),(.86,34*SG),(1,30*SG)],'met',n=60,bev=0,smooth=30)
    bx((U(420),U(560)),(300,480),(700,830),'met2',bev=.01)
    ch=lambda y,a,b,f,k,c_=.16:[q(U(p.x),p.y,y) for p in octo(a,b,k,f,0,c_)]
    bd=loft([ch(792,322,660,520,285),ch(812,312,666,532,276),ch(1120,312,666,532,276),ch(1160,330,650,515,292)],'met',bev=.012,seg=3)
    ot=H([(U(300),x,y) for x,y in((300,800),(400,790),(400,1165),(300,1168))]+[(U(330),x,y) for x,y in((280,800),(420,790),(420,1165),(280,1168))],'yel',bev=.012)
    bk=H([(U(a),x,y) for a,x,y in((330,276,815),(650,276,815),(330,262,830),(650,262,830),(330,262,1165),(645,262,1165),(330,284,1172),(640,284,1172))],'yel',bev=.012)
    # 正面の板・四角いふた・赤いランプ
    pl=bx((U(386),U(632)),(520,556),(782,1080),'met',bev=.012,seg=3);bx((U(396),U(615)),(500,535),(740,790),'met2',bev=.008);sq=bx((U(463),U(572)),(550,580),(846,955),'met',bev=.008)
    riv(pl,[(U(430),0,822),(U(427),0,1020)],F,.036);bx((U(566),U(608)),(552,561),(992,1042),'met2',bev=.004);lp=bx((U(571),U(603)),(552,566),(997,1037),'lensb',bev=.005)
    for a,b,y in((498,528,998),(502,530,1010),(498,522,1022),(508,530,1034),(496,518,1046)):line([pl],[q(U(a),0,y),q(U(b),0,y)],F,.012)
    sp=bx((U(312),U(362)),(516,546),(788,1085),'met',bev=.010);line([sp],[q(U(308),0,932),q(U(366),0,932)],F,.012);riv([sp],[(U(322),0,1030)],F,.022)
    riv(bd,[(-900,480,935),(-900,480,1130)],RS,.024);riv(bk,[(U(340),0,1100),(U(630),0,1100)],BK,.022)
    # 弾の箱（外がわの前）
    O=[(520,816),(690,806),(770,830),(770,1168),(690,1186),(520,1186)];ab=H([(U(66),x,y) for x,y in((530,835),(700,828),(700,1165),(530,1165))]+[(U(90),x,y) for x,y in((505,815),(740,812),(740,1185),(505,1185))]+[(U(292),x,y) for x,y in((505,815),(748,812),(748,1185),(505,1185))],'met',bev=.014,seg=3) if 0 else H([(U(a),x,y) for a,x,y in((62,470,822),(62,650,815),(130,735,812),(292,735,812),(292,440,822),(62,470,1180),(62,650,1185),(130,735,1186),(292,735,1186),(292,440,1180),(80,455,822),(80,455,1180))],'met',bev=.014,seg=3)
    riv(ab,[(U(a),0,y) for a in(145,268) for y in(850,1110)],F,.022);riv(ab,[(900,x,y) for x in(490,630) for y in(845,1155)],RS,.022);line(ab,[q(900,560,816),q(900,560,1184)],RS,.004)
    bx((U(280),U(318)),(440,540),(860,1120),'met2',bev=.008)
    # 弾帯
    for i in range(5):
        y=691+i*44;x=754-(i%2)*4;a=q(U(98),x,y);b=q(U(338),x-14,y+2);lathe(a,b,[(0,17*SG),(.02,20*SG),(.05,20*SG),(.06,17*SG),(.08,17*SG),(.09,20.5*SG),(.56,20.5*SG),(.60,17*SG),(.97,16*SG),(1,12*SG)],'gold',n=22,bev=0,smooth=35)
        for t in(.27,.72):lathe(a.lerp(b,t),a.lerp(b,t+.07),[(0,22.5*SG),(1,22.5*SG)],'met2',n=18,bev=0)
    H([(U(a),x,y) for a in(322,352) for x in(500,768) for y in(668,890)],'met2',bev=.008)
    # 黒いホース（外の後ろ）・銅のホース（箱→銃身の根もと）
    BONE[0]='fore_R'
    hose([q(U(282),372,618),q(U(262),366,650),q(U(232),362,700),q(U(226),366,770),q(U(246),376,826),q(U(312),390,858)],23*SG,'rub',n=16,k=5,rib=.18)
    hose([q(U(262),620,1130),q(U(290),640,1165),q(U(345),640,1198),q(U(400),606,1212),q(U(450),560,1212)],28*SG,'wrap',n=18,k=5,rib=.17)
    # 銃身の根もと
    ax=lambda y:q(0,404,y)
    lathe(ax(1140),ax(1262),[(0,150*SG),(.10,162*SG),(.34,162*SG),(.40,150*SG),(.42,137*SG),(.96,137*SG),(1,130*SG)],'met',n=60,bev=0,smooth=32)
    tone.paint(PARTS[n0:],'gun',ginv)
    BONE[0]='gat';n1=len(PARTS)
    lathe(ax(1230),ax(1650),[(0,36*SG),(1,36*SG)],'met2',n=24,bev=0)
    for i in range(6):
        a=TAU*i/6;o=V((math.cos(a),math.sin(a),0))*86*SG;p=lambda y:ax(y)+o
        lathe(p(1240),p(1748),[(0,30*SG),(.975,30*SG),(1,28*SG),(1,18*SG),(.93,17*SG)],'pipe',n=24,bev=0,smooth=35);k=p(1738);mesh([k+V((math.cos(t),-math.sin(t),0))*18*SG for t in [TAU*j/16 for j in range(16)]],[tuple(range(16))],'dark',out=lambda p_:V((0,0,-1)),bev=0)
    lathe(ax(1424),ax(1470),[(0,121*SG),(.15,134*SG),(.85,134*SG),(1,121*SG),(1,112*SG),(0,112*SG)],'met',n=60,bev=0,smooth=32)
    lathe(ax(1592),ax(1694),[(0,132*SG),(.10,143*SG),(.90,143*SG),(1,134*SG),(1,122*SG)],'met',n=60,bev=0,smooth=32);lathe(ax(1600),ax(1690),[(0,120*SG),(1,120*SG)],'met2',n=48,bev=0)
    tone.paint(PARTS[n1:],'gun',ginv)
def gun_local():gun()
# ---- 左腕と大剣
SA=.0034;AX_,AS_,AY_=400,318,995
a_=lambda u,x,y:V((u*SA,-(x-AS_)*SA,(AY_-y)*SA))      # u=外へ（機体の左） x=横の図（右が前）
ainv=lambda p:((30+(AX_-p.x/SA)/2.9,30+(AY_-p.z/SA)/2.9),(670+(AS_-p.y/SA)/2.9,30+(AY_-p.z/SA)/2.9),(30+(1430+p.x/SA)/2.9,30+(AY_-p.z/SA)/2.9))
EL_=V((.18,.27,-1.02));WR_=V((.44,-.96,-1.40))      # ひじ・手首（肩の軸から）
SW=V((.36,.13,.93)).normalized();GC=WR_+V((.10,-.50,-.06));SB=.00285      # 剣の向き・にぎる所・剣の縮尺
MET={}
def left():
    q=a_;H,riv,bx=tools(q);BONE[0]='arm_L';n0=len(PARTS);U=lambda x:AX_-x
    # 肩の装甲：前後が丸く切りかかれた半球
    def hem(u,x):
        y=1052+(x-318)*.06
        if u<130:y=min(y,1085-math.sqrt(max(0,150**2-(min(150,130-u))**2))*1.0) if u>-20 else 935
        return y
    k=1.10;d,rim=dome(q,(20,318,1000),(340*k,250*k,285*k),hem,U(432),n=144,rows=18);tubel(rim,14*SA,'yel',n=10)
    # 内がわの立ったふち
    A=[]
    for i in range(33):
        a=math.radians(-104+208*i/32);r=math.sqrt(1-((20+32)/(340*k))**2);x=318+250*k*r*math.sin(a);y=1000-285*k*r*math.cos(a);nx,ny=math.sin(a),-math.cos(a);A.append([q(u,x+nx*h,y+ny*h) for u,h in((-24,-14),(-24,12),(-46,12),(-46,-14))])
    loft(A,'yel',bev=.006,ang=30)
    for i in range(9):
        a=math.radians(-80+160*i/8);r=math.sqrt(1-((0)/(340*k))**2);p=q(2,318+250*k*r*math.sin(a)*1.4,1000-285*k*r*math.cos(a)*1.4);c=q(2,318,1000);rivet([d],p,c-p,.028)
    for i in range(13):
        a=math.radians(-90+180*i/12);u=20+math.cos(a)*400;x=318+math.sin(a)*300
        if u>150 or 1:
            if u>140:p=q(u,x,1006);c=q(20,318,1006);rivet([d],p,c-p,.028)
    # 赤い爪あと（全身の絵では左肩にはっきり出ている）
    fr_=lambda x,y:q(x,0,y)
    for a,b,w in(((160,790),(208,908),13),((202,778),(256,905),15),((248,785),(296,892),13)):claw([d],fr_,a,b,w*1.6,(-.12,1,-.10) if 0 else F,bend=.08)
    # 肩の軸
    lathe(q(-28,318,995),q(-168,318,995),[(0,120*SA),(.30,122*SA),(.32,140*SA),(.45,142*SA),(.47,128*SA),(.60,128*SA),(.62,146*SA),(.95,146*SA),(1,140*SA)],'met',n=60,bev=0,smooth=32)
    for i in range(12):a=TAU*i/12;p=q(-142,318+math.cos(a)*146,995+math.sin(a)*146);c=q(-142,318,995);d_=(p-c).normalized();lathe(p-d_*.004,p+d_*.02,[(0,.026),(.6,.026),(1,.016)],'pipe',n=10,bev=0)
    for g in(-1,1):
        c=lambda h:q(16,318+g*h,995);lathe(c(60),c(150),[(0,86*SA),(.6,86*SA),(.66,74*SA),(.80,72*SA),(.82,48*SA),(.92,46*SA),(.94,26*SA),(1,24*SA)],'met',n=44,bev=0,smooth=32)
    H([(u,x,y) for u in(-40,150) for x in(230,410) for y in(900,1080)],'met2',bev=.012)
    # 二の腕
    A0=V((.10,.0,-.10));E=EL_;dn=(E-A0).normalized();s=V((1,0,0));s=(s-dn*s.dot(dn)).normalized();fw=dn.cross(s);fw=fw if fw.y<0 else -fw
    L=(E-A0).length;P=lambda a,b,t:A0+dn*L*t+s*a*SA+fw*b*SA;lo=lambda rows,m,**k_:loft([[P(ru*spw(math.sin(TAU*i/48),2.6),rx*spw(math.cos(TAU*i/48),2.6),t) for i in range(48)] for t,ru,rx in rows],m,**{'bev':.006,'ang':28,'smooth':35,**k_})
    lo([(.10,96,90),(.95,70,66)],'met2');ua=lo([(.20,122,112),(.23,130,118),(.62,130,118),(.66,120,110)],'yel');lo([(.60,112,104),(.74,100,92)],'met')
    for g in(-1,1):hull([P(g*a,b,t) for a in(60,132) for b,t in((-50,.60),(50,.60),(-40,.98),(40,.98))],'met2',bev=.008)
    for a,b in((128,60),(128,-60)):rivet([ua],P(a*3,b,.52),-s,.024)
    # ひじ
    lathe(E-s*150*SA,E+s*150*SA,[(0,56*SA),(.02,70*SA),(.06,80*SA),(.24,80*SA),(.26,72*SA),(.74,72*SA),(.76,80*SA),(.94,80*SA),(.98,70*SA),(1,56*SA)],'met',n=48,bev=0,smooth=32)
    for g in(-1,1):lathe(E+s*g*146*SA,E+s*g*160*SA,[(0,42*SA),(.5,42*SA),(.6,24*SA),(1,22*SA)],'pipe',n=30,bev=0)
    hose([P(70,-92,.48),P(74,-128,.56),P(74,-140,.74),P(70,-126,.92),P(64,-92,1.04)],17*SA,'rub',n=14,k=5,rib=.18)
    tone.paint(PARTS[n0:],'arm',ainv);n1=len(PARTS)
    # 前腕
    BONE[0]='fore_L';W=WR_;d=(W-E).normalized();s2=(s-d*s.dot(d)).normalized();up=s2.cross(d);up=up if up.z>0 else -up;L=(W-E).length;G=lambda a,b,t:E+d*L*t+s2*a*SA+up*b*SA
    lf=lambda rows,m,**k_:loft([[G(ru*spw(math.sin(TAU*i/56),2.3),rx*spw(math.cos(TAU*i/56),2.3),t) for i in range(56)] for t,ru,rx in rows],m,**{'bev':.005,'ang':28,'smooth':35,**k_})
    lf([(.05,74,74),(.96,78,78)],'met2');fa=lf([(.30,110,104),(.33,124,118),(.55,132,126),(.84,130,124)],'yel');bn=lf([(.83,136,130),(.85,144,138),(.95,144,138),(.97,134,128),(.97,104,98),(.90,100,94)],'yel',cap=False);lf([(.92,96,92),(1.04,70,68)],'met2')
    for t,L_ in((.40,range(0,360,40)),(.78,range(20,380,40))):
        for a in L_:a=math.radians(a);p=G(400*math.sin(a),400*math.cos(a),t);rivet([fa],p,G(0,0,t)-p,.024)
    line([fa],[G(400,40,.50),G(400,40,.74),G(400,-42,.74),G(400,-42,.50)],-s2,.010,closed=True)
    for b,t in((26,.535),(26,.705),(-28,.535),(-28,.705)):rivet([fa],G(400,b,t),-s2,.018)
    # ひじの後ろのおおい
    R=[]
    for i in range(15):
        a=math.radians(-62+150*i/14);r0,r1=104,126;c_,s_=math.cos(a),math.sin(a);w=112-26*abs(i-7)/7;R.append([E-d*c_*r*SA-up*s_*r*SA+s2*u*SA for u,r in((-w,r0),(w,r0),(w,r1-8),(w-12,r1),(-w+12,r1),(-w,r1-8))])
    el=loft(R,'yel',bev=.007,ang=28,smooth=35)
    for i in(2,7,12):
        a=math.radians(-62+150*i/14);dd=(-d*math.cos(a)-up*math.sin(a))
        for g in(-1,1):rivet([el],E+dd*2+s2*g*72*SA,-dd,.022)
    for g in(-1,1):hull([E+s2*g*u*SA-d*c1*SA+up*c2*SA for u in(60,80) for c1,c2 in((-60,30),(110,30),(-60,-90),(110,-60))],'met2',bev=.008)
    tone.paint(PARTS[n1:],'arm',lambda p:tuple((min(1343,max(0,a)),min(755,max(0,b))) for a,b in ainv(p)))
    # 手
    BB=V((1,0,0));O,UU=HN.hand(GC,SW,d,BB,'grip','hand_L',axis=(80,-62));wr=O-UU*6*HN.HS;HN.cuff(wr,UU,BB,'hand_L')
    lathe(W-d*.02,wr,[(0,60*SA),(1,60*SA)],'met2',n=30,bev=0)
    return O
def sword():
    """大剣：正面の資料（柄がまっすぐ立つ向きに直してある）。v=柄にそって、w=刃のある外がわへ"""
    BONE[0]='sword';n0=len(PARTS);W=SW;X=V((1,0,0));X=(X-W*X.dot(W)).normalized();Y=W.cross(X);Y=Y if Y.y<0 else -Y;R0=(530,1560)      # にぎる所の中心（資料 px）
    th=math.radians(6.8);ct,st=math.cos(th),math.sin(th)
    def P(x,y,h=0):
        dx,dy=x-R0[0],-(y-R0[1]);a=dx*ct-dy*st;b=dx*st+dy*ct;return GC+X*a*SB+W*b*SB+Y*h*SB
    # 刀身：みね（左）と、欠けた刃（右）
    SP=[(735,33),(597,207),(592,330),(582,480),(568,620),(553,760),(536,850),(530,900),(536,940),(556,985),(562,1040),(556,1120),(540,1215),(523,1322)]
    IN=[(722,50),(795,150),(790,210),(812,275),(805,350),(800,470),(788,540),(800,590),(788,680),(782,745),(790,800),(775,900),(762,1000),(772,1050),(755,1130),(738,1230),(715,1300),(700,1352)]
    ED=[(735,33),(812,142),(822,205),(846,290),(842,318),(858,335),(854,450),(842,500),(858,545),(846,660),(832,760),(841,802),(828,900),(812,985),(823,1050),(806,1150),(778,1235),(735,1335)]
    n=len(IN);T_=15
    def fc(g):
        vs=[P(x,y,g*T_) for x,y in SP]+[P(x,y,g*T_) for x,y in IN[::-1]];return vs
    a=fc(1);b=fc(-1);m=len(a);vs=a+b+[P(x,y,0) for x,y in ED];k=2*m;fs=[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]
    # みね
    for i in range(len(SP)-1):fs.append((i,i+1,m+i+1,m+i))
    ia=lambda i:m-1-i;ib=lambda i:2*m-1-i
    for i in range(n-1):fs+=[(ia(i),ia(i+1),k+i+1,k+i),(ib(i),ib(i+1),k+i+1,k+i)]
    fs+=[(ia(0),0,k),(ib(0),m,k),(0,ia(0),ib(0),m)] if 0 else [(ia(0),k,ib(0),m,0)]
    fs+=[(ia(n-1),k+n-1,ib(n-1),m+len(SP)-1,len(SP)-1)]
    bl=mesh(vs,fs,'steel',bev=.008,seg=2,ang=18,smooth=18)
    # 欠け・へこみ
    rn=random.Random(4)
    for x,y,r,el in((622,308,13,1.3),(716,338,20,1.7),(772,345,8,1),(782,330,6,1),(790,352,7,1.2),(700,508,22,1.1),(796,566,13,2.2),(606,486,11,1.2),(574,776,17,1.5),(772,190,15,.6),(768,543,10,1.3),(640,1112,9,1.2),(628,1008,8,1.4),(616,1196,7,2.4),(690,1048,7,1)):
        for g in(-1,1):
            c=P(x+(0 if g>0 else rn.uniform(-30,30)),y+(0 if g>0 else rn.uniform(-60,60)),g*(T_+.9));N_=13;k_=[1+rn.uniform(-.48,.42) for _ in range(N_)];t0=rn.uniform(-.5,.5);cc,ss=math.cos(t0),math.sin(t0);A_=[(math.cos(TAU*i/N_)*r*k_[i]/math.sqrt(el),math.sin(TAU*i/N_)*r*k_[i]*math.sqrt(el)) for i in range(N_)]
            mesh([c]+[c+(X*(a*cc-b*ss)+W*(a*ss+b*cc))*SB for a,b in A_],[(0,i+1,(i+1)%N_+1) for i in range(N_)],'wrap',out=lambda p,g=g:Y*g,bev=0)
    for x0,y0,x1,y1 in((655,430,628,570),(640,620,612,805),(700,700,688,800),(612,690,665,655),(690,1020,694,1120),(600,1290,596,1335)):
        for g in(-1,1):sweep([P(x0,y0,g*T_),P(x1,y1,g*T_)],[Y*g]*2,.009,.0015,'wrap',bev=0)
    # 根もとの板・つば
    for g in(-1,1):
        o=hull([P(x,y,g*h) for h in(T_-2,T_+12) for x,y in((560,1130),(608,1126),(618,1150),(628,1330),(556,1330))],'met',bev=.006);hull([P(x,y,g*h) for h in(T_-2,T_+7) for x,y in((556,1212),(545,1230),(530,1330),(640,1330),(640,1240))],'met',bev=.006)
        for x,y in((585,1160),(590,1285)):lathe(P(x,y,g*(T_+10)),P(x,y,g*(T_+19)),[(0,13*SB),(.6,13*SB),(1,8*SB)],'pipe',n=12,bev=0)
    hull([P(x,y,h) for h in(-22,22) for x,y in((492,1262),(545,1262),(540,1335),(484,1335))],'met',bev=.008)
    hull([P(x,y,h) for h in(-46,46) for x,y in((430,1330),(430,1372),(722,1412),(724,1368))]+[P(x,y,h) for h in(-34,34) for x,y in((424,1322),(424,1378),(728,1420),(730,1362))],'met',bev=.010,seg=3)
    # 柄：革を巻いてある
    a,b=P(575,1392),P(508,1822);N=52;ax=(b-a).normalized();s_,u_,_=frame(ax);R=[]
    for i in range(N+1):
        t=i/N;R.append([a+(b-a)*t+(s_*math.cos(p)*1.0+u_*math.sin(p))*(44+3.2*(((t*9+p/TAU)%1)))*SB for p in [TAU*j/28 for j in range(28)]])
    loft(R,'wrap',bev=0,smooth=28)
    e=P(504,1850);lathe(e-ax*46*SB,e+ax*52*SB,[(0,48*SB),(.10,66*SB),(.30,72*SB),(.62,72*SB),(.82,62*SB),(.86,50*SB),(1,46*SB)],'met',n=36,bev=.004,smooth=32)
    tone.paint(PARTS[n0:],'arm',lambda p:((330,200),)*3) if 0 else None
PV={}
def build(z):
    n=len(PARTS);gun();SR.z=z;e=g_(0,410,735);R=M.Translation(e)@M.Rotation(math.radians(9),4,'Y')@M.Rotation(math.radians(-4),4,'X')@M.Translation(-e)
    for p in PARTS[n:]:
        if p['bone'] in('fore_R','gat'):p.data.transform(R)
        p.data.transform(M.Translation(SR))
    PV['fore_R']=SR+e;PV['gat']=SR+R@g_(0,404,1240);PV['gat2']=SR+R@g_(0,404,1700)
    n=len(PARTS);left();sword();SL.z=z
    for p in PARTS[n:]:p.data.transform(M.Translation(SL))
