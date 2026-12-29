"""腕：腕の資料の px。原点＝ひじ。u=外へ（右腕で作って左へ写す）、x=横の図（右が前）、y=高さ"""
from lib import *
import tone,hand as HN
from body import SH
k=.45*FS;a=lambda u,x,y:V((-u*k,-x*k,(357-y)*k))
def inv(p):y=357-p.z/k;return (200+p.x/k,y),(487-p.y/k+8,y),(868-p.x/k,y)
H=lambda L,m='yel',**kw:hull([a(*p) for p in L],m,**kw)
def R_(o,L,ray,r=.020,m='rivet'):riv(o,[a(*p) for p in L],ray,r,m)
def lat(g,c,prof,m,n=52,smooth=32):
    us=[u for u,_ in prof];lo,hi=min(us),max(us);return lathe(a(g*lo,*c),a(g*hi,*c),[((u-lo)/(hi-lo),r*k) for u,r in prof],m,n=n,bev=0,smooth=smooth)
ns=lambda P,c:[V((p.x-c.x,p.y-c.y,0)).normalized() for p in P]
def upper(side='R'):
    n_=len(PARTS);upper_(side);[p.data.transform(M.Scale(1.06,4)) for p in PARTS[n_:] if 0]
def upper_(side):
    c=lambda y:12-3*(y-240)/75
    pf=lambda y:(0,c(y),55-2*(y-240)/75,55-2*(y-240)/75)
    d=lambda t:abs(math.cos(t))
    rp=lambda v,a,b:max(0,min(1,(v-a)/(b-a)));bot=lambda t:319+7*rp(d(t),.28,.40)-14*rp(d(t),.78,.88)
    U=shell(a,pf,lambda t:236,bot,'yel',n=160,rows=8,e=2.5,fs=1,solid=.030,bev=.005,ang=35)
    shell(a,lambda y:(0,c(y),50,50),lambda t:206,lambda t:246,'mount',n=60,rows=3,e=2.5,fs=1,solid=.02,bev=.004)
    loft([ell((0,c(y),y),r,r*.88,a,40,2.3) for y,r in((206,46),(300,50),(322,46))],'met2',bev=0)
    for g in(-1,1):
        r=(g,0,0);line(U,[a(g*900,4,y) for y in(258,285,316)],r,.010);R_(U,[(g*900,x,y) for x,y in((-7,268),(19,270),(-10,305),(16,307),(44,252),(56,261),(49,307))],r,.0165)
    o=H([(u,x,y) for u in(48,59) for x,y in((-6,222),(42,222),(44,252),(38,260),(-8,258),(-8,226))],'yel',bev=.008,seg=3);R_(o,[(900,x,y) for x,y in((2,246),(31,250))],(1,0,0),.017)
    R_(U,[(u,900,y) for u,y in((-20,254),(20,250),(4,304),(-34,310))],F,.016)
    # 後ろの油圧
    L=lambda y0,y1,pr,m:lathe(a(-6,-52,y0),a(-6,-52+(y1-y0)*.04,y1),[(t,r*k) for t,r in pr],m,n=30,bev=0,smooth=32)
    L(226,302,[(0,10),(.06,15),(1,15)],'met');L(238,250,[(0,17),(1,17)],'gold');L(288,298,[(0,17),(1,17)],'gold');L(300,334,[(0,8),(1,8)],'pipe');lat(1,(-50,338),[(-16,9),(6,9)],'met',24)
    lat(1,(-51,338),[(-34,8),(34,8)] if side=='L' else [(-17,7),(17,7)],'met',28)
    for g in(-1,1) if side=='L' else():
        P=[(g*u,-50+8*math.cos(t),338+8*math.sin(t)) for u in(30.5,33.8) for t in [TAU*i/14 for i in range(14)]]+[(g*u,13*math.cos(t),357+13*math.sin(t)) for u in(30.5,33.8) for t in [TAU*i/14 for i in range(14)]];H(P,'met',bev=.004)
    # ひじの関節
    for g in(-1,1):
        lat(g,(0,357),[(34,28),(38,31),(48,31),(49,29),(52,29),(53,31.5),(60,31.5),(61,30)],'met2');lat(g,(0,357),[(55,31.5),(58,32.5),(63,32.5),(66,30),(66,24),(62,23)],'gold',60);lat(g,(0,357),[(60,23),(66.5,23),(68,21),(68,.5)],'gold',48)
        for x,y in((-10,-10),(10,-10),(-10,11),(10,11)):dome_(a(g*68,x,357+y),(-g,0,0),.013)
    lat(1,(0,357),[(-36,26),(36,26)],'met2',40)
    for g in(-1,1):lathe(a(g*19,33,322),a(g*18,34,402),[(0,5*k),(.40,5*k),(.42,3.8*k),(.75,3.8*k),(.77,5.2*k),(1,5.2*k)],'pipe',n=18,bev=0,smooth=32)
    for i in range(7):y=337+i*7;H([(u,x,y+e) for u in(-9,9) for x in(20,33-abs(i-3)*.5) for e in(-2.4,2.4)],'met',bev=.003)
    H([(u,x,y) for u in(-30,30) for x in(-28,26) for y in(312,345)],'met2',bev=.01)
AXF=lambda y:(0,14+12*(y-400)/150)
def fore(side='R'):
    pf=lambda y:(0,AXF(y)[1],65-12*((y-396)/156)**1.1 if y>396 else 65,62-9*((y-396)/156) if y>396 else 62)
    d=lambda t:math.cos(t)
    top=lambda t:396+24*max(0,min(1,(d(t)-.72)/.12))+40*max(0,min(1,(-d(t)-.45)/.35))
    bot=lambda t:540+12*(-d(t))*.5+6*math.sin(t)-14*max(0,min(1,(d(t)-.55)/.2))
    n=120;U=shell(a,pf,top,bot,'yel',n=n,rows=14,e=2.25,fs=1,solid=.030,bev=.004,ang=35);cc=a(0,20,470)
    for f,s in((top,8),(bot,-8)):
        P=edge_pts(a,pf,lambda t:f(t)+s,n,2.25,1);sweep(P,ns(P,cc),.080,.014,'gold',closed=True,bev=.004)
        for i in range(0,n,n//10):dome_(P[i]+ns([P[i]],cc)[0]*.013,ns([P[i]],cc)[0],.0145)
    for g in(-1,1):
        r=(g,0,0);R_(U,[(g*900,x,y) for x,y in((-17,430),(40,417),(4,525),(60,512),(66,442))],r,.022)
    line(U,[a(-6,900,y) for y in(426,470,520)],F,.010);line(U,[a(-10,-900,y) for y in(462,500,530)],BK,.010);R_(U,[(6,900,440),(6,900,490),(30,900,510)],F,.022);R_(U,[(-20,-900,472),(-20,-900,516)],BK,.022)
    loft([ell((*AXF(y),y),r,r*.95,a,40,2.2) for y,r in((404,52),(536,50))],'inner',bev=0);loft([ell((*AXF(y),y),r,r,a,40) for y,r in((520,49.5),(541,49.5),(543,45),(552,44),(554,39),(568,38))],'met2',bev=0,smooth=32)
    # ひじの後ろ：軸をつつむ丸い受け（すきまをふさぐ）
    arc=[(-39*math.cos(math.radians(p)),357-39*math.sin(math.radians(p))) for p in range(-75,(76 if side=='R' else 16),10)]
    for u0,u1 in((-29,29),):H([(u,x,y) for u in(u0,u1) for x,y in arc+[(0,357),(20,385),(-20,410),(20,410)]],'met2',bev=.006)
    if side=='R':
        # 曲げた腕：ひじ先から前腕の中まで続く、丸いひじ当て（8面図）
        rr=lambda p:52-8.5*max(0,min(1,(p-35)/45));pr=[(-rr(p)*math.cos(math.radians(p)),357-rr(p)*math.sin(math.radians(p))) for p in range(120,-1,-6)]+[(-52,368),(-51,382),(-49,398),(-46,416),(-43,436),(-41,450)];N=24;vs=[]
        for x,y in pr:
            r=math.hypot(x,min(0,y-357));L_=min(1,1) 
            for q_ in range(N+1):
                v=-1+2*q_/N;w=47;dk=1-.20*abs(v)**4;yy=357+(y-357)*(dk if y<357 else 1);vs.append(a(w*math.copysign(abs(v)**.92,v),x*dk,yy))
        n=N+1;m_=len(pr);o=mesh(vs,[(b*n+c,b*n+c+1,(b+1)*n+c+1,(b+1)*n+c) for b in range(m_-1) for c in range(N)],'yel',out=lambda p:p-a(0,0,372),solid=.034,bev=0,smooth=50,even=False)
        ed_=[vs[c] for c in range(n)];tubel(ed_,.014,'yel2',n=8,closed=False)
        for u in(-34,34):
            for x,y in((-20,322),(-52,366),(-49,398)):
                g_=bvh(o).ray_cast(a(u,x*3,357+(y-357)*(3 if y<357 else 1)),(a(u,0,357 if y<357 else y)-a(u,x*3,357+(y-357)*(3 if y<357 else 1))).normalized())
                if g_[0] is not None:n_=g_[1];n_=n_ if n_.dot(g_[0]-a(0,0,372))>0 else -n_;dome_(g_[0],n_,.0165)
    else:
        p=H([(u,x,y) for u,x,y in((-24,-64,345),(24,-64,345),(-30,-52,350),(30,-52,350),(-43,-52,372),(43,-52,372),(-42,-54,398),(42,-54,398),(-20,-54,424),(20,-54,424),(-30,-60,408),(30,-60,408),(-22,-73,372),(22,-73,372),(-22,-74,392),(22,-74,392),(-26,-40,350),(26,-40,350),(-40,-38,390),(40,-38,390))],'yel',bev=.010,seg=3);R_(p,[(u,-900,y) for u,y in((-18,356),(18,356),(-30,382),(30,382),(-14,408),(14,408))],BK,.015)
        H([(g*u,x,y) for g in(-1,1) for u in(30,40) for x,y in((-46,352),(-20,340),(-10,372),(-40,392))],'met2',bev=.006)
KF=1.05;KW=1.03                                            # 前腕の大きさ（全身の4面図に合わせる）
WR0=a(0,26*KW/KF,556)*KF
# ---- 肩アーマー（全身の資料の px。u=外へ）
C0=(64,515,263);RU,RX,RY=66,46,58
AO,AB=6.5,6                                         # 8面図：肩と腕を外へ・後ろへ
p_=lambda u,x,y:V((-(u+AO)*FS,-(x-AB-520)*FS,(G0Y-y)*FS))
def dm(al,be,g=0):
    r=math.cos(be)**.80 if be<math.pi/2 else 0
    return p_(C0[0]+(RU+g)*math.sin(be),C0[1]+(RX+g)*r*math.sin(al),C0[2]-(RY+g)*r*math.cos(al))
def lim(be):return math.radians(97-9*(be/(math.pi/2)))
def pad():
    BONE[0]='pad_R';n0=len(PARTS);NA,NB=56,20;vs=[];C_=p_(80,515,262)
    for j in range(NB+1):
        be=math.radians(1+88*j/NB)
        for i in range(NA+1):vs.append(dm(-lim(be)+2*lim(be)*i/NA,be))
    r=NA+1;D_=mesh(vs,[(j*r+i,j*r+i+1,(j+1)*r+i+1,(j+1)*r+i) for j in range(NB) for i in range(NA)],'yel',out=lambda p:p-C_,solid=.035,bev=0,smooth=60)
    nn=lambda al,be:((dm(al+.02,be)-dm(al-.02,be)).cross(dm(al,be+.01)-dm(al,be-.01))).normalized()
    def nr(al,be):n=nn(al,be);return n if n.dot(dm(al,be)-C_)>0 else -n
    # 内がわの大きなえり（真ちゅう）
    def arc(rx,ry,u,a0,n=60):return [p_(u,515+rx*math.sin(t),263-ry*math.cos(t)) for t in [a0*(-1+2*i/n) for i in range(n+1)]]
    A0=math.radians(86);sec=[(44.5,57,61),(50.5,65,60),(51.5,66,62),(51.5,66,66),(49,63.5,68),(45,58,68)]
    R=[arc(*s,A0) for s in sec];n=61;m_=len(sec);mesh([p for r_ in R for p in r_],[(j*n+i,j*n+i+1,((j+1)%m_)*n+i+1,((j+1)%m_)*n+i) for j in range(m_) for i in range(n-1)]+[tuple(j*n for j in range(m_)),tuple(j*n+n-1 for j in range(m_))],'gold',bev=.006,ang=30,smooth=35)
    b1=math.radians(8);P=[dm(t,b1) for t in [math.radians(-88+176*i/50) for i in range(51)]]
    # えりとの間の帯の鋲
    for t in(-68,-40,0,40,68):q=(math.radians(t),math.radians(12));dome_(dm(*q),nr(*q),.017)
    # 2本目の帯：前後の丸い軸から、上へわたる
    be=lambda t:math.radians(20+13*math.cos(t)**2);T_=[math.radians(-90+180*i/56) for i in range(57)];sweep([dm(t,be(t)) for t in T_],[nr(t,be(t)) for t in T_],.078,.016,'gold',bev=.005)
    for t in(-60,-25,25,60):q=(math.radians(t),be(math.radians(t)));dome_(dm(*q)+nr(*q)*.015,nr(*q),.016)
    for s in(-1,1):c=p_(86,515+s*44,264);n_=V((0,-s,0));lathe(c-n_*.10,c+n_*.078,[(0,12.5*FS),(.80,12.5*FS),(.90,11.8*FS),(1,10.6*FS),(1,8*FS),(.88,7.6*FS),(.88,6*FS),(.97,5.4*FS),(.97,.001)],'gold',n=48,bev=0,smooth=32)
    # すその帯：弓なりに反って、外へ少し開く
    E_=[];M_=72
    for i in range(M_+1):
        t=math.pi*(-.5+i/M_)*1.0;u=72+63*max(0,math.cos(t))**.62;x=515+47.5*math.sin(t);y=263+13*abs(math.sin(t))**2.2;E_.append((u,x,y))
    o_=lambda q_,k_:(q_[0]+k_*max(0,(q_[0]-72)/63),515+(q_[1]-515)*(1+k_/60))
    R=[]
    for q_ in E_:
        f=lambda k_,dy:p_(*o_(q_,k_),q_[2]+dy);R.append([f(-4,-10),f(-.5,-10),f(7,4),f(6.5,6.5),f(1,6.5)])
    mesh([p for r_ in R for p in r_],[(i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j) for i in range(M_) for j in range(5)]+[tuple(range(5)),tuple(range(M_*5,M_*5+5))],'gold',bev=.005,ang=30,smooth=35)
    for i in range(6,M_,10):dome_((R[i][1]+R[i][2])/2,((R[i][1]-R[i][2]).cross(R[i+1][1]-R[i-1][1])*(1)).normalized()*(1 if ((R[i][1]-R[i][2]).cross(R[i+1][1]-R[i-1][1])).dot(R[i][1]-p_(80,515,263))>0 else -1),.0165)
    # ドームの鋲と、外の丸いかざり
    riv(D_,[p_(900,515+x,y) for x,y in((-36,249),(-18,244),(0,242),(18,244),(36,249))],RS,.018);c=bvh(D_).ray_cast(p_(900,515,226),V((1,0,0)));n_=c[1] if c[1].x<0 else -c[1];o=c[0];s,u,_=frame(n_)
    for r0,h0,h1,m in((12.5,-.02,.016,'gold'),(10,.010,.034,'gold')):loft([[o+(s*1.16*math.cos(t)+u*.92*math.sin(t))*r0*z_*FS+n_*h for t in [TAU*i/40 for i in range(40)]] for h,z_ in((h0,1),(h1-.008,1),(h1,.90))],m,bev=0,smooth=32)
    for g in(-1,1):dome_(o+n_*.034+s*g*7*FS,n_,.013)
    tone.paint(PARTS[n0:],'parts',lambda p:((500+(515-p.y/FS-515)*2.2,105+(G0Y-p.z/FS-195)*2.2),)*3,.35)
def lames(E):
    """腕の上にかぶさる2枚の板（上腕といっしょに動く）。E=ひじの位置"""
    n0=len(PARTS);BONE[0]='lam_R'
    for y0,y1,ru,rx,m in((262,286,43,45.5,'yel2'),(280,300,40.5,42.5,'gold')):
        cu=90;f=lambda t:7*abs(math.cos(t))**1.6
        U=shell(p_,lambda y:(cu,520,ru-2.0*(y-y0)/20,rx-2.0*(y-y0)/20),lambda t:y0+f(t)*.6,lambda t:y1+f(t),'yel',n=72,rows=5,e=2.1,fs=1,solid=.028,bev=.004,cut=lambda p:-p.x/FS<cu-6)
        P=edge_pts(p_,lambda y:(cu,520,ru-2.0*(y-y0)/20,rx-2.0*(y-y0)/20),lambda t:y1+f(t)-2.2,48,2.1,1,0,math.radians(-9),math.radians(189));c=p_(cu,520,280);sweep(P,ns(P,c),.044,.012,m,bev=.003)
        riv(U,[p_(900,520+x,y1-9+f(math.acos(min(1,abs(x)/rx)))) for x in(-15,15)],RS,.015)
    return n0
TA=math.radians(12)                                 # 上腕の開き
SJ=p_(90,515,262)                                   # 肩の回る所
PV={}
def T_(p):return M.Translation(p)
def rb(d,fw):
    """d=腕の向き（下へのびる軸を回す） fw=ひじの前の向き"""
    d=V(d).normalized();z=-d;fw=V(fw);y=-(fw-d*fw.dot(d)).normalized();x=y.cross(z);return M((x,y,z)).transposed().to_4x4()
UL=85*FS                                            # 肩→ひじ
def armor(side):
    """右腕の形で作って置く。side='L' は左右を写す"""
    n0=len(PARTS);pad();BONE[0]='arm_R'
    E=SJ+rb(DU[side],FU[side]).to_3x3()@V((0,0,-UL));MU=T_(E)@rb(DU[side],FU[side]);n=len(PARTS);upper(side);lathe(V((0,0,UL-33*FS)),V((0,0,UL+33*FS)),[(i/14,max(.01,33*FS*math.sqrt(max(0,1-(i/7-1)**2)))) for i in range(15)],'met2',n=44,bev=0,smooth=60);tone.paint(PARTS[n:],'arm',inv)
    for p in PARTS[n:]:p.data.transform(MU)
    # 板も上腕の開きに合わせて少し傾ける
    BONE[0]='fore_R';n=len(PARTS);fore(side);tone.paint(PARTS[n:],'arm',inv);MF=T_(E)@rb(DF[side],FF[side])
    for p in PARTS[n:]:p.data.transform(MF@M.Diagonal((KW,KW,KF,1)))
    W=MF@WR0
    if side=='L':
        o=PARTS[n0:];mirror(o);[D.objects.remove(p) for p in o];del PARTS[n0:n0+len(o)]
    m=(lambda v:V((-v.x,v.y,v.z))) if side=='L' else (lambda v:V(v));PV.update({'arm_'+side:m(SJ),'fore_'+side:m(E),'hand_'+side:m(W),'pad_'+side:m(p_(70,515,262)),'lam_'+side:m(SJ)});return m(E),m(W)
# 腕の向き（右腕の形での向き。x の−が外）
DU={'R':(-.29,.09,-.95),'L':(-.31,.06,-.94)};FU={'R':(0,-1,0),'L':(0,-1,0)}
DF={'R':(-.40,-.91,-.16),'L':(-.17,-.10,-1)};FF={'R':(0,0,1),'L':(.24,-1,0)}
def build():
    import weapon as WP
    E,W=armor('R');f=(W-E).normalized();O=W+f*.02;U=V((-.40,-.91,-.05)).normalized();Wd=V((0,0,1));B=U.cross(Wd);B=B if B.x<0 else -B
    G=O+(U*80+B*-62)*HN.HS;HN.hand(G,Wd,U,B,'grip','hand_R');PV['sword']=G;WP.halberd(G,Wd,V((-.85,-1,0)))
    E,W=armor('L');d=(W-E).normalized();O=W+d*.02;Wd=V((-.26,-1,0));Wd=(Wd-d*Wd.dot(d)).normalized();B=d.cross(Wd);B=B if B.x>0 else -B
    G=O+(d*80+B*-62)*HN.HS;HN.hand(G,Wd,d,B,'bar','hand_L');c=E+(W-E)*.50;PV['shield']=c;WP.shield(G,d,Wd,B,c)
    n=len(PARTS);WP.gun();HN_=gunhands()
def gunhands():
    """銃をにぎる手（銃の座標で作る）"""
    import weapon as WP
    P,X,Y,Z=WP.GP,WP.GX,WP.GY,WP.GZ          # X=銃口へ Y=銃の上 Z=銃の右
    Wd=(X*.64+Y*.77).normalized();U=(X*.77-Y*.64).normalized();o,u=HN.hand(P(937,142,2),Wd,U,Z,'fire','hand_R2',axis=(80,-62),spread=(4,2,0,0));PV['hand_R2']=o;PV['U_R2']=u
    U=(-Z*.0+Z*1.0+X*.25).normalized();Wd=(X-Z*.25).normalized();o,u=HN.hand(P(655,121,0),Wd,U,-Y,'fore','hand_L2',axis=(80,-62));PV['hand_L2']=o;PV['U_L2']=u
