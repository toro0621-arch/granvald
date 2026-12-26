"""腕・手・剣・盾：腕の資料の3倍 px から（右腕で作り、左はうら返す）。u=外へ、x=横の図（左が前）、y=高さ"""
from lib import *
import tone,hand as HN
from body import bolt,trim,np_plane,SH
SA=.00170
F=(0,1,0);BK=(0,-1,0);RS=(1,0,0);LS=(-1,0,0)
q=lambda u,x,y:V((-u*SA,(x-360)*SA,(425-y)*SA))
inv=lambda p:((90+(525+p.x/SA)/3,70+(425-p.z/SA)/3),(700+(360+p.y/SA)/3,60+(445-p.z/SA)/3),(90+(1050-p.x/SA)/3,70+(425-p.z/SA)/3))
H=lambda L,m='yel',**k:hull([q(*p) for p in L],m,**k)
def riv(o,L,ray,r=.020,m='rivet'):
    for p in L:rivet(o,q(*p),ray,r,m)
# ---- 肩：かまぼこ形で、外がわが丸い
CU,CX_,CY=70,360,400
def surf(a,t,g=0):
    """a=まわりの角度（0=外 90=前 -90=後）t=0 頂上〜1 ふち"""
    pass
HEM=lambda u:532-max(0,u-140)*.215-max(0,95-u)*1.0
def outl(u):
    """u の位置での、上のふくらみの高さと前後の幅"""
    k=min(1,max(0,(u-150)/292));return 296*(1-k**2.5)**.5 if k<1 else 0,250*(1-k**2.9)**.5 if k<1 else 0
def dpt(ph,y_or_s,u,g=0):pass
def shoulder(bx_):
    U=[24,40,70,110,150,190,225,255,285,312,336,358,378,396,411,423,431,436,439.5,441.5]
    M_=40
    def sec(u,g=0,hem=None,m=M_):
        """u の断面：前のすそ→上→後ろのすそ"""
        h,w=outl(u);w=max(w,1);h=max(h,1);hy=(HEM(u) if hem is None else hem);P=[]
        for i in range(7):P.append((CX_-(w+g),hy+(CY-hy)*i/7))
        for i in range(m+1):a=math.pi*i/m;P.append((CX_-(w+g)*math.cos(a),CY-(h+g)*math.sin(a)))
        for i in range(1,8):P.append((CX_+(w+g),CY+(hy-CY)*i/7))
        return P
    R=[[q(u,x,y) for x,y in sec(u)] for u in U];n=len(R[0]);vs=[p for r in R for p in r];fs=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(U)-1) for j in range(n-1)]
    last=(len(U)-1)*n;fs.append(tuple(last+j for j in range(n)))
    c=q(100,360,420);d=mesh(vs,fs,'yel',out=lambda p:p-c,solid=.022,bev=0,smooth=50,even=False)
    # 内がわの金のふち（アーチ）
    def arch(u0,u1,g0,g1,m):
        A=[]
        for (x0,y0),(x1,y1),(x2,y2),(x3,y3) in zip(sec(u0,g0),sec(u1,g0),sec(u1,g1),sec(u0,g1)):A.append([q(u0,x0,y0),q(u1,x1,y1),q(u1,x2,y2),q(u0,x3,y3)])
        return loft(A,m,bev=.007,ang=30,smooth=40)
    ar=arch(20,80,12,-10,'gold')
    # すその金のふち
    E=[]
    k=[95,140,200,260,310,350,385,412,430,438]
    side=lambda s,g:[(u,CX_+s*(outl(u)[1]+g)) for u in k]
    path=[(u,x) for u,x in side(-1,0)]+[(441.5,CX_-40),(442,CX_),(441.5,CX_+40)]+[(u,x) for u,x in side(1,0)[::-1]]
    P0=[V((u,x,0)) for u,x in path];rs=[]
    for i,p in enumerate(P0):
        t=(P0[min(len(P0)-1,i+1)]-P0[max(0,i-1)]).normalized();nn=V((t.y,-t.x,0));nn=nn if nn.dot(p-V((60,360,0)))>0 else -nn
        if i in(0,len(P0)-1):nn=V((0,-1 if i==0 else 1,0))
        hy=HEM(p.x);f=lambda g,dy:q(p.x+nn.x*g,p.y+nn.y*g,hy+dy);rs.append([f(-9,-50),f(8,-52),f(17,-6),f(22,4),f(12,10),f(-9,8)])
    rm=loft(rs,'gold',bev=.006,ang=28,smooth=40)
    # 前・後ろの、ななめの角
    for s in(-1,1):
        x0=CX_+s*250;P=[(24,HEM(24)-60),(24,HEM(24)+6),(96,HEM(96)+8),(150,HEM(140)+10),(150,HEM(140)-50),(112,HEM(110)-52),(80,HEM(80)-60)];hull([q(u,x0+s*h,y) for u,y in((22,HEM(22)-40),(22,HEM(22)+6),(97,HEM(95)+9),(140,540),(140,490),(80,430)) for h in(-10,17)],'gold',bev=.007)
        n=V((0,s,0));p=q(152,x0,432);bolt(p+n*(.004),n,.050,'gold')
        ray=(0,-s,0);riv([d],[(118,0,250),(338,0,402),(400,0,385)],ray,.022);riv([ar],[(76,0,250)],ray,.020)
        line([d],[q(u,0,y) for u,y in((100,214),(160,205),(200,205),(240,222),(268,290),(290,400),(300,440))],ray,.009) if bx_ or s>0 else None;line([d],[q(u,0,y) for u,y in((240,222),(290,172))],ray,.022) if bx_ or s>0 else None
    riv([d],[(900,x,y) for x,y in((205,415),(360,388),(515,412))],RS,.022)
    for a in(35,62,90,118,145):aa=math.radians(a);p=q(50,CX_-262*math.cos(aa),CY-308*math.sin(aa));dd=V((0,-math.cos(aa),math.sin(aa)));lathe(p-dd*.01,p+dd*.014,[(0,.020),(.6,.020),(1,.013)],'rivet',n=12,bev=0)
    if bx_:
        # 四角い筒と、そのささえ
        w=72;A=[];pr=[(268,118),(300,112),(330,130),(368,182),(402,252),(424,310)]
        top=lambda u:CY-outl(u)[0]
        for u in(262,285,308,330,350,368,384,398,410,420,428):
            du=6;t=V((du*2,top(u+du)-top(u-du),0)).normalized();nn=V((-t.y,t.x,0));nn=-nn if nn.y>0 else nn;nn=nn if nn.x>0 else -nn
            sag=CY-outl(u)[0]*math.sqrt(max(0,1-(w/max(w+1,outl(u)[1]))**2))       # 帯の両はじは面の丸みでさがるので、そこまで足をのばす
            v=66;A.append([q(u-10,CX_-v,sag+45),q(u+nn.x*15,CX_-v,top(u)+nn.y*15),q(u+nn.x*15,CX_+v,top(u)+nn.y*15),q(u-10,CX_+v,sag+45)])
        loft(A,'yel',bev=.006,ang=25)
        H([(u,CX_+s*w,y) for s in(-1,1) for u,y in((250,150),(276,80),(286,66),(316,64),(330,84),(352,160),(330,190))],'yel',bev=.009)
        bx=[(400,150),(446,148),(456,160),(420,290),(404,300),(340,176),(380,270)];b=H([(u,CX_+s*w,y) for s in(-1,1) for u,y in bx],'yel',bev=.010)
        for s in(-1,1):p=q(296,CX_+s*w,98);lathe(p-V((0,s*.01,0)),p+V((0,s*.014,0)),[(0,.022),(.6,.022),(1,.014)],'rivet',n=12,bev=0)
        P=[q(457-(y-160)*.275,x,y) for x,y in((306,182),(414,182),(414,276),(306,276))];n=(P[1]-P[0]).cross(P[3]-P[0]).normalized();n=n if n.x<0 else -n;hull([p+n*h for p in P for h in(-.05,.003)],'dark',bev=0)
        sweep([p+n*.002 for p in P],[n]*4,.030,.016,'yel',closed=True,bev=.003)
    else:
        from kzeagle import eagle
        T=bvh([d])
        def pt(u,v,h):
            r=T.ray_cast(q(246-u/SA,-2000,302-v/SA),V(F));n=r[1] if r[1].y<0 else -r[1];return r[0]+n*h
        eagle(pt,.40)
    # 肩の軸：円い板と、つなぎ
    lathe(q(-12,360,425),q(24,360,425),[(0,150*SA),(.1,156*SA),(.9,156*SA),(1,150*SA)],'met',n=64,bev=0,smooth=30);lathe(q(20,360,425),q(64,360,425),[(0,122*SA),(.5,122*SA),(.5,96*SA),(1,96*SA)],'met2',n=48,bev=0,smooth=30)
    for i in range(10):a=TAU*i/10;p=q(42,360+math.cos(a)*106,425+math.sin(a)*106);box(p,(.055,.030,.030),'met',bev=.004)
    lathe(q(-46,360,425),q(-8,360,425),[(0,84*SA),(1,88*SA)],'met2',n=40,bev=0)
    H([(u,x,y) for u in(60,300) for x,y in((250,330),(470,330),(250,500),(470,500))],'met2',bev=.012)
def upper():
    # 二の腕
    H([(u,x,y) for u,x,y in((80,232,505),(330,232,505),(80,498,505),(330,498,505),(86,250,560),(322,250,565),(86,488,560),(322,488,565))],'met2',bev=.012)
    T=H([(90,268,552),(300,268,535),(322,300,535),(322,470,535),(88,300,555),(88,470,555),(140,276,748),(160,300,790),(330,276,700),(345,300,742),(342,440,748),(142,440,786),(140,420,790),(332,268,700),(136,268,700)],'met',bev=.012,seg=3)
    riv(T,[(130,0,585),(240,0,562),(150,0,682),(262,0,660)],F,.020);line(T,[q(900,x,y) for x,y in((372,540),(372,580),(384,592),(406,592),(418,580),(418,540))],RS,.008);riv(T,[(900,292,672)],RS,.014)
    for a in(150,292):H([(a+b,x,y) for b in(-18,34) for x,y in((440,540),(500,540),(512,690),(466,760),(440,780))],'met',bev=.008)
    for a in(190,262):a_=q(a,500,540);b=q(a+14,502,690);lathe(a_,b,[(0,27*SA),(.12,29*SA),(.15,24*SA),(.72,24*SA),(.73,28*SA),(.80,28*SA),(.82,25*SA),(1,26*SA)],'met',n=26,bev=0,smooth=32);lathe(b,q(a+20,500,800),[(0,12*SA),(1,12*SA)],'steel',n=18,bev=0);lathe(a_.lerp(b,.86),a_.lerp(b,.96),[(0,27*SA),(1,27*SA)],'pouch',n=26,bev=0)
    # ひじ：両わきの丸い軸と、まん中の金具
    EB=(425,828)
    for u0,u1,g in((318,414,1),(196,112,-1)):
        s=1 if u1>u0 else -1;L=abs(u1-u0);lathe(q(u0,*EB),q(u1,EB[0],EB[1]+(-12 if g>0 else 12)),[(0,64*SA),(.02,78*SA),(.30,80*SA),(.32,74*SA),(.38,74*SA),(.40,82*SA),(.80,82*SA),(.94,74*SA),(1,66*SA),(1,58*SA),(.94,56*SA)],'met',n=56,bev=0,smooth=30)
        a=q(u1-s*7,EB[0],EB[1]+(-11 if g>0 else 11));n=V((-s,0,0));lathe(a-n*.01,a+n*.010,[(0,58*SA),(.6,58*SA),(1,54*SA)],'gold',n=48,bev=0);lathe(a+n*.004,a+n*.016,[(0,44*SA),(1,42*SA)],'pouch',n=40,bev=0);d=V((0,.72,.70))*38*SA;sweep([a+n*.016-d,a+n*.016+d],[n]*2,.018,.003,'dark',bev=0)
    lathe(q(190,*EB),q(324,*EB),[(0,52*SA),(1,52*SA)],'met2',n=36,bev=0)
    for u in(206,300):H([(u+b,x,y) for b in(-11,11) for x,y in((352,745),(400,735),(352,880),(330,930),(400,930),(430,830))],'met',bev=.006)
    H([(u,x,y) for u in(222,284) for x,y in((340,738),(400,738),(340,770),(400,770))],'met',bev=.006);H([(u,x,y) for u in(234,272) for x,y in((336,760),(380,760),(336,800),(380,800))],'met',bev=.005)
    for y in(850,900):lathe(q(222,352,y),q(284,352,y),[(0,22*SA),(1,22*SA)],'met',n=24,bev=0)
def fore():
    """ひじの先"""
    PF=cr([(880,276,400,136,100),(940,278,404,142,122),(1000,284,406,143,130),(1060,292,404,132,126),(1120,300,394,120,118),(1200,308,378,110,108),(1240,312,370,108,106)])
    top=cr([(-180,930),(-130,935),(-100,935),(-70,935),(-35,955),(-18,958),(14,952),(32,900),(48,872),(70,888),(90,916),(112,900),(135,905),(180,930)])
    # 0=前 90=外
    th=shell(q,PF,lambda a:top(math.degrees((a+math.pi)%TAU-math.pi))[0],lambda a:1226,'yel',n=88,rows=20,e=2.35,solid=.020,bev=0)
    H([(u,x,y) for u in(190,375) for x,y in((320,900),(480,900),(320,1200),(470,1200))],'met2',bev=0)
    # ふちの帯・重なった板の線
    L=lambda P,ray,w=.010:line(th,[q(*p) for p in P],ray,w)
    L([(415,0,1092),(398,0,1060),(355,0,1012),(320,0,1004),(200,0,1012),(176,0,1040),(160,0,1078)],F,.012);L([(328,0,1008),(342,0,1206)],F,.012)
    L([(900,280,1010),(900,310,1040),(900,345,1090),(900,440,1126),(900,520,1050)],RS,.010);L([(900,440,1126),(900,425,1210)],RS,.009)
    L([(406,0,1090),(330,0,1050),(300,0,1054),(180,0,1054),(150,0,1090)],BK,.012);L([(332,0,1060),(322,0,1210)],BK,.010);L([(196,0,1060),(208,0,1210)],BK,.010)
    riv(th,[(372,0,905),(292,0,968),(206,0,985),(363,0,1055),(378,0,1182),(322,0,1184),(248,0,1194)],F,.020);riv(th,[(900,340,922),(900,484,940),(900,314,1076),(900,302,1190)],RS,.020);riv(th,[(300,0,1078),(218,0,1068),(290,0,1212),(222,0,1204)],BK,.020)
    # ひじ当て
    g_=[(66,526,772),(66,596,752),(112,616,880),(112,520,900),(78,604,985),(80,556,1034),(74,500,900),(70,520,830),(60,588,1010),(100,530,980)];c=272
    eb=H([(c+s*u,x,y) for s in(-1,1) for u,x,y in g_],'yel',bev=.012,seg=3);riv(eb,[(c+s*42,0,784) for s in(-1,1)]+[(c+s*40,0,985) for s in(-1,1)],BK,.022)
    H([(c+s*50,x,y) for s in(-1,1) for x,y in((450,800),(560,790),(450,1000),(560,980))],'met2',bev=.01)
    # 金の輪
    a,b=q(318,363,1212),q(323,350,1346);ld=(b-a).normalized();rr=lambda t,k:[a.lerp(b,t)+V((ru*spw(math.sin(TAU*i/72),2.25)*SA,rx*spw(math.cos(TAU*i/72),2.25)*SA,0)) for i in range(72) for ru,rx in((126*k,124*k),)]
    bn=loft([rr(0,.93),rr(.03,.99),rr(.12,1),rr(.90,1),rr(.97,.985),rr(1,.93),rr(1,.82),rr(.75,.80)],'gold',bev=0,smooth=32)
    for i in range(12):aa=TAU*(i+.5)/12;p=a.lerp(b,.34);dd=V((math.sin(aa),math.cos(aa),0));h=bvh(bn).ray_cast(p+dd*2,-dd)[0];lathe(h-dd*.005,h+dd*.014,[(0,.021),(.6,.021),(1,.013)],'rivet',n=12,bev=0)
    lathe(a.lerp(b,.8),a.lerp(b,1.12),[(0,104*SA),(.8,104*SA),(.82,92*SA),(1,90*SA)],'met2',n=44,bev=0,smooth=32)
WR=q(326,343,1400);EL=q(262,425,828)
PS=q(200,360,430);SPR=M.Translation(PS)@M.Rotation(math.radians(6.5),4,'Y')@M.Translation(-PS);qr=lambda *a:SPR@q(*a)      # 腕を少し外へひらく（全身の絵）
WR=qr(326,343,1400);EL=qr(262,425,828)
def armor(side,box):
    n=len(PARTS);BONE[0]='arm_R';shoulder(box);k=len(PARTS);upper();m=len(PARTS);BONE[0]='fore_R';fore();tone.paint(PARTS[n:],'arm',inv)
    for p in PARTS[k:]:p.data.transform(SPR)
    if side=='L':
        o=PARTS[n:];mirror(o);[D.objects.remove(p) for p in o];del PARTS[n:n+len(o)]
    s=V((-.655 if side=='R' else .655,SH.y,SH.z))
    for p in PARTS[n:]:p.data.transform(M.Translation(s))
    return s
mir=lambda v:V((-v.x,v.y,v.z))
PV={}
# ---- 剣（右手）
SW=V((.27,-.76,-.59)).normalized();SB=3.30/1493      # 剣の拡大 px（全長1493）
def sword(G):
    """G=にぎる所。刃先は SW の向き。u=つばの横、h=厚み"""
    BONE[0]='sword';n0=len(PARTS);W=SW;X=W.cross(V((0,0,1))).normalized();Y=W.cross(X).normalized();CX2,CYg=264,262
    P=lambda x,y,h=0:G+(Y*(x-CX2)+W*(y-CYg)+X*h)*SB
    # 刀身：ひし形の断面、まん中にみぞ
    hw=cr([(466,44),(486,46),(500,58),(620,56),(900,51),(1200,46),(1340,43),(1400,36),(1470,19),(1532,1.5)]);ys=[466,486,500,560,640,720,800,900,1000,1100,1200,1280,1340,1370,1400,1430,1460,1490,1515,1532]
    R=[]
    for y in ys:
        w=hw(y)[0];t=11*min(1,(1545-y)/190);f=max(0,min(1,(1352-y)/60));iw=min(13,w*.5);R.append([P(CX2-w,y,0),P(CX2-iw,y,t),P(CX2-iw*.55,y,t-5*f*min(1,t/11)),P(CX2+iw*.55,y,t-5*f*min(1,t/11)),P(CX2+iw,y,t),P(CX2+w,y,0),P(CX2+iw,y,-t),P(CX2+iw*.55,y,-t+0),P(CX2-iw*.55,y,-t),P(CX2-iw,y,-t)])
    loft(R,'steel',bev=.002,ang=20,smooth=16)
    # 裏の、みぞの板とびょう
    hull([P(CX2+a,y,h) for h in(-9,-15) for a,y in((-19,466),(19,466),(19,755),(0,790),(-19,755))],'met',bev=.004)
    for y in(495,740):p=P(CX2,y,-14);lathe(p,p-X*.012,[(0,.018),(.6,.018),(1,.011)],'pipe',n=12,bev=0)
    for g in(-1,1):
        for y in(524,608,740):p=P(CX2+g*35,y,-3);lathe(p,p-X*.014,[(0,.016),(.6,.016),(1,.010)],'met',n=12,bev=0)
    # つば
    O=[(-184,444),(-162,414),(-120,420),(-40,422),(40,422),(120,420),(162,414),(184,444),(158,472),(128,452),(70,446),(34,460),(0,474),(-34,460),(-70,446),(-128,452),(-158,472)]
    plate([P(CX2+a,y,16) for a,y in O],-X*32*SB,'gold',bev=.007,ang=25,seg=2)
    hull([P(CX2+a,y,h) for h,k in((17,1),(23,.6)) for a,y in((-32*k,456),(32*k,456),(20*k,500),(0,546),(-20*k,500))],'gold',bev=.004)
    for s in(-1,1):
        for a,r in((-157,.030),(157,.030),(0,.045)):p=P(CX2+a,443 if a else 438,s*16);lathe(p-X*s*.005,p+X*s*(.030 if a==0 else .016),[(0,r),(.55,r),(.7,r*.72),(1,r*.5)],'gold',n=20,bev=0)
    # 柄：革巻き・柄頭
    a,b=P(CX2,410),P(CX2,140);lathe(P(CX2,424),P(CX2,392),[(0,36*SB),(.6,36*SB),(1,32*SB)],'gold',n=28,bev=0);N=60;R=[]
    for i in range(N+1):
        t=i/N;r=31-7*t;R.append([a+(b-a)*t+(Y*math.cos(p)+X*math.sin(p)*.86)*(r+3.2*((t*10+p/TAU)%1))*SB for p in [TAU*j/28 for j in range(28)]])
    loft(R,'wrap',bev=0,smooth=28);lathe(P(CX2,150),P(CX2,128),[(0,26*SB),(1,26*SB)],'gold',n=28,bev=0);c=P(CX2,88);lathe(c-X*25*SB,c+X*25*SB,[(0,20*SB),(.02,24*SB),(.08,24*SB),(.10,32*SB),(.22,37*SB),(.32,44*SB),(.68,44*SB),(.78,37*SB),(.90,32*SB),(.92,24*SB),(.98,24*SB),(1,20*SB)],'gold',n=48,bev=0,smooth=30)
# ---- 盾（左の前腕）。ox=拡大 px の横、oy=高さ
SS=3.25/1290
def shield(Wd,BW,Gd,fd):
    """Wd=手首 BW=前腕の太さの中心 Gd=にぎる所 fd=前腕の向き"""
    BONE[0]='shield';n0=len(PARTS);n=V((.955,-.27,.06)).normalized();up=V((0,0,1));up=(up-n*up.dot(n)).normalized();r=up.cross(n).normalized()   # r=表から見て右…裏返しに注意
    r=n.cross(up) if n.cross(up).y>0 else -n.cross(up)            # r＝後ろ向き
    CX3,CY3=418,560;off=.33;O=BW+n*off;O=O+up*.10
    # 表から見た右は、+y（後ろ）側
    P=lambda x,y,h=0:O+(r*(x-CX3)-up*(y-CY3))*SS+n*(h*SS-(((x-CX3)/350)**2*.085+((y-CY3)/780)**2*.10))
    out=[(418,50),(500,78),(590,118),(680,165),(768,212),(768,330),(756,480),(742,600),(722,720),(690,840),(645,960),(590,1080),(520,1210),(460,1300),(418,1342)];out=out+[(836-x,y) for x,y in out[-2:0:-1]]
    k=lambda P_,w:[(CX3+(x-CX3)*w,CY3+(y-CY3)*w) for x,y in P_]
    def inset(d):
        N=len(out);o=[]
        for i in range(N):
            a=V((*out[i-1],0));b=V((*out[i],0));c=V((*out[(i+1)%N],0));e1=(b-a).normalized();e2=(c-b).normalized();s1=V((-e1.y,e1.x,0));s2=V((-e2.y,e2.x,0));s=(s1+s2).normalized();o.append(tuple((b+s*d/max(.5,s.dot(s1))).xy))
        return o
    I=inset(50)
    # 面：まん中のりょう線で折れる。格子にして曲げる
    def face(poly,h,m,flip,sub=16):
        rows=[];ys=sorted({round(y) for _,y in poly});y0,y1=min(ys),max(ys);Y_=[y0+(y1-y0)*i/40 for i in range(41)]
        half=sorted([(y,x) for x,y in poly if x>=CX3-1])
        def wd(y):
            for (a,xa),(b,xb) in zip(half,half[1:]):
                if a<=y<=b:return xa+(xb-xa)*(y-a)/max(1e-6,b-a)-CX3
            return 0
        vs=[];
        for y in Y_:
            w=max(.5,wd(min(y1-.5,max(y0+.5,y))))
            for j in range(-6,7):vs.append(P(CX3+w*j/6,y,h))
        return mesh(vs,[(i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j) for i in range(40) for j in range(12)],m,out=lambda p:n*flip,bev=0,smooth=12 if flip>0 else 30)
    fr=face(I,20,'yel',1);bk=face(I,-8,'met',-1)
    # 金のふち
    N=len(out);R=[]
    I2=inset(56)
    for (x,y),(a,b) in zip(out,I2):
        ex,ey=x+(a-x)*.10,y+(b-y)*.10;R.append([P(x,y,-10),P(x,y,18),P(ex,ey,32),P(a,b,32),P(a,b,16),P(a,b,-6),P(a,b,-22),P(ex,ey,-22)])
    vs=[p for q_ in R for p in q_];m_=8;rim=mesh(vs,[(i*m_+j,i*m_+(j+1)%m_,((i+1)%N)*m_+(j+1)%m_,((i+1)%N)*m_+j) for i in range(N) for j in range(m_)],'gold',bev=.007,ang=30,smooth=30)
    RV=[(418,78),(246,140),(590,140),(95,230),(740,230),(97,405),(737,405),(108,560),(726,560),(124,720),(708,720),(168,905),(668,900),(216,1036),(620,1036),(268,1124),(576,1120),(418,1303)]
    for x,y in RV:rivet([rim],P(x,y,400),-n,.030);rivet([rim],P(x,y,-400),n,.022)
    for x,y in((418,140),(264,192),(568,192),(142,258),(692,258),(144,406),(687,406),(155,553),(678,553),(175,720),(660,720),(213,899),(622,899),(308,1108),(528,1106)):rivet([fr],P(x,y,400),-n,.034)
    # 城の紋章
    CS=[[(276,366),(330,366),(330,412),(384,412),(384,362),(374,362),(374,332),(462,332),(462,362),(452,362),(452,412),(504,412),(504,366),(560,366),(560,470),(280,470)],[(316,484),(524,484),(516,510),(526,688),(550,694),(550,716),(582,720),(582,784),(448,784),(446,745),(436,718),(418,702),(400,718),(388,745),(386,784),(254,784),(254,720),(286,716),(286,694),(308,688),(322,510)]]
    import mathutils.geometry as mg
    T=bvh([fr])
    def emb(poly,m,h):
        # 細かく分けて、面にそわせる
        p2=[V((x,y,0)) for x,y in poly];t=mg.tessellate_polygon([p2]);bm=bmesh.new();vv=[bm.verts.new(p) for p in p2]
        for q_ in t:
            try:bm.faces.new([vv[i] for i in q_])
            except ValueError:pass
        for c in((CX3,'x'),):bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(CX3,0,0),plane_no=(1,0,0))
        for x in range(300,560,40):bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(x,0,0),plane_no=(1,0,0))
        for y in range(360,790,60):bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,y,0),plane_no=(0,1,0))
        bm.verts.ensure_lookup_table();[setattr(v,'index',i) for i,v in enumerate(bm.verts)]
        vs=[]
        for v in bm.verts:hh=T.ray_cast(P(v.co.x,v.co.y,400),-n);vs.append((hh[0] if hh[0] else P(v.co.x,v.co.y,20))+n*h)
        fs=[tuple(v.index for v in f.verts) for f in bm.faces];bm.free();return mesh(vs,fs,m,out=lambda p:n,bev=0,smooth=60)
    for e in CS:emb(e,'redp',.0045)
    emb([(396,592),(396,560),(402,544),(418,535),(434,544),(440,560),(440,592)],'yel',.0075)
    # 裏の鉄の帯。裏から見た x はうら返し
    bx=lambda x:836-(x-872);B_=lambda x,y,h=0:P(bx(x),y,-8-h)
    def strap(pts,w=.085,t=.030):return sweep([B_(*p) for p in pts],[-n]*len(pts),w,t,'met',bev=.005,inset=.012)
    for L in([(1160,190),(1160,380),(1160,700),(1160,975)],[(1418,190),(1418,380),(1418,700),(1418,975)],[(1160,388),(1418,388)],[(1022,718),(1160,718),(1418,718),(1552,718)],[(1160,978),(1418,978)],[(1012,260),(1160,386)],[(1566,260),(1418,386)],[(1122,1032),(1160,978)],[(1456,1032),(1418,978)]):strap(L)
    for x,y in((1160,388),(1418,388),(1160,718),(1418,718)):c=B_(x,y,16);hull([c+(r*a+up*b)*SS-n*h*SS for h in(-14,8) for a,b in((-30,-20),(-20,-30),(20,-30),(30,-20),(30,20),(20,30),(-20,30),(-30,20))],'met',bev=.006);bolt(B_(x,y,23),-n,.040,'pipe')
    for x,y in((1155,188),(1418,188),(1012,262),(1565,262),(1024,720),(1552,720),(1122,1032),(1454,1032),(1290,136),(1288,1238),(1160,978),(1418,978)):p=B_(x,y,0);lathe(p,p-n*.040,[(0,.056),(.8,.056),(1,.046)],'met',n=20,bev=0);bolt(p-n*.040,-n,.026,'pipe')
    # 剣をとめる金具（たたんだ形）
    L_=[B_(1418+a,y,h) for a,y,h in((-14,432,22),(56,432,30),(66,442,32),(66,574,32),(50,588,32),(24,588,26))];tubel(L_,.020,'pipe',n=10,closed=False);hull([B_(1418+a,y,h) for h in(8,28) for a in(-16,16) for y in(424,606)],'met',bev=.006)
    # 前腕をはさむ輪と、にぎり
    d=fd.normalized();c=BW;w1=(n-d*n.dot(d)).normalized();w2=d.cross(w1);R=[]
    ra=.234
    for i in range(49):
        a=TAU*i/48;e=w1*math.cos(a)+w2*math.sin(a);R.append([c+e*(ra+dr)+d*dz for dr,dz in((-.012,-.06),(.028,-.06),(.028,.06),(-.012,.06))])
    loft(R,'met',bev=.005,ang=30,cap=False,smooth=40)
    for g in(-1,1):   # 盾へとめる足
        hull([c+w2*g*b+w1*a+d*z for z in(-.075,.075) for a,b in((.10,.224),(.10,.302),(.25,.224),(.25,.302))]+[c+w2*g*b+w1*.27+d*z for z in(-.075,.075) for b in(.24,.40)],'met',bev=.008)
        Tb=bvh([bk]);bp=c+w2*g*.355;h=Tb.ray_cast(bp-n*.5,n);hd=h[0] if h[0] else bp+n*.3;hull([p+w2*g*b+d*z for p in(c+w2*g*.32+w1*.26,hd-w2*g*.035+n*.01) for b in(-.045,.075) for z in(-.085,.085)],'gold',bev=.008);bolt(c+w2*g*.372+w1*.262,-w1,.030,'pipe')
    m=c-w1*(ra+.030);hull([m+w2*a+d*z+w1*h for a in(-.055,.055) for z in(-.072,.072) for h in(-.022,.03)],'met',bev=.006);[lathe(m-w1*.022+w2*a-d*.074,m-w1*.022+w2*a+d*.074,[(0,.018),(1,.018)],'pipe',n=14,bev=0) for a in(-.034,.034)]
    g_=Gd;ax=r*1.0;ax=(ax-n*ax.dot(n)).normalized();L=.235;lathe(g_-ax*L,g_+ax*L,[(0,.052),(.02,.052)]+[(.02+.96*i/40,.050+.004*(i%2)) for i in range(41)]+[(1,.052)],'wrap',n=22,bev=0,smooth=40)
    for s in(-1,1):
        e=g_+ax*s*L;lathe(e-ax*s*.02,e+ax*s*.075,[(0,.064),(.85,.064),(1,.056)],'gold',n=26,bev=0);h=Tb.ray_cast(e+ax*s*.04-n*.05,n);hd=h[0] if h[0] else e+n*.3;c2=e+ax*s*.035
        hull([c2+up*b+ax*a for a in(-.032,.032) for b in(-.050,.050)]+[hd+n*.01+up*b+ax*s*a for a in(-.02,.10) for b in(-.060,.060)],'gold',bev=.008)
    tone.paint(PARTS[n0:],'weapon',lambda p:((40+660,300),(980,300),(980,300))) if 0 else None
def build():
    # 右腕：鷲の肩、剣
    s=armor('R',False);w=s+WR;ud=(WR-qr(318,363,1212)).normalized();W=(SW+ud*-.0).normalized()
    U=V((-.10,.06,-1)).normalized();U=(U-SW*U.dot(SW)).normalized();a=math.radians(13);Wh=(SW*math.cos(a)-U*math.sin(a)).normalized();Uh=(U*math.cos(a)+SW*math.sin(a)).normalized();Bk=V((-1,-.18,0))
    # 手首の位置から、にぎる所をもとめる
    Uo=(Uh-Wh*Uh.dot(Wh)).normalized();Bo=(Bk-Wh*Bk.dot(Wh)-Uo*Bk.dot(Uo)).normalized();G=w+(Uo*(80+6)-Bo*62)*HN.HS;HN.hand(G,Wh,Uo,Bk,'grip','hand_R',axis=(80,-62));lathe(s+qr(323,350,1346),w+Uo*8*HN.HS,[(0,60*SA),(1,56*SA)],'met2',n=26,bev=0)
    PV['arm_R']=s;PV['fore_R']=s+EL;PV['hand_R']=w;PV['sword']=G;sword(G)
    # 左腕：四角い筒の肩、盾
    s=armor('L',True);w=s+mir(WR);U=V((.05,-.03,-1)).normalized();W=V((-.0,-1,.0));Bk=V((1,0,0));Uo=(U-W*U.dot(W)).normalized();Bo=(Bk-W*Bk.dot(W)-Uo*Bk.dot(Uo)).normalized();G=w+(Uo*86-Bo*62)*HN.HS;n=V((.955,-.27,.06)).normalized()
    W=V((-n.y*-1 if 0 else -.27,-.955,0)).normalized();Bk=V((.955,-.27,0));Uo=(U-W*U.dot(W)).normalized();Bo=(Bk-W*Bk.dot(W)-Uo*Bk.dot(Uo)).normalized();G=w+(Uo*86-Bo*62)*HN.HS
    HN.hand(G,W,Uo,Bk,'grip','hand_L',axis=(80,-62));lathe(s+mir(qr(323,350,1346)),w+Uo*8*HN.HS,[(0,60*SA),(1,56*SA)],'met2',n=26,bev=0)
    a,b=mir(qr(306,382,1150)),mir(qr(318,363,1212));fd=(mir(qr(314,370,1212))-mir(qr(292,404,1060))).normalized();shield(w,s+mir(qr(304,388,1150)),G,fd)
    PV['arm_L']=s;PV['fore_L']=s+mir(EL);PV['hand_L']=w;PV['shield']=s+mir(qr(304,388,1150))
