"""胴・腰・背中の箱：胴体の資料の px。u=まん中から（機体の左が＋） f=前へ y=高さ"""
from lib import *
import tone
kb=.715*FS;YB=300
z_=lambda y:(G0Y-YB-(y-322)*.715)*FS
B=lambda u,f,y:V((u*kb,-f*kb,z_(y)))
def inv(p):y=322+((G0Y-YB)-p.z/FS)/.715;return (120+p.x/kb,y),(436+p.y/kb,y),(752-p.x/kb,y)
sy=lambda L,m='yel',**k:hull([B(g*u,x,y) for g in(-1,1) for u,x,y in L],m,**k)
one=lambda g,L,m='yel',**k:hull([B(g*u,x,y) for u,x,y in L],m,**k)
def R_(o,L,ray,r=.021,m='rivet'):riv(o,[B(*p) for p in L],ray,r,m)
def lat(g,c,prof,m,n=56,smooth=32,e=1.0):
    """横向きの軸。c=(f,y)"""
    us=[u for u,_ in prof];V_=[]
    for u,r in prof:V_.append([B(g*u,c[0]+r*math.cos(t),c[1]+r*e*math.sin(t)) for t in [TAU*i/n for i in range(n)]])
    return loft(V_,m,bev=0,smooth=smooth)
def screw(o,p,ray,r=.036):
    h=bvh(o).ray_cast(B(*p)-V(ray).normalized()*20,V(ray).normalized())
    if h[0] is None:return print('SC',p)
    n=h[1] if h[1].dot(V(ray))<0 else -h[1];bolt(h[0],n,r,'met',True,.012)
# ---- 胸の板
CP=cr([(321,14,43),(323.5,24,45),(328,37,49),(334,39.5,53.5),(345,40.3,60),(358,41,64),(364,40.5,64),(372,36.5,61),(380,28,57.5),(387,14,54),(391,3,52)])
def cf(u,y,h=0):
    w,f=CP(y);s=min(1,abs(u)/41);return B(u*(1),f-(19)*s**2.3+h,y)
def chestplate():
    N=36;K=28;vs=[]
    for j in range(K+1):
        y=321+70*j/K;w=CP(y)[0]
        for i in range(N+1):vs.append(cf(w*(-1+2*i/N),y))
    r=N+1;o=mesh(vs,[(j*r+i,j*r+i+1,(j+1)*r+i+1,(j+1)*r+i) for j in range(K) for i in range(N)],'yel',out=lambda p:V((0,-1,0)),solid=.10,bev=.014,seg=3,ang=50,smooth=40)
    return o
def sun(put,cx,cy,r,rays,m='redp'):
    """半分の太陽の紋。put(x,y)=面の上の点（y は下が＋）"""
    def strip(L,R,n=8,k=6):
        vs=[]
        for i in range(n+1):
            t=i/n;a=[L[0][q]+(L[1][q]-L[0][q])*t for q in(0,1)];b=[R[0][q]+(R[1][q]-R[0][q])*t for q in(0,1)]
            for j in range(k+1):vs.append(put(a[0]+(b[0]-a[0])*j/k,a[1]+(b[1]-a[1])*j/k))
        c=(vs[1]-vs[0]).cross(vs[k+1]-vs[0]);mesh(vs,[(i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j) for i in range(n) for j in range(k)],m,out=lambda p:put.out,bev=0,smooth=60)
    n,k=24,14;vs=[]
    for i in range(n+1):
        y=cy-r*math.sin(math.pi/2*i/n);w=math.sqrt(max(0,r*r-(cy-y)**2))
        for j in range(k+1):vs.append(put(cx-w+2*w*j/k,y))
    mesh(vs[:-(k+1)]+[put(cx,cy-r)],[(i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j) for i in range(n-1) for j in range(k)]+[((n-1)*(k+1)+j,(n-1)*(k+1)+j+1,n*(k+1)) for j in range(k)],m,out=lambda p:put.out,bev=0,smooth=60)
    for a,r0,r1,w0,w1 in rays:
        a=math.radians(a);d=(math.cos(a),-math.sin(a));s=(d[1],-d[0]);P=lambda rr,w:(cx+d[0]*rr+s[0]*w,cy+d[1]*rr+s[1]*w);strip([P(r0,-w0),P(r1,-w1)],[P(r0,w0),P(r1,w1)])
class Put:
    def __init__(s,f,out):s.f=f;s.out=V(out)
    def __call__(s,x,y):return s.f(x,y)
def chest():
    BONE[0]='body';n0=len(PARTS)
    core=sy([(42,22,316),(42,-26,316),(36,14,305),(36,-26,302),(28,14,310),(28,-26,304),(41,31,330),(43,34,350),(43,34,372),(43,-28,330),(43,-28,378),(36,30,392),(36,-22,394),(28,36,327),(30,40,342),(30,42,372)],'yel',bev=.018,seg=3)
    # 横の大きな丸い面と、肩のうけ
    lat(1,(0,346),[(-49,37),(-50,39),(-46,41),(46,41),(50,39),(49,37)],'yel',80,e=1.06)
    for g in(-1,1):
        o=lat(g,(0,346),[(46,40),(51,38.5),(53,35),(53,34.6),(46.5,34.6)],'yel',80,e=1.04);_c=lambda u,cy,rr,e:[B(g*u,rr*math.cos(t),cy+rr*e*math.sin(t)) for t in [TAU*i/80 for i in range(80)]];o=loft([_c(52,346,36,1.04),_c(53,346,34.8,1.04),_c(53,338.6,29,1.0),_c(47,338.3,28.3,1.0)],'yel',cap=False,bev=.006,ang=30,smooth=35)
        for a in(0,90,180,270):
            a=math.radians(a+90);P=[B(g*u,r*math.cos(a),346+r*1.04*math.sin(a)) for u,r in((53,34.8),(51,38.5),(46.5,40))];n=V((g*.8,-math.cos(a)*.6,-math.sin(a)*.6));sweep([p+n.normalized()*.002 for p in P],[n]*4,.012,.003,'dark',bev=0)
        c=(0,338);lat(g,c,[(46,28),(53.6,28),(54.4,27),(54.4,24.5),(53,24)],'met',72);lat(g,c,[(47,24.5),(50,24.5)],'dark',48);lat(g,c,[(49,23.5),(54.5,23.5),(55.5,22.5),(55.5,20.5)],'met2',64)
        # 丸い軸と、前後の留め
        lat(g,c,[(44,19.5)]+[(52+21*math.sin(t),20*math.cos(t)**.8) for t in [math.radians(4+8*i) for i in range(9)]]+[(72,9.5),(66,9)],'pipe',64,smooth=50);lat(g,c,[(65,9.2),(66,.5)],'dark',40)
        # 肩の上の金色の帯：前のふちから、上を通って後ろへ
        A_=[(37.5,37.5,337),(37,36,330),(35.5,32,321),(34,24,313),(33.5,16,307.5),(33.5,6,303.5),(33.5,-6,301),(33.5,-18,302.5),(34,-27,309)];ns=[(.25,-1,.1),(.22,-1,.25),(.2,-.85,.5),(.15,-.6,.8),(.1,-.3,1),(.08,0,1),(.05,.1,1),(.05,.4,1),(.05,.8,.7)]
        P=[B(g*u,f,y) for u,f,y in A_];Q_=[];N_=[]
        for i in range(len(P)-1):
            for t in(0,.25,.5,.75):Q_.append(P[i].lerp(P[i+1],t));N_.append(V(ns[i]).lerp(V(ns[i+1]),t))
        N_=[V((n.x*g,n.y,n.z)) for n in N_];sweep(Q_,N_,.235,.050,'gold',bev=.012,inset=.06)
        # 胸の下、ななめの板
        A=[(38,33,373),(18,47,388),(24,42,404),(41,31,390)];p=hull([B(g*u,f+h,y+h*.1) for u,f,y in A for h in(-8,3)],'yel',bev=.012,seg=3)
        screw([p],(g*37,900,387),F,.020) if 0 else None
        one(g,[(36,24,388),(41,18,388),(34,22,408),(38,12,408),(40,-10,388),(34,-6,404)],'met',bev=.014,seg=3)
        # 前の油圧と、横をまわる管
        a,b=B(g*30,20,404),B(g*20,25,438);lathe(a,b,[(0,5*kb),(.30,5*kb),(.32,4.2*kb),(.62,4.2*kb),(.64,5.2*kb),(1,5.2*kb)],'pipe',n=26,bev=0,smooth=32);lathe(b-(b-a)*.30,b,[(0,5.6*kb),(1,5.6*kb)],'gold',n=26,bev=0)
        hose([B(g*u,f,y) for u,f,y in((36,18,394),(38,10,404),(39,0,408),(39,-12,406),(37,-22,398),(33,-28,389))],4.4*kb,'met',n=18,k=5,rib=.10)
        lathe(B(g*17,-14,400),B(g*17,-17,438),[(0,4.6*kb),(.4,4.6*kb),(.42,3.4*kb),(.7,3.4*kb),(.72,4.6*kb),(1,4.6*kb)],'gold',n=24,bev=0,smooth=32)
    cp=chestplate()
    for p in((-20,900,328),(20,900,328),(-31,900,331),(31,900,331)):screw([cp],p,F,.027)
    for g in(-1,1):screw([cp],(g*37.5,900,366),F,.044)
    # 胸の紋：昇る太陽
    H=.55;put=Put(lambda x,y:cf(x,y,H),(0,-1,0))
    RY=[(1.5,22.5,35,1.9,1.9),(178.5,22.5,35,1.9,1.9)]+[(a,22.5,r,3.0,.5) for a,r in((30,33),(150,33),(60,34.5),(120,34.5),(90,35))]
    sun(put,0,362,19.8,RY)
    # 地平線の下：両わきの金茶の三角
    for g in(-1,1):
        for tri in([(24,366.5),(26,381),(31.5,376.5)],[(27.5,370),(33.5,374.5),(36,370.5)]):
            vs=[];n=8
            for i in range(n+1):
                for j in range(n+1-i):
                    a,b=i/n,j/n;x=tri[0][0]*(1-a-b)+tri[1][0]*a+tri[2][0]*b;y=tri[0][1]*(1-a-b)+tri[1][1]*a+tri[2][1]*b;vs.append(cf(g*x,y,H))
            ix=lambda i,j:sum(n+1-q for q in range(i))+j;fs=[]
            for i in range(n):
                for j in range(n-i):
                    fs.append((ix(i,j),ix(i+1,j),ix(i,j+1)))
                    if j<n-i-1:fs.append((ix(i+1,j),ix(i+1,j+1),ix(i,j+1)))
            mesh(vs,fs,'gold',out=lambda p:V((0,-1,0)),bev=0,smooth=60)
    P=[cf(20.6*math.cos(t),362+20.6*math.sin(t),H) for t in [math.pi*i/40 for i in range(41)]];sweep(P,[V((0,-1,0))]*41,.018,.003,'dark',bev=0)
    line([cp],[B(u,900,364) for u in(-39,-30,-21)],F,.010);line([cp],[B(u,900,364) for u in(39,30,21)],F,.010)
    # えり：前が低く、後ろが高い輪
    LT=lambda k,dy,dw=0:[B((28+dw)*k*spw(math.sin(a),2.2),5+(31+dw)*k*spw(math.cos(a),2.2),298.5+31*math.cos(a)*.42+dy) for a in [TAU*i/64 for i in range(64)]]
    co=loft([LT(1,24,3),LT(1,12,2),LT(1,0,0),LT(.985,-1.5),LT(.90,-1.5),LT(.87,1),LT(.86,14)],'yel',cap=False,bev=.006,ang=30,smooth=36);loft([LT(.875,6),LT(.875,16)],'inner',bev=0)
    for g in(-1,1):screw([co],(g*14,900,317),F,.040);line([co],[B(g*24,900,y) for y in(303,312,322)],F,.012)
    # 腹
    b=sy([(16,47,388),(16,30,388),(20,44,398),(20,24,398),(11.5,36,416),(11.5,20,416),(14,40,392)],'yel2',bev=.010,seg=3,ang=14)
    loft([[B(24*k*spw(math.sin(t),2.6),2+19*k*spw(math.cos(t),2.6),y) for t in [TAU*i/60 for i in range(60)]] for y,k in((384,1.1),(398,1.0),(399,.96),(408,.96),(409,1.0),(418,1.0),(419,.95),(428,.95),(429,1),(440,1))],'met2',bev=0,smooth=32)
    BONE[0]='hip';sy([(11,29,420),(15,27,426),(10,33,438),(11,10,420),(15,10,426),(10,10,438)],'yel2',bev=.010,seg=3);BONE[0]='body'
    # 首
    BONE[0]='body';loft([[B(r*math.cos(t),6+r*math.sin(t)+(320-y)*.10,y) for t in [TAU*i/40 for i in range(40)]] for y,r in((330,15),(312,15),(311,13.5),(306,13.5),(305,15),(300,15),(299,13.5),(294,13.5),(293,15),(286,15))],'met2',bev=0,smooth=32)
    for g in(-1,1):lathe(B(g*19,24,322),B(g*13,20,288),[(0,3.4*kb),(.45,3.4*kb),(.47,2.6*kb),(1,2.6*kb)],'pipe',n=18,bev=0,smooth=32);lathe(B(g*19,24,322),B(g*16.6,22.4,308),[(0,4*kb),(1,4*kb)],'gold',n=18,bev=0)
    tone.paint(PARTS[n0:],'body',inv)
def hips():
    n0=len(PARTS);BONE[0]='hip'
    sy([(31,16,424),(31,-16,424),(27,20,421),(27,-20,421),(34,20,440),(34,-20,440),(30,18,470),(30,-18,470),(16,16,502),(16,-16,502)],'met2',bev=.014,seg=3)
    for g in(-1,1):one(g,[(19,23,440),(22,22,421),(26,19,418),(34,18,436),(30,-18,422),(23,-20,418),(37,14,440),(37,-14,440),(20,-23,424),(20,-23,440)],'yel',bev=.012,seg=3)
    # 前のまん中
    BONE[0]='sk_F';a=sy([(12,44,455),(12,57,455),(10,58,458),(15,46,498),(14,59,496),(11,60,500),(9.5,57,519),(9.5,46,519),(12.5,48,510),(12,40,455),(11,40,519)],'yel',bev=.014,seg=3,ang=14);R_(a,[(g*7.5,900,465) for g in(-1,1)],F,.024)
    b=sy([(8,60,436),(10.5,58,438),(10.5,60,452),(8.5,64,452),(9.5,60,456.5),(9,42,436),(10.5,42,456),(8,62,440)],'gold',bev=.012,seg=3,ang=14);sweep([B(u,900,0) for u in(0,1)],[V((0,-1,0))]*2,.01,.01,'dark') if 0 else None
    line([a],[B(u,900,500) for u in(-14,14)],F,.014);sy([(8,57.5,503),(9.5,55,503),(8,54,518),(8,58.5,510)],'met',bev=.008) if 0 else None
    for g in(-1,1):
        s='R' if g<0 else 'L'
        # 前の左右
        BONE[0]='sf_'+s;O=[(18,440),(39,440),(53,489),(53,499),(25.5,512),(16.5,501)];ff=lambda u:53-.24*max(0,u-22)
        p=one(g,[(u,ff(u),y) for u,y in O]+[(18,37,441),(17,42,500),(25,42,509)]+[(39.5,26,441),(46,31,466),(53.5,38,489),(53.5,38,498)]+[(u+(1.5 if u>38 else 0),ff(u)-5,y+(0)) for u,y in O],'yel',bev=.014,seg=3);screw([p],(g*47,900,491),F,.036);screw([p],(g*25,900,505),F,.036)
        O=[(19,438.5),(38.5,440),(40.5,456),(23,466.5),(18,460.5)];d=one(g,[(u,ff(u)+h,y) for u,y in O for h in(-3,4.2)]+[(u,ff(u)-14,y) for u,y in O[:2]],'gold',bev=.012,seg=3);screw([d],(g*34.5,900,444.5),F,.030)
        # 横
        BONE[0]='ss_'+s;N=V((1,0,.33)).normalized()
        def T(f,y,h,g=g):u=43+(y-437)*.285;return B(g*(u+h),f,y-h*.2)
        O=[(-21,437),(21,437),(22,489),(16,500),(-16,500),(-22,489)];p=hull([T(f,y,h) for f,y in O for h in(0,7.5)]+[T(f*.94,y+(1.5 if y<440 else -2),9) for f,y in O],'yel',bev=.012,seg=3);[screw([p],(g*900,f,490.5),(g,0,0),.034) for f in(-15,15)]
        q=hull([T(f,y,h) for f in(-11,11) for y,h in((431,2),(431,11),(456,12.5),(456,4))],'yel',bev=.014,seg=3);hull([T(f*1,y,h) for f in(-11,11) for y,h in((455,4),(455,11),(468,10.5),(468,4),(466,12))],'yel',bev=.012,seg=3)
        c=T(0,443.5,11.6);n=V((g,0,.16)).normalized();lathe(c-n*.02,c+n*.03,[(0,3.8*kb),(.7,3.8*kb),(1,3*kb)],'met',n=6,bev=.003);lathe(c,c+n*.034,[(0,1.6*kb),(1,1.6*kb)],'dark',n=16,bev=0)
        line([q],[T(f,453,20) for f in(-7,7)],(-g,0,0),.012)
        # 後ろの左右
        BONE[0]='sb_'+s;ff=lambda u:-(46-.24*max(0,u-22));O=[(18,440),(40,440),(50,489),(50,499),(25,517),(16.5,497)]
        p=one(g,[(u,ff(u),y) for u,y in O]+[(18,-33,441),(17,-37,497),(25,-37,513),(40.5,-23,441),(46,-27,466),(51,-32,489),(51,-32,498)]+[(u+(1.5 if u>38 else 0),ff(u)+5,y) for u,y in O],'yel',bev=.014,seg=3);screw([p],(g*44.5,-900,491),BK,.036);screw([p],(g*24,-900,504),BK,.036)
        O=[(19.5,438),(40,438),(41,456),(24,466.5),(19,461)];d=one(g,[(u,ff(u)-h,y) for u,y in O for h in(-3,3.6)]+[(u,ff(u)+13,y) for u,y in O[:2]],'mount',bev=.012,seg=3);[screw([d],(g*u,-900,y),BK,.024) for u,y in((23,443),(35,443),(36,456),(24,459.5))]
    # 後ろのまん中
    BONE[0]='sk_B';p=sy([(13,-50,442),(13,-38,442),(16.5,-54,478),(16.5,-40,478),(10,-52,490),(10,-40,490),(16,-52,484)],'yel',bev=.014,seg=3);[screw([p],(g*11,-900,478),BK,.030) for g in(-1,1)]
    sy([(12,-56,432),(12.5,-40,431),(14,-55,441),(10.5,-56,448),(14,-40,441),(10.5,-46,448)],'yel',bev=.012,seg=3);sy([(8,-51.6,448),(8,-48,448),(8,-52.2,452),(8,-48,452)],'dark',bev=.003);R_([p],[(0,-900,470)],BK,.001) if 0 else None
    BONE[0]='hip';sy([(9,-20,490),(9,-36,490),(9,-20,513),(8,-34,513)],'met',bev=.012,seg=3)
    tone.paint(PARTS[n0:],'body',inv)
def pack():
    BONE[0]='pack';n0=len(PARTS);X=-1
    # 上の横長の筒（角の丸い箱）
    def rr(u,k=1,dy=0):   # 横から見た、上が丸い板の輪郭
        P=[];cx,cy,r=-43.5,287.5,17.5
        for i in range(21):a=math.pi*i/20;P.append(B(u,cx+r*k*math.cos(a),cy-r*k*math.sin(a)+dy))
        return P
    loft([[*rr(u,k),B(u,-43.5-17.5*k,306),B(u,-43.5+17.5*k,306)] for u,k in((-45,.90),(-43.5,.97),(-41,1),(41,1),(43.5,.97),(45,.90))],'yel',bev=.004,smooth=32)
    for g in(-1,1):
        loft([[*rr(g*u,1.035),B(g*u,-43.5-18.1,306),B(g*u,-43.5+18.1,306)] for u in(38,42)],'gold',bev=.006,smooth=35)
        for u0,u1,k,m in((16,20,1.07,'yel2'),(20.5,30,1.045,'yel')):loft([[*rr(g*u,k),B(g*u,-43.5-17.5*k,305),B(g*u,-43.5+17.5*k,305)] for u in(u0,u1)],m,bev=.006,smooth=35)
        b=one(g,[(21,-60,290),(29.5,-60,290),(21,-64.5,291),(29.5,-64.5,291),(21,-64.5,301),(29.5,-64.5,301),(21,-60,302),(29.5,-60,302)],'met',bev=.008,seg=2);one(g,[(a,-65,y) for a in(23.5,27) for y in(293.5,295.5)]+[(a,-64,y) for a in(23.5,27) for y in(293.5,295.5)],'dark',bev=0)
        c=(-43.5,283);lat(g,c,[(44,10),(46.5,10),(47.5,9),(47.5,7.5),(46.5,7),(46.5,.5)],'met' if g<0 else 'gold',44)
        # アンテナ：後ろへしなる
        A=lambda y,f:B(g*25,f,y);lathe(A(273,-43),A(255,-43.4),[(0,5.2*kb),(.35,5.2*kb),(.40,4.4*kb),(.93,4.2*kb),(1,3.2*kb)],'met',n=28,bev=0,smooth=32);P=[bez([A(258,-43.4),A(222,-45),A(190,-62),A(165,-88)],i/22) for i in range(23)];tubel(P,lambda t:(2.35-.65*t)*kb,'gun',n=14,closed=False);d=(P[-1]-P[-3]).normalized();lathe(P[-1]-d*.10,P[-1]+d*.012,[(0,2.0*kb),(.1,2.35*kb),(.85,2.35*kb),(1,1.4*kb)],'met',n=16,bev=0)
    # 箱の本体
    b=sy([(37,-26,302),(40,-26,306),(40,-60,307),(37,-64,310),(40,-26,376),(41,-60,340),(39.5,-60,376),(37,-64,374),(31,-60,392),(31,-28,392),(36,-28,388)],'yel',bev=.018,seg=3,ang=14)
    for g in(-1,1):   # 横の板
        s=one(g,[(38,-24.5,300),(44,-24.5,300),(38,-62,300),(44,-62,300),(38,-24.5,374),(44,-24.5,374),(38,-61,378),(44,-61,378),(38,-46,391),(44,-46,391),(38,-34,389),(44,-34,389)],'yel',bev=.014,seg=3)
        o=one(g,[(43,-38,297),(50,-38,298.5),(43,-56.5,297),(50,-56,298.5),(43,-36.5,338),(49.5,-37,337),(43,-57,338),(49.5,-56.5,337)],'yel2',bev=.014,seg=3)
        for y in(306,310.5,315):draw([o],[B(g*900,f,y) for f in(-41.5,-52)],(-g,0,0),.028,.004,'dark',bev=0,step=.03)
        o=one(g,[(43,-43,355),(46,-43.5,355),(43,-54,355),(46,-53.5,355),(43,-43,376),(46,-43.5,376),(43,-54,376),(46,-53.5,376)],'yel2',bev=.010,seg=3);draw([o],[B(g*900,f,y) for f,y in((-45.5,358),(-51.5,358),(-51.5,372),(-45.5,372))],(-g,0,0),.012,.003,'dark',closed=True,bev=0,step=.03);[line([o],[B(g*900,f,y) for f in(-46.5,-50.5)],(-g,0,0),.012) for y in(361,364,367)]
        # 明るい板・放熱口・噴射口
        o=one(g,[(a,-h,y) for a,y in((22,311),(37.5,311),(37.5,336.5),(22,336.5)) for h in(60,67.5)],'mount',bev=.012,seg=3);[screw([o],(g*a,-900,y),BK,.022) for a in(25.5,34) for y in(315.5,332)]
        one(g,[(a,-h,y) for a,y in((22.5,353.5),(37,353.5),(37,380),(22.5,380)) for h in(58,66.5)],'yel',bev=.010,seg=3);one(g,[(a,-h,y) for a,y in((25.2,356),(34.3,356),(34.3,377.5),(25.2,377.5)) for h in(60,66.9)],'dark',bev=0)
        for i in range(5):one(g,[(a,-h,y) for a in(25.4,34.1) for h,y in((67.6,358.2+i*4.1),(66,357+i*4.1),(66,359.6+i*4.1),(67.6,359.6+i*4.1))],'met',bev=.002)
        a,e=B(g*29,-50,385),B(g*31.5,-57,400);d=(e-a).normalized();lathe(a,e,[(0,6*kb),(.35,6*kb),(.37,7*kb),(.55,7*kb),(.57,7.6*kb),(.92,8*kb),(1,7.6*kb),(1,6.2*kb),(.8,5.6*kb)],'pipe',n=36,bev=0,smooth=32);lathe(a+d*.02,a+(e-a)*.86,[(0,5.9*kb),(1,5.9*kb)],'dark',n=28,bev=0)
    # ふた
    o=sy([(17.5,-60,308),(17.5,-66.3,309),(17.5,-60,342),(17.5,-67,341.5),(19,-60,345),(19,-65,345)],'yel',bev=.010,seg=3);[screw([o],(g*14,-900,340.5),BK,.020) for g in(-1,1)];sy([(4,-60,343),(4,-68.2,343),(3.5,-60,352),(3.5,-67,352)],'met',bev=.006)
    M_=[(9,318.5,320.5),(6,322,323.8),(3,325.2,326.8)]
    for w,y0,y1 in M_:decal([o],[B(w,-900,y) for y in(y0,y1)],[B(-w,-900,y) for y in(y0,y1)],BK,'mark',.003,n=2)
    line([b],[B(u,-900,y) for u,y in((-19,350),(-19,381),(19,381),(19,350))],BK,.012);[R_([b],[(u,-900,374)],BK,.016) for u in(-15,15)]
    sy([(26,-30,384),(26,-54,384),(24,-32,396),(24,-48,396)],'met2',bev=.012)
    # だいだい色の布（左）
    ribbon()
    tone.paint(PARTS[n0:],'body',inv)
def ribbon():
    c=(-43.5,283);P=[(48,-43,281),(50.5,-46,280),(51,-50,284),(51.5,-55,293),(54,-60,305),(58,-64,318),(65,-68,331),(75,-75,343)];N=len(P);pts=[]
    for i in range(41):
        t=i/40*(N-1);k=min(N-2,int(t));f=t-k;p0,p1,p2,p3=[V(P[max(0,min(N-1,k+d))]) for d in(-1,0,1,2)];pts.append(.5*((2*p1)+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3))
    vs=[];K=10
    for i,p in enumerate(pts):
        t=i/40;w=2.2+7.2*min(1,t*1.25)**.9;tw=math.radians(20+50*t);d=(pts[min(40,i+1)]-pts[max(0,i-1)]).normalized();s0=V((0,1,0));s1=V((1,0,0));s=(s0*math.cos(tw)+s1*math.sin(tw));s=(s-d*s.dot(d)).normalized();nn=d.cross(s)
        for j in range(K+1):
            v=-1+2*j/K;e=0
            if i==40:e=7*(1-abs(v))      # すそはV字に切れこむ
            q=p+s*w*v+nn*(1.5*math.sin(v*3.1+t*5)*min(1,t*2))-d*e;vs.append(B(*q))
    mesh(vs,[(i*(K+1)+j,i*(K+1)+j+1,(i+1)*(K+1)+j+1,(i+1)*(K+1)+j) for i in range(40) for j in range(K)],'cloth',solid=.014,bev=0,smooth=70,even=False)
    lathe(B(47,-43.5,283),B(51.5,-43.5,283),[(0,6*kb),(.6,6*kb),(.8,5*kb),(1,2*kb)],'cloth',n=30,bev=0,smooth=60)
def build():chest();hips();pack()
