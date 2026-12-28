"""腕：腕の資料の px。原点＝ひじ。u=外へ（右腕で作って左へ写す）、x=横の図（右が前）、y=高さ"""
from lib import *
import tone,hand as HN
k=.45*FS;a=lambda u,x,y:V((-u*k,-(x-497)*k,(345-y)*k))
def inv(p):y=345-p.z/k;return (215+p.x*-1/k,y),(497-p.y/k,y),(850+p.x/k*-1,y)
H=lambda L,m='yel',**kw:hull([a(*p) for p in L],m,**kw)
def R_(o,L,ray,r=.020,m='rivet'):riv(o,[a(*p) for p in L],ray,r,m)
def lat(g,c,prof,m,n=52,smooth=32):
    us=[u for u,_ in prof];lo,hi=min(us),max(us);return lathe(a(g*lo,*c),a(g*hi,*c),[((u-lo)/(hi-lo),r*k) for u,r in prof],m,n=n,bev=0,smooth=smooth)
# ---- 肩アーマー：横から見たアーチと、正面から見た外の線の、重なる形
KP=.466*FS;p_=lambda u,x,y:V((-u*KP,-(x-513)*KP,(262-y)*KP))     # u=正面図の x-218
def pinv(p):y=262-p.z/KP;return (218-p.x/KP,y),(513-p.y/KP,y),(855-p.x/KP,y)
def lerp(T,x):
    if x<=T[0][0]:return T[0][1]
    for (p,q_),(c,d) in zip(T,T[1:]):
        if x<=c:t=(x-p)/(c-p);return q_+(d-q_)*t
    return T[-1][1]
W_=[(78,0),(80,17),(84,31),(92,48),(104,63),(120,77),(140,87),(165,93),(200,97),(262,101)]
UO=[(78,-8),(84,2),(92,17),(104,31),(120,42),(150,55),(200,69),(262,85)];UI=[(78,-60),(100,-70),(262,-43)]
yb=lambda x:236+29*min(1.12,abs(x)/100)**2.4
def pad():
    N=40;R=26;ys=[79+(262-79)*(j/R)**1.55 for j in range(R+1)];vs=[];rows=[]
    for y0 in ys:
        r=[]
        for i in range(N+1):
            t=math.pi*i/N;w=lerp(W_,y0);ui,uo=lerp(UI,y0),lerp(UO,y0);c,s=math.cos(t),math.sin(t);e=2/3.3;x=w*math.copysign(abs(c)**e,c);uu=ui+(uo-ui)*max(0,abs(s)**e)
            y=y0 if y0<150 else 150+(y0-150)*(yb(x)-150)/(112);r.append((uu,x,y))
        rows.append(r)
    vs=[p_(u,513+x,y) for r in rows for u,x,y in r];n=N+1;fs=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(R) for i in range(N)]
    c=p_(-20,513,180);o=mesh(vs,fs+[tuple(range(n))],'yel',out=lambda p:p-c,solid=.045,bev=.007,seg=2,ang=40,smooth=40)
    rim=[p_(*(lambda u,x,y:(u,513+x,y-2))(*q_)) for q_ in rows[-1]];tubel(rim,.013,'yel2',n=8,closed=False);side=[p_(r[0][0],513+r[0][1],r[0][2]) for r in rows];side2=[p_(r[-1][0],513+r[-1][1],r[-1][2]) for r in rows];tubel(side[::-1]+side2,.011,'yel2',n=8,closed=False)
    P=lambda u,x,y:p_(u,x,y)
    riv(o,[P(u,1500,y) for u,y in((-48,143),(-27,240),(57,226))],F,.023);riv(o,[P(u,-500,y) for u,y in((-48,143),(-27,240),(57,226))],BK,.023);riv(o,[P(900,x,y) for x,y in((455,216),(557,220),(425,160),(603,163))],(1,0,0),.021)
    # 白い十字
    X=lambda A,B:decal([o],[P(900,*q_) for q_ in A],[P(900,*q_) for q_ in B],(1,0,0),'white',.0022,n=16,k=5)
    X([(505,109),(498,155),(496,202)],[(526,108),(521,155),(515,203)]);X([(464,163),(498,158)],[(464,144),(499,142)]);X([(519,158),(562,168)],[(521,143),(563,151)])
    for L in([(470,86),(471,120),(471,158)],[(556,86),(555,120),(555,158)],[(471,158),(513,155),(555,158)],[(471,158),(440,200),(438,232)],[(555,158),(588,200),(590,232)]):0
    # 中のうけと、丸い関節
    lathe(p_(-66,513,196),p_(34,513,196),[(0,50*KP),(.06,56*KP),(.30,56*KP),(.33,50*KP),(.62,50*KP),(.65,56*KP),(.94,56*KP),(1,50*KP)],'met',n=52,bev=0,smooth=32)
    for r0,r1,m in((46,40,'met2'),(34,28,'met'),(20,.1,'met2')):lathe(p_(-66,513,196),p_(-71,513,196),[(0,r0*KP),(1,r0*KP),(1,r1*KP),(.3,r1*KP)] if r1>1 else [(0,r0*KP),(1,r0*KP),(1,.001)],m,n=44,bev=0,smooth=32)
    lathe(p_(-120,513,196),p_(-64,513,196),[(0,34*KP),(1,34*KP)],'met2',n=36,bev=0)
def upper():
    T=H([(u,x,y) for u,x,y in((-62,462,240),(32,462,240),(-62,560,240),(32,560,240),(-65,450,290),(33,450,290),(-60,566,280),(33,566,280),(-52,452,308),(38,452,308),(-52,470,322),(39,470,322),(-52,530,328),(39,530,328),(-50,558,312),(38,558,312),(-40,444,300),(24,444,300),(-40,572,285),(20,572,285))],'yel',bev=.012,seg=3)
    0
    line(T,[a(u,-500,y) for u,y in((-28,250),(-28,277),(15,277),(15,250))],BK,.007)
    H([(u,x,y) for u in(-34,30) for x in(470,530) for y in(300,345)],'met2',bev=.01)
    for g in(-1,1):
        lat(g,(495,345),[(26,24),(29,27),(38,27),(39,24.5),(43,24.5),(44,28),(51,28),(55,25.5),(55,20),(52,19)],'met');lat(g,(495,345),[(50,19.5),(56.5,19.5),(57.5,18.5),(57.5,16.5),(56,16),(56,.5)],'yel2',48);n=V((-g,0,0));p=a(g*56.2,495,345);d=V((0,.70,.72))*15*k;sweep([p+d,p-d],[n]*2,.013,.0022,'dark',bev=0)
    lat(1,(495,345),[(-40,22),(40,22)],'met2',40)
    for u in(-24,14):lat(1,(495,345),[(u,29),(u+3,31),(u+9,31),(u+12,29)],'met',44)
    for y in(322,372):H([(u,x,yy) for u in(-9,9) for x in(512,528) for yy in(y-7,y+7)],'met',bev=.005)
def fore():
    n0=len(PARTS)
    def R(y,u0,u1,x0,x1,c,d,sl=0):
        P=[(u0+c,x1),(u1-c,x1),(u1,x1-d),(u1,x0+d),(u1-c,x0),(u0+c,x0),(u0,x0+d),(u0,x1-d)];Y=y if callable(y) else (lambda u,x:y);return [a(u,x,Y(u,x)-sl*(x-(x0+x1)/2)) for u,x in P]
    top=lambda u,x:(394 if x>520 and u<40 else 372 if x>520 else 384)
    T=loft([R(top,-50,62,458,548,14,16),R(424,-49,65,454,561,16,20),R(462,-38,65,464,570,16,20,.10),R(500,-33,65,478,578,16,20,.22)],'yel',bev=.011,seg=3,ang=12)
    C=loft([R(499,-34,67,474,583,17,22,.26),R(504,-37,70,472,586,18,23,.26),R(532,-37,70,482,592,18,23,.26),R(541,-31,64,489,587,17,22,.26)],'yel',bev=.010,seg=3,ang=14)
    r=(1,0,0);R_(T,[(900,x,y) for x,y in((473,396),(528,381),(503,488),(552,474))],r,.021);R_(T,[(-900,x,y) for x,y in((473,396),(503,488),(552,474))],(-1,0,0),.021)
    line(T,[a(26,1500,y) for y in(385,420,460,490)],F,.011);line(T,[a(u,1500,y) for u,y in((-34,400),(-29,440),(-23,488))],F,.008);line(T,[a(u,1500,432) for u in(-24,0,22)],F,.007);line(C,[a(26,1500,y) for y in(494,530)],F,.009);line(T,[a(-28,-500,y) for y in(440,500)],BK,.009);line(T,[a(27,-500,y) for y in(440,500)],BK,.009)
    H([(u,x,y) for u in(-28,34) for x in(476,536) for y in(352,400)],'met2',bev=.01)
    # ひじの後ろの板
    p=H([(u,x,y) for u in(-32,34) for x,y in((434,324),(424,350),(422,384),(444,431))]+[(u,x,y) for u in(-44,46) for x,y in((456,334),(462,342),(470,372),(458,386),(455,418),(440,350),(440,386))],'yel',bev=.011,seg=3);R_(p,[(u,-500,y) for u in(-18,21) for y in(338,420)],BK,.018)
    H([(u,x,y) for u in(-26,28) for x in(450,480) for y in(345,410)],'met2',bev=.006)
    lathe(a(14,542,520),a(14,555,550),[(0,38*k),(.6,38*k),(.62,33*k),(1,33*k)],'met2',n=36,bev=0,smooth=32);return n0
PV={};WR0=(14,557,556)
def arm(side):
    EL=Q(-116,504,311);PDp=Q(-105.5,516,275);SH=Q(-100,512,238);RF_=M.Rotation(math.radians(6),4,'Y')@M.Rotation(math.radians(-7),4,'X')   # 8面図：ひじは体の後ろ寄り、前腕は少し前へ
    n=len(PARTS);BONE[0]='pad_R';pad();tone.paint(PARTS[n:],'arm',pinv,.4)
    for p in PARTS[n:]:p.data.transform(M.Translation(PDp))
    m=len(PARTS);BONE[0]='arm_R';upper();e=len(PARTS);BONE[0]='fore_R';fore();tone.paint(PARTS[m:],'arm',inv)
    for i,p in enumerate(PARTS[m:]):p.data.transform(M.Translation(EL)@(RF_ if m+i>=e else M.Identity(4)))
    W=EL+RF_.to_3x3()@a(*WR0);U=V((-.30,-.10,-1)).normalized();Wd=V((.10,-1,.05));Bk=V((-1,-.10,0));Uo=U;Bo=(Bk-U*Bk.dot(U)).normalized();HN.hand(W+(Uo*80-Bo*62)*HN.HS,Wd,U,Bk,'hang','hand_R')
    if side=='L':o=PARTS[n:];mirror(o);[D.objects.remove(p) for p in o];del PARTS[n:n+len(o)]
    mr=(lambda v:V((-v.x,v.y,v.z))) if side=='L' else V
    PV.update({'pad_'+side:mr(SH),'arm_'+side:mr(SH),'fore_'+side:mr(EL),'hand_'+side:mr(W)})
def build():arm('R');arm('L')
