"""斧槍・丸盾・ボルト式の長銃"""
from lib import *
import tone
# ---- 斧槍：全身の資料の高さ（先 y=32、石づき y=705、にぎり y=347）。細部は部品の資料
def halberd(G,W,X):
    """G=にぎる所 W=穂先の向き X=斧の刃の向き"""
    BONE[0]='sword';W=V(W).normalized();X=V(X);X=(X-W*X.dot(W)).normalized();Y=W.cross(X).normalized();s=FS
    gy=G0Y-G.z/FS;yy=lambda y:y+UP*max(0,min(1,(y-485)/150));P=lambda y,x=0,z=0:G+W*((gy-yy(y))*s)+X*x*s+Y*z*s
    L=lambda y0,y1,pr,m,n=36,**k:lathe(P(y0),P(y1),[((y0-y)/(y0-y1),r*s) for y,r in pr],m,n=n,**{'bev':0,'smooth':32,**k})
    H=lambda L_,m,**k:hull([P(*p) for p in L_],m,**{'bev':.005,**k})
    # 穂先：四つの面
    H([(32,0,0),(112,10.5,0),(112,-10.5,0),(112,0,5.5),(112,0,-5.5),(117,8.5,0),(117,-8.5,0),(119,3,3),(119,-3,-3),(119,3,-3),(119,-3,3),(62,5.4,0),(62,-5.4,0),(62,0,3.4),(62,0,-3.4)],'steel',bev=.003)
    L(138,117,[(138,7),(134,7),(132,5),(129.5,5),(128,7.6),(125,7.6),(123.5,5),(120,4.2),(117,5)],'met',32)
    # 頭の真ちゅうの箱
    H([(y,x,z) for y in(139,175) for x in(-9.5,9.5) for z in(-8.5,8.5)],'gold',bev=.012,seg=3)
    for y in(147,167):
        for z in(-1,1):dome_(P(y,0,z*8.5),Y*z,.022,'gold')
    # 斧の刃：まん中が厚く、刃先へ薄い
    top=[(147,8),(143,18),(138,24),(130,29),(120,32),(111,34),(106,37)];edge=[(91,51),(108,58),(126,62.5),(145,65),(164,65.5),(184,64),(203,60),(222,53),(240,42)];low=[(222,33),(215,29.5),(206,32),(196,31),(186,27),(178,20),(172,8)]
    O=top+edge+low;c=(160,20);n=len(O);sm_=[]
    def th(i):return 0.25 if len(top)<=i<len(top)+len(edge) else 2.3
    inn=[(151,11),(147,21),(141,28),(132,33),(121,37),(113,40),(110,43)]+[(105,47),(117,51),(130,54),(146,56),(163,56),(180,55),(196,52),(210,47),(222,41)]+[(212,38.5),(207,35),(202,36),(194,35),(184,31),(175,24),(168,11)]
    vs=[];
    for z in(1,-1):vs+=[P(y,x,z*th(i)) for i,(y,x) in enumerate(O)]+[P(y,x,z*2.7) for y,x in inn]
    fs=[];N2=2*n
    for k,b in enumerate((0,N2)):
        fs+=[(b+i,b+(i+1)%n,b+n+(i+1)%n,b+n+i) for i in range(n)]
        # 内側は三角に分ける
        import mathutils;tr=mathutils.geometry.tessellate_polygon([[V((y,x,0)) for y,x in inn]]);fs+=[tuple(b+n+t for t in q) for q in tr]
    fs+=[(i,(i+1)%n,N2+(i+1)%n,N2+i) for i in range(n)];mesh(vs,fs,'steel',bev=0,smooth=18)
    H([(y,x,z) for y,x in((148,6),(148,30),(157,37),(166,30),(166,6)) for z in(-4.6,4.6)],'met',bev=.006)
    for x in(16,28):
        for z in(-1,1):dome_(P(157,x,z*4.6),Y*z,.021,'pipe')
    # うしろの鉤
    K_=[(140,-8),(143,-20),(150,-31),(160,-40),(173,-48)];J=[(166,-36),(162,-29),(161,-25),(168,-20),(168,-8)];O=K_+J;m_=[(147,-9),(150,-19),(155,-27),(160,-34),(168,-42)];
    hull_=lambda A_:None
    vs=[];nK=len(O);ctr=[(y*.5+158*.5,x*.62-6) for y,x in O]
    for z in(1,-1):vs+=[P(y,x,z*.35) for y,x in O]+[P(y,x,z*3.2) for y,x in ctr]
    fs=[]
    for b in(0,2*nK):fs+=[(b+i,b+(i+1)%nK,b+nK+(i+1)%nK,b+nK+i) for i in range(nK)];tr=mathutils.geometry.tessellate_polygon([[V((y,x,0)) for y,x in ctr]]);fs+=[tuple(b+nK+t for t in q) for q in tr]
    fs+=[(i,(i+1)%nK,2*nK+(i+1)%nK,2*nK+i) for i in range(nK)];mesh(vs,fs,'steel',bev=0,smooth=18)
    H([(y,x,z) for y in(150,164) for x in(-6,-22) for z in(-4.4,4.4)],'met',bev=.006);[dome_(P(157,-16,z*4.4),Y*z,.020,'pipe') for z in(-1,1)]
    # 柄：八角の補強、輪、革巻き、石づき
    L(264,174,[(264,8.4),(174,8.4)],'met',8,smooth=20)
    for i in range(8):
        t=TAU*(i+.5)/8;d=X*math.cos(t)+Y*math.sin(t);
        if i%2==0:
            sweep([P(y)+d*7.6*s for y in(180,260)],[d]*2,.030,.022,'met2',bev=.004)
    for i in range(4):
        t=TAU*i/4;d=X*math.cos(t)+Y*math.sin(t)
        for y in(189,207,234,256):dome_(P(y)+d*8.1*s,d,.021,'yel')
    for y in(268,459,667):L(y+5,y-5,[(y+5,8.4),(y+4.2,9.8),(y-4.2,9.8),(y-5,8.4)],'gold',40);[dome_(P(y)+(X*math.cos(t)+Y*math.sin(t))*9.7*s,X*math.cos(t)+Y*math.sin(t),.017) for t in [TAU*(i+.5)/4 for i in range(4)]]
    pr=[]
    y=455
    while y>273:pr+=[(y,7.0),(y-1,7.7),(y-7.5,7.7),(y-8.6,7.0)];y-=9
    L(456,272,[(456,7)]+pr+[(272,7)],'wrap',32);L(664,462,[(664,7),(462,7)],'pipe',32)
    L(702,670,[(702,.3),(684,9),(681,8.4),(674,7.4),(670,7.4)],'met',36)
# ---- 丸盾：盾の資料（直径306px）
SS=.627*FS
def shield(G,d,f,n,arm):
    """G=取っ手の中心 d=前腕の向き f=前の向き n=表の向き arm=前腕のまん中"""
    BONE[0]='shield';n0=len(PARTS);n=(n-d*n.dot(d)).normalized();f=n.cross(d).normalized();f=f if f.dot(V((0,-1,0)))>0 else -f
    # 裏の面から前腕の中心までの距離
    hc=66;O=arm+n*(hc*SS);O=O+d*((G-d*84*SS-O).dot(d));O=O+f*((arm-O).dot(f))
    import arms;arms.SHF=(O,d,f,n)
    P=lambda a,b,h=0:O+(d*a+f*b+n*h)*SS
    def L(pr,m,k=96,**kw):
        R=pr if pr[-1][1]<1 or pr[0][1]<1 else pr+[pr[0]]      # 輪は断面を閉じる（穴をふさがない）
        us=[TAU*i/k for i in range(k)];V_=[O+(d*math.cos(t)*r+f*math.sin(t)*r+n*h)*SS for h,r in (R if R is pr else pr) for t in us];m_=len(pr);nn=m_ if R is not pr else m_-1
        return mesh(V_,[(a*k+b,a*k+(b+1)%k,((a+1)%m_)*k+(b+1)%k,((a+1)%m_)*k+b) for a in range(nn) for b in range(k)],m,**{'bev':0,'smooth':28,**kw})
    f_=lambda r:16*(1-(r/153)**2)                      # 表のふくらみ
    R=[153,140,120,100,80,60,45,30,15,.05]
    vs=[(f_(r),r) for r in R];L(vs+[(f_(r)-7,r) for r in R[::-1]],'yel')
    L([(-9,150),(-9,153),(-3,155),(4,155),(6.5,152),(f_(132)+4.5,133),(f_(132)+3.5,131),(f_(132)-1,131)],'gold');L([(-9,151),(-10.5,148),(-10,138),(-6,137),(-4,140)],'gold')
    L([(f_(72),71),(f_(71)+5,70.5),(f_(68)+5.5,69),(f_(54)+5.5,54),(f_(54)+4.5,52),(f_(54),52)],'gold')
    L([(f_(52)+1,52),(f_(50)+2.5,50),(f_(34)+3,33),(f_(34)+7,31),(42,10),(53,4),(56,.05)],'yel',80)
    for i in range(8):
        t=TAU*i/8;e=d*math.cos(t)+f*math.sin(t);q=[O+(e*r+n*(f_(r)))*SS for r in(66,80,96,112,134)];sweep(q,[n]*5,15.5*SS,4.6*SS,'gold',bev=.004)
        for r in(83,101,119):dome_(O+(e*r+n*(f_(r)+4.4))*SS,n,.019)
        t+=TAU/16;e=d*math.cos(t)+f*math.sin(t);dome_(O+(e*42+n*(f_(42)+2.6))*SS,n,.019,'yel');dome_(O+(e*61+n*(f_(61)+5.2))*SS,n,.018)
    for i in range(16):t=TAU*(i+.5)/16;e=d*math.cos(t)+f*math.sin(t);dome_(O+(e*142+n*(f_(142)+4.6))*SS,n,.021)
    # 裏：鉄の帯・ふちの帯・まん中の円板
    b_=lambda r:f_(r)-7
    pr=lambda r0,r1,h:[(b_(r0)+1,r0),(b_(r0)-h,r0),(b_(r1)-h,r1),(b_(r1)+1,r1)]
    L(pr(120,136,4.5),'met');L(pr(.05,50,4),'met',64);L(pr(.05,34,8),'yel2',56)
    for i in range(8):
        t=TAU*i/8;e=d*math.cos(t)+f*math.sin(t);q=[O+(e*r+n*b_(r))*SS for r in(40,60,80,100,128)];sweep(q,[-n]*5,14*SS,3.6*SS,'met',bev=.003)
        for r in(60,88,128):dome_(O+(e*r+n*(b_(r)-(3.8 if r<120 else 4.6)))*SS,-n,.017,'yel')
        t+=TAU/16;e=d*math.cos(t)+f*math.sin(t);dome_(O+(e*26+n*(b_(26)-8))*SS,-n,.016,'yel')
    tone.paint(PARTS[n0:],'shield',lambda p:((190+(p-O).dot(f)/SS,378+(p-O).dot(d)/SS),)*3,.40);BONE[0]='shgrip'
    # 取っ手：にぎる棒と、両はしの曲がった受け
    hg=(O-G).dot(n)/SS;ga=(G-O).dot(d)/SS;gb=(G-O).dot(f)/SS;q=lambda b,h:P(ga,gb+b,-h)
    for g in(-1,1):
        z=b_(math.hypot(ga,gb+g*50));hull([P(ga+x,gb+g*(50+e),z-h) for x in(-20,20) for e in(-14,14) for h in(-3,4)],'gold',bev=.006);[dome_(P(ga+x,gb+g*(50+e),z-4),-n,.017) for x in(-13,13) for e in(-8,8)]
        tubel([q(g*50,-z+2),q(g*50,hg*.45),q(g*50,hg-14),q(g*48.5,hg-6),q(g*44,hg-1),q(g*37,hg)],8.4*SS,'pipe',n=16,closed=False)
        lathe(q(g*50,-z+3),q(g*50,-z+12),[(0,11.5*SS),(1,10*SS)],'gold',n=24,bev=0)
    pr=[];N=11
    for i in range(N):t0=i/N;pr+=[(t0+.002,9.0),(t0+.02,10.2),(t0+.072,10.2),(t0+.088,9.0)]
    lathe(q(-38,hg),q(38,hg),[(0,9*SS)]+[(t,r*SS) for t,r in pr]+[(1,9*SS)],'wrap',n=24,bev=0,smooth=40)
    # 革のベルト：前腕をしめる
    a0=(arm-O).dot(d)/SS;rx,rh=51,52;pts=[];ns_=[]
    zb=-b_(70)
    for i in range(41):
        t=math.radians(-68+(360-44+0)*0+ (316)*i/40) if 0 else math.radians(-62+304*i/40)
        b=rx*math.cos(t);h=hc+rh*math.sin(t);pts.append(P(a0,b,-h));ns_.append((f*math.cos(t)-n*math.sin(t)).normalized())
    foot=lambda g:[P(a0,g*56,-zb-3)]
    ar=[math.radians(a) for a in range(0,181,9)];pts=[P(a0,rx,-(zb+1)),P(a0,rx,-(zb+(hc-zb)*.5))]+[P(a0,rx*math.cos(t),-(hc+rh*math.sin(t))) for t in ar]+[P(a0,-rx,-(zb+(hc-zb)*.5)),P(a0,-rx,-(zb+1))]
    c_=P(a0,0,-hc);ns_=[f,f]+[(f*math.cos(t)-n*math.sin(t)).normalized() for t in ar]+[-f,-f];sweep(pts,ns_,25*SS,3.4*SS,'belt',bev=.004)
    for g in(-1,1):hull([P(a0+x,g*(62+e),-(zb+h)) for x in(-15,15) for e in(-13,13) for h in(-4,4)],'gold',bev=.006);[dome_(P(a0+x,g*66,-(zb+4)),-n,.016) for x in(-8,8)]
    # バックル
    t=math.radians(78);nb=(f*math.cos(t)-n*math.sin(t)).normalized();sb=d.cross(nb).normalized();cb=P(a0,rx*math.cos(t),-(hc+rh*math.sin(t)))+nb*4*SS;C4=[cb+d*x*SS+sb*y*SS for x,y in((-17,-13),(17,-13),(17,13),(-17,13))];sweep(C4,[nb]*4,5*SS,4*SS,'gold',closed=True,bev=.003);sweep([cb-sb*14*SS+nb*3*SS,cb+sb*13*SS+nb*3*SS],[nb]*2,3.4*SS,2.4*SS,'gold',bev=.002)
    for y in(26,):sweep([cb+d*x*SS+sb*y*SS-nb*5*SS for x in(-15,15)],[nb]*2,8*SS,5*SS,'belt',bev=.004)
# ---- 銃：銃の資料の px（右の図：左が銃口）。ふだんは背中に斜めにかける
SG=.335*FS;SC=.400*FS                              # 長さと太さの倍率（全身の4面図に合わせる）
GO=V((0,0,0));GX=V((0,-1,0));GY=V((0,0,1));GZ=V((-1,0,0))
GR=(720,125)                                       # 銃の座標の原点
GP=lambda x,y,z=0:GO+GX*(GR[0]-x)*SG+(GY*(GR[1]-y)+GZ*z)*SC
def gun():
    BONE[0]='gun';n0=len(PARTS);P=GP;S=SC
    H=lambda L,m='met',**k:hull([P(*p) for p in L],m,**{'bev':.005,**k})
    cy=lambda x0,x1,y,pr,m='met',z=0,n=36,**k:lathe(P(x0,y,z),P(x1,y,z),[(t,r*S) for t,r in pr],m,n=n,**{'bev':0,'smooth':32,**k})
    zp=lambda x,y,z,r=.014,m='rivet':[dome_(P(x,y,g*z),GZ*g,r,m) for g in(-1,1)]
    # 銃身
    AY=105;cy(152,715,AY,[(0,15.2),(1,16.4)],'pipe');cy(140,156,105,[(0,15.6),(.06,17.2),(.90,17.2),(1,16.2)],'gold',n=40);cy(139,170,105,[(0,14.5),(.02,15.6),(1,15.6)],'pipe',n=36) if 0 else None;cy(139.4,146,105,[(0,10.8),(1,10.8)],'dark',n=28);0
    H([(x,y,z) for x,y in((161,88),(188,90),(161,80),(177,76),(163,75),(177,73),(178,80)) for z in(-3.4,3.4)],'met',bev=.003)
    # 木の先台
    def wood(rows,**k):
        R=[]
        for x,yt,yb,w,e in rows:cyy=(yt+yb)/2;h=(yb-yt)/2;R.append([P(x,cyy+h*spw(math.sin(t),e),w*spw(math.cos(t),e)) for t in [TAU*i/40 for i in range(40)]])
        return loft(R,'wood',**{'bev':.006,'ang':40,'smooth':50,**k})
    wood([(212,106,143,18,2.8),(400,107,146,20,2.8),(560,107,149,21.5,2.8),(712,106,153,23,2.8)])
    H([(x,y,z) for x,y,z_ in((186,110,14),(222,110,18),(186,128,12),(196,133,13),(222,140,17)) for z in(-z_,z_)],'gold',bev=.007,seg=3)
    def band(x0,x1,y0,y1,w):
        pts=[(math.sin(t),math.cos(t)) for t in [TAU*i/44 for i in range(44)]];f=lambda x,k:[P(x,(y0+y1)/2+(y1-y0)/2*k*spw(s_,2.6),w*k*spw(c_,2.6)) for s_,c_ in pts];loft([f(x0,.96),f(x0,1.0),f(x1,1.0),f(x1,.96)],'gold',bev=.004,ang=30,smooth=35);zp((x0+x1)/2,123,w)
    band(213,233,86.5,147.5,21.5);band(373,392,85.5,147.5,22.5);band(533,552,85,150,23.8)
    # 込め矢
    cy(156,290,140,[(0,6),(.02,7),(.10,7),(.13,4.6),(1,3.8)],'met',n=20)
    # 負い環
    def ringD(x,y,h=26):lathe(P(x,y,-9),P(x,y,9),[(0,4.5*S),(1,4.5*S)],'met',n=16,bev=0);H([(x+a,y+b,z) for a in(-4,4) for b in(-7,2) for z in(-4,4)],'met');tubel([P(x,y+2+(h-4)*(.5-.5*math.cos(t)),9.5*math.sin(t)) for t in [TAU*i/28 for i in range(28)]],2.4*S,'met',n=10)
    ringD(382.5,153);ringD(1120,233)
    # 照尺
    H([(x,y,z) for x,y in((626,95),(690,95),(628,86),(688,86)) for z in(-9,9)],'met',bev=.004);H([(x,y,z) for x,y in((630,86),(684,87),(631,79),(683,83)) for z in(-5.5,5.5)],'yel',bev=.004);H([(x,y,z) for x,y in((686,86),(692,86),(688,75),(693,74)) for z in(-8,8)],'met',bev=.003);lathe(P(677,82.5,-10),P(677,82.5,10),[(0,6*S),(.15,6.4*S),(.85,6.4*S),(1,6*S)],'pipe',n=22,bev=0);lathe(P(634,82,-8),P(634,82,8),[(0,3.4*S),(1,3.4*S)],'pipe',n=16,bev=0)
    # 機関部
    cy(705,724,104,[(0,17.5),(.2,19),(1,19)],'yel2')
    H([(x,y,z) for x,y,z_ in((714,94,15),(746,94,15),(714,84.5,9),(746,84.5,9),(714,108,23),(836,108,23),(714,156,23),(840,156,23),(836,100,20)) for z in(-z_,z_)],'met',bev=.008,seg=3)
    cy(742,822,103,[(0,14),(1,14)],'pipe');H([(x,y,z) for x,y,z_ in((815,84,9),(832,84,9),(812,92,17),(835,92,17),(812,110,23),(835,110,23)) for z in(-z_,z_)],'met',bev=.006);[H([(x,y,g*z) for x in(745,814) for y in(98,110) for z in(14,20)],'yel2',bev=.003) for g in(-1,1)]
    # 右：横にねた弾の筒と枠
    H([(x,y,z) for x,y in((680,120),(692,117),(712,118),(722,107),(833,107),(833,157),(722,157),(712,139),(690,137),(680,133)) for z in(20,26)],'met',bev=.004);cy(738,812,128,[(0,14),(.02,15.5),(.08,15.5),(.09,13.6),(.14,13.6),(.15,15),(.20,15),(.21,13),(.95,13),(.96,14.5),(1,14.5)],'pipe',z=23,n=36);cy(716,742,128,[(0,8.5),(1,8.5)],'yel',z=24,n=24);H([(x,y,z) for x in(818,834) for y in(103,159) for z in(22,31)],'met',bev=.006)
    for x,y,z in((726,114,26),(726,147,26),(685,127.5,26),(825,107,31),(825,150,31)):bolt(P(x,y,z),GZ,.026,'pipe',True,.012)
    # 左：真ちゅうの当て板
    H([(x,y,-z) for x,y in((680,120),(712,120),(717,109),(734,109),(740,120),(815,120),(815,136),(690,137),(680,133)) for z in(20,26)],'gold',bev=.004);H([(x,y,-z) for x in(815,834) for y in(107,172) for z in(20,28)],'gold',bev=.006);H([(x,y,-z) for x,y in((716,136),(738,136),(734,157),(720,157)) for z in(20,25)],'met',bev=.004)
    for x,y,z,r in((685,127.5,26,.026),(725,127,26,.038),(754,127,26,.022),(824,113,28,.024),(824,145,28,.024),(824,163,28,.024)):bolt(P(x,y,-z),-GZ,r,'gold',True,.012)
    # 弾倉
    H([(x,y,z) for x,y in((747,150),(818,150),(819,193),(747,176)) for z in(-14,14)],'yel2',bev=.006)
    H([(x,y,z) for x,y in((744,176),(820,193),(820,198),(744,181)) for z in(-16,16)],'met',bev=.004)
    for g in(-1,1):
        for x in(767,804):sweep([P(x,160,g*14),P(x,180-(6 if x<780 else 0),g*14)],[GZ*g]*2,6*S,.004,'dark',bev=0)
    # 木：機関部の後ろから、細い首、ふくらみ、銃床
    def st(L):   # 上と下の線と幅
        f=cr([(x,a,b,w) for x,a,b,w in L]);xs=[L[0][0]+(L[-1][0]-L[0][0])*i/64 for i in range(65)];return wood([(x,*f(x),2.35) for x in xs],bev=0)
    st([(832,90,156,23.5),(870,90,157,23.5),(905,98,160,23),(930,108,166,21.5),(955,124,176,20.5),(975,133,194,20),(988,135.5,206,20),(1000,132,206,20.5),(1012,124.5,201,21),(1024,122,199,21.5),(1060,122.5,210,22.5),(1120,124.5,227,23.5),(1184,127.5,246,24)])
    H([(x,y,z) for x in(838,846) for y in(92,150) for z in(-23,23)],'met',bev=.004) if 0 else None
    # 撃鉄と側板（両側）
    for g in(-1,1):
        B=[(836,103),(852,104),(890,110),(912,122),(923,136),(912,143),(890,145),(836,142)];H([(x,y,g*z) for x,y in B for z in(21,25.5)],'yel2',bev=.004);[dome_(P(x,y,g*25.5),GZ*g,.013,'pipe') for x,y in((840,108),(843,137.5),(889,136),(891,119),(914,135))]
    H([(x,y,z) for x,y in((848,120),(866,112),(884,126),(866,142),(852,134)) for z in(25,31)],'met',bev=.006) if 0 else None
    lathe(P(867,126,25),P(867,126,33),[(0,14.5*S),(.7,14.5*S),(1,13*S)],'met',n=36,bev=0,smooth=32);bolt(P(867,126,33),GZ,.042,'pipe',True,.016)
    Hm=[P(x,y,31) for x,y in((860,128),(854,112),(853,98),(857,86),(858,78))];tubel(Hm,lambda t:(8.2-1.6*t)*S,'met',n=14,closed=False,sq=.62)
    tubel([P(x,y,30) for x,y in((829,72),(834,69),(842,67.5),(851,70),(858,74),(864,72),(868,65),(870,57),(874,51.5))],lambda t:(6.6-3.6*max(0,(t-.45)/.55))*S,'met',n=14,closed=False);H([(x,y,z) for x,y in((824,77),(831,70),(837,75),(829,82)) for z in(22,33)],'met',bev=.004);cy(822,834,86,[(0,4),(1,5)],'met',z=22,n=14)
    lathe(P(867,126,-25),P(867,126,-31),[(0,14.5*S),(.7,14.5*S),(1,13*S)],'met',n=36,bev=0,smooth=32);bolt(P(867,126,-31),-GZ,.042,'pipe',True,.014)
    # 上の細い板
    H([(x,y,z) for x,y in((834,88),(880,88),(882,93),(834,93)) for z in(-7,7)],'met',bev=.004);H([(x,y,z) for x,y in((878,90),(884,90),(886,96),(878,96)) for z in(-6,6)],'yel',bev=.003);H([(x,y,z) for x,y in((906,97),(916,95),(920,101),(906,103)) for z in(-7,7)],'yel',bev=.003);H([(x,y,z) for x,y in((880,92),(945,115),(944,119),(880,96)) for z in(-7,7)],'met',bev=.004)
    # 用心金・引き金
    G_=[(842,160),(844,172),(852,184),(866,192),(882,195),(897,192),(907,183),(911,172),(913,164),(922,163)];tubel([P(*p) for p in G_],3.4*S,'gold',n=12,closed=False,sq=1);tubel([P(*p) for p in((905,186),(912,193),(916,202),(915,211))],lambda t:(3.6-.8*t)*S,'gold',n=12,closed=False);H([(x,y,z) for x,y in((838,154),(935,162),(965,178),(963,182),(930,168),(838,161)) for z in(-7,7)],'gold',bev=.004)
    tubel([P(*p) for p in((878,156),(887,162),(890,171),(886,181),(882,186))],lambda t:(3.6-1.2*t)*S,'met',n=12,closed=False);tubel([P(*p) for p in((831,166),(836,176),(838,186),(840,192))],lambda t:(4.4-1.8*t)*S,'met',n=12,closed=False);lathe(P(838,165,-10),P(838,165,10),[(0,6*S),(1,6*S)],'met',n=20,bev=0)
    # 床尾：真ちゅう・右の留め金
    f=lambda x,yt,yb,w:[P(x,(yt+yb)/2+(yb-yt)/2*spw(math.sin(t),2.4),w*spw(math.cos(t),2.4)) for t in [TAU*i/40 for i in range(40)]];loft([f(1177,126.5,245,24.4),f(1177,125.5,246,26),f(1186,125.5,250,26.4),f(1197,127,251,25.5),f(1203,134,246,21)],'gold',bev=.005,ang=30,smooth=40);H([(x,y,z) for x,y in((1148,122),(1184,124),(1184,128),(1148,126)) for z in(-8,8)],'gold',bev=.004);dome_(P(1158,122.5,0),GY,.018)
    for y in(151,218):zp(1190,y,25.5,.018)
    H([(x,y,z) for x,y in((1130,154),(1142,154),(1144,196),(1127,196)) for z in(20,26.5)],'gold',bev=.005);dome_(P(1136,157,26.5),GZ,.016);tubel([P(1136+12*math.cos(t),198+10*math.sin(t),27) for t in [math.pi*i/14 for i in range(15)]],2.4*S,'pipe',n=10,closed=False);lathe(P(1122,196,26),P(1150,196,26),[(0,3.4*S),(1,3.4*S)],'pipe',n=14,bev=0)
