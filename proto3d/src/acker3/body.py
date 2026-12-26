"""アッカーの胴・操縦席・荷物・腰：胴体の資料の3倍 px から。u=中心から外へ（機体の左が＋）、x=横の図（左が前）、y=高さ"""
from lib import *
import tone
S=.0030;CX=325;Y0=860;ZB=3.52;WU=50
F=(0,1,0);BK=(0,-1,0);RS=(1,0,0);LS=(-1,0,0)
Q=lambda u,x,y:V((u*S,(x-CX)*S,ZB-(y-Y0)*S))
W_=lambda u,x,y:Q(u,x,y-WU)                      # 腰（全身の絵に合わせて少しつめる）
inv=lambda p:((60+(370+p.x/S)/3,100+(Y0+(ZB-p.z)/S)/3),(710+(CX+p.y/S)/3,100+(Y0+(ZB-p.z)/S)/3),(400+(380-p.x/S)/3,100+(Y0+(ZB-p.z)/S)/3))
def sy(L,m='yel',q=Q,**k):return hull([q(g*u,x,y) for g in(-1,1) for u,x,y in L],m,**k)
def one(g,L,m='yel',q=Q,**k):return hull([q(g*u,x,y) for u,x,y in L],m,**k)
def bx(u0,u1,x0,x1,y0,y1,m='yel',q=Q,**k):return hull([q(u,x,y) for u in(u0,u1) for x in(x0,x1) for y in(y0,y1)],m,**k)
def riv(o,L,ray,r=.026,m='rivet',q=Q):
    """丸い頭のびょう"""
    T=bvh(o)
    for p in L:
        d=V(ray).normalized();h=T.ray_cast(q(*p)-d*20,d)
        if h[0] is None:print('RIV',p);continue
        n=h[1] if h[1].dot(d)<0 else -h[1];lathe(h[0]-n*.006,h[0]+n*r*.62,[(0,r*1.15),(.18,r*1.15),(.20,r),(.55,r*.86),(.85,r*.5),(1,r*.12)],m,n=14,bev=0,smooth=50)
def disc(p,n,prof,m,k=48,sm=32):
    """p を中心に n の向きへ重なる円盤。prof=[(高さ, 半径)]"""
    p,n=V(p),V(n).normalized();return lathe(p,p+n,prof,m,n=k,bev=0,smooth=sm)
def tube(P,r,m='rub',n=12,**k):
    """なめらかな曲がった管"""
    f=[];P=[V(p) for p in P];N=len(P)
    for i in range(N-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(N-1,i+2)]
        for j in range(6):t=j/6;f.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    f.append(P[-1]);return tubel(f,r,m,n=n,closed=False,**k)
def quad(obs,P,ray,m='redp'):
    """面にはりつく四角い塗り。P=4点（左上・右上・右下・左下）"""
    return decal(obs,[P[0],P[3]],[P[1],P[2]],ray,m,h=.0035,n=6)
def chest():
    BONE[0]='body';n0=len(PARTS)
    fr=sy([(224,36,556),(224,36,812),(246,66,548),(246,66,822),(224,42,538),(246,100,533),(214,78,856),(240,96,856),(240,176,856),(246,176,534)],'yel',bev=.018,seg=3)
    core=sy([(236,150,560),(236,150,850),(236,525,560),(236,525,740),(230,470,852)],'yel',bev=.014)
    L=lambda P,w=.016:line([fr],[Q(*p) for p in P],F,w)
    L([(-80,0,540),(-80,0,856)],.020);L([(80,0,540),(80,0,856)],.024);L([(80,0,631),(224,0,631)],.018);L([(-62,0,700),(62,0,700)],.010)
    riv(fr,[(u-370,0,y) for u,y in((181,568),(178,737),(186,802),(309,572),(426,573),(318,688),(420,690),(303,752),(303,800),(426,792),(563,562),(563,613),(468,613),(523,614),(470,653),(565,652),(560,796))],F,.024)
    P=[Q(u,36,y) for u,y in((-22,600),(20,600),(20,645),(-22,645))];n=V((0,-1,0));hull([p+n*h for p in P for h in(-.05,.003)],'dark',bev=0);sweep([p for p in P],[n]*4,.028,.014,'steel',closed=True,bev=.003)
    for i in range(4):x=-206+i*28;quad([fr],[Q(x+22,0,590),Q(x+40,0,590),Q(x+18,0,634),Q(x,0,634)],F)
    for g in(-1,1):
        r=(-g,0,0)
        w=plate([Q(g*242,x,y) for x,y in((100,470),(332,470),(405,352),(516,352),(524,362),(524,620),(100,620))],V((-g*44*S,0,0)),'yel',bev=.012,seg=3)
        sp=one(g,[(u,x,y) for u,k in((236,0),(256,0),(262,8)) for x,y in((100+k,540+k),(116+k,530+k),(204-k,530+k),(206-k,690),(214-k,762-k),(204-k,770-k),(134+k,770-k),(100+k,738-k))],'yel',bev=.010);riv(sp,[(g*900,120,600),(g*900,120,722),(g*900,190,752)],r,.018)
        lw=one(g,[(u,x,y) for u,k in((230,0),(250,0),(256,7)) for x,y in((168+k,784+k),(446-k,784+k),(464-k,818),(442-k,853-k),(168+k,853-k))],'yel',bev=.010)
        riv([fr,core],[(g*900,133,816)],r,.016);line([w,core],[Q(g*900,436,565),Q(g*900,520,565)],r,.014);line([core],[Q(g*900,440,770),Q(g*900,480,680)],r,.010)
        # 横の丸い軸
        for x,y,R,h,u in((200,500,32,.115,242),(458,490,26,.05,242),(203,816,31,.055,254),(497,812,29,.045,236)):disc(Q(g*u,x,y),(g,0,0),[(-.02,R*S),(h*.55,R*S),(h*.6,R*.86*S),(h*.9,R*.80*S),(h*.92,R*.52*S),(h*1.12,R*.48*S)],'met')
        # 肩の受け：歯のならんだ輪
        c=Q(g*236,325,632);disc(c,(g,0,0),[(0,.396),(.030,.396),(.036,.384),(.036,.352),(.01,.350)],'met2',72);disc(c,(g,0,0),[(0,.342),(.070,.342),(.080,.330),(.080,.25)],'met',72)
        for i in range(18):a=TAU*i/18;d=V((0,math.cos(a),math.sin(a)));e=d.cross(V((1,0,0)));hull([c+V((g*h,0,0))+d*k+e*w_ for h in(.03,.098) for k in(.285,.336) for w_ in(-.036,.036)],'met',bev=.005)
        disc(c,(g,0,0),[(.02,.265),(.105,.265),(.115,.250),(.115,.215),(.02,.21)],'met',64)
        # 柱の根もと・前の柱
        one(g,[(u,x,y) for u in(188,243) for x,y in((92,462),(98,453),(150,453),(156,462),(156,532),(92,532))],'met',bev=.010);lathe(Q(g*208,122,470),Q(g*208,122,176),[(0,17*S),(1,17*S)],'met',n=20,bev=0);lathe(Q(g*222,580,700),Q(g*222,580,176),[(0,17*S),(1,17*S)],'met',n=20,bev=0);lathe(Q(g*200,543,540),Q(g*200,543,186),[(0,11*S),(1,11*S)],'met2',n=16,bev=0)
        bx(g*214,g*236,560,602,430,470,'met',bev=.006);bx(g*214,g*236,560,602,620,650,'met',bev=.006)
    # 操縦席
    sy([(204,104,560),(204,520,560),(204,104,575),(204,520,575)],'inner',bev=0);sy([(206,500,360),(206,520,360),(206,500,570),(206,520,570)],'yel2',bev=.006)
    sy([(92,92,496),(98,96,508),(98,96,526),(92,130,496),(98,130,526)],'met',bev=.010);sy([(150,104,526),(150,150,526),(150,104,560),(150,150,560)],'met2',bev=.006)
    for g in(-1,1):   # 操縦の棒
        tube([Q(g*62,150,545),Q(g*70,158,515),Q(g*78,170,486)],.018,'met2');b=Q(g*80,172,478);disc(b-V((0,0,.03)),(0,-.2,1),[(0,.022),(.02,.030),(.07,.028),(.085,.012)],'rub',18)
    st=sy([(118,392,410),(118,440,400),(124,372,540),(124,440,540)],'pouch',bev=.030,seg=4);sy([(112,300,530),(112,400,530),(108,296,552),(112,400,556)],'pouch',bev=.022,seg=3)
    lathe(Q(-140,402,372),Q(140,402,372),[(0,28*S),(.03,36*S),(.30,38*S),(.31,34*S),(.33,38*S),(.67,38*S),(.69,34*S),(.70,38*S),(.97,36*S),(1,28*S)],'pouch',n=28,bev=0,smooth=60)
    for u in(-60,0,60):line([st],[Q(u,0,415),Q(u,0,530)],F,.010)
    # 下まわり：台車の金具
    b=sy([(98,118,870),(98,205,870),(98,118,934),(98,205,934)],'gold',bev=.010);riv(b,[(g*75,0,905) for g in(-1,1)],F,.022)
    for g in(-1,1):
        q_=[(163+50*math.cos(a),912+58*math.sin(a)) for a in [TAU*i/20 for i in range(20)]]+[(118,866),(210,866)];o=one(g,[(u,x,y) for u in(122,178) for x,y in q_],'met',bev=.010);riv(o,[(g*u,0,944) for u in(138,162)],F,.012);disc(Q(g*178,163,908),(g,0,0),[(-.02,.140),(.05,.140),(.06,.128),(.06,.095),(.085,.090),(.09,.05)],'met');one(g,[(u,x,y) for u in(120,196) for x,y in((243,862),(393,862),(393,928),(243,928))],'yel',bev=.010)
        disc(Q(g*196,322,888),(g,0,0),[(-.01,.055),(.02,.055),(.03,.04)],'met');lathe(Q(g*66,235,925),Q(g*66,235,1010),[(0,8*S),(1,8*S)],'pipe',n=14,bev=0)
        tube([Q(g*150,285,928),Q(g*168,300,962),Q(g*176,355,976),Q(g*176,410,962),Q(g*170,455,920),Q(g*160,472,880)],.034,'copper')
        for k,(a,bb) in enumerate(((560,770),(510,730))):tube([Q(g*(258-k*26),a,872),Q(g*(262-k*26),a+14,915),Q(g*(262-k*26),a+60,944-k*4),Q(g*(262-k*26),bb-70,944-k*6),Q(g*(258-k*26),bb,890)],.028,'rub')
    lathe(Q(0,322,850),Q(0,322,1010),[(.0,104*S),(.42,104*S)]+[(.44+.52*i/12,(108 if i%2 else 98)*S) for i in range(13)]+[(1,104*S)],'met2',n=48,bev=0,smooth=32)
    sy([(150,200,850),(150,470,850),(140,200,870),(140,470,870)],'met2',bev=.01)
    tone.paint(PARTS[n0:],'body',inv)
def exhaust():
    BONE[0]='body';n0=len(PARTS);c=lambda y:Q(262,533,y)
    lathe(c(522),c(690),[(0,18*S),(.02,38*S),(.04,41*S),(.10,41*S),(.12,38*S),(.80,38*S),(.82,41*S),(.88,41*S),(.92,34*S),(1,30*S)],'met',n=40,bev=0,smooth=32);lathe(c(494),c(524),[(0,24*S),(1,24*S)],'met',n=28,bev=0);lathe(c(686),c(724),[(0,28*S),(.5,28*S),(.55,20*S),(1,20*S)],'met',n=28,bev=0)
    tube([c(505),c(450),Q(260,540,412),Q(252,562,390),Q(236,592,384)],.054,'met',16);tube([c(715),Q(262,532,745),Q(258,512,762),Q(250,480,766),Q(236,450,764)],.052,'met',16)
    # 右うしろの煙突・左の細い煙突
    for g,P,r in((-1,[(262,566,560),(262,566,470),(262,572,425),(266,588,398),(270,604,388)],.072),(1,[(168,560,430),(168,562,350),(168,572,318),(168,592,304),(168,612,300)],.060)):
        R=[Q(g*u,x,y) for u,x,y in P];tube(R,r,'met',20);d=(R[-1]-R[-2]).normalized();disc(R[-1]-d*.02,d,[(0,r*1.12),(.03,r*1.12),(.03,r*.86),(-.02,r*.84)],'met',28);s,u,_=frame(d);mesh([R[-1]-d*.005+(s*math.cos(t)+u*math.sin(t))*r*.86 for t in [TAU*i/24 for i in range(24)]],[tuple(range(24))],'dark',out=lambda p,d=d:d,bev=0);disc(R[0]+V((0,0,.12)),(0,0,1),[(0,r*1.3),(.09,r*1.3),(.10,r*1.05)],'met',28)
    # エンジン：空気の筒と、しま模様の箱
    lathe(Q(-162,520,362),Q(140,520,362),[(0,20*S),(.03,30*S),(.42,31*S),(.43,34*S),(.55,34*S),(.56,31*S),(.97,30*S),(1,20*S)],'met',n=36,bev=0,smooth=40);bx(-20,16,545,560,340,372,'met',bev=.008)
    g_=sy([(66,545,396),(58,548,382),(66,586,396),(58,582,382),(70,545,505),(70,592,505)],'met',bev=.014,seg=3);hull([Q(u,x,y) for u in(-46,42) for x in(560,593.5) for y in(400,490)],'dark',bev=0)
    for i in range(7):y=406+i*13.5;sweep([Q(-46,593+(y-396)*.05,y),Q(42,593+(y-396)*.05,y)],[V((0,1,.5)).normalized()]*2,.018,.012,'pipe',bev=.002)
    for g,r in((1,36),(-1,30)):p=Q(g*110,560,452);disc(p,(0,1,0),[(-.10,r*S),(.02,r*S),(.06,r*.8*S),(.065,r*.5*S),(.10,r*.42*S)],'met',32)
    bx(-150,-76,540,575,412,480,'pipe',bev=.012);tube([Q(-120,575,470),Q(-130,592,488),Q(-150,590,500)],.016,'rub');bx(-170,170,500,560,480,560,'met2',bev=.01)
    tone.paint(PARTS[n0:],'body',inv)
def crate(u0,u1,x0,x1,y0,y1,k=4,seed=1):
    """木の箱：横板と、角の当て木"""
    rn=random.Random(seed);t=9;h=(y1-y0)/k
    bx(u0+t+3,u1-t-3,x0+t+3,x1-t-3,y0+5,y1-3,'inner',bev=0)
    for i in range(k):
        a,b=y0+h*i+1.2,y0+h*(i+1)-1.2;j=lambda:rn.uniform(-1.2,1.2);m='wood' if rn.random()<.72 else 'wood2'
        for u in(u0,u1):s=1 if u==u1 else -1;bx(u-s*(t+4)+j(),u-s*4+j(),x0+4,x1-4,a,b,m,bev=.005)
        for x in(x0,x1):s=1 if x==x1 else -1;bx(u0+4,u1-4,x-s*(t+4)+j(),x-s*4+j(),a,b,m,bev=.005)
    w=36 if u1-u0>170 else 26
    for u in(u0,u1):
        for x in(x0,x1):
            su=1 if u==u1 else -1;sx=1 if x==x1 else -1
            bx(u-su*w,u+su*1.2,x-sx*8,x+sx*1.2,y0-.6,y1+.6,'wood',bev=.005);bx(u-su*8,u,x-sx*w,x,y0+.5,y1-.5,'wood',bev=.005)
            for y in(y0+14,y1-14):p=Q(u-su*w*.5,x,y);disc(p,(0,sx,0),[(0,.010),(.004,.010),(.006,.005)],'met2',10)
    for i in range(5):a=u0+(u1-u0)*i/5+1;bx(a,u0+(u1-u0)*(i+1)/5-1,x0+3,x1-3,y0-3,y0+5,'wood' if i%2 else 'wood2',bev=.004)
def cargo():
    BONE[0]='crate';n0=len(PARTS)
    crate(4,264,592,800,706,846,3,1);crate(-264,-4,592,800,706,846,3,2);crate(4,264,592,800,526,692,4,3);crate(-264,-4,592,800,526,692,4,4)
    crate(100,262,594,780,356,512,4,5);crate(-262,-100,594,780,356,512,4,6)
    # 鉄の台と、わく
    sy([(288,566,850),(288,816,850),(288,566,880),(288,816,880)],'met',bev=.010);bx(-270,270,520,575,840,874,'met2',bev=.01)
    for y in(590,712):
        for g in(-1,1):bx(g*272,g*290,572,816,y-8,y+8,'met',bev=.006)
        bx(-290,290,802,818,y-8,y+8,'met',bev=.006)
    for g in(-1,1):
        bx(g*272,g*288,802,816,560,852,'met',bev=.006);bx(g*268,g*286,570,588,500,852,'met',bev=.006)
        # なわ
        k=276;tube([Q(g*k,612,350),Q(g*(k+2),660,430),Q(g*(k+4),738,560)],.014,'rope',8);tube([Q(g*k,602,528),Q(g*(k+18),690,618),Q(g*(k+18),795,700)],.014,'rope',8);tube([Q(g*k,585,700),Q(g*(k+18),680,780),Q(g*(k+16),765,862)],.014,'rope',8);tube([Q(g*(k+4),738,560),Q(g*(k+18),738,650),Q(g*(k+16),736,866)],.014,'rope',8)
    r=lambda P:tube([Q(-(x-380),820+d*.6,y) for x,y,d in P],.016,'rope',8)
    r([(108,590,2),(200,700,4),(300,790,-2),(378,842,-4)]);r([(585,512,-14),(560,570,3),(520,640,-6),(478,698,3)]);r([(586,500,-14),(587,585,3),(587,690,4)])
    tone.paint(PARTS[n0:],'body',inv) if 0 else None
def canopy():
    BONE[0]='cano';hw=234
    prof=cr([(58,112),(64,106),(110,98),(200,82),(290,60),(350,44),(366,41),(382,45),(440,60),(520,82),(590,100),(612,106),(618,112)])
    N=44;K=40;vs=[];ys={}
    def top(u,x):return prof(x)[0]+4*math.sin(u*.021+1)*math.sin(x*.017)+3*math.sin(u*.05+x*.03)+7*(abs(u)/hw)**3
    xs=[58+560*i/N for i in range(N+1)];us=[-hw+2*hw*j/K for j in range(K+1)]
    mesh([Q(u,x,top(u,x)) for x in xs for u in us],[(i*(K+1)+j,i*(K+1)+j+1,(i+1)*(K+1)+j+1,(i+1)*(K+1)+j) for i in range(N) for j in range(K)],'canv',out=lambda p:V((0,0,1)),solid=.020,bev=0,smooth=60,even=False)
    # ふちのたれ：ぎざぎざ
    rn=random.Random(12)
    def hang(P0,out,drop,n,cuts):
        """P0(t)=ふちの点 out=外の向き"""
        hm=[];v=0
        ky=[rn.uniform(-9,9)+(rn.uniform(8,18) if rn.random()<.16 else 0) for _ in range(n//4+2)]
        for i in range(n+1):t=i/n;a=i/4;j=int(a);hm.append(drop(t)+ky[j]+(ky[j+1]-ky[j])*(a-j)+rn.uniform(-1.6,1.6))
        for c,w,d in cuts:
            for i in range(n+1):hm[i]-=max(0,1-abs(i/n-c)/w)*d
        R=9;vs=[]
        for i in range(n+1):
            t=i/n;p=P0(t)
            for j in range(R+1):
                k=j/R;f=1-(1-k)**2;vs.append(p+V(out)*((9*f+5*math.sin(t*23)*k+3*math.sin(t*51+1)*k)*S)-V((0,0,1))*hm[i]*k*S)
        r=R+1;mesh(vs,[(i*r+j,i*r+j+1,(i+1)*r+j+1,(i+1)*r+j) for i in range(n) for j in range(R)],'canv',solid=.018,bev=0,smooth=70,even=False)
    E=.0
    hang(lambda t:Q(-hw+2*hw*t,58,top(-hw+2*hw*t,58)),(0,-1,0),lambda t:62+44*abs(2*t-1)**6,120,[(.28,.012,18),(.62,.02,14)])
    hang(lambda t:Q(-hw+2*hw*t,618,top(-hw+2*hw*t,618)),(0,1,0),lambda t:66+40*abs(2*t-1)**6,120,[(.4,.012,16),(.75,.015,14)])
    for g in(-1,1):hang(lambda t,g=g:Q(g*hw,58+560*t,top(g*hw,58+560*t)),(g,0,0),lambda t:(76+34*abs(2*t-1)**5),130,[(.30,.008,40),(.53,.008,46),(.70,.008,38)])
    # 四すみのとがった布
    for g in(-1,1):
        for x,sx in((58,-1),(618,1)):
            p=Q(g*hw,x,top(g*hw,x));a=V((g*9*S,0,0));b=V((0,sx*9*S,0));dz=V((0,0,-1))*S;mesh([p,p+a+dz*60,p+b+dz*60,p+a*1.5+dz*106,p+b*1.5+dz*102,p+(a+b)*1.25+dz*132,p+(a+b)*.9+dz*50],[(0,1,6),(0,6,2),(1,3,6),(6,4,2),(3,5,6),(6,5,4)],'canv',solid=.016,bev=0,smooth=70,even=False)
    # 骨組み
    for x,u in((122,215),(580,226)):lathe(Q(-u,x,188),Q(u,x,188),[(0,10*S),(1,10*S)],'met',n=14,bev=0)
    for g in(-1,1):tube([Q(g*210,122,186),Q(g*212,250,140),Q(g*214,366,116),Q(g*216,480,140),Q(g*220,580,186)],.026,'met',10)
def pilot():
    """農夫の操縦士"""
    BONE[0]='pilot';C=lambda u,x,y:Q(u-2,x+14,y)
    def ball(c,r,m,n=28,k=16,f=None):
        vs=[];c=V(c)
        for i in range(k+1):
            a=math.pi*i/k
            for j in range(n):b=TAU*j/n;d=V((math.sin(a)*math.sin(b),-math.sin(a)*math.cos(b),math.cos(a)));p=V((d.x*r[0],d.y*r[1],d.z*r[2]))*S;vs.append(c+(f(d,p) if f else p))
        return mesh(vs,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)],m,out=lambda p:p-c,bev=0,smooth=80)
    # 頭：あごを細く、鼻と目のくぼみ
    def face(d,p):
        lo=max(0,-d.z);p=V((p.x*(1-.30*lo**1.3),p.y*(1-.10*lo),p.z*(1.08 if d.z<0 else 1)))
        if d.y<0:
            fr=max(0,-d.y);p.y-=S*8*math.exp(-(d.x/.13)**2-((d.z+.10)/.16)**2)*fr;p.y-=S*3*math.exp(-(d.x/.22)**2-((d.z+.46)/.09)**2);p.y-=S*4*math.exp(-(d.x/.28)**2-((d.z+.78)/.16)**2)
            for g in(-1,1):p.y+=S*4*math.exp(-((d.x-g*.34)/.15)**2-((d.z-.10)/.11)**2)
        return p
    hd=C(0,292,352);ball(hd,(27,33,40),'skin',48,40,face);lathe(C(0,304,376),C(0,310,412),[(0,17*S),(1,20*S)],'skin',n=24,bev=0)
    for g in(-1,1):
        e=C(g*11,262,347);ball(e,(4.6,2.6,2.2),'steel',14,8);ball(e+V((0,-.0055,0)),(1.9,1.6,1.9),'dark',12,8);tubel([C(g*u,258.5,y) for u,y in((5,340),(11,337.5),(17.5,340))],.0052,'hair',n=8,closed=False);ball(C(g*28,298,354),(4,7,10),'skin',14,10)
    tubel([C(u,257.4,y) for u,y in((-8,371),(-3,370.4),(3,370.4),(8,371))],.0036,'wrap',n=6,closed=False)
    ball(C(0,300,340),(28.5,34,28),'hair',28,16)
    # 帽子
    R=[]
    for r,z in((1,0),(1.02,-2),(1.0,-4.5),(.62,-3),(.46,-6)):R.append([C(77*r*math.sin(a),292-74*r*math.cos(a),330+z+9*abs(math.sin(a))**2*0-7*abs(math.cos(a))*(r>.8)*0+6*(r-.45)*math.cos(2*a)) for a in [TAU*i/56 for i in range(56)]])
    loft(R,'hat',bev=0,smooth=60);R=[]
    for k,y in((37,330),(36,316),(35,300),(33,282),(29,270),(20,265),(4,268)):R.append([C(k*math.sin(a),292-k*1.10*math.cos(a),y+(4*math.cos(a)**2 if y<285 else 0)) for a in [TAU*i/40 for i in range(40)]])
    loft(R,'hat',bev=0,smooth=60);loft([[C(k*math.sin(a),292-k*1.10*math.cos(a),y) for a in [TAU*i/40 for i in range(40)]] for k,y in((37.5,328),(38,326),(37.2,314),(36.2,312))],'hat2',bev=0,smooth=50)
    # 胴：シャツとオーバーオール
    T=lambda rows,m:loft([[C(ru*spw(math.sin(a),2.5),x-rx*spw(math.cos(a),2.5),y) for a in [TAU*i/44 for i in range(44)]] for y,ru,x,rx in rows],m,bev=0,smooth=60)
    T([(394,16,318,14),(399,40,320,20),(407,60,322,27),(424,66,322,32),(460,62,322,34),(505,60,326,36),(545,62,326,38)],'shirt')
    T([(449,40,318,33),(452,54,320,37.5),(480,64,322,38),(515,64,326,41),(548,66,326,43)],'denim')
    for g in(-1,1):
        sweep([C(g*31,x,y) for x,y in((283,455),(288,425),(296,404),(312,394),(334,400),(350,430))],[V((0,-1,0)),V((0,-1,.2)),V((0,-.6,.8)),V((0,0,1)),V((0,.6,.8)),V((0,1,0))],.038,.008,'denim',bev=.002);disc(C(g*31,281.5,452),(0,-1,0),[(0,.013),(.004,.013),(.006,.007)],'steel',12)
        hull([C(g*u,x,y) for u,x,y in((3,300,399),(20,300,396),(22,297,410),(10,292,416),(3,297,408),(20,312,393),(4,308,394))],'shirt',bev=.004)
        # うで・手・足
        ball(C(g*57,322,413),(19.5,20,19),'shirt',24,14)
        tubel([C(g*58,322,412),C(g*76,318,432),C(g*88,300,458),C(g*92,270,476)],lambda t:(19-4*t)*S,'shirt',n=16,closed=False);tubel([C(g*92,276,474),C(g*89,240,478),C(g*84,205,478)],lambda t:(12.5-3*t)*S,'skin',n=14,closed=False);ball(C(g*82,184,476),(10,15,12),'skin',18,12)
        for k in range(4):tubel([C(g*(90-k*0),180-6+k*0,466+k*6),C(g*84,166,466+k*6),C(g*75,168,467+k*6)],.0105,'skin',n=8,closed=False)
        tubel([C(g*72,186,470),C(g*70,174,462)],.011,'skin',n=8,closed=False)
        tubel([C(g*28,318,538),C(g*38,240,536),C(g*40,188,540)],lambda t:(26-6*t)*S,'denim',n=16,closed=False)
def waist():
    n0=len(PARTS);BONE[0]='hip';q=W_
    pl=hull([q(g*u,x,y) for g in(-1,1) for u,x in((180,168),(206,190),(206,440),(150,466)) for y in(1000,1056)]+[q(g*170,x,1066) for g in(-1,1) for x in(190,440)],'yel',bev=.014,seg=3);riv(pl,[(g*136,0,1040) for g in(-1,1)],F,.026,q=q)
    hull([q(g*u,x,y) for g in(-1,1) for u,x,y in((92,185,1060),(92,470,1060),(92,190,1200),(80,250,1290),(80,440,1290))],'met2',bev=.012)
    # うしろの箱と、左右の通気口
    b=hull([q(g*u,x,y) for g in(-1,1) for u,x,y in((76,430,996),(76,530,996),(80,548,1060),(80,546,1200),(80,520,1236),(76,500,1300),(76,410,1300))],'yel',bev=.014,seg=3);riv(b,[(g*u,0,y) for g in(-1,1) for u,y in((56,1090),(64,1196),(56,1284))],BK,.022,q=q);hull([q(u,x,y) for u in(-46,46) for x in(500,541) for y in(1000,1034)],'gold',bev=.008);tubel([q(u,x,1100) for u,x in((-52,548),(-48,558),(48,558),(52,548))],.010,'met',n=8,closed=False)
    o=hull([q(u,x,y) for u in(118,200) for x,y in((440,1036),(532,1036),(546,1050),(546,1122),(530,1140),(440,1140))],'met',bev=.014,seg=3)
    for i in range(6):y=1056+i*12;sweep([q(138,547,y),q(180,547,y)],[V((0,1,0))]*2,.020,.006,'met2',bev=.002)
    c=q(-158,440,1090);disc(c,(0,1,0),[(0,.165),(.29,.165),(.31,.152),(.31,.112),(.28,.108)],'met',48);disc(c,(0,1,0),[(.20,.108),(.275,.108)],'dark',36)
    for i in range(5):y=1090-28+i*14;w=33*math.sqrt(1-((y-1090)/36)**2);sweep([q(-158-w,534,y),q(-158+w,534,y)],[V((0,1,.3)).normalized()]*2,.018,.008,'met',bev=.002)
    for g in(-1,1):hull([q(g*u,x,y) for u in(80,196) for x,y in((440,1010),(530,1010),(440,1050),(530,1050))],'yel2',bev=.010);disc(q(g*88,325,1110),(g,0,0),[(-.05,.24),(.06,.24),(.08,.20)],'met2',48)
    # 前の板（黄色い帯と、取っ手）
    f=hull([q(g*u,x,y) for g in(-1,1) for u,x,y in((82,122,1020),(82,122,1102),(66,120,1140),(82,152,1020),(82,152,1102),(66,150,1140))],'yel',bev=.014,seg=3);riv(f,[(g*52,0,1112) for g in(-1,1)],F,.028,q=q);riv(f,[(g*60,0,1034) for g in(-1,1)],F,.014,q=q)
    for P in([(-80,1022),(-34,1022),(-34,1036),(-80,1036)],[(34,1022),(80,1022),(80,1036),(34,1036)],[(-72,1036),(-50,1036),(-26,1066),(-44,1066)],[(50,1036),(72,1036),(44,1066),(26,1066)],[(-44,1050),(44,1050),(40,1066),(-40,1066)]):quad([f],[q(a,0,y) for a,y in P],F)
    hull([q(u,x,y) for u in(-40,40) for x in(114,124) for y in(1020,1040)],'met2',bev=.006)
    tone.paint(PARTS[n0:],'body',lambda p:tuple((a,b+WU/3) for a,b in inv(p)))
    # 赤茶の布と、羽の紋
    BONE[0]='cl_F';hm=saw([(-108,1630),(-100,1592),(-92,1604),(-84,1570),(-76,1600),(-62,1640),(-50,1602),(-38,1610),(-26,1652),(-12,1660),(-4,1704),(8,1662),(20,1655),(32,1600),(44,1620),(54,1590),(66,1604),(80,1586),(92,1598),(100,1640),(108,1636)])
    ws=lambda u,t:158+(9*math.sin(u*.062+.4)+5*math.sin(u*.13+t*3))*(.25+.75*t)-10*math.sin(t*2.6)*(1-(u/115)**2)+4*t
    ct=cloth(lambda u,x,y:q(u,x,y),[-108+216*i/72 for i in range(73)],lambda u:1022+(16*(1-(u/108)**2)),lambda u:hm(u),ws,rows=34,solid=.016)
    T_=[];leaf=lambda P:T_.append(P)
    C_=[[(0,1330),(14,1345),(0,1392),(-14,1345)],[(0,1398),(8,1420),(3,1468),(-3,1468),(-8,1420)]]
    for g in(-1,1):C_+=[[(g*8,1352),(g*36,1335),(g*46,1338),(g*24,1378),(g*8,1395)],[(g*28,1352),(g*68,1346),(g*52,1372),(g*18,1398),(g*8,1400)],[(g*62,1364),(g*58,1384),(g*28,1412),(g*9,1428),(g*8,1408)],[(g*42,1406),(g*30,1424),(g*9,1446),(g*8,1432)]]
    import mathutils.geometry as mg
    B=bvh([ct])
    for P in C_:
        cx_=sum(a for a,_ in P)/len(P);cy_=sum(b for _,b in P)/len(P);P=[(cx_+(a-cx_)*.86,cy_+(b-cy_)*.90) for a,b in P]
        t=mg.tessellate_polygon([[V((a,b,0)) for a,b in P]]);vs=[];fs=[]
        for tr in t:   # 布のしわに沿うように細かく
            A=[V((*P[i],0)) for i in tr];n=6
            for i in range(n):
                for j in range(n-i):
                    g_=lambda a,b:A[0]+(A[1]-A[0])*a/n+(A[2]-A[0])*b/n
                    for T3 in(((i,j),(i+1,j),(i,j+1)),((i+1,j),(i+1,j+1),(i,j+1)) if i+j<n-1 else None):
                        if not T3:continue
                        k=len(vs)
                        for a,b in T3:
                            p=g_(a,b);h=B.ray_cast(q(p.x,-900,p.y),V(F));vs.append((h[0] or q(p.x,150,p.y))+V((0,-.006,0)))
                        fs.append((k,k+1,k+2))
        kd={};ix=[];nv=[]
        for v in vs:
            ky=(round(v.x,4),round(v.z,4))
            if ky not in kd:kd[ky]=len(nv);nv.append(v)
            ix.append(kd[ky])
        vs=nv;fs=[tuple(ix[i] for i in f) for f in fs];fs=[f for f in fs if len(set(f))==3]
        mesh(vs,fs,'tan',out=lambda p:V((0,-1,0)),bev=0,smooth=70)
def build():chest();exhaust();cargo();canopy();pilot();waist()
