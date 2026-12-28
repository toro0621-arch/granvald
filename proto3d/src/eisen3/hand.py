"""手：手の資料の px を、既存の手の骨組みの単位（手の幅 約136）に合わせて作る"""
from lib import *
import tone
HS=.0031;KN=((50,120,-9),(12,126,-8),(-27,122,-9),(-60,112,-11));LN=((45,40,36),(48,43,40),(45,41,36),(36,32,30));WD=(16.8,17.2,16.8,14.6);SP=(5,0,-3,-9)
SHAPE={'grip':(((78,44,54),(78,44,54),(78,44,54),(76,46,52)),((72,42,-46),(72,50,-93),(54,94,-104))),
 'bar':(((82,56,60),(82,56,60),(82,56,60),(80,58,58)),((72,42,-46),(70,60,-90),(48,100,-92))),
 'fire':(((36,42,48),(70,50,46),(74,48,48),(76,46,46)),((70,46,-44),(66,78,-88),(36,110,-112))),
 'fore':(((58,40,36),(60,40,34),(60,40,36),(58,44,40)),((82,48,-34),(88,40,-76),(76,56,-112)))}
def hand(Gc,W,U,B,shape,bone,axis=(80,-62),spread=None,hs=None):
    """Gc=にぎる棒の中心、W=親指の側、U=指先の向き、B=手の甲"""
    HS_=hs or HS;BONE[0]=bone;n0=len(PARTS);W,U,B=[V(q).normalized() for q in(W,U,B)];U=(U-W*U.dot(W)).normalized();B=(B-W*B.dot(W)-U*B.dot(U)).normalized();HS_=HS_
    O=V(Gc)-(U*axis[0]+B*axis[1])*HS_;P=lambda w,u,b:O+(W*w+U*u+B*b)*HS_;H=lambda L,m='yel',bev=.004,**k:hull([P(*p) for p in L],m,bev=bev,**k)
    # 手のひら
    H([(w,u,b) for w,u in((60,122),(-64,114),(60,40),(44,6),(-42,6),(-60,40)) for b in(6,-18)],'met2',.0030)
    H([(w,u,b) for w,u in((62,80),(48,90),(24,74),(14,46),(18,18),(40,10),(60,28)) for b in(-14,-31)],'yel',.005,seg=2);H([(w,u,b) for w,u in((-20,64),(-60,56),(-58,24),(-44,14),(-16,18)) for b in(-14,-28)],'yel',.0035);H([(w,u,b) for w,u in((-20,68),(-60,60),(-64,88),(-24,88)) for b in(-14,-28)],'yel',.0035)
    for w0,w1,u0,u1 in((32,64,94,118),(-7,29,97,121),(-45,-10,94,118),(-72,-48,87,109)):H([(w,u,b) for w,u in((w0,u1),(w1,u1),(w0,u0),(w1,u0)) for b in(-14,-27)],'yel',.0030)
    # 手の甲：ふちが真ちゅうの、丸みのある1枚板
    OL=[(68,112),(58,122),(12,128),(-30,125),(-60,114),(-71,104),(-71,70),(-58,2),(-46,-10),(-30,-8),(-22,2),(24,2),(32,-8),(48,-10),(58,2),(70,70)]
    f=lambda w:24-.0021*(w+1)**2
    def rg(k,b,c=1):return [P(-1+(w+1)*k,58+(u-58)*k,(f(w)*c if c else 0)+b) for w,u in OL]
    loft([rg(1.0,-15,.4),rg(1.02,-14,.5),rg(1.02,-8,.8),rg(.99,-7,.85)],'gold',bev=.002,ang=30);loft([rg(.985,-9,.8),rg(.985,2)],'yel',bev=.003,ang=30)
    M_=10;vs=[];L_=[V((-1+(w+1)*.955,58+(u-58)*.955,0)) for w,u in OL];
    bk=hull([P(x*1,y,f(x)+7) for x,y,_ in [(-1+(w+1)*.95,58+(u-58)*.95,0) for w,u in OL]]+[P(x,y,f(x)-6) for x,y in [(-1+(w+1)*.955,58+(u-58)*.955) for w,u in OL]]+[P(x,y,f(x)+8.5) for x in(-40,-20,0,20,40) for y in(10,108)],'yel',bev=.004,seg=2)
    # 指のつけ根の帯と、丸い真ちゅうの頭
    for (w,u,r) in((49,97,15.5),(12,101,16.5),(-26,98,15.5),(-56,89,13)):
        c=P(w,u,f(w)+6);n=(B+W*(w*.0042)).normalized();lathe(c-n*8*HS_,c+n*4.5*HS_,[(0,(r+4)*HS_),(.75,(r+4)*HS_),(1,(r+1.5)*HS_)],'yel2',n=26,bev=0,smooth=40);dome_(c+n*4*HS_,n,r*HS_,'gold',.62)
    riv(bk,[P(w,u,60) for w,u in((40,14),(17,20),(-19,20),(-42,14),(58,52),(-60,52))],-B,.0105)
    # 手首
    lathe(P(0,16,-4),P(0,-16,-4),[(0,34*HS_),(.15,38*HS_),(.42,38*HS_),(.45,35*HS_),(.55,35*HS_),(.58,38*HS_),(.88,38*HS_),(1,34*HS_)],'met2',n=36,bev=.002)
    def seg(a,d,up,L,w,last=False):
        s=d.cross(up).normalized();q=lambda x,y,z:a+(s*x+d*y+up*z)*HS_
        lathe(a-s*w*.92*HS_,a+s*w*.92*HS_,[(0,5.5*HS_),(.06,8.4*HS_),(.24,8.4*HS_),(.27,7*HS_),(.38,7*HS_),(.40,8.2*HS_),(.60,8.2*HS_),(.62,7*HS_),(.73,7*HS_),(.76,8.4*HS_),(.94,8.4*HS_),(1,5.5*HS_)],'met',n=18,bev=0,smooth=40)
        if last:
            hull([q(x*w,y,z) for x in(-1,1) for y,z in((6,-5),(8,6),(L*.55,6),(L*.55,-7))]+[q(x*w*.70,y,z) for x in(-1,1) for y,z in((8,11),(L*.6,11),(L*.92,6),(L*.92,-5))]+[q(x*w*.36,L*1.06,z) for x in(-1,1) for z in(-3,3)],'yel',bev=.005,seg=2);hull([q(x*w*.5,y,z) for x in(-1,1) for y,z in((L*.45,11),(L*.45,12.2),(L*.86,7.6),(L*.86,8.8))],'met',bev=.0015)
        else:
            hull([q(x*w,y,z) for x in(-1,1) for y,z in((6,-6),(6,6),(L-7,-6),(L-7,6))]+[q(x*w*.66,y,z) for x in(-1,1) for y,z in((8,11.8),(L-9,11.8),(4,11.2),(L-5,11.2))],'yel',bev=.0035,seg=2);hull([q(x*w*.82,y,z) for x in(-1,1) for y,z in((8,-4),(L-8,-4),(10,-11),(L-10,-11))],'met',bev=.002)
            for y in(12,L-13):dome_(q(0,y,11.6),up,.0065,'rivet')
        hull([q(x*w*.5,y,z) for x in(-1,1) for y in(0,L*(.6 if last else 1)) for z in(-5,5)],'met2',bev=0);return a+d*L*HS_
    fi,th=SHAPE[shape];spread=spread or (0,0,0,0)
    for k,l,w,sp,cv in zip(KN,LN,WD,spread,fi):
        a=P(*k);t=0;sp=math.radians(sp);Wn=(W*math.cos(sp)-U*math.sin(sp));u_=(U*math.cos(sp)+W*math.sin(sp)).normalized()
        for i,(L,c) in enumerate(zip(l,cv)):t+=math.radians(c);d=u_*math.cos(t)-B*math.sin(t);up=u_*math.sin(t)+B*math.cos(t);a=seg(a,d,up,L,w,i==2)
    A,J1,J2,TP=[P(*q) for q in((48,16,-18),)+th];d=(J1-A).normalized();up=W*.8+B*.3;up=(up-d*up.dot(d)).normalized();s=d.cross(up).normalized();L=(J1-A).length/HS_;q=lambda x,y,z:A+(s*x+d*y+up*z)*HS_
    hull([q(x*w,y,z) for x in(-1,1) for w,y,z in((14,-8,0),(17,10,-8),(16,L-6,-7),(11,-6,12),(13,10,17),(12,L-7,13))],'yel',bev=.005,seg=2)
    for a,b,last in((J1,J2,False),(J2,TP,True)):d=(b-a).normalized();u2=(up-d*up.dot(d)).normalized();seg(a,d,u2,(b-a).length/HS_,14.5,last)
    return O,U
