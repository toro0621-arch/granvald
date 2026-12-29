"""カービン銃・刀と鞘・丸盾。どれも資料の px"""
from lib import *
import tone
from math import cos,sin
# ---- カービン銃
kg=.36*FS;GR=(352,320)
G_={}
def GP(x,y,z=0):return G_['O']+G_['X']*(GR[0]-x)*kg+G_['Y']*(GR[1]-y)*kg-G_['Z']*z*kg   # z=銃の左がわが＋
def gun(O,X,Y):
    BONE[0]='gun';X=V(X).normalized();Y=(V(Y)-X*V(Y).dot(X)).normalized();G_.update(O=V(O),X=X,Y=Y,Z=X.cross(Y));P=GP;L_=-G_['Z'];Zr=G_['Z']
    H=lambda L,m='gun',**k:hull([P(*p) for p in L],m,**{'bev':.005,'seg':2,**k})
    S=lambda L,z,m='gun',**k:H([(x,y,s*z) for x,y in L for s in(-1,1)],m,**k)
    def PL(L,z,m='gun',**k):return plate([P(x,y,z) for x,y in L],-L_*(-1)*0+Zr*(2*z*kg),m,**{'bev':.005,'seg':2,**k})
    T=lambda x0,x1,y,pr,m='gun',n=32,z=0,**k:lathe(P(x0,y,z),P(x1,y,z),[((x-x0)/(x1-x0),r*kg) for x,r in pr],m,n=n,**{'bev':0,'smooth':32,**k})
    # 銃口
    T(40,84,257,[(40,5.2),(40,8.0),(41,8.6),(66,8.6),(67,7.6),(69,7.6),(70,8.6),(73,8.6),(74,7.6),(75.5,7.6),(76.5,8.8),(83,8.8),(84,7)],n=40);T(39.8,60,257,[(39.9,.1),(39.9,5),(60,5)],'dark',20)
    for i in range(6):
        t=TAU*(i+.5)/6;d=Y*cos(t)+Zr*sin(t);sweep([P(x,257)+d*8.55*kg for x in(45,54,64)],[d]*3,3.0*kg,.002,'dark',bev=0)
    T(84,142,257,[(84,6.1),(142,6.1)],'mag')
    # 照星
    T(118,137,257,[(118,8),(119,8.8),(136,8.8),(137,8)]);S([(121,250),(135,250),(136,232),(131,218),(126,216),(122,220)],3.6,bev=.006);S([(122,240),(136,240),(136,252),(122,252)],6.5);T(117,122,244,[(117,3),(122,3)],'mag',16,z=0);S([(118,262),(134,262),(134,272),(118,272)],5);T(116,120,269,[(116,3.4),(120,3.4)],'mag',16)
    # 被筒：8角の筒に、4面のレール
    def oc(x,k=1):return [P(x,258.5+dy*k,z*k) for z,dy in((-7,-20),(7,-20),(12,-12),(12,12),(7,19),(-7,19),(-12,12),(-12,-12))]
    loft([oc(x,k) for x,k in((137,.94),(139,1),(240,1),(242,.96))],'gun',bev=.006)
    n=17
    for i in range(n):
        x=140+i*(100/(n-.4));S([(x,233),(x+3.6,233),(x+3.6,239),(x,239)],6.4,bev=.002,seg=1);S([(x,276),(x+3.6,276),(x+3.6,280.5),(x,280.5)],6.4,bev=.002,seg=1)
    S([(138,235.4),(241,235.4),(241,241),(138,241)],5.4);S([(138,275),(241,275),(241,278.6),(138,278.6)],5.4)
    for s in(-1,1):
        H([(x,y,s*z) for x in(142,238) for y,z in((248,11),(266,11),(249.5,13.4),(264.5,13.4))])
        for i in range(12):x=151+i*6.6;H([(x+a,y,s*z) for a in(0,3.6) for y,z in((248.5,12.6),(265.5,12.6),(249.5,15.6),(264.5,15.6))],bev=.002,seg=1)
        for x in(142.5,236):H([(x+a,257+b,s*z) for a in(-5.5,5.5) for b in(-5.5,5.5) for z in(12,15.4)],bev=.004);dome_(P(x,257,s*15.4),L_*s,.020,'mag')
        for x0 in(146,163,180,197,212):
            for y,z,w in((244.6,10.4,3.0),(269.6,11.2,2.6)):
                nn=(L_*s*.8+Y*(.6 if y<257 else -.6)).normalized();c0,c1=P(x0,y,s*z),P(x0+9.5,y,s*z);sweep([c0+nn*.004,c1+nn*.004],[nn]*2,w*kg,.003,'dark',bev=0)
    # 上の機関部
    H([(x,y,s*z) for s in(-1,1) for x in(242,360) for y,z in((237,5.5),(243,8.4),(262,8.8),(268,8.4))]+[(370,y,s*z) for s in(-1,1) for y,z in((244,6),(262,8))],bev=.010,seg=3)
    T(241,368,254,[(241,8),(242,9.4),(362,9.4),(368,7.5)],n=36)
    S([(242,235.4),(352,235.4),(352,240),(242,240)],5.4)
    for i in range(18):x=244+i*6.1;S([(x,233),(x+3.6,233),(x+3.6,238),(x,238)],6.4,bev=.002,seg=1)
    H([(260,246,9),(273,246,9),(260,252,9),(273,252,9),(260,246,11.6),(273,246,11.6),(260,251,11.6),(273,251,11.6)],'mag');S([(344,235),(362,235.5),(364,240),(344,241.5)],7.5,'gun');S([(357,234),(363,234),(363,238),(357,238)],10,'mag')
    # 下の機関部
    PL([(243,263),(370,266),(371,278),(360,281),(355,292),(330,292),(296,290),(293,311),(248,302),(250,286),(246,280)],7.6,bev=.006)
    H([(x,y,s*8.7) for s in(-1,1) for x,y in((249,300),(293,309),(293,312.5),(248,304))],bev=.004)
    for s in(1,):
        H([(x,y,z) for x,y in((275.5,266),(285,266),(285,279),(275.5,279)) for z in(7,8.6)],bev=.003);H([(x,y,z) for x,y in((276,281),(299,280),(299,283.5),(282,285),(277,287)) for z in(7,9.2)],'mag',bev=.004);H([(x,y,z) for x,y in((294,260),(299,260),(299,276),(294,276)) for z in(7,10.2)],'mag',bev=.004)
        lathe(P(337,279,7),P(337,279,10.6),[(0,4*kg),(.8,4*kg),(1,3.2*kg)],'mag',n=24,bev=0);H([(x,y,z) for x,y in((326,277.6),(349,277.6),(349,280.4),(326,280.4)) for z in(7,9.6)],'mag',bev=.003)
        for x,y in((248,273),(351,271),(306,277),(318,284)):dome_(P(x,y,7.6),L_,.012,'mag')
    H([(x,y,-z) for x,y in((262,247),(300,247),(300,260),(262,260)) for z in(8,9.9)],'mag',bev=.004)
    # 引き金と用心がね
    tubel([P(*p) for p in((295,292),(295,304),(299,309.5),(310,310),(322,309.5),(327,305),(329,292))],2.0*kg,'gun',n=10,closed=False);tubel([P(*p) for p in((314,290),(317,296),(316.5,302),(313.5,306))],1.9*kg,'mag',n=10,closed=False)
    # 弾倉
    M_=[(270.5,303,0),(269.5,318,2),(267.5,334,6),(264,350,11),(260,367,15)];R=[]
    for x,y,an in M_:
        an=math.radians(an);dx,dy=cos(an),sin(an);R.append([P(x+dx*u,y+dy*u,z) for u,z in((-20,-4.4),(-18,-5.4),(18,-5.4),(20,-4.4),(20,4.4),(18,5.4),(-18,5.4),(-20,4.4))])
    loft(R,'mag',bev=.006,ang=30,smooth=30)
    for u in(-9,3.5,13):
        for s in(-1,1):
            q=[];
            for x,y,an in M_[1:]:an=math.radians(an);q.append(P(x+cos(an)*u,y+sin(an)*u-(3 if y>360 else 0),s*5.4))
            sweep(q,[L_*s]*4,2.2*kg,.004,'gun',bev=.001)
    # にぎり
    H([(x,y,s*z) for s in(-1,1) for x,y,z in((332,290,7),(355,290,7),(337,304,8),(357,300,8),(349,330,9),(371,329,9),(354,347,9),(379,341,9),(352,352,8),(381,343.5,8))],'grip',bev=.012,seg=3);H([(x,y,s*6) for s in(-1,1) for x,y in((336,318),(334,324),(341,324))],'grip',bev=.004)
    # 銃床
    T(370,392,257,[(370,10),(372,11.6),(378,11.6),(379,9.4),(382,9.4),(383,10.6),(387,10.6),(388,9),(392,9)],'mag',30)
    H([(x,y,s*z) for s in(-1,1) for x,y,z in((387,245,7),(478,244,7),(387,252,11),(474,252,11),(396,270,9.5),(474,270,9.5),(388,266,9.5))],bev=.010,seg=3)
    PL([(396,268),(474,268),(474,316),(470,316),(442,290),(440,300),(436,300),(424,282),(402,283),(398,280)],5.2,bev=.006);H([(x,y,s*z) for s in(-1,1) for x,y,z in((472,243,9),(483,243,8),(472,317,9),(483,317,8),(484,247,9),(484,313,9))],'gun2',bev=.010,seg=3)
    for s in(-1,1):sweep([P(440,277,s*5.3),P(463,277,s*5.3)],[L_*s]*2,3*kg,.002,'dark',bev=0);dome_(P(458,289,s*5.2),L_*s,.022,'mag')
    S([(412,283),(417,283),(417,292),(412,292)],2.5,'mag')
    # 照準の筒
    y=211;T(222,353,y,[(222,11),(222,13.2),(224,13.7),(244,13.7),(262,9.6),(266,8.4),(282,8.4),(284,11.6),(297,11.6),(299,8.4),(318,8.4),(322,11.4),(334,11.4),(335,10.4),(337,11.6),(351,11.6),(353,10.4)],n=48);T(221.6,226,y,[(222.2,.1),(222.4,11.4),(226,11.4)],'lensb',40);T(349,353.4,y,[(350,9.8),(352.9,9.8),(353.0,.1)],'lensb',36)
    lathe(P(290,201),P(290,192),[(0,8*kg),(.55,8*kg),(.6,7*kg),(.7,7.6*kg),(.95,7.6*kg),(1,6.8*kg)],'gun',n=30,bev=0,smooth=32);lathe(P(290,211,-8),P(290,211,-19),[(0,7.6*kg),(.9,7.6*kg),(1,6.6*kg)],'gun',n=30,bev=0,smooth=32);lathe(P(290,211,8),P(290,211,13),[(0,7.6*kg),(.8,7.6*kg),(1,6.6*kg)],'gun',n=30,bev=0,smooth=32)
    for x in(270,309):
        T(x-5,x+5,y,[(x-5,9.6),(x-4.4,10.4),(x+4.4,10.4),(x+5,9.6)],'gun2',36);S([(x-5,218),(x+5,218),(x+5,230),(x-5,230)],5)
        for s in(-1,1):dome_(P(x,206.5,s*9.4),L_*s,.013,'mag')
    S([(265,228),(315,228),(315,236),(313,238),(267,238),(265,236)],7.4,bev=.006)
    for x in(273,307):
        for s in(-1,1):lathe(P(x,233.5,s*7),P(x,233.5,s*9.8),[(0,4.4*kg),(.8,4.4*kg),(1,3.6*kg)],'mag',n=20,bev=0,smooth=32)
    G_['hand']=P
# ---- 刀と鞘
ks=.40*FS;SG=(428,557)
cy_=cr([(50,540),(120,551.5),(200,560.5),(260,563.5),(310,564),(348,563.5),(371,562),(400,559.5),(440,555),(481,550.5)])   # 刀のまん中の線
S_={}
def SP(x,v,z=0,cen=True):
    """x=資料の横 v=まん中の線から刃のほうへ z=厚み"""
    d=(cy_(x+2)[0]-cy_(x-2)[0])/4;n=V((-d,1)).normalized();X=x+n.x*v;Y_=cy_(x)[0]+n.y*v;return S_['O']+S_['X']*(SG[0]-X)*ks+S_['Y']*(SG[1]-Y_)*ks+S_['Z']*z*ks
def sframe():
    a,b=Q(48.8,20,369),Q(79,-56,513);d=(b-a).normalized();up=V((0,0,1));up=(up-d*up.dot(d)).normalized();return a,b,d,up
def sword():
    a,b,d,up=sframe();S_.update(X=d,Y=up,Z=d.cross(up),O=V());S_['O']=a-(SP(481,0)-S_['O']);P=SP;Z=S_['Z']
    BONE[0]='sword'
    # 刀身：峰が厚く、刃が薄い。しのぎの線
    R=[];xs=[52,56,62,70,79,90,110]+list(range(130,351,20))+[352]
    hw=lambda x:9.6 if x>85 else 9.6*min(1,((x-49)/36))**.62
    for x in xs:
        w=hw(x);c=-(9.6-w)*.95;t=min(1,(x-48)/30);q=lambda v,z:P(x,c+v,z)
        R.append([q(-w,1.6*t),q(-w*.35,2.5*t),q(w,.12),q(w,-.12),q(-w*.35,-2.5*t),q(-w,-1.6*t),q(-w*1.06,0)])
    loft(R,'steel',bev=0,smooth=18)
    for s in(-1,1):   # 刃文：刃のほうの明るい帯
        vs=[];k_=4;X_=[78+3.4*i for i in range(80)]
        for x in X_:
            e=1.2+1.1*sin(x*.35)+.7*sin(x*.83)
            for j in range(k_+1):
                v=9.3+(e-9.3)*j/k_;w=9.6;tz=2.5*(w-v)/(w*1.35)+.12;vs.append(P(x,v,s*(tz+.10)))
        mesh(vs,[(i*(k_+1)+j,i*(k_+1)+j+1,(i+1)*(k_+1)+j+1,(i+1)*(k_+1)+j) for i in range(len(X_)-1) for j in range(k_)],'steelh',out=lambda p,s=s:Z*s,bev=0,smooth=60)
        sweep([P(x,-6.2,s*2.05) for x in range(96,346,10)],[Z*s]*25,1.8*ks,.002,'met2',bev=0)
    H=lambda L,m,**k:hull([P(*p) for p in L],m,**{'bev':.006,'seg':2,**k})
    H([(x,v,z) for x in(348,364) for v in(-10.4,10.4) for z in(-3.6,3.6)],'gold')
    def ov(x,rv,rz,n=44,e=2.4):return [P(x,rv*spw(cos(t),e),rz*spw(sin(t),e)) for t in [TAU*i/n for i in range(n)]]
    loft([ov(x,r,r*.86) for x,r in((362.5,22),(363.5,24),(369.5,24),(370.5,22))],'gold',bev=.004,ang=30);loft([ov(x,r,r*.72) for x,r in((360.5,13),(362.5,13))],'gold',bev=.003);loft([ov(x,r,r*.72) for x,r in((370,11.4),(378,11.4),(379,10))],'gold',bev=.004,ang=30)
    # 柄：さめ皮の上に、ひし形のひも巻き
    loft([ov(x,10.0,6.6) for x in range(377,467,6)],'samekawa',bev=0,smooth=50)
    n=9
    for s in(-1,1):
        for g in(-1,1):
            for i in range(n):
                x0=378+i*9.7;pts=[];ns=[]
                for k_ in range(9):
                    t=k_/8;an=math.pi*t;v=-10.2*cos(an)*g;z=s*6.9*sin(an)**.8;x=x0+9.7*t;pts.append(P(x,v,z));ns.append((P(x,v*1.2,z*1.4)-P(x,0,0)).normalized())
                sweep(pts,ns,5.2*ks,.011 if (i+(g>0))%2 else .016,'wrap',bev=.002)
    loft([ov(x,r,r*.68) for x,r in((462,10.6),(464,11.4),(476,11.2),(480,9.6),(481.5,6.5))],'gold',bev=.004,ang=30,smooth=40)
    # 鞘
    BONE[0]='saya';o2=lambda x,rv,rz:[P(x,.8+rv*spw(cos(t),2.6),rz*spw(sin(t),2.6)) for t in [TAU*i/40 for i in range(40)]]
    xs=[40,42,46,52,60]+list(range(75,350,15))+[357.5];rr=lambda x:12.2*(min(1,(x-37)/12)**.45)
    loft([o2(x,rr(x),rr(x)*.56) for x in xs]+[o2(357.5,10.2,4.2),o2(330,10.2,4.2)],'saya',cap=True,bev=.003,ang=40,smooth=40)
    loft([o2(x,rr(x)+1.1,rr(x)*.56+1.1) for x in(38.4,40,43,48,56,60)],'gold',bev=.004,ang=35,smooth=40)
    for x0,x1 in((350,359.4),(306,315),(267,276)):loft([o2(x0,12.6,7.0),o2(x0+.6,13.6,8),o2(x1-.6,13.6,8),o2(x1,12.6,7.0)],'gold',bev=.003,ang=35)
    for x in(310.5,271.5):
        c=P(x,-19.4,0);X_,Y_=S_['X'],S_['Y'];H([(x+a_,v,z) for a_ in(-3,3) for v in(-12,-16) for z in(-2.4,2.4)],'gold');tubel([c+(X_*cos(t)+Y_*sin(t))*5.6*ks for t in [TAU*i/24 for i in range(24)]],1.5*ks,'gold',n=10)
    tubel([P(x,-17.4-1.6*abs(x-291)/15*0,0) for x in(304,298,291,284,278)],1.5*ks,'gold',n=10,closed=False);loft([ov_ for ov_ in [[P(x,-17.4+2.5*cos(t),2.5*sin(t)) for t in [TAU*i/14 for i in range(14)]] for x in(286,296)]],'mount',bev=0)
    # 腰の横の板へ、金具でとめる：板にボルトどめの台座 → 鞘をつかむ輪、後ろの環へ太い棒
    T=bvh([p for p in PARTS if p['bone']=='ss_L']);BONE[0]='saya';h=T.ray_cast(SP(341.5,.8,0),V((-1,0,0)));N=h[1] if h[1].x>0 else -h[1];o=h[0];fy=V((0,1,0));u_=N.cross(fy).normalized();u_=u_ if u_.z>0 else -u_
    B_=lambda f,u,h_:o+(fy*f+u_*u+N*h_)*FS       # f=後ろへ u=上へ h=外へ（全身の資料の px）
    hull([B_(f,u,h_) for f,u in((-10.5,-3.8),(-8,-6),(8,-6),(10.5,-3.8),(10.5,2.6),(8,4.8),(-8,4.8),(-10.5,2.6)) for h_ in(-.8,1.5)],'met',bev=.012,seg=3)
    for f in(-7.8,7.8):
        for u in(-3.4,2.2):bolt(B_(f,u,1.5),N,.034,'pipe',True,.022)
    loft([o2(x,r,q) for x,r,q in((335.4,12.6,7),(336,15,9.6),(348.8,15,9.6),(349.4,12.6,7))],'met',bev=.004,ang=35)
    hull([B_(f,u,1) for f in(-4.8,4.8) for u in(-4.4,3.6)]+[P(x,v,-6.5 if (P(338,0,-6.5).x<P(338,0,6.5).x) else 6.5) for x in(337,348) for v in(-7,7)],'met',bev=.008)
    for v in(-14.4,15.6):   # 輪をしめるボルト
        c=P(342.4,v,0);d=(P(342.4,v,0)-P(342.4,0,0)).normalized();hull([c+S_['X']*a*ks+S_['Z']*b*ks+d*e*ks for a in(-4,4) for b in(-5,5) for e in(-1.5,3.4)],'met',bev=.006,seg=2);dome_(c+d*3.2*ks,d,.026,'pipe')
    a_=B_(8.4,-.6,2.4);b_=P(310.5,-24.2,0);lathe(B_(8.4,-.6,.5),B_(8.4,-.6,3.6),[(0,2.5*FS),(.8,2.5*FS),(1,2.0*FS)],'met',n=24,bev=0,smooth=32);d=(b_-a_).normalized()
    lathe(a_,b_,[(0,1.05*FS),(1,1.05*FS)],'pipe',n=18,bev=0);lathe(a_.lerp(b_,.30),a_.lerp(b_,.72),[(0,1.3*FS),(.1,1.75*FS),(.9,1.75*FS),(1,1.3*FS)],'met',n=6,bev=.003);tubel([b_+(d*cos(t)+S_['Z']*sin(t))*3.4*ks for t in [TAU*k_/20 for k_ in range(20)]],1.5*ks,'pipe',n=10)
# ---- 丸盾
kd=.315*FS
SH_={}
def shield(c,d,n):
    """c=前腕のまん中 d=前腕の向き n=表の向き"""
    BONE[0]='shield';n0=len(PARTS);n=V(n);n=(n-d*n.dot(d)).normalized();f=n.cross(d).normalized();f=f if f.y<0 else -f;O=c+n*(66*kd);up=-d;SH_.update(O=O,d=d,n=n,f=f)
    P=lambda x,y,h=0:O+(f*x+up*y+n*h)*kd
    fz=lambda r:17*(1-(r/135)**2)
    U=[TAU*i/112 for i in range(112)];ringp=lambda r,h:[P(r*cos(t),r*sin(t),h) for t in U]
    def L(pr,m,closed=False,**k):
        R=pr+([pr[0]] if closed else []);V_=[p for h,r in R for p in ringp(r,h)];N=112;c_=len(R);cen=O
        return mesh(V_,[(a*N+b,a*N+(b+1)%N,(a+1)*N+(b+1)%N,(a+1)*N+b) for a in range(c_-1) for b in range(N)],m,**{'bev':0,'smooth':28,**k})
    rs=[.05,12,25,40,55,70,85,98.5];L([(fz(r),r) for r in rs]+[(fz(100)-2.5,99.2),(fz(100)-2.5,101.2),(fz(102),102)]+[(fz(r),r) for r in(112,124,131)]+[(fz(r)-9,r) for r in(131,110,90,60,30,.05)],'yel')
    # 金のふちと8つのつめ
    L([(-9,128),(-10.5,132),(-9,135),(-3,136),(3.5,135),(6.5,132),(fz(122)+4.5,121),(fz(122)+3.5,119.6),(fz(122)-2,119.6)],'gold',True)
    for i in range(8):
        t0=TAU*i/8;hp=lambda r,s,h:P(r*cos(t0)-s*sin(t0),r*sin(t0)+s*cos(t0),h)
        hull([hp(r,s*g,fz(r)+h) for g in(-1,1) for r,s in((104,10),(122,14.5)) for h in(-2,4.4)],'gold',bev=.006,seg=2);bolt(hp(114,0,fz(114)+4.2),n,.040,'met',True,.012)
        t0+=TAU/16
        if i%2==0:hull([hp(r,s,fz(r)+h) for r in(95,100) for s in(-4,4) for h in(-1,1.4)],'met2',bev=.003)
    # 太陽
    def patch(f_,n1,n2,m='redp'):
        vs=[]
        for i in range(n1+1):
            for j in range(n2+1):x,y=f_(i/n1,j/n2);r=math.hypot(x,y);vs.append(P(x,y,fz(r)+.9))
        mesh(vs,[(i*(n2+1)+j,i*(n2+1)+j+1,(i+1)*(n2+1)+j+1,(i+1)*(n2+1)+j) for i in range(n1) for j in range(n2)],m,out=lambda p:n,bev=0,smooth=60)
    L([(fz(r)+.9,r) for r in(.05,14,28,41)],'redp')
    for i in range(16):
        t=TAU*i/16;lg=i%2==0;r1=87.5 if lg else 68;w=9.2 if lg else 6;patch(lambda p,q_:((lambda r,s:(r*cos(t)-s*sin(t),r*sin(t)+s*cos(t)))(47.5+(r1-47.5)*p,w*(1-p*.97)*(2*q_-1))),10,4)
    # 裏：輪と8本の骨、前腕をおさえる金具
    for r in(76,101):L([(fz(r)-10,r-2.4),(fz(r)-13,r-2),(fz(r)-13,r+2),(fz(r)-10,r+2.4)],'met',True)
    for i in range(8):
        t0=TAU*i/8;hp=lambda r,s,h:P(r*cos(t0)-s*sin(t0),r*sin(t0)+s*cos(t0),h);hull([hp(r,s,fz(r)+h) for r in(50,122) for s in(-9,9) for h in(-8,-15)],'met',bev=.006,seg=2);[dome_(hp(r,0,fz(r)-15),-n,.022,'rivet') for r in(66,88,111)]
    hull([P(x,y,h) for x in(-46,46) for y in(-36,36) for h in(8,-3)],'met',bev=.012,seg=3)
    hull([P(x,y,h) for x in(-30,30) for y in(-30,30) for h in(0,-12)],'met2',bev=.010,seg=2)
    for y0 in(-20,20):   # 前腕をまわる帯
        rr=50;Pn=[];Nn=[]
        for i in range(41):
            t=math.radians(-125+250*i/40);e=(-n*cos(t)+f*sin(t))*(1-.09*abs(cos(2*t)));Pn.append(P(0,y0,-66)+e*rr*kd);Nn.append(e.normalized())
        Pn=[P(-40,y0,-6)]+Pn+[P(40,y0,-6)];Nn=[-f]+Nn+[f];sweep(Pn,Nn,15*kd,.030,'mount',bev=.005)
        for s in(-1,1):hull([P(s*x,y0+yy,h) for x in(34,46) for yy in(-10,10) for h in(-3,-15)],'met',bev=.006);dome_(P(s*46,y0,-9),f*s,.022,'rivet')
    tone.paint(PARTS[n0:],'hand',lambda p:((197+(p-O).dot(f)/kd,552-(p-O).dot(up)/kd),)*3,.30)
def hands():
    """刀をにぎる右手と、銃身をささえる左手"""
    import hand as HN,arms as AR
    X,Y,Z=S_['X'],S_['Y'],S_['Z'];ax=(SP(400,0)-SP(440,0)).normalized();o,u=HN.hand(SP(402,0,0),ax,-Y,-Z,'grip','hand_R2');AR.PV['hand_R2']=o;AR.PV['U_R2']=u;AR.PV['Bs']=-Z
    X,Y,Z=G_['X'],G_['Y'],G_['Z'];U=(Z*1.0+X*.22).normalized();Wd=(X-Z*.22).normalized();o,u=HN.hand(GP(196,266,0),Wd,U,-Y,'fore','hand_L2');AR.PV['hand_L2']=o;AR.PV['U_L2']=u
