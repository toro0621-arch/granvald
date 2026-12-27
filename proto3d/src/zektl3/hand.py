"""手：手部詳細から（ゼクトの手と同じ骨組み）"""
from lib import *
import tone
# ---- 手
HS=.0030;KN=((50,120,-9),(12,124,-8),(-28,120,-9),(-58,111,-11));LN=((45,42,38),(48,44,42),(45,42,37),(38,34,32));WD=(13.5,14,13,11);SP=(4,0,-3,-9)
SHAPE={'open':(((22,30,22),(26,34,24),(30,38,26),(36,42,28)),((80,72,-38),(94,112,-52),(98,150,-62))),
 'rest':(((26,34,26),(32,38,30),(38,42,32),(44,44,34)),((78,62,-44),(86,96,-66),(84,130,-84))),
 'lance':(((78,44,54),(78,44,54),(78,44,54),(76,46,52)),((72,42,-46),(72,50,-93),(54,94,-104))),
 'curl':(((46,56,44),(52,58,46),(56,60,48),(58,62,48)),((76,60,-44),(84,88,-74),(74,116,-98))),
 'fist':(((62,72,58),(66,74,58),(68,76,58),(68,78,58)),((74,58,-44),(78,86,-70),(62,112,-92))),
 'grip':(((78,44,54),(78,44,54),(78,44,54),(76,46,52)),((72,44,-48),(70,58,-94),(48,82,-124))),
 'met':(((38,34,20),(84,34,62),(84,34,62),(82,36,60)),((72,44,-44),(74,62,-86),(58,92,-112)))}
def hand(Gc,W,U,B,shape,bone,cuffd=None,axis=(85,-57)):
    """Gc=にぎる棒の中心、W=親指の側、U=指先の向き、B=手の甲"""
    BONE[0]=bone;n0=len(PARTS);W,U,B=[V(q).normalized() for q in(W,U,B)];U=(U-W*U.dot(W)).normalized();B=(B-W*B.dot(W)-U*B.dot(U)).normalized()
    O=V(Gc)-(U*axis[0]+B*axis[1])*HS;P=lambda w,u,b:O+(W*w+U*u+B*b)*HS;H=lambda L,m='yel',bev=.004,**k:hull([P(*p) for p in L],m,bev=bev,**k)
    H([(w,u,b) for w,u in((62,122),(-66,114),(60,40),(44,6),(-42,6),(-60,40)) for b in(6,-18)],'met2',.0030)
    for w0,w1,u0,u1 in((32,64,92,117),(-7,30,96,120),(-46,-9,92,117),(-70,-48,86,108)):H([(w,u,b) for w,u in((w0,u1),(w1,u1),(w0,u0),(w1,u0)) for b in(-14,-26)],'met',.0025)
    H([(w,u,b) for w,u in((62,78),(44,86),(18,64),(12,40),(14,12),(40,8),(62,30)) for b in(-14,-30)],'yel',.0035);H([(w,u,b) for w,u in((-20,74),(-62,78),(-66,60),(-56,14),(-16,12),(-10,50)) for b in(-14,-28)],'yel',.0035);H([(w,u,b) for w,u in((24,90),(-14,86),(0,56),(10,56)) for b in(-14,-26)],'met',.0025)
    # 手の甲：1枚の青い板
    OL=[(66,112),(60,120),(10,125),(-30,122),(-62,112),(-70,104),(-70,72),(-58,8),(-52,2),(-28,2),(-20,16),(28,16),(34,2),(50,2),(56,8),(69,72),(70,104)]
    rg=lambda k,b:[P(-1+(w+1)*k,62+(u-62)*k,b) for w,u in OL]
    bk=loft([rg(1,2),rg(1,18),rg(.90,27)],'yel',bev=.002,ang=20,smooth=30)
    for (w,u) in((48,98),(12,102),(-26,98),(-56,90)):H([(w+x,u+y,b) for x,y,b in((-13,-17,25),(13,-17,25),(-13,17,25),(13,17,25),(-9,-10,37),(9,-10,37),(-10,15,37),(10,15,37))],'yel',.0030)
    for g in(-1,1):slot(bk,P(g*48,64,300),P(g*34,55,300),-B,.007);rivet(bk,P(g*42,16,300),-B,.010,'rivet')
    H([(w,u,b) for w,u in((34,6),(-28,6),(34,-20),(-28,-20)) for b in(24,40)],'yel',.0035)
    lathe(P(0,14,-4),P(0,-14,-4),[(0,36*HS),(.2,40*HS),(.45,40*HS),(.48,37*HS),(.55,37*HS),(.58,40*HS),(.9,40*HS),(1,36*HS)],'met',n=36,bev=.002)
    def seg(a,d,up,L,w,last=False):
        s=d.cross(up).normalized();q=lambda x,y,z:a+(s*x+d*y+up*z)*HS
        lathe(a-s*w*.86*HS,a+s*w*.86*HS,[(0,6.5*HS),(.10,8.2*HS),(.28,8.2*HS),(.31,7*HS),(.69,7*HS),(.72,8.2*HS),(.90,8.2*HS),(1,6.5*HS)],'met',n=18,bev=0,smooth=40)
        if last:hull([q(x*w,y,z) for x in(-1,1) for y,z in((7,-6),(8,7),(L*.6,7),(L*.6,-7))]+[q(x*w*.68,y,z) for x in(-1,1) for y,z in((8,11),(L*.6,11),(L*.9,7),(L*.9,-6))]+[q(x*w*.3,L*1.02,z) for x in(-1,1) for z in(-3,3)],'yel',bev=.004)
        else:
            hull([q(x*w,y,z) for x in(-1,1) for y,z in((7,-5),(7,7),(L-7,-5),(L-7,7))]+[q(x*w*.68,y,z) for x in(-1,1) for y,z in((7,11.5),(L-7,11.5))],'yel',bev=.003);hull([q(x*w*.80,y,z) for x in(-1,1) for y,z in((8,-4),(L-8,-4),(10,-11),(L-10,-11))],'met',bev=.002)
        hull([q(x*w*.5,y,z) for x in(-1,1) for y in(0,L*(.6 if last else 1)) for z in(-5,5)],'met2',bev=0);return a+d*L*HS
    fi,th=SHAPE[shape]
    for k,l,w,sp,cv in zip(KN,LN,WD,SP,fi):
        a=P(*k);t=0;sp=math.radians(sp if shape=='open' else 0)
        for i,(L,c) in enumerate(zip(l,cv)):t+=math.radians(c);u_=(U*math.cos(sp)+W*math.sin(sp)).normalized();d=u_*math.cos(t)-B*math.sin(t);up=u_*math.sin(t)+B*math.cos(t);a=seg(a,d,up,L,w,i==2)
    A,J1,J2,TP=[P(*q) for q in((48,16,-18),)+th];d=(J1-A).normalized();up=W*.8+B*.3;up=(up-d*up.dot(d)).normalized();s=d.cross(up).normalized();L=(J1-A).length/HS;q=lambda x,y,z:A+(s*x+d*y+up*z)*HS
    hull([q(x*w,y,z) for x in(-1,1) for w,y,z in((14,-8,0),(17,10,-8),(16,L-6,-7),(11,-6,12),(13,10,17),(12,L-7,13))],'yel',bev=.004)
    for a,b,last in((J1,J2,False),(J2,TP,True)):d=(b-a).normalized();u2=(up-d*up.dot(d)).normalized();seg(a,d,u2,(b-a).length/HS,14.5,last)
    tone.paint(PARTS[n0:],'arm',lambda p:((140,560),(480,560),(800,560)));return O,U
def cuff(p,d,fw,bone):
    """手のほうの手首の輪"""
    BONE[0]=bone;d=V(d).normalized();fw=V(fw);fw=(fw-d*fw.dot(d)).normalized();s=d.cross(fw)
    R=lambda k,u:[p+(s*x*k+fw*y*k-d*u)*HS for x,y in((-38,-44),(38,-44),(56,-28),(56,28),(38,44),(-38,44),(-56,28),(-56,-28))]
    c=loft([R(.92,8),R(.99,14),R(1.03,46),R(1.0,50)],'yel',bev=.008);lathe(p-d*12*HS,p-d*2*HS,[(0,38*HS),(1,38*HS)],'dark',n=30,bev=0)
    for g in(-1,1):
        for x in(-24,24):rivet(c,p+s*x*HS-d*26*HS+fw*g*2,-fw*g,.015)
