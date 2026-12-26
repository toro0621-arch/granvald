"""車輪1つ（8輪で使い回す）。軸は X、外側が＋X。中心は原点"""
from kit import *
RW=134
def wheel(r=RW,w=104,lod=False):
    n0=len(PARTS);Z=lambda X:V((X*S,0,0));hw=w/2;k=r/134
    pr=[(-hw*.62,66),(-hw*.86,72),(-hw*.98,92),(-hw,108),(-hw*.94,121),(-hw*.80,127),(hw*.80,127),(hw*.94,121),(hw,108),(hw*.985,92),(hw*.90,76),(hw*.70,68)]
    L=lambda pr,m,**kk:lathe(Z(-100),Z(100),[((x+100)/200,q*k*S) for x,q in pr],m,cap=False,**{'n':64,'bev':0,'smooth':42,**kk})
    L(pr,'tire')
    # 横のふくらみの細い輪
    for q,x in((103,hw*.995),(84,hw*.955)):L([(x-2,q-2.4),(x+1.4,q-1.2),(x+1.4,q+1.2),(x-2,q+2.4)],'tire',n=64)
    # 溝の山：六角のブロックを4列＋肩
    b=Batch('tire');N=34
    def pt(a,X,q):return V((X*S,math.cos(a)*q*k*S,math.sin(a)*q*k*S))
    da=TAU/N
    for c,(X,off) in enumerate(((-hw*.56,0),(-hw*.19,.5),(hw*.19,0),(hw*.56,.5))):
        for i in range(N):
            a=(i+off)*da;hx=[(.40,-.20),(.40,.20),(0,.46),(-.40,.20),(-.40,-.20),(0,-.46)];W=hw*.43
            b.solid([pt(a+v*da*.80,X+u*W,134) for u,v in hx],[pt(a+v*da*.92,X+u*W*1.12,125) for u,v in hx])
    for sg in(-1,1):
        for i in range(N):
            a=(i+(.5 if sg<0 else 0))*da;ln=1 if i%2 else .62
            t=[(.74,132.5),(.93,127),(1.0,127-17*ln)];p=[pt(a+v*da,sg*hw*u,q) for v in(-.29,.29) for u,q in t];p=[p[0],p[1],p[2],p[5],p[4],p[3]]
            q_=[pt(a+v*da*1.15,sg*hw*u,q) for v in(-.29,.29) for u,q in((.70,124),(.86,121),(.95,127-18*ln))];q_=[q_[0],q_[1],q_[2],q_[5],q_[4],q_[3]]
            k0=len(b.v);b.v+=p+q_;b.f+=[(k0,k0+1,k0+4,k0+5),(k0+1,k0+2,k0+3,k0+4)]+[(k0+j,k0+6+j,k0+6+(j+1)%6,k0+(j+1)%6) for j in range(6)]
    b.done(smooth=25)
    # ホイール
    L([(hw*.30,40),(hw*.34,58),(hw*.80,64),(hw*.93,70),(hw*1.0,73),(hw*1.0,69),(hw*.88,62),(hw*.60,57),(hw*.52,52),(hw*.52,36),(hw*.62,34)],'rim',smooth=35,bev=.004)
    L([(-hw*.8,68),(-hw*.75,60),(hw*.30,56),(hw*.30,10)],'rim')
    L([(-hw*.78,63),(-hw*.78,73),(hw*.90,73),(hw*.90,66),(hw*.2,60),(-hw*.78,63)],'rim',smooth=35)
    L([(hw*.50,44),(hw*.62,42),(hw*.64,30),(hw*.80,28),(hw*.84,24),(hw*1.02,22),(hw*1.10,17),(hw*1.12,0.1)],'hub',bev=.004,smooth=35)
    B=Batch('hub')
    for i in range(10):a=TAU*i/10;B.prism(pt(a,hw*.56,37),(1,0,0),4.6*S,9*S)
    for i in range(8):a=TAU*(i+.5)/8;B.prism(pt(a,hw*1.03,18.5),(1,0,0),2.4*S,4*S)
    B.done();B=Batch('dark')
    for i in range(10):a=TAU*(i+.5)/10;B.prism(pt(a,hw*.525,49),(1,0,0),4.4*S,1.2*S,12)
    B.done();return PARTS[n0:]
def move(obs,c,flip=False,spin=0,axis=None):
    m=M.Translation(c)@(axis or (M.Rotation(math.pi,4,'Z') if flip else M.Identity(4)))@M.Rotation(spin,4,'X')
    for o in obs:o.data.transform(m)
