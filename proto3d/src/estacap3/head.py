"""頭：頭部の資料の px。u=まん中から x=右横の図（右が前） y=高さ"""
from lib import *
import tone
K=.365;HT=240.5;FO=4
def H(u,x,y):return Q(u*K,(x-430)*K+FO,HT+(y-304)*K)
kh=K*FS;hq=H
def inv(p):y=304+((G0Y-HT)-p.z/FS)/K;x=430+(-p.y/FS-FO)/K;return (118.5+p.x/kh,y),(x,y),(750-p.x/kh,y)
sy=lambda L,m='yel',**k:hull([H(g*u,x,y) for g in(-1,1) for u,x,y in L],m,**k)
def ring(ru,xb,xf,y,e=2.15,n=72,cut=None):
    """横断面。まん中 x=434、前と後ろで奥行きがちがう"""
    R=[]
    for i in range(n):
        a=TAU*i/n;c=math.cos(a);x=434+(xf-434)*spw(c,e) if c>0 else 434+(434-xb)*spw(c,e)
        if cut:x=min(x,cut)
        Y=y(ru*spw(math.sin(a),e),x) if callable(y) else y;R.append(H(ru*spw(math.sin(a),e),x,Y))
    return R
# 兜の丸み：横の半径、後ろ、前
PR=cr([(304,3,428,440),(305.5,16.5,411,458),(309,27,400,470),(315,36,391,479.5),(323,42.8,383.5,487),(332,47.8,377.5,493),(343,51.6,372.5,499),(354,53.7,370,503),(365,55,369,506),(374,55.3,369,507.5),(386,55,369.5,505),(395,53.8,371,500),(404,51.5,376,494),(413,47,384,486),(420,42,393,478)])
def dome():
    ys=[304.6,305.5,307,309,312,315,319,323,327.5,332,337.5,343,348.5,354,359.5,365,370,374];R=[ring(*PR(y),y) for y in ys]
    return loft([[H(0,434,303.9)+(p-H(0,434,p.z*0+304))*0+(p-H(0,434,304.6))*.02 for p in R[0]]]+R+[ring(PR(374)[0]-3.4,372.5,503.5,374),ring(PR(374)[0]-3.6,373,503,366)],'yel',cap=False,bev=.006,seg=2,ang=50,smooth=40)
def build():
    BONE[0]='head';n0=len(PARTS)
    D_=dome()
    # 後ろの下半分：前は目のすき間のうしろで切る
    R=[ring(PR(y)[0],PR(y)[1],PR(y)[2],y,cut=c) for y,c in((372,452),(384,452),(394,451),(396,450),(404,448),(412,444),(420,438))];lo=loft(R+[ring(36,398,430,421)],'yel',bev=.006,ang=40,smooth=40)
    # 後ろの帯（少し出っぱる）
    bt=lambda x:354+max(0,(x-372))*.16;bb=lambda x:392.5+max(0,(x-372))*.16;vs=[];n=70;m_=5
    for i in range(n+1):
        a=math.radians(86+188*i/n);s_,c_=math.sin(a),math.cos(a)
        for j in range(m_+1):
            t=j/m_;y0=bt(434-65*abs(spw(c_,2.15))*(1 if c_<0 else 0));y1=y0+38.5;y=y0+(y1-y0)*t;ru,xb,xf=PR(y);k=1.6;x=434+(434-xb+k)*spw(c_,2.15) if c_<0 else 434+(xf-434+k)*spw(c_,2.15);vs.append(H((ru+k)*spw(s_,2.15),x,y))
    r=m_+1;bd=mesh(vs,[(i*r+j,i*r+j+1,(i+1)*r+j+1,(i+1)*r+j) for i in range(n) for j in range(m_)],'yel',out=lambda p:p-H(0,434,374),solid=.03,bev=.007,seg=2,ang=40,smooth=40)
    # 口もと：前へつき出たあご当て
    top=lambda a:409-23.5*min(1,abs(math.sin(a)))**1.25;bot=lambda a:440.5-25*min(1,abs(math.sin(a)))**2.2
    P_=cr([(384,55.8,503),(392,55.3,504),(401,53.5,505.5),(410,50.5,504.5),(420,45.5,500.5),(430,39,496),(441,30,490)]);vs=[];n=84;m_=14
    def jp(a,y,g=0):
        ru,xf=P_(y);e=2.45;return H((ru+g)*spw(math.sin(a),e),434+(xf-434+g)*spw(math.cos(a),e),y)
    A0=math.radians(97)
    for i in range(n+1):
        a=-A0+2*A0*i/n
        for j in range(m_+1):vs.append(jp(a,top(a)+(bot(a)-top(a))*j/m_))
    r=m_+1;J=mesh(vs,[(i*r+j,i*r+j+1,(i+1)*r+j+1,(i+1)*r+j) for i in range(n) for j in range(m_)],'yel',out=lambda p:p-H(0,434,405),solid=.075,bev=.010,seg=3,ang=40,smooth=40,even=False)
    for g in(-1,1):
        line([J],[H(g*43.5,1500,y) for y in(396,408,424)],F,.010);riv(J,[H(g*39,1500,409)],F,.020,'gold')
    loft([[H(r_*math.sin(t),440+48*k*math.cos(t),y) for t in [TAU*i/40 for i in range(40)]] for y,r_,k in((408,44,1),(428,36,.92),(434,24,.8))],'met2',bev=0)
    # 目の奥：黒いくぼみ
    loft([ring(47,390,484,y) for y in(369,414)],'inner',bev=0)
    for g in(-1,1):sy([(50,440,374),(50,462,374),(44,440,392),(44,466,396)],'met2',bev=.006) if g<0 else 0
    # 3つの目：丸い筒とレンズ
    for u,x,y,r_,a in((0,490,392,14.6,0),(-31,480,389,12.2,-17),(31,480,389,12.2,17)):
        a=math.radians(a);d=V((math.sin(a),-math.cos(a),0));c=H(u,x,y);s=kh
        lathe(c-d*14*s,c+d*5*s,[(0,r_*s),(.55,r_*s),(.56,(r_+.8)*s),(.93,(r_+.8)*s),(1,(r_-.4)*s),(1,(r_-2.6)*s),(.80,(r_-3.2)*s)],'met',n=52,bev=0,smooth=32)
        lathe(c-d*2*s,c+d*1.0*s,[(0,(r_-2.9)*s),(1,(r_-2.9)*s)],'glass',n=40,bev=0)
        R=(r_-3.4);prof=[(math.sin(t)*3.4/3.4,R*math.cos(t)) for t in [math.pi/2*i/9 for i in range(10)]];lathe(c+d*.9*s,c+d*4.3*s,[(h,max(.01,q)*s) for h,q in prof],'glow',n=44,bev=0,smooth=70)
    # 耳の丸い板
    for g in(-1,1):
        c=(430,381);p=lambda u:H(g*u,*c);us=[(50,28),(60,28),(62.5,26.5),(63.2,23),(63.2,21.3),(62.4,20.8),(65,20.2),(66,18.6),(66.2,.5)];lo_,hi=50,66.2;e_=lathe(p(lo_),p(hi),[((u-lo_)/(hi-lo_),r_*kh) for u,r_ in us],'yel',n=72,bev=0,smooth=28)
        for a in(128,-42):
            a=math.radians(a);q=p(66.3)+V((0,-math.cos(a),math.sin(a)))*17*kh*.92;d=V((0,-math.cos(math.radians(140)),math.sin(math.radians(140))))
            sweep([q-d*4.4*kh,q+d*4.4*kh],[V((g,0,0))]*2,4.2*kh,.006,'gold',bev=.002);sweep([q-d*3.4*kh,q+d*3.4*kh],[V((g,0,0))]*2,2.2*kh,.0075,'met2',bev=0)
    # 線：頭のまん中の板、横の合わせ目
    dn=V((0,0,-1))
    for g in(-1,1):
        L=[H(g*30,x,0) for x in(505,498,485,465,440,415,395,382,375)];line([D_],[H(g*29.5,1500,y) for y in(372,355,340,326)],F,.011);line([D_],[H(g*29.5,x,-900) for x in(485,465,440,415,398)],dn,.011);line([D_],[H(g*29.5,-900,y) for y in(322,336,353)],BK,.011)
        line([D_],[H(g*900,428,y) for y in(316,335,353)],(-g,0,0),.011)
        for u,y,a in((20,322,30),(21,347,35)):
            d=V((math.cos(math.radians(a))*g,0,math.sin(math.radians(a))*.55));c=H(g*u,1500,y);draw([D_],[c-d*3.6*kh,c+d*3.6*kh],F,4*kh,.0035,'yel2',bev=0,step=.01);draw([D_],[c-d*3*kh,c+d*3*kh],F,1.8*kh,.005,'dark',bev=0,step=.01)
        c=H(g*900,450,352);d=V((0,-.5,.85));draw([D_],[c-d*4*kh,c+d*4*kh],(-g,0,0),4*kh,.004,'gold',bev=0,step=.01);draw([D_],[c-d*3*kh,c+d*3*kh],(-g,0,0),2*kh,.005,'dark',bev=0,step=.01)
        riv(D_,[H(g*34,-900,349)],BK,.022,'met');riv(lo,[H(g*32,-900,404)],BK,.022,'met')
    line([D_,bd],[H(u,-900,y) for u,y in((-15.5,353),(-13,341),(13,341),(15.5,353),(15.5,362),(12,367),(-12,367),(-15.5,362))],BK,.011,closed=True);draw([D_],[H(u,-900,347) for u in(-9,9)],BK,.016,.003,'dark',bev=0,step=.03);riv(bd,[H(g*13,-900,361) for g in(-1,1)],BK,.012,'met')
    # 後ろの放熱口
    T=bvh(lo);pt=lambda u,y,h:H(u,T.ray_cast(H(u,-900,y),V((0,-1,0)))[0].y*-1/FS/K-FO/K+430-h,y)
    O=[(-18,396),(18,396),(22.5,416),(-22.5,416)];hull([pt(u,y,h) for u,y in O for h in(-3,3.4)],'yel',bev=.006);hull([pt(u*.82,406+(y-406)*.76,h) for u,y in O for h in(-3,3.7)],'dark',bev=0)
    for i in range(4):y=400+i*4.1;hull([pt(g*(15.5+i*.8),y+a,h) for g in(-1,1) for a,h in((-1.1,3.2),(1.1,3.2),(-.8,4.6),(1.1,4.6))],'met',bev=.002)
    # 底と首
    loft([ring(33,404,470,y) for y in(410,419)],'met2',bev=0)
    lathe(H(0,428,412),H(0,426,446),[(0,21*kh),(.3,21*kh),(.32,19*kh),(.55,19*kh),(.57,21*kh),(.8,21*kh),(.82,19*kh),(1,19*kh)],'met2',n=40,bev=0,smooth=32)
    tone.paint(PARTS[n0:],'head',inv)
