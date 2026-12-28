"""頭：頭部の資料の px（目のまわりは2枚目の資料 head2.jpg）（u=まん中から横、x=右横の図、y=高さ）"""
from lib import *
import tone
K=.277*HS;HT=131+(440-141)*(.277-K);H=lambda u,x,y:Q(u*K,532+(x-508)*K,HT+(y-141)*K)
def inv(p):u=p.x/FS/K;x=508+(520-p.y/FS-532)/K;y=141+(G0Y-p.z/FS-HT)/K;return ((186+u,y),(x,y),(832-u,y))
CX=515
def lerp(T,x):
    if x<=T[0][0]:return T[0][1]
    for (a,b),(c,d) in zip(T,T[1:]):
        if x<=c:k=(x-a)/(c-a);return b+(d-b)*k
    return T[-1][1]
PR=cr([(187,2,2,2),(190,27,31,31),(200,51,59,58),(218,73,85,83),(250,92,107,103),(290,101,118,114),(330,103,120,118)])
def hu(x,y):   # 頭の丸い所の、横の広がり
    a,f,b=PR(y);return a*math.sqrt(max(0,1-((x-CX)/(f if x>CX else b))**2))
def skull():
    hem=[(0,298),(80,298),(82,362),(88,366),(97,367),(110,396),(117,405),(130,398),(150,380),(168,366),(180,362)];N=96;vs=[];R0,R1=16,12
    for i in range(N):
        a=TAU*i/N;d=math.degrees(abs((a+math.pi)%TAU-math.pi));c,s=math.cos(a),math.sin(a)
        hy=lerp(hem,d);yb=min(330,hy-1)
        for j in range(R0+1):y=187+(yb-187)*(j/R0)**1.6;ru,rf,rr=PR(y);vs.append(H(ru*s,CX+(rf if c>0 else rr)*c,y))
        for j in range(1,R1+1):t=j/R1;e=t**1.7*(1 if yb>329 else 0);y=yb+(hy-yb)*t;vs.append(H((103+13*e*(1 if d>70 else .3))*s,CX+(120 if c>0 else 118+47*e)*c,y))
    r=R0+R1+1;c0=H(0,CX,300);vs=[V((v.x*(1-.11*max(0,min(1,((520-v.y/FS-532)/K+508-525)/28))),v.y,v.z)) for v in vs]
    o=mesh(*snip(vs,[(i*r+j,i*r+j+1,((i+1)%N)*r+j+1,((i+1)%N)*r+j) for i in range(N) for j in range(r-1)]+[tuple(i*r for i in range(N))],[('side',L) for L in(WEDGE,REAR,JAW)]),'yel',out=lambda p:p-c0,solid=.014,bev=0,smooth=50,even=False)
    rim=[vs[i*r+r-1] for i in range(N) if 98<math.degrees(abs((TAU*i/N+math.pi)%TAU-math.pi))];k=next(i for i in range(len(rim)) if (rim[i]-rim[i-1]).length>.1);rim=rim[k:]+rim[:k];rim=rim[1:-1]
    tubel(rim,.0085,'hr',n=8,closed=False)
    # とさか：内がわの低い段と、上の高い段
    out=[(357,352),(371,300),(380,255),(396,220),(420,189),(452,164),(486,150),(518,146),(548,149),(580,160),(608,179)];
    P=[V((*p,0)) for p in out]
    for _ in range(2):P=[P[0]]+[q for a,b in zip(P,P[1:]) for q in(a.lerp(b,.25),a.lerp(b,.75))]+[P[-1]]
    P+=[V((*p,0)) for p in((602,190),(600,204),(604,220),(614,238),(630,254))]
    c=V((512,300,0))
    def fin(sec,m,k0=0,k1=0,end=None):
        R=[]
        for i,p in enumerate(P):
            d=(c-p).normalized();R.append([H(w,*((p+d*(dp+k0)).xy)) for w,dp in sec])
        return loft(R,m,bev=.004,seg=2,ang=30,smooth=35)
    f=fin([(-17,80),(-17,7),(-13,0),(13,0),(17,7),(17,80)],'yel');fin([(-25,85),(-25,37),(-22,33),(22,33),(25,37),(25,85)],'yel2')
    for g in(-1,1):
        r=(-g,0,0);riv(f,[H(g*900,x,y) for x,y in((388,297),(399,249),(427,206),(465,178),(513,167),(564,177))],r,.0165)
        A_=[V((*p,0)) for p in((411,352),(414,310),(424,272),(445,240),(474,223),(505,217),(535,222),(562,238),(582,264))]
        for _ in range(3):A_=[A_[0]]+[q for a,b in zip(A_,A_[1:]) for q in(a.lerp(b,.25),a.lerp(b,.75))]+[A_[-1]]
        draw(o,[H(g*900,p.x,p.y) for p in A_],r,.0085,.0045,'hr',step=.02,bev=.001)
        riv(o,[H(g*900,x,y) for x,y in((436,354),(405,340),(498,361),(462,386))],r,.014)
        for L in([(414,337),(440,346),(481,359),(494,337)],[(481,359),(489,371)],[(401,296),(417,303)]):line(o,[H(g*900,x,y) for x,y in L],r,.006)
        riv(o,[H(g*900,x,y) for x,y in((475,346),(582,253),(538,268))],r,.0072)
    for y in(175,222):riv(f,[H(0,1000,y)],F,.016)
    riv(f,[H(0,x,y) for x,y in((-300,185),(-300,240),(-300,293))],BK,.016);riv(o,[H(u,-300,y) for u,y in((0,358),(-35,347),(35,347),(-60,351),(60,351))],BK,.013);h=bvh(f).ray_cast(H(0,515,-500),V((0,0,-1)));dome_(h[0],(0,0,1),.016)
    return o
XR=cr([(214,634),(228,638),(300,655),(338,662),(368,666),(430,655),(490,639)])
PL=[(0,0),(.28,14),(.55,33),(.80,60),(.93,88),(1.0,122),(1.045,155),(1.06,195)]    # 横の広がり（u/106）と、うしろへの下がり
PF=[0,29.5,58.5,85,101,122,155,195]    # 目から下は、2枚の平らな板がくさび形に合わさる
def plan(s,y=400):
    k=max(0,min(1,(y-282)/52));k=k*k*(3-2*k);s*=len(PL)-1;i=min(int(s),len(PL)-2);t=s-i
    P=[V((p[0],p[1]+(f-p[1])*k,0)) for p,f in zip(PL,PF)];a=P[i-1] if i else P[0]*2-P[1];b=P[i];c=P[i+1];d=P[min(len(P)-1,i+2)]
    q=.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3);return q.x*106,q.y
wd=lambda y:1-.105*max(0,min(1,(y-332)/92))
def VP(s,y,k=0):
    """バイザーの面。s=-1〜1（0がまん中の折れ目）"""
    g=-1 if s<0 else 1;u,b=plan(abs(s),y);x=XR(y)[0]-b;return H(g*(u*wd(y)-k*abs(s)**.6),x-k*(1-abs(s)*.8),y)
def bis(f,v):
    lo,hi=0,1
    for _ in range(30):
        m=(lo+hi)/2
        if f(m)<v:lo=m
        else:hi=m
    return lo
sX=lambda x,y:bis(lambda s:plan(s,y)[1],XR(y)[0]-x);sU=lambda u,y:bis(lambda s:plan(s)[0]*wd(y),u)
def VN(s,y,e=.012):
    a,b=max(-1,s-e),min(1,s+e);n=(VP(b,y)-VP(a,y)).cross(VP(s,y+2)-VP(s,y-2)).normalized();return -n if n.dot(VP(s,y)-H(0,500,y))<0 else n
CHIN=lambda u:488-60*min(1,abs(u)/97)
def dens(L,st):
    o=[]
    for a,b in zip(L,L[1:]):
        n=max(1,int(math.dist(a,b)/st));o+=[tuple(p+(q-p)*i/n for p,q in zip(a,b)) for i in range(n)]
    return o+[L[-1]]
def chai(L,k):
    P=[V((*p,0)) for p in L]
    for _ in range(k):P=[P[0]]+[q for a,b in zip(P,P[1:]) for q in(a.lerp(b,.25),a.lerp(b,.75))]+[P[-1]]
    return [(p.x,p.y) for p in P]
# 横から見たバイザーのふち：上のとがり → まわる軸をまわって → 後ろの S字 → 下のとがり
EDGE=chai([(639,223),(627,242),(612,256),(597,268),(570,280),(537,287),(526,284)],2)[:-1]+[(509+24*math.cos(math.radians(a)),300-24*math.sin(math.radians(a))) for a in range(62,262,12)]+chai([(514,325),(526,330),(537,346),(536,370),(530,390),(525,413),(527,424)],2)+[(530,440)]
def snip(vs,fs,holes):
    """面を輪郭の線で切り分けて、中を抜く。holes=(向き,輪郭[,残す]) 向き side=横から見た形（左右とも） front=正面から見た形"""
    me=D.meshes.new('m');me.from_pydata([tuple(v) for v in vs],[],fs);bm=bmesh.new();bm.from_mesh(me);Y=lambda c:141+(G0Y-c.z/FS-HT)/K
    PJ={'side':lambda c:(508+(520-c.y/FS-532)/K,Y(c)),'front':lambda c:(c.x/FS/K,Y(c))}
    def ins(x,y,L):
        k=False
        for (a,b),(c,d) in zip(L,L[1:]+L[:1]):
            if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a:k=not k
        return k
    for q_ in holes:
        kind,L=q_[:2];S=PJ[kind];P3=(lambda p:H(0,*p)) if kind=='side' else (lambda p:H(p[0],500,p[1]));ax=V((1,0,0)) if kind=='side' else V((0,1,0))
        for a,b in zip(L,L[1:]+L[:1]):
            if a==b:continue
            x0,x1,y0,y1=min(a[0],b[0])-1.5,max(a[0],b[0])+1.5,min(a[1],b[1])-1.5,max(a[1],b[1])+1.5;f=[]
            for q in bm.faces:
                if len(q.verts)>8:continue
                U=[S(v.co) for v in q.verts];X=[u[0] for u in U];Z=[u[1] for u in U]
                if min(X)<=x1 and max(X)>=x0 and min(Z)<=y1 and max(Z)>=y0:f.append(q)
            A,B=P3(a),P3(b);n=(B-A).cross(ax)
            if f:bmesh.ops.bisect_plane(bm,geom=f+list({e for q in f for e in q.edges})+list({v for q in f for v in q.verts}),dist=1e-5,plane_co=A,plane_no=n)
        keep=len(q_)>2
        bmesh.ops.delete(bm,geom=[q for q in bm.faces if ins(*S(q.calc_center_median()),L)!=keep],context='FACES')
    bm.verts.ensure_lookup_table();bm.verts.index_update();return [v.co.copy() for v in bm.verts],[tuple(v.index for v in q.verts) for q in bm.faces]
EY=(46,340);sT=lambda u:338-14*abs(u)/92
def rot2(L,g):return [(g*u,y) for u,y in L]
cap2=lambda x0,y0,x1,y1,r:[(x0+r*math.cos(math.radians(a)),y0-r*math.sin(math.radians(a))) for a in range(0,181,20)]+[(x1-r*math.cos(math.radians(a)),y1+r*math.sin(math.radians(a))) for a in range(0,181,20)]
VENT=((-66.5,373,-65,428),(-49,378,-48,440),(-29,383,-28.6,449))
CHEEK=[(531,364),(542,369),(560,380),(570,393),(568,403),(561,399),(557,388),(541,378),(531,374)]
WEDGE=[(531,276),(570,253),(585,266),(590,300),(531,300)];REAR=[(417,304),(427,306),(433,318),(438,343),(415,336)];JAW=[(508,322),(526,322),(545,340),(545,372),(531,366),(518,350),(510,336)]
def visor():
    NS,NY=96,62;ys=[216+(496-216)*j/NY for j in range(NY+1)];S_=[-1+2*i/NS for i in range(NS+1)]
    vs=[VP(s,y) for s in S_ for y in ys];r=NY+1;fs=[(i*r+j,i*r+j+1,(i+1)*r+j+1,(i+1)*r+j) for i in range(NS) for j in range(NY)]
    slit=[(-93,325),(0,337),(93,325),(84,341.5),(0,363),(-84,341.5)]
    cut=[('side',EDGE+[(530,520),(760,520),(760,225)],1),('front',[(-160,428),(-97,428),(0,488),(97,428),(160,428),(160,560),(-160,560)]),('front',slit)]
    for g in(-1,1):cut.append(('front',rot2([(78,322),(69,309),(39,313.5),(31,329),(40,335),(74,331)],g)));cut+=[('front',cap2(g*-a,b,g*-c,d,3.5)) for a,b,c,d in VENT]
    cut.append(('side',CHEEK));o=mesh(*snip(vs,fs,cut),'yel',out=lambda p:V((0,-1,0)),solid=.020,bev=.0022,seg=1,ang=50,smooth=30)
    pt=lambda s,y,k=0:VP(s,y)+VN(s,y)*k
    # ふち：ひと回り盛り上がった縁どり（上から後ろをまわって下まで、左右ひとつづき）
    c=(590,360);E_=dens([p for p in EDGE if p[1]<424.5],5);In=[]
    for i,(x,y) in enumerate(E_):
        a=E_[max(0,i-1)];b=E_[min(len(E_)-1,i+1)];d=(b[0]-a[0],b[1]-a[1]);l=math.hypot(*d);In.append((x-d[1]/l*-2.6*-1,y-d[0]/l*2.6*1))
    if math.dist(In[len(In)//2],c)>math.dist(E_[len(In)//2],c):In=[(2*x-p,2*y-q) for (x,y),(p,q) in zip(E_,In)]
    P=[];N=[]
    for x,y in In:
        s=sX(x,y);P.append((s,y))
    P=[p for p in P if p[0]>.012];ub=plan(P[-1][0])[0]*wd(425);P=[(0,P[0][1]-2.5)]+P+[(sU(u,CHIN(u)-2.4) if u else 0,CHIN(u)-2.4) for u in [96*(1-i/20) for i in range(21)]]
    L=[(s,y) for s,y in P]+[(-s,y) for s,y in P[-2:0:-1]]
    sweep([pt(s,y) for s,y in L],[VN(s,y) if abs(s)>.02 else V((0,-1,0)) for s,y in L],.0165,.0085,'hr',closed=True,bev=.0025)
    # 目のすき間のふち：上は真ちゅうの棒、下は鉄のふち
    us=[-95+190*i/38 for i in range(39)];A=[(math.copysign(sU(abs(u),sT(u)-4),u),334.5-14*abs(u)/92) for u in us]
    sweep([pt(s,y,-.004) for s,y in A],[VN(s,y) if abs(s)>.02 else V((0,-1,0)) for s,y in A],.0225,.018,'gold',bev=.003)
    B=dens([(-94,327),(-85,343.5),(0,365.5),(85,343.5),(94,327)],5);B=[(math.copysign(sU(abs(u),y),u),y) for u,y in B]
    sweep([pt(s,y) for s,y in B],[VN(s,y) if abs(s)>.02 else V((0,-1,0)) for s,y in B],.0150,.007,'hr',bev=.002)
    for g in(-1,1):
        for a,b,c_,d in VENT:
            L=cap2(-g*a if g>0 else a,b,-g*c_ if g>0 else c_,d,4.1);L=[(g*abs(u),y) for u,y in L];L=[(math.copysign(sU(abs(u),y),u),y) for u,y in L];sweep([pt(s,y) for s,y in L],[VN(s,y) for s,y in L],.0042,.0022,'hr',closed=True,bev=0)
    def ln(L):
        q=[(math.copysign(sU(abs(u),y),u),y) for u,y in dens(L,3)];sweep([pt(s,y) for s,y in q],[VN(s,y) for s,y in q],.0050,.0010,'dark',bev=0)
    def lnx(g,L):
        q=[(g*sX(x,y),y) for x,y in dens(L,3)];sweep([pt(s,y) for s,y in q],[VN(s,y) for s,y in q],.0050,.0010,'dark',bev=0)
    for g in(-1,1):
        ln(rot2([(73,270),(68.5,307)],g));ln(rot2([(92,346),(78,350),(69,359),(39,368),(33,362.5)],g));ln(rot2([(23,366),(15,380),(.8,388)],g))
        lnx(g,[(534,291),(537,305),(543,312),(556,316),(561,328),(566,341)]);lnx(g,[(568,404),(566,437)])
        riv(o,[H(g*u,900,y) for u,y in((34,261),)],F,.0165);riv(o,[H(g*900,x,y) for x,y in((560,293),(552,348),(543,407))],(-g,0,0),.0165)
        riv(o,[H(g*u,900,y) for u,y in((64,304),(10,324),(80,356),(15,371),(26,368),(69,279),(76,281),(68,437),(13,466))],F,.0072)
        # まわる軸：頭の側の丸い板（小さい鋲つき）と、真ちゅうの大きなねじ
        lathe(H(g*96,509,300),H(g*106.5,509,300),[(0,36*K*FS),(.9,36*K*FS),(1,34.6*K*FS),(1,.001)],'yel',n=56,bev=0,smooth=32)
        for a in(75,115,155,195,235):t=math.radians(a);dome_(H(g*106.5,509+30*math.cos(t),300-30*math.sin(t)),(g,0,0),.0072)
        p=H(g*(plan(sX(509,300))[0]-1),509,300);bolt(p,(g,0,0),.046,'gold',False,.012);bolt(p+V((g*.010,0,0)),(g,0,0),.036,'gold',True,.014)
        hull([H(g*u,x,y) for x,y in((470,372),(520,372),(528,432),(480,432),(462,410)) for u in(60,88)],'met',bev=.006);bolt(H(g*88,497,414),(g,0,0),.042,'gold',True,.018);dome_(H(g*88,513,381),(g,0,0),.010)
    mecha()
def mecha():
    """穴の奥の機械：カメラの目、配管、シリンダー"""
    f=K*FS;L_=lambda a,b,pr,m,n=28:lathe(H(*a),H(*b),[(t,max(.0004,r*f)) for t,r in pr],m,n=n,bev=0,smooth=34)
    bx=lambda u0,u1,x0,x1,y0,y1,m,b=.003:hull([H(u,x,y) for u in(u0,u1) for x in(x0,x1) for y in(y0,y1)],m,bev=b)
    # 奥の暗い壁
    R=[]
    for y in(296,325,350,380,420,452):R.append([H((u:=plan(abs(s))[0])*(.80 if y<440 else .7)*(1 if s>0 else -1),XR(y)[0]-plan(abs(s))[1]*.80-58,y) for s in [-.84+1.68*i/30 for i in range(31)]])
    loft(R,'dark',cap=False,closed=False,bev=0,out=lambda p:V((0,-1,0)))
    loft([[H(.86*a*math.sin(t),CX+(.86*b)*math.cos(t),y) for t in [TAU*i/40 for i in range(40)]] for y,a,b in((215,66,72),(250,90,100),(300,99,112),(345,101,108),(372,98,100))],'dark',bev=0)
    hull([H(u,x,y) for u in(-4,4) for x,y in((520,290),(622,296),(628,330),(628,440),(520,430))],'dark',bev=0);bx(-2,2,600,637,290,331,'dark',0);bx(-2,2,600,640,376,430,'dark',0);bx(-2,2,560,630,425,468,'dark',0)   # 左右のしきり（横から向こうが透けないように）
    # まん中の柱
    loft([[H(r*math.sin(t),632+r*.8*math.cos(t),y) for t in [TAU*i/20 for i in range(20)]] for y,r in((328,11),(337,8.5),(346,7),(356,8),(364,12),(369,13))],'met',bev=0)
    for y in(342,350):L_((0,632,y),(0,632,y+2.4),[(0,8.6),(1,8.6)],'met2',20)
    for g in(-1,1):
        u,y=EY;c=lambda x,du=0:(g*(u+du),x,y)
        W0=len(PARTS)
        # 目：太い筒、真ちゅうの輪、奥の暗い輪、光る玉
        L_(c(574),c(617),[(0,12),(.12,16),(.30,16),(.31,14.5),(.42,14.5),(.43,16.5),(.62,16.5),(.63,15),(.80,15),(.81,16),(.96,16),(1,15.2),(1,12.6),(.90,12.0),(.90,.1)],'met2',40)
        L_(c(613.5),c(618.5),[(0,15.0),(.8,15.0),(1,14.2),(1,12.4),(0,11.8)],'gold',40);L_(c(610),c(616.4),[(0,12.3),(.9,12.0),(1,11.4),(1,8.6),(.5,8.0)],'met',40);L_(c(611),c(615.2),[(0,8.6),(.9,8.6),(1,8.0),(1,7.2),(.3,7)],'glass',40)
        L_(c(609),c(621),[(0,7.3),(.55,7.3),(.72,6.7),(.86,5.2),(.95,3.2),(1,.2)],'glow',36)
        for a in(35,145,215,325):t=math.radians(a);dome_(H(g*(u+15.4*math.cos(t)),617,y-15.4*math.sin(t)),(0,-1,0),.0042)
        # 目から外へのびる筒
        L_((g*60,604,340),(g*88,576,334),[(0,10),(.10,12),(.20,12),(.21,9.5),(.30,9.5),(.31,12),(.42,12),(.43,9.5),(.50,9.5),(.51,11.5),(.68,11.5),(.69,8),(.80,8),(.81,10),(1,10)],'pipe');L_((g*66,606,349),(g*90,574,342),[(0,3),(1,3)],'gold',12);dome_(H(g*77,596,333),(g*.6,-.8,0),.008,'met')
        # 柱と目のあいだの配管
        for k,(du,x0,m,w) in enumerate(((0,627,'pipe',2.3),(6,624,'met',2.6),(12,620,'gold',1.7))):
            hose([H(g*(9+du*.6),x0,326),H(g*(10+du*.7),x0+2,340),H(g*(13+du),x0+3,351),H(g*(21+du*1.3),x0,360),H(g*(31+du*1.5),x0-4,366)],w*f,m,n=10,k=5,rib=.18 if k==1 else 0)
        for i in range(3):bx(g*(24+i*3.6),g*(26+i*3.6),610,617,345+i*2,356+i*1.5,'met')
        # 眉の上のくぼみ：箱と銅の板、光る小窓
        bx(g*36,g*77,586,601,306,331,'met2');bx(g*46,g*67,598,613,319.5,323,'gold',.002);bx(g*44,g*69,598,609,314.2,316.6,'pipe',.002);bx(g*47,g*56,600,611,311.2,313.2,'glass',.001);bx(g*58,g*63,600,611,311.2,313.2,'glass',.001);bx(g*49,g*64,602,614,317.3,318.6,'glass',.001)
        for q in(41,72):L_((g*q,600-(q-41)*.35,309),(g*q,602-(q-41)*.35,328),[(0,3),(.3,3),(.32,2),(.6,2),(.62,3),(1,3)],'pipe',14)
        # 平らな板のすぐ奥にならぶよう、外がわほど後ろへずらす
        for p in PARTS[W0:]:
            for v in p.data.vertices:
                u_=abs(v.co.x)/FS/K;sb=bis(lambda t:plan(t)[0],min(u_,104));v.co.y+=(plan(sb,400)[1]-plan(sb,0)[1]-1.5)*K*FS*(1 if u_<96 else 0)
        # 口のすき間の奥
        for a,b,_,d in VENT:
            q=abs(a);xb=XR(410)[0]-plan(sU(q,410))[1]-16
            bx(g*(q-10),g*(q+9),xb-11,xb-8.5,b-6,d+12,'dark',0)
            for k,h in enumerate((b+3,b+17,b+30,b+44)):bx(g*(q-5),g*(q+5),xb-8,xb,h,h+7,'met2' if k%2 else 'met',.002)
            for du,h,w_,l_ in {29:((-1.6,19,.9,3.4),(1.2,25,.8,1.8),(-.6,37,1.5,1.0),(1.4,45,.8,3.2)),48.6:((.8,16,.8,2.4),(-1.4,28,1.0,3.8),(.9,33,1.6,1.1),(-.8,44,.8,2.0)),66:((-.9,22,.7,1.8),(1.0,36,.8,2.6))}[29 if q<40 else 48.6 if q<60 else 66]:bx(g*(q+du-w_/2),g*(q+du+w_/2),xb-4,xb+2,b+h,b+h+l_,'glass',0)
            for h in(8,21,34):L_((g*(q-5),xb-1,b+h),(g*(q+5),xb-1,b+h+2),[(0,1.5),(1,1.5)],'pipe',8)
        # ほおのL字の穴
        w=lambda x,y:plan(sX(x,y))[0]*wd(y)-13
        for i in range(6):x=536+i*4.6;y=368+i*2.9;q=w(x,y);bx(g*(q-8),g*q,x,x+3,y-3,y+9,'pipe' if i%2 else 'met',.0015)
        for i in range(3):q=w(565,393);bx(g*(q-6),g*(q+1),561,570,389+i*4.4,391.6+i*4.4,'gold',.0015)
        # 頭の横のくさび形の穴：小さなシリンダーの列
        hw=lambda x:90 if x<560 else 78
        for i in range(5):
            x=540+i*9.5;y0=268-i*3.4;q=hu(x,y0+8)-4.5;L_((g*(q-3),x,y0-4),(g*q,x+3,y0+20),[(0,3),(.16,3.8),(.40,3.8),(.42,2.4),(.55,2.4),(.57,3.8),(1,3.8)],'pipe' if i%2 else 'met',14);L_((g*(q-2.3),x+.8,y0+2),(g*(q-2),x+1.1,y0+4.4),[(0,4.3),(1,4.3)],'gold',14)
        # 後ろの穴：たての板と軸
        for i in range(4):bx(g*(hu(417+i*5.5,325)-16),g*(hu(417+i*5.5,325)-5),417+i*5.5,420.4+i*5.5,300,347,'pipe' if i%2 else 'met',.002)
        for y in(313,324,335):L_((g*(hu(414,325)-4.5),414,y),(g*(hu(440,325)-6),440,y+2),[(0,2.4),(1,2.4)],'gold',12)
        # 耳の下：配管と小さな輪
        for d,m,w_ in((0,'pipe',3.2),(8,'met',2.8),(14,'gold',1.8)):hose([H(g*96,508+d*.6,318),H(g*98,512+d,334),H(g*99,520+d,350),H(g*98,532+d,366)],w_*f,m,n=10,k=5,rib=.2 if m=='met' else 0)
        L_((g*92,524,349),(g*103,524,349),[(0,6),(.8,6),(1,5),(1,3),(.7,2.6),(.7,.1)],'gold',22)
def neck():
    loft([[H(ru*math.sin(a),(c+r*math.cos(a)),y) for a in [TAU*i/40 for i in range(40)]] for y,c,ru,r in((322,505,66,74),(385,512,72,80),(425,516,72,80),(452,530,60,68))],'inner',bev=0)
    a,b=H(0,498,385),H(0,505,520);k=K*FS;lathe(a,b,[(0,62*k),(.16,62*k),(.17,68*k),(.34,68*k),(.35,63*k),(.44,63*k),(.45,70*k),(.64,70*k),(.65,64*k),(.74,64*k),(.75,72*k),(1,72*k)],'met2',n=48,bev=0,smooth=32)
def build():
    BONE[0]='head';n0=len(PARTS);skull();visor();tone.paint(PARTS[n0:],'head2',inv,.55)
    for p in PARTS[n0:]:
        if p.data.materials[0].name in('yel','yel2'):p.data.materials[0]=mat('hm')
    neck()
