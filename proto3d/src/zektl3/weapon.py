"""槍（長いほう）と盾。槍：lance.jpg の px（先 y=38、石づき y=702）。盾：shield.jpg の拡大（2.12倍）の px"""
from lib import *
import tone
LS_=.0062;GY=500                                    # 槍の倍率・にぎる所
def lance(G,W,X):
    """G=にぎる所 W=先の向き X=管のつく側"""
    BONE[0]='sword';W=V(W).normalized();X=V(X);X=(X-W*X.dot(W)).normalized();Y=W.cross(X).normalized();s=LS_
    P=lambda y,a=0,r=0:G+W*((GY-y)*s)+(X*math.cos(a)+Y*math.sin(a))*r*s
    L=lambda y0,y1,prof,m,n=36,**k:lathe(P(y0),P(y1),[((y0-y)/(y0-y1),r*s) for y,r in prof],m,n=n,**{'bev':0,'smooth':32,**k})
    # ドリル：円すいに、らせんの段をつける（1段ごとに太くなって、みぞでくびれる）
    # みぞのふちがギザギザにならないよう、らせんの向きにそって格子を作る
    N=84;y0,y1=248.5,38;K=8.0;TW=2;FS=[(0,1.05),(.02,.86),(.07,.80),(.17,.80),(.235,.88),(.255,1.035),(.275,1.05),(.5,1.02),(.75,.99),(.96,.955),(.985,.94)];nf=len(FS);VS=[];key={};fs=[]
    def vid(p):
        k=tuple(round(c,5) for c in p)
        if k not in key:key[k]=len(VS);VS.append(p)
        return key[k]
    TOP=.965;rows=nf*int(K+TW+1);G_=[]
    for i in range(N+1):
        a=TAU*(i%N)/N;col=[]
        for j_ in range(rows):
            m_,k=divmod(j_,nf);f,sh=FS[k];v=m_+f-TW*i/N;t=min(TOP,(max(0,v)/K)**(1/.88));e=min(1,(TOP-t)*14,t*40)
            col.append(vid(P(y0+(y1-y0)*t,a,(34.5*(1-t)**.93+.25*(1-t))*(1+(sh-1)*e))))
        G_.append(col)
    tip=vid(P(y1));bs=vid(P(y0))
    for i in range(N):
        A_,B_=G_[i],G_[i+1]
        for j_ in range(rows-1):
            q_=[]
            for v in(A_[j_],A_[j_+1],B_[j_+1],B_[j_]):
                if v not in q_:q_.append(v)
            if len(q_)>2:fs.append(tuple(q_))
        if A_[-1]!=B_[-1]:fs.append((A_[-1],tip,B_[-1]))
        if A_[0]!=B_[0]:fs.append((A_[0],B_[0],bs))
    mesh(VS,fs,'steel',bev=0,smooth=34)
    L(256,247,[(256,31),(247,31)],'dark')
    # 真ちゅうの頭：太い輪・4本の腕・受け
    L(283,252,[(283,30),(283,37),(280,39.5),(258,39.5),(253.5,36),(252,30)],'gold',56)
    L(297,280,[(297,20),(290,24),(287,28),(280,28)],'met',40);L(316,292,[(316,16),(315,19),(299,20.5),(294,18),(292,14)],'gold',40)
    for i in range(8):
        a=TAU*i/8;p=P(268,a,39.4);d=(p-P(268)).normalized();r=(6.6 if i%2==0 else 3.0)*s;lathe(p-d*.01,p+d*(.030 if i%2==0 else .014),[(0,r),(.5,r),(.55,r*.72),(1,r*.55)],'gold',n=20,bev=0)
    for i in range(4):
        a=TAU*i/4;d=(P(0,a,1)-P(0)).normalized();t=W.cross(d).normalized();w=5.2*s
        pts=[P(278,a,38),P(278,a,44),P(284,a,43),P(306,a,25),P(309,a,18),P(302,a,18),P(284,a,36)];hull([p+t*k for p in pts[:4]+[P(290,a,30)] for k in(-w,w)],'gold',bev=.006) if 0 else None
        for A_ in((P(274,a,38),P(274,a,43.5),P(285,a,42),P(287,a,35)),(P(285,a,42),P(285,a,35.5),P(305,a,19),P(309,a,24))):hull([p+t*k for p in A_ for k in(-w,w)],'gold',bev=.005)
        p=P(305,a,22);lathe(p-t*(w+.012),p+t*(w+.012),[(0,3.6*s),(1,3.6*s)],'gold',n=18,bev=0)
    # 柄
    L(347,314,[(347,13),(344,16),(338,18),(322,18),(318,17),(317,14.5),(314,14.5)],'met2',40)
    for i in range(4):a=TAU*(i+.5)/4 if 0 else TAU*i/4;p=P(328,a,17.8);d=(p-P(328)).normalized();lathe(p-d*.005,p+d*.018,[(0,4*s),(.6,4*s),(1,2.6*s)],'met2',n=16,bev=0)
    L(646,340,[(646,11.6),(340,11.6)],'grip',32)
    for y in(389,462,537):L(y+7.5,y-7.5,[(y+7.5,12),(y+7,14.3),(y-6,14.3),(y-7.5,12.6)],'met2',36)
    # にぎり：斜めの細かいきざみ
    N=44;R=[]
    for j in range(121):
        t=j/120;y=530+(470-530)*t;ph=(y*1.05);R.append([P(y,TAU*i/N,11.7+.34*(1 if (i+j)%2 else -1)) for i in range(N)])
    loft(R,'grip',bev=0,smooth=20)
    for y in(389,647):
        for i in range(4):a=TAU*i/4;p=P(y,a,14);d=(p-P(y)).normalized();lathe(p-d*.005,p+d*.013,[(0,3.4*s),(1,2.2*s)],'pipe',n=14,bev=0)
    L(655,638,[(655,13),(653,14.6),(641,14.6),(638,12)],'met2',36);L(666,654,[(666,13.4),(654,13.4)],'met2',36)
    L(702,664,[(702,13),(700,16.5),(694,18.5),(688,21),(674,21),(669,18),(667,15),(664,13)],'gold',44)
    for i in range(8):a=TAU*i/8;d=(P(0,a,1)-P(0)).normalized();t=W.cross(d).normalized();hull([P(y,a,r)+t*k*s for y in(675,690) for r in(18,22.4) for k in(-3,3)],'gold',bev=.004)
    # 横をはう細い管
    p=[P(300,0,23),P(308,0,26.5),P(322,0,28),P(340,0,27),P(352,0,25.5),P(362,0,21),P(368,0,14),P(372,0,11)];tubel(sm(p),2.6*s,'pipe',n=12,closed=False);hull([P(y,0,r)+Y*k*s for y in(321,335) for r in(20,33) for k in(-6,6)],'met2',bev=.006)
    for y0,y1 in((400,455),(548,636)):
        for a0 in(math.pi/2,-math.pi/2):
            Q_=[P(y0+(y1-y0)*t,a0+.42*math.sin(t*TAU*1.0)*(1 if .12<t<.88 else 0),12.8) for t in [i/16 for i in range(17)]];tubel(sm(Q_),1.7*s,'pipe',n=10,closed=False)
            for y in(y0+2,y1-2):hull([P(y+dy,a0+da,r) for dy in(-5,5) for da in(-.24,.24) for r in(11,15.4)],'met2',bev=.003)
def sm(P):
    for _ in range(2):P=[P[0]]+[q for a,b in zip(P,P[1:]) for q in(a.lerp(b,.25),a.lerp(b,.75))]+[P[-1]]
    return P
SS=.00172;SXW=1.36     # 盾は全身の資料（4面図・8面図とも）に合わせて、部品の資料より横に広い
def shield(c,fd):
    """c=前腕のまん中 fd=前腕の向き（下へ）"""
    BONE[0]='shield';n0=len(PARTS);n=V((.94,-.34,.03)).normalized();up=V((0,.17,1));up=(up-n*up.dot(n)).normalized();r=up.cross(n).normalized()   # r=後ろ向き（表から見て左）
    if r.y<0:r=-r
    O=c+n*.40-up*.02+V((0,-.08,0));CY=470
    P=lambda x,y,h=0:O+(r*x*SXW-up*(y-CY))*SS+n*h          # x=横（0がまん中）
    half=[(194,37),(296,230),(296,935),(165,1212)];full=lambda L:[(x,y) for x,y in L]+[(-x,y) for x,y in L[::-1]]
    def ins(L,d):
        N=len(L);o=[]
        for i in range(N):
            a,b,k=[V((*L[j%N],0)) for j in(i-1,i,i+1)];e1=(b-a).normalized();e2=(k-b).normalized();s1=V((-e1.y,e1.x,0));s2=V((-e2.y,e2.x,0));s=(s1+s2).normalized();o.append((b+s*d/max(.4,s.dot(s1))).to_2d())
        return o
    OUT=full(half)
    if sum(abs(x) for x,_ in ins(OUT,10))>sum(abs(x) for x,_ in OUT):OUT=OUT[::-1]
    T=.062
    # 本体：ふちの枠（裏がくぼむ）と、面の板
    I=ins(OUT,30);N=len(OUT);R=[]
    for (x,y),(a,b) in zip(OUT,I):R.append([P(x,y,-T),P(x,y,0),P(a,b,0),P(a,b,-T)])
    rim=mesh([p for q_ in R for p in q_],[(i*4+j,i*4+(j+1)%4,((i+1)%N)*4+(j+1)%4,((i+1)%N)*4+j) for i in range(N) for j in range(4)],'yel',bev=.014,seg=3,ang=30)
    I2=ins(OUT,20);hull([P(x,y,h) for x,y in I2 for h in(-.004,-.030)],'met2',bev=0)
    A=ins(OUT,38);a=hull([P(x,y,-.01) for x,y in A]+[P(x,y,.030) for x,y in ins(OUT,42)]+[P(x,y,.040) for x,y in ins(OUT,50)],'yel',bev=.008)
    b=hull([P(x,y,h) for x,y in((-161,322),(161,322),(161,845),(-161,845)) for h in(.02,)]+[P(g*x,y,.075) for g in(-1,1) for x,y in((158,326),(158,840))]+[P(g*x,y,.092) for g in(-1,1) for x,y in((145,340),(145,826))],'yel',bev=.008)
    for g in(-1,1):
        for l in(((g*215,158),(g*141,320)),((g*113,850),(g*198,1032))):line(a,[P(x,y,1) for x,y in l],-n,.012)
        for x,y in((163,147),(213,258),(210,903),(115,1104)):bolt(P(g*x,y,.040),n,.034)
        for y in(388,769):bolt(P(g*108,y,.092),n,.034)
    for L_,R_ in(([(196,166),(172,250),(150,312)],[(206,172),(190,240),(158,316)]),([(-118,870),(-150,930),(-196,1040)],[(-134,866),(-172,930),(-204,1030)])):decal([a],[P(x,y,1) for x,y in L_],[P(x,y,1) for x,y in R_],-n,'redp',.002)
    # 裏：骨組み
    Bk=-.030;B=lambda x,y,h=0:P(x,y,Bk-h)
    def bar(p0,p1,w,h=.030,m='met'):
        p0,p1=V((*p0,0)),V((*p1,0));d=(p1-p0).normalized();t=V((-d.y,d.x,0))*w/2;return hull([B(q_.x+g*t.x,q_.y+g*t.y,k) for q_ in(p0,p1) for g in(-1,1) for k in(-.006,h)],m,bev=.006)
    for g in(-1,1):
        bar((g*150,120),(g*150,470),50,.034);bar((g*150,205),(g*150,385),18,.036,'dark')
        bar((g*150,735),(g*150,1100),44,.018)
        for y0,y1 in((165,440),(755,1030)):bar((g*112,y0),(-g*112,y1),24,.024+.003*(g>0))
        # 角の板・横の金具
        for y,k in((112,1),(1115,-1)):
            hull([B(g*x,yy,h) for h in(-.004,.040) for x,yy in((100,y-40*k),(182-20,y-40*k),(205,y+38*k),(100,y+46*k))],'met',bev=.008);bolt(B(g*132,y+10*k,.040),-n,.032)
        for y in(305,888):hull([B(g*x,y+d,h) for h in(-.004,.042) for x,d in((258,-44),(258,44),(212,-20),(212,20))],'met',bev=.008);bolt(B(g*234,y,.042),-n,.030);bar((g*215,y),(g*165,y),16,.024)
        # ばねつきの棒
        x=g*152;lathe(B(x,770,.075),B(x,1052,.075),[(0,8*SS),(1,8*SS)],'pipe',n=16,bev=0);R=[];
        for y in(828,972):lathe(B(x,y-8,.075),B(x,y+8,.075),[(0,20*SS),(1,20*SS)],'met',n=24,bev=0)
        co=[B(x,836+128*i/140,.075)+(r*math.cos(TAU*9*i/140)+n*math.sin(TAU*9*i/140))*15*SS for i in range(141)];tubel(co,3.6*SS,'pipe',n=8,closed=False)
        for y in(768,1050):hull([B(x+d,y+e,h) for d in(-22,22) for e in(-20,20) for h in(0,.10)],'met',bev=.008)
    bar((-120,152),(120,152),22,.026);bar((-140,452),(140,452),22,.026);bar((-140,742),(140,742),22,.026);bar((-120,1062),(120,1062),22,.026)
    hull([B(x,y,h) for x in(-236,236) for y in(478,720) for h in(-.004,.026)],'met2',bev=.008)
    # 前腕に固定する台（ちょうつがい）と、前の取っ手
    d=(fd-n*fd.dot(n)).normalized();w=-n
    pl=hull([B(x,y,h) for x in(60,225) for y in(505,695) for h in(.02,.050)],'met',bev=.008);[bolt(B(x,y,.050),-n,.022) for x in(78,208) for y in(520,680)]
    for y in(528,668):lathe(B(142,y-14,.105),B(142,y+14,.105),[(0,46*SS),(.2,50*SS),(.8,50*SS),(1,46*SS)],'met',n=36,bev=0,smooth=32)
    lathe(B(142,545,.105),B(142,650,.105),[(0,36*SS),(1,36*SS)],'met2',n=8,bev=.006);hull([B(x,y,h) for x in(-60,120) for y in(540,656) for h in(.075,.112)],'met',bev=.008)
    hull([B(x,y,h) for x,y in((-30,520),(-60,470),(-190,455),(-190,488),(-90,492),(-66,520)) for h in(.05,.085)],'met',bev=.008);hull([B(x,y,h) for x,y in((-30,676),(-60,726),(-190,741),(-190,708),(-90,704),(-66,676)) for h in(.05,.085)],'met',bev=.008)
    lathe(B(-155,484,.068),B(-155,712,.068),[(0,20*SS),(.06,20*SS),(.10,16*SS),(.35,22*SS),(.65,22*SS),(.90,16*SS),(.94,20*SS),(1,20*SS)],'met2',n=28,bev=0,smooth=40)
    # 腕をしめるベルト
    e1=(n-fd*n.dot(fd)).normalized();e2=fd.cross(e1).normalized();c0=c+fd*.13;pts=[];NN=[]
    for i in range(32):
        a=TAU*i/32;p=c0+e1*math.copysign(abs(math.cos(a))**.42,math.cos(a))*.272+e2*math.copysign(abs(math.sin(a))**.42,math.sin(a))*.292;pts.append(p);NN.append((e1*math.cos(a)+e2*math.sin(a)).normalized())
    sweep(pts,NN,.105,.020,'belt',closed=True,bev=.004,inset=.010)
    for a,k in((-40,1),(-138,0)):
        a=math.radians(a);p=c0+e1*math.copysign(abs(math.cos(a))**.42,math.cos(a))*.272+e2*math.copysign(abs(math.sin(a))**.42,math.sin(a))*.292;m=(-e1*.0+(e2 if math.sin(a)>0 else -e2)).normalized();t=fd.cross(m).normalized();hull([p+m*h+t*x+fd*y for h in(.012,.040) for x in(-.045,.045) for y in(-.068,.068)],'pipe',bev=.006)
    hull([c0+e1*x+e2*y+fd*z for x in(.24,.40) for y in(-.06,.06) for z in(-.10,.10)],'met',bev=.01)
    tone.paint(PARTS[n0:],'shield',lambda p:((150,300),(150,300),(150,300)),0)
from body import bolt
