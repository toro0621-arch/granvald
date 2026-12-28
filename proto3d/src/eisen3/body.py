"""胴・背中・腰：胴体の資料の px（全身の資料と同じ大きさ）"""
from lib import *
import tone
inv=lambda p:((217+p.x/FS,G0Y-p.z/FS),(520-p.y/FS,G0Y-p.z/FS),(853-p.x/FS,G0Y-p.z/FS))
sy=lambda L,m='yel',**k:hull([Q(g*u,x,y) for g in(-1,1) for u,x,y in L],m,**k)
one=lambda g,L,m='yel',**k:hull([Q(g*u,x,y) for u,x,y in L],m,**k)
def lat(g,c,prof,m,n=56,smooth=32):
    """機体の横向きの軸。prof=[(u,半径px)…]"""
    us=[u for u,_ in prof];lo,hi=min(us),max(us);return lathe(Q(g*lo,*c),Q(g*hi,*c),[((u-lo)/(hi-lo),r*FS) for u,r in prof],m,n=n,bev=0,smooth=smooth)
SH=(520,264)
def chest():
    BONE[0]='body';n0=len(PARTS)
    core=sy([(33,584,241),(33,608,272),(33,599,311),(20,584,241),(56,566,229),(61,572,252),(62,574,283),(58,566,309),(50,500,214),(56,484,226),(61,478,250),(61,478,290),(57,484,314),(40,545,219)],'yel',bev=.016,seg=3)
    sy([(50,490,300),(50,560,300),(42,500,322),(42,572,322)],'met',bev=.014,seg=3)
    # えり
    LT=lambda k,dy,dw=0:[Q((37+dw)*k*math.sin(a),541+(41+dw)*k*math.cos(a),203+(541+41*math.cos(a)-500)*.355+dy) for a in [TAU*i/56 for i in range(56)]]
    co=loft([LT(1,17,3),LT(1,10,1),LT(1,1,0),LT(.98,0),LT(.91,0),LT(.88,3),LT(.86,20)],'yel',cap=False,bev=.004,ang=30,smooth=36);loft([LT(.875,7),LT(.875,22)],'inner',bev=0)
    P=LT(1,16.5,3);sweep(P,[(p-Q(0,541,230)).normalized() for p in P],.030,.012,'yel2',closed=True,bev=.002)
    riv(co,[Q(u,900,y) for u,y in((0,238),(-18,236),(18,236))],F,.019);riv(co,[Q(g*900,x,y) for g in(-1,1) for x,y in((556,229),(528,219))],RS,.016) if 0 else None
    for g in(-1,1):
        r=(-g,0,0);riv(co,[Q(g*900,x,y) for x,y in((560,230),(532,221),(510,213))],r,.016)
        b=draw([core],[Q(g*31,900,y) for y in(243,258,272,285,300,311)],F,.090,.013,'gold',bev=.004);riv(b,[Q(g*31,900,y) for y in(247,263,277,303)],F,.0165)
        line(core,[Q(g*60,900,y) for y in(250,300)],F,.007) if 0 else None
        # 横の大きな受け
        lat(g,SH,[(55,45),(63,45),(64.5,44),(64.5,41.5),(55,41)],'pipe',72);lat(g,SH,[(56,41),(61,41)],'dark',48);lat(g,SH,[(56,39),(65,39),(66.5,37.5),(66.5,33),(58,32.5)],'met',64);lat(g,SH,[(56,28),(68,28),(70,26),(70,22),(60,21)],'yel2',64)
        line(core,[Q(g*900,520,y) for y in(309,313,318)],r,.008) if 0 else None
        # 腕のつけ根の箱
        o=one(g,[(66,500,246),(66,540,246),(66,496,262),(66,544,262),(66,503,287),(66,537,287),(90,504,243),(90,536,243),(96,502,252),(96,538,252),(97,503,275),(97,537,275),(91,508,284),(91,532,284)],'met',bev=.012,seg=3)
        for s in(-1,1):
            c=lambda k:Q(g*80,520+s*k,265);lathe(c(18),c(27),[(0,13.5*FS),(.5,13.5*FS),(.7,12.5*FS),(1,11.5*FS),(1,8.5*FS),(.5,8*FS),(.5,5*FS),(.95,4.5*FS),(.95,.001)],'met2',n=40,bev=0,smooth=32)
        draw([core],[Q(g*900,x,y) for x,y in((481,240),(488,230),(500,222),(516,218),(530,218),(546,222),(558,230),(568,241))],r,.030,.012,'gold',bev=.003)
        # 前のななめ下の丸い口
        p=bvh(core).ray_cast(Q(g*61,900,303),V((-g*.45,.9,0)).normalized())[0] or Q(g*55,570,303);n=V((g*.72,-.69,-.05)).normalized();lathe(p-n*.06,p+n*.055,[(0,10.5*FS),(.55,10.5*FS),(.7,10*FS),(1,8.6*FS),(1,6.6*FS),(.75,6*FS),(.75,4*FS),(.95,3.6*FS),(.95,.001)],'gold',n=40,bev=0,smooth=32)
        riv(core,[Q(g*900,x,y) for x,y in((577,293),(584,303),(486,297))],r,.012)
        # 肩からの革ベルトとバックル
        S_=[Q(g*49,x,y) for x,y in((505,-900),(525,-900),(545,-900),(560,-900))]
        T=bvh(core);pts=[];ns=[]
        for x,y in((498,0),(512,0),(526,0),(540,0),(552,0),(562,0)):h=T.ray_cast(Q(g*48,x,-500),V((0,0,-1)));pts.append(h[0]);ns.append(h[1])
        for y in(236,243):h=T.ray_cast(Q(g*48,900,y),V((0,1,0)));pts.append(h[0]);ns.append(h[1])
        ns=[n if n.z>0 else -n for n in ns];ns=[(ns[max(0,i-1)]+ns[i]+ns[min(len(ns)-1,i+1)]).normalized() for i in range(len(ns))];sweep(pts,ns,.155,.024,'belt',bev=.005)
        h=T.ray_cast(Q(g*48,900,250),V((0,1,0)));n=(ns[-1]+h[1]*1.5).normalized() if h[1].y<0 else ns[-1];n=(n if n.y<0 else -n);n=(h[1] if h[1].y<0 else -h[1]);s=V((1,0,0));s=(s-n*s.dot(n)).normalized();up=s.cross(n);up=up if up.z>0 else -up;c=h[0]
        B=lambda a,b_,k:c+s*a+up*b_+n*k
        hull([B(a,b_,k) for a,b_ in((-.085,.09),(.085,.09),(.075,-.075),(-.075,-.075),(-.045,-.115),(.045,-.115)) for k in(-.02,.016)],'pipe',bev=.006)
        for b_ in(.055,.010,-.035):hull([B(a,b_+e,k) for a in(-.060,.060) for e in(-.013,.013) for k in(.010,.034)],'yel',bev=.004)
        for b_ in(.033,-.012,-.058):hull([B(a,b_+e,k) for a in(-.056,.056) for e in(-.008,.008) for k in(.010,.0175)],'dark',bev=0)
    line(core,[Q(-900+i*20,0,0) for i in range(2)],F,.004) if 0 else None
    # 腹の板
    b=sy([(31,588,311),(31,560,311),(33,587,317),(23,585,329),(23,560,329)],'yel2',bev=.010,seg=3);riv(b,[Q(g*15,900,324) for g in(-1,1)],F,.013)
    b=sy([(25,580,331),(25,555,331),(29,578,333),(17,575,346),(17,555,346)],'yel2',bev=.010,seg=3);riv(b,[Q(g*15,900,338) for g in(-1,1)],F,.013)
    loft([ell((0,535,y),ru,rx) for y,ru,rx in((312,44,40),(330,36,36),(340,34,36),(341,37,39),(346,37,39),(347,34,36),(356,34,36))],'met2',bev=0,smooth=32)
    for g in(-1,1):
        # 前の油圧
        a,b_=Q(g*44,566,312),Q(g*30,575,356);lathe(a,b_,[(0,6.5*FS),(.30,6.5*FS),(.31,5*FS),(.40,5*FS),(.41,6*FS),(.66,6*FS),(.67,4*FS),(.74,4*FS),(.75,6*FS),(1,6*FS)],'pipe',n=26,bev=0,smooth=32)
        hose([Q(g*u,x,y) for u,x,y in((50,480,306),(56,488,318),(58,503,326),(58,522,329),(57,543,327),(53,560,321),(47,572,312))],4.6*FS,'mount',n=16,k=4,rib=.10)
        for x,y in((503,326),(522,329),(545,326.5)):c=Q(g*58,x,y);lathe(c-V((0,.022,0)),c+V((0,.022,0)),[(0,6*FS),(.2,6.2*FS),(.8,6.2*FS),(1,6*FS)],'met',n=22,bev=0)
    # 腰の帯
    w=loft([ell((0,529,y),56*k,51*k,e=2.6,n=72) for y,k in((353,.95),(354.5,.99),(357,1),(368,1),(370.5,.99),(372,.95))],'yel2',bev=.004,ang=35);
    for g in(-1,1):
        for x in(497,514,536,556):draw([w],[Q(g*900,x,y) for y in(354.5,363,370.5)],(-g,0,0),.020,.010,'met',bev=.002)
        for u in(23,42):draw([w],[Q(g*u,-900,y) for y in(354.5,363,370.5)],BK,.020,.010,'met',bev=.002)
        lathe(Q(g*31,574,363),Q(g*33.5,590,363),[(0,10*FS),(.60,10*FS),(.72,9*FS),(.85,8.6*FS),(.86,6.5*FS),(1,6*FS),(1,4*FS),(.9,3.6*FS),(.9,.001)],'yel',n=40,bev=0,smooth=32)
    b=sy([(15,593,356),(16.5,593,358),(16.5,593,374),(13,593,379),(16.5,574,356),(16.5,574,379)],'yel',bev=.012,seg=3);riv(b,[Q(u,900,y) for u,y in((0,367),(-11.5,359),(11.5,359),(-11.5,374.5),(11.5,374.5))],F,.013)
    tone.paint(PARTS[n0:],'body',inv)
def pack():
    BONE[0]='pack';n0=len(PARTS)
    for g in(-1,1):
        cx=455;c=lambda y,x=cx:Q(g*45,x,y);f=FS;L=lambda a,b,prof,m,n=44:lathe(a,b,[(t,r*f) for t,r in prof],m,n=n,bev=0,smooth=32)
        L(c(222),c(316),[(0,3),(.004,8),(.03,11.5),(.08,14.8),(.14,16.3),(.9,16.3),(.97,14),(1,9)],'yel')
        for y in(245.5,296):L(c(y-4.7),c(y+4.7),[(0,17),(.1,18),(.9,18),(1,17)],'gold')
        for y in(245.5,296):
            for a in(200,250,290,340):a=math.radians(a);d=V((math.cos(a),-math.sin(a),0));dome_(c(y)+d*18*f,d,.0125)
        L(c(224),c(200),[(0,8.6),(.14,8.6),(.15,7),(.72,7),(.73,7.6),(.93,7.4),(1,5.6)],'met',28)
        for i in range(5):L(c(219.5-i*3.4),c(217.5-i*3.4),[(0,7.9),(.5,8.4),(1,7.9)],'pipe',28)
        L(c(228,470),c(207,467),[(0,5),(.75,5),(.76,4.2),(1,4)],'met2',20)
        a=c(311);b=c(336,447);L(a,b,[(0,11),(.18,11),(.20,9.5),(.30,9.5),(.32,12.5),(.45,13),(.47,12.4),(.60,13.2),(.62,12.6),(.76,13.4),(.78,12.9),(1,13.8),(1,11.5),(.7,9)],'pipe');d=(b-a).normalized();p=a+(b-a)*.75;s,u,_=frame(d);mesh([p+(s*math.cos(t)+u*math.sin(t))*10*f for t in [TAU*i/32 for i in range(32)]],[tuple(range(32))],'dark',out=lambda q,d=d:d,bev=0)
        # 筒の内がわの、四角い枠の板
        n=V((-g*.55,.83,0)).normalized();s=V((n.y,-n.x,0));o=c(271)+n*16*f;hull([o+s*x*f+V((0,0,z*f))+n*k*f for x in(-7,7) for z in(-14,14) for k in(-3,1.6)]+[o+s*x*f+V((0,0,z*f))+n*k*f for x in(-5,5) for z in(-16.5,16.5) for k in(-3,1.6)],'met',bev=.006)
        one(g,[(u,x,y) for u in(24,48) for x in(462,486) for y in(232,306)],'met2',bev=.01)
    b=sy([(26,448,218),(26,484,218),(27,446,222),(27,446,316),(27,484,320),(24,448,321)],'yel2',bev=.012,seg=3)
    P=lambda u,y,h:Q(-u,446-h,y)                 # u=背面の図で右へ
    hull([P(u,y,h) for u in(-17,17) for y in(219.5,224.5) for h in(-4,1.2)],'dark',bev=.003);[hull([P(s*18+a,y,h) for a in(-1.6,1.6) for y in(218,226) for h in(-2,3)],'gold',bev=.003) for s in(-1,1)];hull([P(u,y,h) for u in(-19,19) for y in(225,227.5) for h in(-2,2.4)],'gold',bev=.003)
    n=V((0,1,0))
    for u in(-16,17):bolt(P(u,240,0),n,.040,'yel',False,.018);bolt(P(u,240,1.4),n,.020,'met2',False,.010)
    # 太い栓と、横へ出る管
    c=lambda y:P(13,y,4);lathe(c(274),c(253),[(0,5.4*FS),(.1,6.4*FS),(.16,6.4*FS),(.18,5.4*FS),(.30,5.4*FS),(.32,6.6*FS),(.44,6.6*FS),(.46,5.4*FS),(.58,5.4*FS),(.60,6.6*FS),(.72,6.6*FS),(.74,5.6*FS),(1,5*FS)],'gold',n=30,bev=0,smooth=32);tubel([P(*q) for q in((13,272,4),(13,277,4),(15,279.5,4),(19,280,4),(29,280,3.4),(33,280,0))],2*FS,'pipe',n=12,closed=False)
    # 丸い放熱口
    o=P(0,304,0);k=FS;lathe(o-n*.01,o+n*.050,[(0,15.5*k),(.7,15.5*k),(1,14.3*k),(1,12.4*k),(.4,12*k)],'gold',n=52,bev=0,smooth=32);lathe(o,o+n*.022,[(0,12.3*k),(1,12.3*k)],'met2',n=40,bev=0)
    for u in(-7.5,-2.5,2.5,7.5):h=9.2 if abs(u)<4 else 6.5;hull([P(u+a,304+b,z) for a in(-1.3,1.3) for b in(-h,h) for z in(.6,2.6)],'dark',bev=.003)
    for u,ys in((-19,(290,302,314)),(19,(290,302,314)),(-19,(262,)),(0,(262,283))):
        for y in ys:dome_(P(u,y,0),n,.0125,'yel')
    tone.paint(PARTS[n0:],'body',inv)
def waist():
    n0=len(PARTS);BONE[0]='hip'
    sy([(36,494,372),(36,566,372),(44,486,384),(44,574,384),(38,488,425),(38,572,425),(18,505,458),(18,555,458)],'met',bev=.014,seg=3)
    for g in(-1,1):lat(g,(525,421),[(36,29),(46,29),(48,27),(56,27),(58,25),(66,25)],'met2',56)
    # 後ろの革の小物入れ
    H=lambda L,m,**k:hull([Q(u,x,y) for u,x,y in L],m,**k)
    H([(u,x,y) for u in(-19.5,19.5) for x,y in((480,355),(464,356),(461,372),(462,387),(480,388))],'belt',bev=.016,seg=3);H([(u,x,y) for u in(-21,21) for x,y in((482,352),(462,353),(458.5,360),(458,371),(462,373),(482,360))],'belt',bev=.012,seg=3)
    for u in(-11,11):H([(u+a,x,y) for a in(-2.6,2.6) for x,y in((458.5,362),(456.3,364),(456.6,381),(460,382))],'wrap',bev=.004);H([(u+a,x,y) for a in(-4,4) for x,y in((457,370),(455,370),(455,376),(457,376))],'gold',bev=.004)
    for g in(-1,1):one(g,[(u,x,y) for u in(22,32) for x,y in((484,374),(470,375),(470,386),(484,387))],'mount',bev=.01)
    # 後ろの鉄の板
    BONE[0]='sk_B';X=lambda y:471-(y-388)*.15;p=[Q(u,X(y),y) for u,y in((-31,388),(31,388),(31.5,440),(20,467.5),(-20,467.5),(-31.5,440))];n=V((0,1,.15)).normalized();o=hull(p+[q-n*.05 for q in p],'yel',bev=.013,seg=3);riv(o,[Q(g*u,-900,y) for g in(-1,1) for u,y in((26,397),(25,443),(18,460))],BK,.019)
    hull([Q(g*u,X(y)-h,y) for g in(-1,1) for u,y in((11,388),(6.5,408),(11,392)) for h in(-2,1.4)],'met2',bev=.004);sweep([Q(u,X(y)-1.4,y) for u,y in((-11.5,390),(-7,408.5),(7,408.5),(11.5,390))],[n]*4,.024,.012,'yel',bev=.003)
    tone.paint(PARTS[n0:],'body',inv);skirts();cloths()
def skirts():
    """横の腰アーマー：太ももを包む板"""
    n0=len(PARTS)
    for g,b in((-1,'R'),(1,'L')):
        BONE[0]='ss_'+b
        def P(s,t,k=0,yy=None):
            """s=-1（後ろのふち）〜0（外）〜1（前のふち） t=0（上）〜1（下） k=外へ"""
            a=abs(s);ui=41+21*t;uo=70+31*t;xf=50+4.5*t+k;L=[(0,uo+k,0),(.22,uo+k,.50*xf),(.42,uo-3+k*.9,.80*xf),(.56,uo-11+k*.6,.945*xf),(.74,(uo-11+ui)/2+3,xf),(1,ui,.985*xf)]
            i=max(j for j in range(len(L)-1) if L[j][0]<=a);p,q=L[i],L[i+1];w=(a-p[0])/(q[0]-p[0]);u=p[1]+(q[1]-p[1])*w;x=p[2]+(q[2]-p[2])*w
            y=yy if yy is not None else 366+76*t;return Q(g*u,526+(x if s>0 else -x),y+(4*a if yy is None else 0))
        dy=lambda s:1.12 if abs(s)<.36 else 1.12-.12*(abs(s)-.36)/.12 if abs(s)<.48 else 1.0+.05*(abs(s)-.48)/.52
        S_=[-1+2*i/64 for i in range(65)];R=16;vs=[P(s,dy(s)*j/R) for s in S_ for j in range(R+1)];c=Q(g*60,526,405);r=R+1
        o=mesh(vs,[(i*r+j,i*r+j+1,(i+1)*r+j+1,(i+1)*r+j) for i in range(64) for j in range(R)],'yel',out=lambda p:V((p.x-c.x,p.y-c.y,0)),solid=.036,bev=.004,seg=2,ang=30,smooth=24)
        nm=lambda s,t:((P(s+.01 if s<.98 else s,t)-P(s-.01 if s>-.98 else s,t)).cross(P(s,t+.02)-P(s,t-.02))).normalized()
        def N(s,t):n=nm(s,t);q=P(s,t);return n if n.dot(V((q.x-c.x,q.y-c.y,0)))>0 else -n
        # すその真ちゅう：段のある帯
        lo=lambda s:dy(s)-.075;P_=[P(s,lo(s)) for s in S_];sweep(P_,[N(s,min(.97,lo(s))) for s in S_],.108,.013,'gold',bev=.004)
        for s0 in(-1,1):Ts=[.38+(.92-.38)*i/8 for i in range(9)];e=[P(s0*.965,t) for t in Ts];sweep(e,[N(s0*.95,t) for t in Ts],.052,.012,'gold',bev=.004)
        for s in(-.86,-.68,-.53,-.28,0,.28,.53,.68,.86):t=lo(s);dome_(P(s,t)+N(s,.95)*.012,N(s,.95),.0155)
        # 上の帯
        R_=6;vs=[P(s,-.02+.36*j/R_,2.2)+N(s,.2)*.006 for s in S_ for j in range(R_+1)];r=R_+1;bd=mesh(vs,[(i*r+j,i*r+j+1,(i+1)*r+j+1,(i+1)*r+j) for i in range(64) for j in range(R_)],'yel',out=lambda p:V((p.x-c.x,p.y-c.y,0)),solid=.030,bev=.004,seg=2,ang=30,smooth=24)
        for s0 in(-1,1):
            q=lambda s,t,h:P(s0*s,t)+N(s0*.8,.2)*h;hull([q(s,t,h) for s,t in((1.0,-.03),(.76,-.03),(.76,.26),(.84,.40),(1.0,.44)) for h in(.012,.040)],'gold',bev=.007);bolt(q(.885,.075,.040),N(s0*.8,.2),.036,'gold',False,.018);dome_(q(.89,.27,.040),N(s0*.8,.2),.018)
        # 外のまん中にさがる金具
        d=(P(0,1)-P(0,0)).normalized();n=V((-d.z*g,0,d.x*g));n=n if n.x*g>0 else -n;o_=P(0,0);B=lambda x,t,h:o_+V((0,-x*FS,0))+d*t*FS+n*h*FS
        hull([B(x,t,h) for x in(-11.5,11.5) for t in(-8,25) for h in(-7,7)],'mount',bev=.010,seg=3);hull([B(x,t,h) for x,t in((-10.5,24),(10.5,24),(9.5,39),(-9.5,39)) for h in(-7,6)],'mount',bev=.010,seg=3)
        for s in(-1,1):hull([B(s*x,t,h) for x in(10,14.5) for t in(4,28) for h in(-7,4)],'met',bev=.006)
        BONE[0]='hip';one(g,[(u,x,y) for u in(50,70) for x in(512,540) for y in(362,374)],'met2',bev=.01)
    tone.paint(PARTS[n0:],'body',inv)
def cloths():
    jag=random.Random(4);LY=lambda y:374+(y-374)*1.15      # 垂れ布は8面図に合わせて長く
    def make(b,X,W,y0,hem,ray,em):
        hem=[(u,LY(y)) for u,y in hem];BONE[0]=b;rw=44;us=[-W+2*W*i/74 for i in range(75)];hm=saw(hem)
        def P(u,t):y=y0+(hm(u)-y0)*t;return Q(u*(1+.05*t),X(y)+(1.1+1.7*t)*math.sin(u*.19+.6)*(.25+t)+.8*math.sin(u*.41+t*3)*t,y)
        vs=[P(u,j/rw) for u in us for j in range(rw+1)];r=rw+1;c=mesh(vs,[(i*r+j,i*r+j+1,(i+1)*r+j+1,(i+1)*r+j) for i in range(74) for j in range(rw)],'cloth',solid=.016,bev=0,smooth=70,even=False)
        ye=min(y for _,y in hem)-3
        for g in(-1,1):decal([c],[Q(g*(W-.6),0,y) for y in(y0+2,ye)],[Q(g*(W-4.6),0,y) for y in(y0+2,ye)],ray,'emb',.0055,n=60,k=3)
        return c
    # 前
    hem=[(-37,570),(-33,574),(-29,571),(-25,577),(-21,575),(-17,580),(-15.5,570),(-12,582),(-8,580),(-4,586),(0,585),(3,588),(4.5,572),(10,570),(12,571),(13.5,588),(18,582),(22,584),(26,577),(30,579),(34,573),(37,575)]
    X=lambda y:584+(y-376)*.080;c=make('sk_F',X,37,374,hem,F,1)
    D_=lambda L,R,m='emb',h=.0055,n=8:decal([c],[Q(u*(1 if abs(u)>30 or abs(u)<.1 else 1.1),0,LY(y)) for u,y in L],[Q(u*(1 if abs(u)>30 or abs(u)<.1 else 1.1),0,LY(y)) for u,y in R],F,m,h,n=max(6,n),k=14)
    D_([(-36,555),(0,567)],[(-36,550.5),(0,562.5)],n=20);D_([(36,555),(0,567)],[(36,550.5),(0,562.5)],n=20)
    for a,b in((-15,-7),(-4,4),(7,15)):D_([(a,436),(a,444)],[(b,436),(b,444)],n=4)
    D_([(-15,443.8),(-14,449)],[(15,443.8),(14,449)],n=4);D_([(-12.5,450.5),(-11,454)],[(12.5,450.5),(11,454)],n=4);D_([(-10,454),(-12.5,493)],[(10,454),(12.5,493)],n=16);D_([(-16,495.5),(-17,501)],[(16,495.5),(17,501)],n=4)
    D_([(-16.5,501),(-17.5,512),(-19.5,526)],[(-5,501),(-6.5,510),(-6.8,526)],n=10);D_([(16.5,501),(17.5,512),(19.5,526)],[(5,501),(6.5,510),(6.8,526)],n=10);D_([(-5.0,501),(-5.6,506)],[(5.0,501),(5.6,506)],n=4)
    for y0,y1,w in((463,470,2.4),(481,490,2.8)):D_([(-w,y0),(-w,y1)],[(w,y0),(w,y1)],'cloth',.0085,n=4)
    # 後ろ
    hem=[(-36,566),(-32,568),(-30,562),(-27,570),(-22,573),(-17,577),(-12,580),(-10,564),(-7,562),(-4,570),(0,580),(4,578),(9,576),(14,570),(18,572),(20.5,556),(24,565),(28,568),(33,566),(36,567)];hem=[(a,b-13) for a,b in hem]
    make('cl_B',lambda y:477-(y-376)*.075,36,376,hem,BK,0)
def build():chest();pack();waist()
