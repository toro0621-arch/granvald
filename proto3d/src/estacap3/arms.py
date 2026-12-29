"""腕：腕の資料の px。原点＝ひじ。u=外へ（右腕で作って左へ写す）、x=横の図（右が前）、y=高さ"""
from lib import *
import tone,hand as HN
from body import Put,sun
ka=.36*FS;kp=.45*FS;k=ka
a=lambda u,x,y:V((-u*k,-(x-434)*k,(378-y)*k))
def inv(p):y=378-p.z/k;return (120+p.x/k,y),(434-p.y/k,y),(752-p.x/k,y)
H=lambda L,m='yel',**kw:hull([a(*p) for p in L],m,**kw)
def R_(o,L,ray,r=.020,m='rivet'):riv(o,[a(*p) for p in L],ray,r,m)
def lat(g,c,prof,m,n=52,smooth=32):
    us=[u for u,_ in prof];lo,hi=min(us),max(us);return lathe(a(g*lo,*c),a(g*hi,*c),[((u-lo)/(hi-lo),r*k) for u,r in prof],m,n=n,bev=0,smooth=smooth)
def disc(g,r,u0,u1):
    c=(430,378);lat(g,c,[(u0-3,r-3),(u0-2,r-1),(u0,r-1),(u0+.5,r-3)],'met2');lat(g,c,[(u0,r),(u1-3.5,r),(u1-.8,r-2.2),(u1,r-5),(u1-.2,r-6),(u1-2.2,r-7),(u1-2.2,.5)],'gold',64);lat(g,c,[(u1-3,r-8.2),(u1-.6,r-8.2),(u1+.4,r-9.8),(u1+.4,.5)],'gold',56)
    n=V((-g,0,0));p=a(g*(u1+.5),*c);d=V((0,-.70,-.72))*(r-11.5)*k;sweep([p+d,p-d],[n]*2,.036,.004,'met2',bev=0);sweep([p+d*.95,p-d*.95],[n]*2,.020,.0055,'dark',bev=0)
rp=lambda v,p,q:max(0,min(1,(v-p)/(q-p)))
def upper():
    pf=lambda y:(0,433-2.5*(y-279)/75,34,35.5-1.5*(y-279)/75)
    d=lambda t:math.cos(t)
    sm=lambda v:v*v*(3-2*v);bot=lambda t:357-19*sm(rp(d(t),.36,.80))-32*sm(rp(-d(t),.36,.86))
    n=128;U=shell(a,pf,lambda t:279,bot,'yel',n=n,rows=9,e=2.9,fs=1,solid=.035,bev=.007,ang=35)
    loft([ell((0,433,y),r*.985,r,a,44,2.6) for y,r in((284,31),(330,30.5),(334,27))],'met2',bev=0)
    c=loft([ell((0,434,y),r,r,a,60) for y,r in((262,31.5),(263.5,34),(273.5,34),(275,31.5))],'met',bev=.004,ang=40);R_(c,[(900*math.sin(t),434+900*math.cos(t),268) for t in()],F) if 0 else None
    for t in range(0,360,45):
        t=math.radians(t);n_=V((-math.sin(t),-math.cos(t),0));dome_(a(34*math.sin(t),434+34*math.cos(t),268.5),n_,.016)
    loft([ell((0,434,y),r,r,a,44) for y,r in((225,27),(262,27),(280,27))],'met2',bev=0)
    for g in(-1,1):
        r=(g,0,0);p=H([(g*u,x,y) for u in(30,37.5) for x,y in((419,280),(448,280),(451,283),(451,305),(446,310),(421,310),(416,305),(416,283))],'gold',bev=.010,seg=3);R_(p,[(g*900,x,y) for x,y in((422,285),(445,285),(422,304),(445,304))],r,.018)
        ribbon_([U],[a(g*900,430,y) for y in(312,331,350)],r,.036);[line([U],[a(g*900,x,y) for y in(312,331,350)],r,.007) for x in(426.6,433.4)];R_(U,[(g*900,x,342) for x in(418,443)],r,.017)
    H([(g*u,x,y) for g in(-1,1) for u,x,y in((14,466,279.5),(14,469.5,279.5),(9.5,466,296),(9.5,469.3,296))],'met2',bev=.004)
    decal([U],[a(-16,900,y) for y in(320.5,326)],[a(16,900,y) for y in(320.5,326)],F,'redp',.004,n=3)
    line([U],[a(u,-900,y) for u,y in((-18,284),(18,284),(18,314),(-18,314))],BK,.010,closed=True);R_(U,[(g*14,-900,y) for g in(-1,1) for y in(288,310)],BK,.016)
    # 中の棒：前と後ろ
    L=lambda p,q_,pr,m:lathe(a(*p),a(*q_),[(t,r*k) for t,r in pr],m,n=26,bev=0,smooth=32)
    L((0,408.5,316),(0,412,373),[(0,8),(.46,8),(.48,5.2),(1,5.2)],'pipe');L((0,458,328),(0,450,373),[(0,8),(.45,8),(.47,5),(.62,5),(.64,6.5),(1,6.5)],'pipe')
    for g in(-1,1):H([(g*u,x,y) for u in(12.5,18) for x,y in((445,328),(459,328),(405,322),(409,372),(414,386),(446,386),(453,370))],'met',bev=.006)
    H([(g*u,x,y) for g in(-1,1) for u in(26,) for x,y in((410,316),(456,326),(411,360),(452,360),(416,378),(446,378))],'met2',bev=.008)
    lat(1,(430,378),[(-24,17),(24,17)],'met2',40)
def fore():
    P_=cr([(402,37,31,3),(420,40,38,3),(434,42,41.5,2),(441,42,42,1),(452,40,40.5,1),(468,36.5,37,0),(484,35,34.5,0),(506,34,33.5,0)])   # 横、前後、まん中のずれ
    pf=lambda y:(0,430-P_(y)[2]*0+1.5*(y>0)-2*rp(y,402,440)+2.5*rp(y,440,506),P_(y)[0],P_(y)[1]);d=lambda t:math.cos(t)
    sm=lambda v:v*v*(3-2*v);top=lambda t:400+20*sm(rp(d(t),.40,.92))+37*sm(rp(-d(t),.30,.80))
    n=128;U=shell(a,pf,top,lambda t:507,'yel',n=n,rows=13,e=2.7,fs=1,solid=.035,bev=.007,ang=35,smooth=38)
    loft([ell((0,431,y),r,r,a,52,2.5) for y,r in((400,30),(404,33.5),(414,35.5),(430,36),(470,33),(500,31))],'met2',bev=0)
    disc_=[disc(g,21.5,24,38.5) for g in(-1,1)]
    for u0,u1 in((-24.5,-18.5),(18.5,24.5)):lat(1,(430,378),[(u0,19),(u0+1.2,21),(u1-1.2,21),(u1,19)],'met',52)
    lat(1,(430,378),[(-12.3,18.5),(-11.5,19.5),(11.5,19.5),(12.3,18.5)],'met',44)
    H([(g*u,x,y) for g in(-1,1) for u,x,y in((17,436,390),(17,449,395),(20,438,420),(20,454,416),(20,454,420))],'met',bev=.008);H([(g*u,x,y) for g in(-1,1) for u,x,y in((8,446,390),(8,456,395),(8,450,410),(8,459,407))],'pipe',bev=.006)
    H([(g*u,x,y) for g in(-1,1) for u in(20,) for x,y in((415,390),(415,430),(445,392),(445,430),(396,420))],'met2',bev=.008)
    # 折れ目の線、鋲
    for g in(-1,1):
        r=(g,0,0)
        for X in((411,408,414,417,418),(440,446,441.5,441,440)):line([U],[a(g*900,x,y) for x,y in zip(X,(406,436,456,480,504))],r,.010)
        R_(U,[(g*900,x,y) for x,y in((413,413),(435,411.5),(414,440),(438,436),(462,430))],r,.018);b=H([(g*u,x,y) for u in(28,35.8) for x,y in((423,494),(437,494),(439,497),(439,507),(423,507))],'gold',bev=.006)
    R_(U,[(g*19,900,430) for g in(-1,1)],F,.024);R_(U,[(g*17,-900,y) for g in(-1,1) for y in(449,503)],BK,.022)
    H([(g*u,x,y) for g in(-1,1) for u,x,y in((10.5,460,493),(10.5,466.3,493),(14,460,506),(14,466.8,506))],'yel2',bev=.005)
    c=loft([ell((0,433.5,y),r,r,a,64,2.2) for y,r in((505,34),(507,37),(530,37),(536,33.5),(536,28))],'yel',bev=.008,ang=30,seg=2);loft([ell((0,433.5,y),37.35,37.35,a,64,2.2) for y in(510,517)],'redp',cap=False,bev=0,solid=.01)
    loft([ell((0,433.5,y),r,r,a,44) for y,r in((530,27),(541,27),(545,24),(546,18),(556,18))],'met2',bev=.003,ang=35)
    # ひじの後ろ当て
    g_=H([(g*u,x,y) for g in(-1,1) for u,x,y in((17,376,354.5),(18.5,384,356),(29,396,382),(30.5,402,392),(28.5,398,404),(18,384,433),(16,378,432),(17,371,398),(16.5,372,386),(24,380,372),(25,378,412))],'yel',bev=.012,seg=3,ang=14);R_(g_,[(g*u,-900,y) for g in(-1,1) for u,y in((12,362),(12,425))],BK,.021);R_(g_,[(g*900,394,392) for g in(-1,1)],RS,.019) if 0 else [R_(g_,[(g*900,394,392)],(g,0,0),.019) for g in(-1,1)]
    H([(g*u,x,y) for g in(-1,1) for u,x,y in((16,381,361),(24,389,384),(24,388,406),(16,381,428),(19,424,361),(24.5,420,372),(24.5,424,404),(27,404,436),(27,430,436))],'met2',bev=.006)
WR0=a(0,433.5,541)
# ---- 肩アーマー（腕の資料の px を大きめに。v=帯の内がわのふちから外へ）
p_=lambda v,x,y:V((-(72.5-(72-v)*.45)*FS,-((x-437)*.45)*FS,(G0Y-(284+(y-153)*.45))*FS))
def pad():
    BONE[0]='pad_R';n0=len(PARTS)
    # 外の丸い装甲
    def hem(v,x):
        s=abs(x-437);return 259 if s<24 else 259-(s-24)*.42
    D_,rim=dome(p_,(29,437,216),(43.5,52.5,52),hem,29,'yel',n=96,rows=14,solid=.045)
    tubel(rim,.012,'yel2',n=8)
    H_=lambda L,m,**k_:hull([p_(*q) for q in L],m,**k_)
    # 大きな金色の帯：上を通って前後へたれる
    def arc(r,v,n=56):return [p_(v,437+r*math.sin(t),216-r*math.cos(t)) for t in [math.radians(-104+208*i/n) for i in range(n+1)]]
    lo=math.radians(104);sec=[(52,0),(63,0),(63.8,1.5),(63.8,20.5),(63,22),(52,22)]
    def col(r,v):   # 上は半円、下はまっすぐ
        P=[]
        for i in range(61):
            t=-90+180*i/60;t=math.radians(t);P.append(p_(v,437+r*math.sin(t),216-r*math.cos(t)))
        return [p_(v,437-r,248),p_(v,437-r,232)]+P+[p_(v,437+r,232),p_(v,437+r,248)]
    R=[col(*s) for s in sec];n=len(R[0]);m_=len(sec);mesh([p for r_ in R for p in r_],[(j*n+i,j*n+i+1,((j+1)%m_)*n+i+1,((j+1)%m_)*n+i) for j in range(m_) for i in range(n-1)]+[tuple(j*n for j in range(m_)),tuple(j*n+n-1 for j in range(m_))],'gold',bev=.008,ang=30,smooth=35)
    for s in(-1,1):
        H_([(v,437+s*x,y) for v in(18,32) for x,y in((50,221),(58,218),(60,222),(60,243),(50,240))]+[(37,437+s*x,y) for x,y in((50,226),(56,224),(56,239),(50,236))],'gold',bev=.010,seg=3)
        n=V((-.55,-s*.62,.6)).normalized();h=bvh(D_).ray_cast(p_(29,437,216)+n*9,-n);c=h[0];n_=h[1] if h[1].dot(n)>0 else -h[1];sd=n_.cross(V((1,0,0))).normalized();up=sd.cross(n_)
        hull([c+(sd*x+up*y)*FS+n_*z for x,y in((-3.4,-2.2),(3.4,-2.2),(3.4,1.6),(2.2,2.6),(-2.2,2.6),(-3.4,1.6)) for z in(-.03,.028)],'met',bev=.006);dome_(c+n_*.028,n_,.022,'met2')
    # 中の丸い受け
    lat_=lambda v0,v1,r,m:lathe(p_(v0,437,216),p_(v1,437,216),[(0,(r-3)*kp),(.12,r*kp),(.88,r*kp),(1,(r-3)*kp)],m,n=60,bev=0,smooth=32)
    lat_(-16,2,42,'met');lat_(-4,26,47,'met2')
    # 太陽の紋（横から）
    T=bvh(D_)
    def f(x,y):
        q=p_(300,x,y);h=T.ray_cast(q,V((1,0,0)));n=h[1] if h[1].x<0 else -h[1];return h[0]+n*.006
    sun(Put(f,(-1,0,0)),437,226,19,[(b,23,35 if b not in(0,180) else 34.5,2.0,2.0) for b in(2,22.5,45,67.5,90,112.5,135,157.5,178)])
    tone.paint(PARTS[n0:],'arm',lambda p:((120,216),(437-p.y/kp,153+((G0Y-284)-p.z/FS)/.45),(752,216)),.35)
def T_(p):return M.Translation(p)
def rb(d,fw):
    d=V(d).normalized();z=-d;fw=V(fw);y=-(fw-d*fw.dot(d)).normalized();x=y.cross(z);return M((x,y,z)).transposed().to_4x4()
SJ=Q(-53.5,0,311);UL=56*FS;PV={}
def armor(side):
    n0=len(PARTS);pad();BONE[0]='arm_R'
    E=SJ+rb(DU[side],FU[side]).to_3x3()@V((0,0,-UL));MU=T_(E)@rb(DU[side],FU[side]);n=len(PARTS);upper();tone.paint(PARTS[n:],'arm',inv)
    for p in PARTS[n:]:p.data.transform(MU)
    BONE[0]='fore_R';n=len(PARTS);fore();tone.paint(PARTS[n:],'arm',inv);MF=T_(E)@rb(DF[side],FF[side])
    for p in PARTS[n:]:p.data.transform(MF)
    W=MF@WR0
    if side=='L':
        o=PARTS[n0:];mirror(o);[D.objects.remove(p) for p in o];del PARTS[n0:n0+len(o)]
    m=(lambda v:V((-v.x,v.y,v.z))) if side=='L' else (lambda v:V(v));PV.update({'arm_'+side:m(SJ),'fore_'+side:m(E),'hand_'+side:m(W),'pad_'+side:m(Q(-50,0,311))});return m(E),m(W)
DU={'R':(-.12,.13,-1),'L':(-.24,.05,-1)};FU={'R':(0,-1,0),'L':(0,-1,0)}
DF={'R':(-.15,-.42,-1),'L':(-.26,-.16,-1)};FF={'R':(-.1,-1,0),'L':(0,-1,0)}
WS=.030                                            # 手首のすきま
def build():
    import weapon as WP
    # 右手：カービン銃を下げて持つ
    E,W=armor('R');d=(W-E).normalized();O=W+d*.045
    gx=V((-.20,-.01,-1)).normalized();gy=V((0,-1,0));gy=(gy-gx*gy.dot(gx)).normalized();gz=gx.cross(gy)
    G,U=HN.hand((0,0,0),*gdir(gx,gy,gz),'fire','hand_R',axis=(80,-62),spread=(4,2,0,0));off=O-G;n=[p for p in PARTS if p['bone']=='hand_R'];[p.data.transform(T_(off)) for p in n]
    WP.gun(off,gx,gy);PV['gun']=off;PV['GX']=gx;PV['GY']=gy;PV['handO_R']=O;PV['U_R']=U
    # 左手：にぎりこぶし、前腕の外に盾
    E,W=armor('L');d=(W-E).normalized();O=W+d*.045;B=V((1,0,0));B=(B-d*B.dot(d)).normalized();Wd=d.cross(B);Wd=Wd if Wd.y<0 else -Wd
    o,u=HN.hand(O+(d*80-B*62)*HN.HS,Wd,d,B,'fist','hand_L');PV['handO_L']=o;PV['U_L']=u
    c=E+(W-E)*.45;PV['shield']=c;WP.shield(c,d,V((1,-.24,0)))
    WP.sword()
    # 刀をにぎる右手（刀の座標で作る）と、銃身をささえる左手（銃の座標で作る）
    WP.hands()
def gdir(gx,gy,gz):
    """銃の握りにそった手の向き：W=親指の側 U=指先の向き B=手の甲（機体の右）"""
    g=math.radians(25);dn=(-gy*math.cos(g)-gx*math.sin(g)).normalized();Wd=-dn;U=(gx*math.cos(g)-gy*math.sin(g)).normalized();B=gz if gz.x<0 else -gz;return Wd,U,B
def local():
    n=len(PARTS);BONE[0]='arm_R';upper();fore();pad();m=T_(a(0,434,215))@T_(-SJ)
    for p in PARTS[n:]:
        if p['bone']=='pad_R':p.data.transform(T_(a(0,434,215))@M.Scale(.8,4)@T_(-p_(28,437,215)))
