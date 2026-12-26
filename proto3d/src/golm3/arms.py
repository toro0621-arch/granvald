"""腕：腕部単体詳細の px から（右腕で作って左へ写す）。a=外へ（正面図の222から）、x=横の図（左が前）、y=高さ"""
from lib import *
import tone
from skin import *
import hand as HN
S=.00632;X0=.878;ZA=5.72;TAU=2*math.pi;F=(0,1,0);BK=(0,-1,0);RS=(1,0,0);LS=(-1,0,0)
q=lambda a,x,y:V((-(X0+(56+a)*S),(x-828)*S,ZA-(y-112)*S))
qi=lambda p:((222-((abs(p.x)-X0)/S-56),112+(ZA-p.z)/S),(828+p.y/S,112+(ZA-p.z)/S),(558+((abs(p.x)-X0)/S-56) ,112+(ZA-p.z)/S))
AX=[(290,0,838),(345,6,842),(378,15,848),(400,27,843),(545,43,819),(590,50,806),(700,60,790)]
def ax(y):
    for p,r in zip(AX,AX[1:]):
        if y<=r[0]:t=max(0,(y-p[0])/(r[0]-p[0]));return p[1]+(r[1]-p[1])*t,p[2]+(r[2]-p[2])*t
P=lambda a,b,y:q(ax(y)[0]+a,ax(y)[1]+b,y)
SH=q(-10,828,248);EL=q(15,848,378);WR=P(0,0,549)
H=lambda L,m='yel',f=P,**k:hull([f(*p) for p in L],m,**k)
def riv(o,L,ray,r=.02,f=P):
    for p in L:rivet(o,f(*p),ray,r)
def shoulder():
    BONE[0]='arm_R';n0=len(PARTS);R=math.radians
    hem=lambda l:247+31*math.sin(R(l))**4+ (4*abs(math.sin(R(l)))**12)
    def dome(l,y,k=1):
        s,c=math.sin(R(l)),math.cos(R(l));z=max(0,(229-y)/83);w=math.sqrt(max(0,1-z*z))*k+max(0,(y-229))*-.0004;return -36+110*c*w,828+88*s*w,y
    vs=[];n,m=48,14
    for i in range(n+1):
        l=-97+194*i/n;h=hem(l)
        for j in range(m+1):
            t=j/m;z=math.sin(R(88*(1-t)))if t<1 else 0;y=229-83*math.sin(R(89*(1-min(1,t*1.18)))) if t*1.18<1 else 229+(h-229)*(t*1.18-1)/.18;vs.append(q(*dome(l,y)))
    c0=q(-36,828,215);sh=mesh(vs,[(i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j) for i in range(n) for j in range(m)],'yel',out=lambda p:p-c0,solid=.045,bev=0,smooth=40)
    # すその張り出し
    vs=[]
    for i in range(41):
        l=-84+168*i/40;h=hem(l);a,x,y=dome(l,h);s,c=math.sin(R(l)),math.cos(R(l))
        for d,e in((-1.5,-13),(3,-11),(13,1.5),(11,5),(-1.5,-2)):vs.append(q(a+c*d,x+s*d,h+e))
    lp=mesh(vs,[(i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j) for i in range(40) for j in range(5)]+[tuple(range(5)),tuple(range(200,205))],'yel',bev=.006,ang=30)
    # 内がわの大きなフチ
    rg=[]
    for i in range(41):
        t=R(-38+256*i/40);c,s=math.cos(t),math.sin(t);r=88+(3 if s>0 else 0);k=1 if s>-.2 else 1
        rg.append([q(a,828+c*r_,228-s*r_*(.98)) for a,r_ in((-43,r-14),(-38,r-3),(-46,r-1),(-54,r+4),(-58,r+4),(-58,r-9))])
    fl=loft(rg,'yel',bev=.006,ang=28)
    # 前と後ろの当て板
    for s in(-1,1):
        X=lambda d:828+s*d;L=[(17,232),(3,218),(-33,220),(-41,227),(-42,262),(-24,279),(8,277),(17,262)];d=F if s<0 else BK
        o=hull([q(a,X(d_),y) for a,y in L for d_ in(74,91)],'yel',bev=.010);riv(o,[(-34,0,225)],d,.024,q)
        b=q(-13,X(90),250);nn=V((0,s,0));lathe(b,b+nn*.055,[(0,10.5*S),(.35,10.5*S),(.36,9.2*S),(.8,9.2*S),(1,8*S)],'pipe',n=36,bev=0);sweep([b+nn*.0555+V((-.036,0,.036)),b+nn*.0555+V((.036,0,-.036))],[nn]*2,.020,.003,'dark',bev=0)
        riv(sh,[(58,0,233),(-28,0,156+0),(-28,0,180)],d,.018,q)
    riv(sh,[(300,790,228),(300,874,222)],RS,.024,q);riv(lp,[(30,0,268)],F,.018,q) if 0 else None
    # すその下の赤い内板
    vs=[]
    for i in range(25):
        l=-62+124*i/24;s,c=math.sin(R(l)),math.cos(R(l));e=8*(s*s)
        for r0,y in((60,252),(66,285-e),(68,293-e),(60,293-e),(54,252)):vs.append(q(6+r0*c*.95,836+r0*.86*s,y))
    g_=mesh(vs,[(i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j) for i in range(24) for j in range(5)]+[tuple(range(5)),tuple(range(120,125))],'yel',bev=.006,ang=30);riv(g_,[(300,802,278),(300,868,276)],RS,.018,q)
    # 肩の関節と、胴に入る円板
    lathe(q(-60,828,248),q(28,834,252),[(0,42*S),(.10,48*S),(.30,48*S),(.32,44*S),(.50,44*S),(.52,40*S),(.72,40*S),(1,30*S)],'met2',n=52,bev=0,smooth=35)
    lathe(q(-82,828,248),q(-60,828,248),[(0,46*S),(.06,49*S),(.70,49*S),(.76,46*S),(1,40*S)],'met',n=60,bev=0,smooth=35)
    cy=lathe(P(0,0,262),P(0,0,300),[(0,34*S),(1,30*S)],'met2',n=36,bev=0)
    # とげ
    for a0,x0,y0,a1,x1,y1,r in((-3,828,150,-4,826,110,11.5),(29,828,168,66,828,119,13.5),(66,828,200,108,828,192,11.5),(12,764,184,17,739,162,14),(12,892,182,17,917,158,14),(48,770,178+4,62,738,160,0),(0,0,0,0,0,0,0)):
        if r:spike(q(a0,x0,y0),q(a1,x1,y1),r*S,cr=1.35)
    # 二の腕
    H([(a,b,y) for a in(-27,27) for b,y in((-44,292),(38,292),(40,335),(34,347),(-34,347),(-46,330))],'met',bev=.010)
    fr=H([(a,b,y) for a in(-24,24) for b,y in((-49,297),(-40,297),(-38,344),(-47,341))],'met',bev=.008);riv(fr,[(g*17,0,y) for g in(-1,1) for y in(303,334)],F,.022)
    bk=H([(a,b,y) for a in(-24,24) for b,y in((38,295),(44,295),(43,334),(38,336))],'met',bev=.008);riv(bk,[(g*17,0,301) for g in(-1,1)],BK,.022);H([(a,b,y) for a in(-10,10) for b,y in((42,322),(47,324),(46,333),(41,334))],'met2',bev=.005)
    for g in(-1,1):
        L=[(-36,295),(36,295),(40,330),(35,349),(2,345),(-12,360),(-28,352),(-40,326)];o=H([(g*a,b,y) for a in(24,36) for b,y in L]+[(g*39,b*.86,y) for b,y in L if y<350],'yel',bev=.010,seg=3)
        r=LS if g<0 else RS;z=[(300,-20,292),(300,-20,312),(300,-6,322),(300,16,310),(300,16,292)];line(o,[P(*p) for p in z],r,.012);line(o,[P(300,-6,322),P(300,-6,352)],r,.012);riv(o,[(300,-13,314),(300,-30,302),(300,4,336)],r,.016)
        lathe(P(g*13,39,334),P(g*13,32,372),[(0,5.5*S),(.5,5.5*S),(.51,4*S),(1,4*S)],'pipe',n=20,bev=0)
        H([(g*a,b,y) for a in(9,20) for b,y in((-20,340),(20,340),(16,384),(-16,384))],'met2',bev=.008)
    H([(a,b,y) for a in(-13,13) for b,y in((-34,343),(-22,343),(-18,366),(-27,362))],'met',bev=.008)
    tone.paint(PARTS[n0:],'arm',qi)
def fore():
    BONE[0]='fore_R';n0=len(PARTS);E=lambda a:q(15+a,848,378)
    for g in(-1,1):
        lathe(E(g*20),E(g*47),[(0,30*S),(.08,32*S),(.42,32*S),(.44,30*S),(.62,30*S),(.64,31*S),(.88,30*S),(1,27*S)],'met',n=52,bev=0,smooth=35)
        lathe(E(g*46.5),E(g*49.5),[(0,18*S),(.7,18*S),(1,16*S)],'pipe',n=44,bev=0);e=E(g*49.6);nn=V((-g,0,0));sweep([e+V((0,.075,.075)),e+V((0,-.075,-.075))],[nn]*2,.014,.003,'dark',bev=0)
        H([(g*a,b,y) for a in(12,30) for b,y in((-18,384),(20,384),(28,412),(-28,412))],'met2',bev=.008)
    lathe(E(-11),E(11),[(0,22*S),(1,22*S)],'met2',n=36,bev=0)
    for i in range(18):a=TAU*i/18;hull([q(15+u,848+math.cos(a+d)*r,378+math.sin(a+d)*r) for u in(-9,9) for d,r in((-.08,21),(.08,21),(-.06,25),(.06,25))],'pipe',bev=0)
    H([(a,b,y) for a in(-12,12) for b,y in((-28,392),(-20,388),(-20,412),(-30,412))],'met',bev=.006)
    sec=lambda y,a0,a1,b0,b1,c=.24:[P(p.x,p.y,y) for p in octo(a0,a1,b0,b1,0,c)]
    m=loft([sec(404,-38,26,-38,36),sec(412,-40,30,-41,38),sec(470,-40,30,-39,38),sec(502,-38,30,-37,37)],'yel',bev=.010)
    fb=H([(a,b,y) for a,y in((-40,404),(14,406),(14,437),(-36,440)) for b in(-46,-30)],'yel',bev=.010);line(fb,[P(-14,0,417),P(0,0,418),P(0,0,424),P(-14,0,423)],F,.007,closed=True);H([(a,b,y) for a in(-13,-1) for y in(418,423) for b in(-46.6,-44)],'dark',bev=0)
    line(m,[P(-20,0,445),P(-20,0,498)],F,.008);line(m,[P(10,0,440),P(10,0,498)],F,.008);riv(m,[(-4,0,469)],F,.018);line(m,[P(-8,0,454),P(10,0,454)],BK,.008);line(m,[P(-8,0,454),P(-8,0,498)],BK,.008)
    # 手首の太い輪
    bd=loft([sec(499,-41,34,-41,41,.27),sec(502,-43,36,-43,43,.27),sec(537,-43,36,-43,43,.27),sec(544,-40,34,-40,40,.27)],'yel',bev=.010,seg=3)
    lathe(P(0,0,540),P(0,0,560),[(0,33*S),(.4,31*S),(.42,24*S),(1,23*S)],'met2',n=40,bev=0)
    # 内がわの板
    ip=H([(-36,-30,404),(-36,30,404),(-52,-24,404),(-52,26,404),(-60,-22,416),(-60,24,416),(-61,-20,446),(-61,22,446),(-50,-12,474),(-50,14,474),(-36,-24,476),(-36,24,476)],'yel',bev=.010,seg=3)
    # 外がわの、とげの付いた大きな板
    pr=[(6,-49),(30,-51),(44,-42),(52,-24),(54,0),(52,24),(44,42),(30,50),(6,48),(6,40),(26,40),(38,30),(42,0),(38,-30),(26,-41),(6,-41)]
    def sc(y,k,ka=1):return [P(6+(a-6)*ka,b*k,y+(3*abs(b)/50 if y<400 else 0)) for a,b in pr]
    sh=loft([sc(388,.90,.90),sc(392,.97,.97),sc(404,1,1),sc(450,1.0,1.0),sc(500,.96,.98),sc(536,.94,.98),sc(543,.90,.93)],'yel',bev=.008,ang=26,smooth=40)
    line(sh,[P(16,0,398),P(16,0,434),P(24,0,446),P(24,0,536)],F,.005)
    riv(sh,[(300,-32,400),(300,32,404),(300,-34,530),(300,34,530)],RS,.020)
    for i,(y,ys) in enumerate(((426,-4),(467,-3),(507,-3))):
        for x in(-1,0,1):
            b=x*27;a0=[50,54,50][x+1];yy=y+x*5-1;p=P(a0-1,b,yy);spike(p,P(a0+23,b*1.12,yy-1),8.4*S,'met',1.18)
    # ひじの後ろの板
    f=H([(g*k,b,y) for g in(-1,1) for k,b,y in((26,52,357),(26,62,357),(29,58,364),(29,70,408),(27,68,412),(25,55,452),(25,46,452),(27,38,406),(28,44,392),(26,64,362))],'yel',bev=.012,seg=3) if 0 else None
    fq=lambda a,x,y:q(ax(max(378,y))[0]*.55+a+4,x,y)
    f=H([(g*k,x,y) for g in(-1,1) for k,x,y in((25,897,356),(25,907,357),(28,911,368),(28,912,410),(26,892,452),(26,880,440),(28,886,376))],'yel',fq,bev=.012,seg=3);f2=H([(g*k,x,y) for g in(-1,1) for k,x,y in((27,888,378),(27,905,400),(26,890,444),(26,868,440),(27,868,402))],'yel',fq,bev=.010)
    riv(f,[(g*15,0,y) for g in(-1,1) for y in(368,)]+[(g*13,0,440) for g in(-1,1)],BK,.024,fq);line(f,[fq(-24,0,412),fq(24,0,412)],BK,.006)
    tone.paint(PARTS[n0:],'arm',qi)
def d_(y0,y1):return (P(0,0,y1)-P(0,0,y0)).normalized()
SG={'R':1,'L':-1}
GR={}
def hands():
    m=lambda v:V((-v.x,v.y,v.z));w=WR;d=d_(549,590);o=V((-1,0,0));o=(o-d*o.dot(d)).normalized();f=d.cross(o);f=f if f.y<0 else -f
    # 左：軽くにぎったこぶし
    D,O,F_=m(d),m(o),m(f);HN.hand(m(w)+(D*(85+28)-O*57)*HN.HS,F_,D,O,'fist','hand_L')
    # 右：ハンマーをにぎる
    W=V((-.19,-.86,-.50)).normalized();U=(d-W*d.dot(W)).normalized();B=(o-W*o.dot(W)-U*o.dot(U)).normalized()
    c=w+(U*(85+28)-B*57)*HN.HS;HN.hand(c,W,U,B,'grip','hand_R');GR['c']=c;GR['W']=W;GR['B']=B;return c,W,B
def build():
    with both():shoulder();fore()
    return hands()
