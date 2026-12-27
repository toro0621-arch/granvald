"""できた部品の表面に、設定画の線をまっすぐ写しとる道具。(a,b) は図の画素（中心からのずれ・高さ、または横の位置・高さ）"""
from lib import *
import head3 as H, face as Fc
S=.00556
X0=lambda u,g:u*S*g
ZV=lambda v:4.74-(v-266)*S
YD=lambda d:-.05+(d-544)*S
def W(u,v,d,g=-1):return V((X0(u,g),YD(d),ZV(v)))
class Ray(H.Skin):
    def __init__(s,obs,org,c):s.T=bvh(obs);s.o=org;s.c=c;s.g=1;s.k={}
    def hit(s,a,b):
        k=(round(a,3),round(b,3))
        if k in s.k:return s.k[k]
        for q in(1,.997,.99,.98,.96,.92,.86,.75):
            o,d=s.o(s.c[0]+(a-s.c[0])*q,s.c[1]+(b-s.c[1])*q);h=s.T.ray_cast(o,d)
            if h[0] is not None:
                n=h[1] if h[1].dot(d)<0 else -h[1];o2,_=s.o(a,b);p=o2+d*((h[0]-o2).dot(d));s.k[k]=(p,n);return s.k[k]
        print('RAYMISS',a,b);s.k[k]=(o,-d);return s.k[k]
    def P(s,a,b):return s.hit(a,b)[0]
    def N(s,a,b):
        n=s.hit(s.c[0]+(a-s.c[0])*.93 if abs(a)>.01 else a,s.c[1]+(b-s.c[1])*.93)[1]      # 面取りの上に来ても、面そのものの向きを使う
        if s.c[0]!=0 or True:
            if abs(a)<.01 and s.mid:k=max(.5,(n.y*n.y+n.z*n.z)**.5);return V((0,n.y,n.z)).normalized()/k
        return n
    mid=True
def front(obs,c,g=-1):return Ray(obs,lambda u,v:(V((X0(u,g),-6,ZV(v))),V((0,1,0))),c)
def back(obs,c,g=-1):return Ray(obs,lambda u,v:(V((X0(u,g),6,ZV(v))),V((0,-1,0))),c)
def side(obs,c,g=-1,zz=ZV):
    r=Ray(obs,lambda d,v:(V((6*g,YD(d),zz(v))),V((-g,0,0))),c);r.mid=False;return r
GP=[(0,.0060),(.25,.0140),(.70,.0120),(1,.0070)]      # 金の縁の断面
def gold(s,O,I,prof=GP,back=-.006,m='fgold'):return Fc.trim(s,O,I,prof,back,m)
def dline(s,L,w=.0085,t=.0012,m='dark'):
    L=H.dense(L,3);return sweep([s.P(*p) for p in L],[s.N(*p) for p in L],w,t,m,bev=0,inset=.004)
def plate_(s,L,h=.012,m='fnavy',gap=1.1,bev=.0125,groove=True):
    """面に貼る板（まわりに黒い溝）"""
    c=(sum(p[0] for p in L)/len(L),sum(p[1] for p in L)/len(L))
    if groove:
        G=[(p[0]+(p[0]-c[0])/max(1,math.dist(p,c))*gap,p[1]+(p[1]-c[1])/max(1,math.dist(p,c))*gap) for p in L];s.poly(G,-.004,.0014,'dark',bev=0)
    n=sum((s.N(*p) for p in L),V((0,0,0))).normalized();A=[s.P(*p) for p in L];return hull([p-n*.012 for p in A]+[p+n*h for p in A],m,bev=bev)
def well(s,L,m='dark',t=.0016):return s.poly(L,-.004,t,m,bev=0)
def bolt(s,a,b,r=.016,m='navy2'):
    p=s.P(a,b);n=s.N(a,b);fx,fy,_=frame(n)
    sweep([p+(fx*math.cos(t)+fy*math.sin(t))*r*1.30 for t in[2*math.pi*i/16 for i in range(16)]],[n]*16,.005,.0014,'dark',closed=True,bev=0)
    lathe(p-n*.005,p+n*.009,[(0,r),(.6,r),(1,r*.72)],m,n=16,bev=0);sweep([p+n*.0092-fx*r*.5,p+n*.0092+fx*r*.5],[n,n],r*.26,.001,'dark',bev=0)
def slit(s,a,b,w=2.6):
    L=H.capsule(a,b,w+1.2);sweep([s.P(*p) for p in L],[s.N(*p) for p in L],.0038,.0018,'edge',closed=True,inset=.004,bev=0);s.poly(H.capsule(a,b,w),-.004,.0014,'dark',bev=0)
def louver(s,L,n,m='gun'):
    """羽根板の並んだ窓。L=左上・右上・右下・左下"""
    well(s,L);a,b,c,d=L
    for i in range(n):
        t0=(i+.22)/n;t1=(i+.80)/n;q=lambda p,r,t:tuple(x+(y-x)*t for x,y in zip(p,r))
        A=[q(a,d,t0),q(b,c,t0),q(b,c,t1),q(a,d,t1)];s.poly(A,.001,.0085,m,bev=.0015)
