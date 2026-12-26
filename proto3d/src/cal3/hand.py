"""カラドリウスの手（手部・ハンドパーツ詳細のとおり）。画素の座標 (w,u,b)：w＝親指の側、u＝手首から指先、b＝手の甲の側"""
from lib import *
S=.0021
KN=((47,135,-8),(8,139,-6),(-29,135,-8),(-60,124,-10))         # 指の付け根（人さし指から）
LN=((47,41,32),(50,43,36),(46,40,32),(36,32,27));WD=(15,15.5,15,13);SP=(5,1,-4,-11)
# 指の曲げ（付け根・まん中・先）と、親指の関節2つと先
SHAPE={'open':(((30,42,28),(36,48,32),(42,52,34),(48,54,36)),((72,62,-40),(76,98,-60),(62,130,-74))),
       'gun':(((4,8,8),(74,60,42),(75,60,42),(74,62,42)),((63,56,-60),(56,90,-86),(38,120,-96))),
       'sword':(((76,62,46),(77,63,46),(77,63,46),(76,64,46)),((66,55,-58),(72,86,-88),(56,114,-106)))}
def hand(O,W,U,B,shape):
    W,U,B=[V(q).normalized() for q in(W,U,B)];U=(U-W*U.dot(W)).normalized();B=(B-W*B.dot(W)-U*B.dot(U)).normalized()
    W,U,B=[V(q).normalized() for q in(W,U,B)];O=V(O);P=lambda w,u,b:O+(W*w+U*u+B*b)*S
    H=lambda L,m='navy',bev=.0125,**k:hull([P(*p) for p in L],m,bev=bev,**k)
    # 手のひら
    H([(w,u,b) for w,u in((52,128),(-64,120),(50,30),(36,12),(-32,12),(-54,30),(-68,90),(58,90)) for b in(4,-24)],'inner',.010)
    for w0,w1,u0,u1 in((33,60,104,130),(-6,21,106,134),(-43,-15,104,130),(-72,-49,92,118)):H([(w,u,b) for w,u in((w0,u1),(w1,u1),(w0+2,u0),(w1-2,u0)) for b in(-18,-30)]+[((w0+w1)/2,(u0+u1)/2,-33)],'gun',.006)
    H([(w,u,b) for w,u in((58,78),(34,88),(14,64),(12,30),(24,16),(44,18),(58,40)) for b in(-18,-32)]+[(36,50,-40)],'gun',.008);H([(w,u,b) for w,u in((-22,84),(-60,84),(-62,60),(-46,18),(-14,18),(-8,56)) for b in(-18,-31)]+[(-36,48,-36)],'gun',.008);H([(w,u,b) for w,u in((26,96),(-20,92),(2,68)) for b in(-18,-29)],'gun',.005)
    # 手の甲：金の縁の上に、ふくらんだ紺の板
    OL=[(58,131),(64,125),(67,88),(57,70),(56,32),(39,14),(26,32),(-25,34),(-34,15),(-55,16),(-66,74),(-74,118),(-68,129),(-46,134),(-28,138),(8,141),(30,137)];cw,cu=-3,82
    cv=lambda w:-9*(w/70)**2
    def RG(k,b):return [P(cw+(w-cw)*k,cu+(u-cu)*k+(0 if u>40 else 0),b+cv(cw+(w-cw)*k)) for w,u in OL]
    loft([RG(1,4),RG(1,12),RG(.97,15)],'gold',bev=.004,ang=35)
    pl=loft([RG(.93,6),RG(.93,17),RG(.80,22)],'navy',bev=.0125,ang=16,smooth=50)
    for w,u in((36,42),(20,48),(-22,48),(-44,38)):lathe(P(w,u,15+cv(w)),P(w,u,23.5+cv(w)),[(0,3.2*S),(.8,3.2*S),(1,2.6*S)],'navy2',n=10,bev=0)
    for (w,u,b),h in zip(KN,(0,0,0,0)):
        c=cv(w);H([(w+q,u+1,b_+c) for q,b_ in((-12,14),(12,14),(-10,25),(10,25))]+[(w+q,u-9,b_+c) for q,b_ in((-12.5,16),(12.5,16),(-8,31),(8,31))]+[(w-4,u-40,18+c),(w+4,u-40,18+c),(w-4,u-34,27+c),(w+4,u-34,27+c)],'gold',.005)
        for q in(-5,5):lathe(P(w+q,u-6,26+c),P(w+q,u-6,30.8+c),[(0,1.8*S),(1,1.6*S)],'dark',n=8,bev=0)
    # 手首
    lathe(P(0,24,-10),P(0,2,-10),[(0,24*S),(.12,29*S),(.45,29*S),(.5,26*S),(.55,29*S),(.88,29*S),(1,24*S)],'gun',n=32)
    def seg(a,d,up,L,w,last=False,first=False):
        """指の節：a＝関節、d＝向き、up＝甲の側"""
        s=d.cross(up).normalized();q=lambda x,y,z:a+(s*x+d*y+up*z)*S
        lathe(a-s*w*.80*S,a+s*w*.80*S,[(0,7.4*S),(.10,8.6*S),(.30,8.6*S),(.33,7.4*S),(.67,7.4*S),(.70,8.6*S),(.90,8.6*S),(1,7.4*S)],'gun',n=20,bev=.002)
        if last:hull([q(x*w,y,z) for x in(-1,1) for y,z,x_ in((6,-4,1),(9,8,1),(L*.55,8,1),(L*.55,-7,1)) for x in((x*1.0),)]+[q(x*w*.62,8,12.5) for x in(-1,1)]+[q(x*w*.62,L*.55,12) for x in(-1,1)]+[q(x*w*.62,L*.92,z) for x in(-1,1) for z in(-6,6)]+[q(x*w*.30,L*1.03,z) for x in(-1,1) for z in(-4,2)],'navy',bev=.0125);hull([q(x*w*.62,y,z) for x in(-1,1) for y,z in((9,-4),(L*.86,-4),(12,-10.5),(L*.74,-10.5))],'gun',bev=.006)
        else:
            hull([q(x*w,y,z) for x in(-1,1) for y,z in((7,-5),(7.5,7),(L-7,-5),(L-7,7))]+[q(x*w*.66,y,z) for x in(-1,1) for y,z in((6,12.5),(L-5.5,12))],'navy',bev=.0125);hull([q(x*w*.74,y,z) for x in(-1,1) for y,z in((9,-3),(L-9,-3),(11,-10.5),(L-11,-10.5))],'gun',bev=.005)
        hull([q(x*w*.45,y,z) for x in(-1,1) for y in(0,L*(.6 if last else 1)) for z in(-5,5)],'inner',bev=0)
        return a+d*L*S
    fi,th=SHAPE[shape]
    for k,l,w,sp,cu_ in zip(KN,LN,WD,SP,fi):
        a=P(*k);H([(k[0]+x*w*.7,k[1]+y,k[2]+z) for x in(-1,1) for y in(-14,0) for z in(-6,6)],'inner',0);t=0;sp=math.radians(sp*(1 if shape=='open' else .25))
        for i,(L,c) in enumerate(zip(l,cu_)):
            t+=math.radians(c);u_=(U*math.cos(sp)+W*math.sin(sp)).normalized();d=u_*math.cos(t)-B*math.sin(t);up=u_*math.sin(t)+B*math.cos(t);a=seg(a,d,up,L,w,i==2)
    # 親指
    b0=(46,24,-20);j1,j2,tp=th;A,J1,J2,TP=[P(*q) for q in(b0,j1,j2,tp)]
    d=(J1-A).normalized();pal=(-B+W*.0);up=(W*.55+B*.45 if shape=='open' else W*.9-B*.25);up=(up-d*up.dot(d)).normalized();s=d.cross(up).normalized();L=(J1-A).length/S;q=lambda x,y,z:A+(s*x+d*y+up*z)*S
    hull([q(x*w,y,z) for x in(-1,1) for w,y,z in((14,-6,2),(17,14,-6),(18,L*.72,-6),(14,L-6,-4),(12,-4,13),(14,14,17),(14,L*.72,17),(11,L-7,12))],'navy',bev=.0125);hull([q(x*13,y,z) for x in(-1,1) for y,z in((-4,-12),(L-4,-9),(-6,8),(L-2,6))],'inner',bev=.004)
    for a,b,last in((J1,J2,False),(J2,TP,True)):
        d=(b-a).normalized();u2=(up-d*up.dot(d)).normalized();seg(a,d,u2,(b-a).length/S,15.5,last)
def cuff(p,d,fwd):
    """手首の筒。p＝手の側の端、d＝手の向き"""
    d=V(d).normalized();fw=V(fwd);fw=(fw-d*fw.dot(d)).normalized();s=d.cross(fw);p=V(p)
    def R(k,u,nt=0):
        o=[]
        for i in range(24):
            t=2*math.pi*(i+.5)/24;x,y=math.cos(t),math.sin(t);n=(abs(x)**2.8+abs(y)**2.8)**(-1/2.8);dz=nt if abs(x*n)<.50 else 0;o.append(p+(s*x*n*56*k+fw*y*n*47*k+d*(u+dz))*S)
        return o
    loft([R(1.0,-40,9),R(1.05,-22),R(1.03,-3,-9),R(.95,0,-9),R(.88,-3,-9),R(.88,-30,9)],'navy',cap=False,closed=True,bev=.006,ang=30,smooth=40) if 0 else None
    o=loft([R(1.0,-42,9),R(1.06,-22,0),R(1.03,0,-10)],'navy',cap=False,solid=.020,out=lambda q:(q-p)-d*(q-p).dot(d),bev=.0125,ang=33,smooth=45)
    r=R(.985,1,-10);sweep(r,[d]*24,.018,.006,'gold',closed=True,inset=.01,bev=.003)
    lathe(p-d*36*S,p+d*2*S,[(0,40*S),(1,38*S)],'inner',n=30);lathe(p-d*4*S,p+d*8*S,[(0,36*S),(.8,35*S),(1,32*S)],'gun',n=30,bev=.003)
