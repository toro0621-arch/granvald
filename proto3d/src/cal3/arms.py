"""カラドリウスの剣と盾（武装 詳細設計のとおり）"""
from lib import *
from rig import PIV,STOW,SN,SW,SC
import model as MO
K=.00546                                    # 剣：画素 → 単位
def swf():
    a,d,n=[V(q) for q in STOW['sword']];s=V(SW);return a,d,s,n,(lambda t,x=0,y=0:a+d*t+s*x+n*y)
def sword():
    BONE[0]='sword';a,d,s,n,P0=swf();P=lambda y,x=0,h=0:P0((y-153)*K,x*K,h*K)
    L=lambda pr,m,**k:lathe(P(pr[0][0]),P(pr[-1][0]),[((y-pr[0][0])/(pr[-1][0]-pr[0][0]),r*K) for y,r in pr],m,**k)
    L([(153,1),(156,6),(164,11.5),(175,16.5),(187,9.5)],'gold',n=8,bev=.004,ang=20);L([(186.5,9),(187.5,11),(192,11),(193,9)],'gold',n=20)
    g=[(192,8.8)]
    for i in range(9):g+=[(193+i*10,9.6),(201.2+i*10,9.6),(202+i*10,8.4),(202.8+i*10,8.4)]
    L(g+[(283,9)],'inner',n=16,bev=0);L([(236,9),(236.8,11),(239.6,11),(240.4,9)],'gold',n=20);L([(281,10),(282,13),(290,14),(292,12)],'gold',n=8,bev=.004,ang=20)
    # つば
    for g_ in(-1,1):
        loft([[P(y0,g_*x,-.55*t),P(y0,g_*x,.55*t),P((y0+y1)/2,g_*x,t),P(y1,g_*x,.55*t),P(y1,g_*x,-.55*t),P((y0+y1)/2,g_*x,-t)] for x,y0,y1,t in((0,286,330,13.5),(6,287,326,13),(13,289,316,11.5),(20,291.5,310.5,9),(31,293.5,309,7.5),(45,294,309.5,7.5),(56,290,314.5,8),(66,301,303.5,4))],'gold',bev=.006,ang=22)
        hull([P(289,0,g_*11),P(301,12,g_*11),P(301,-12,g_*11),P(328,0,g_*10),P(300,0,g_*18)],'gold',bev=.004);hull([P(325,-6,g_*3),P(325,6,g_*3),P(325,0,g_*12),P(398,0,g_*3),P(394,0,g_*6.6),P(350,-3,g_*4),P(350,3,g_*4),P(350,0,g_*9)],'gold',bev=.003)
        # 刃の中の黒い面と金の線
        IN=[(312,13),(328,13),(345,19.5),(354,16),(364,13.6),(382,11.6),(420,10.6),(616,8.6),(632,6),(642,3),(651,.3)]
        loft([[P(y,x,g_*h) for x,h in((w,3),(w,5.0),(-w,5.0),(-w,3))] for y,w in IN],'gold',bev=0);loft([[P(y,x,g_*h) for x,h in((w-1.7,3),(w-1.7,5.6),(-w+1.7,5.6),(-w+1.7,3))] for y,w in IN[:-2]]+[[P(640,x,g_*h) for x,h in((.6,3),(.6,5.6),(-.6,5.6),(-.6,3))]],'navy2',bev=0)
        for y in(352,364,377,391,404):
            for q in(-1,1):sweep([P(y,q*(8 if y<360 else 6.5),g_*5.6),P(y+7,q*2.6,g_*5.6)],[n*g_]*2,.006,.002,'gold',bev=0)
    W=[(309,20),(320,18.6),(331,20.5),(338,24),(345,29),(353,26),(364,23.4),(382,21.4),(420,20.4),(560,18.2),(630,16.8),(645,15.8),(658,13.4),(670,10.4),(682,6.6),(693,3),(702,.2)]
    loft([[P(y,w,0),P(y,w*.62,h),P(y,-w*.62,h),P(y,-w,0),P(y,-w*.62,-h),P(y,w*.62,-h)] for y,w in W for h in(4.6 if y<645 else max(.1,4.6*(702-y)/57),)],'steel',bev=0,smooth=8)
SS=.00955;OL=((0,153),(23,167),(69,182),(74,208),(83,234),(77,289),(67,308),(56,342),(44,379),(33,403),(21,426),(0,442))
YV=lambda y:(297.5-y)*SS
def shield():
    BONE[0]='shield';n=V(SN);w=V(SW);z=V((0,0,1));c=V(SC)
    dep=lambda u,v:.225*(1-(min(1.05,abs(u)/.80))**1.25)-.02*(v/1.38)**2
    P=lambda u,v,h=0:c+w*u+z*v+n*(dep(u,v)+h);D_=lambda x,y,h=0:P(x*SS,YV(y),h);Bk=lambda x,y,h=0:P(x*SS,YV(y),-.056-h)
    def wid(y):
        for (p,a),(q,b) in zip(OL,OL[1:]):
            if a<=y<=b:return (p+(q-p)*(y-a)/(b-a))*SS
        return 0
    ys=sorted({y for _,y in OL}|{160,175,195,221,248,262,276,325,360,391,415,434});Kk=8;nn=2*Kk+1;G=[[P(wid(y)*i/Kk,YV(y)) for i in range(-Kk,Kk+1)] for y in ys]
    bm=bmesh.new();q=[bm.verts.new(p) for r in G for p in r];[bm.faces.new([q[i] for i in(j*nn+i,j*nn+i+1,(j+1)*nn+i+1,(j+1)*nn+i)]) for j in range(len(G)-1) for i in range(nn-1)]
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005);bmesh.ops.dissolve_degenerate(bm,dist=.0005,edges=bm.edges);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if sum(f.normal.dot(n) for f in bm.faces)<0:bmesh.ops.reverse_faces(bm,faces=bm.faces)
    me=D.meshes.new('s');bm.to_mesh(me);bm.free();me2=me.copy();finish(me,'navy',solid=.05,bev=.004,ang=50,smooth=12);me2.transform(M.Translation(-n*.056));me2.flip_normals();finish(me2,'inner',bev=0,smooth=12)
    # 金のふち：外の形にそった、面取りのある帯
    o=[(x*SS,YV(y)) for x,y in OL]+[(-x*SS,YV(y)) for x,y in OL[-2:0:-1]];N=len(o)
    def off(d):
        r=[]
        for i in range(N):
            a,b,c_=V((*o[i-1],0)),V((*o[i],0)),V((*o[(i+1)%N],0));e1,e2=(b-a).normalized(),(c_-b).normalized();n1,n2=V((e1.y,-e1.x,0)),V((e2.y,-e2.x,0));m=(n1+n2).normalized();r.append(b+m*d/max(.5,m.dot(n1)))
        return r
    sgn=1 if off(.05)[0].y<o[0][1] else -1;R=[(0,-.085),(-.004,.012),(.022,.034),(.055,.034),(.075,.0),(.075,-.02)];rg=[off(sgn*d) for d,h in R];Bq=[];
    for i in range(N):
        a=[rg[k][i] for k in range(len(R))];b=[rg[k][(i+1)%N] for k in range(len(R))];m_=3
        for t in range(m_):Bq.append([P(p.x+(q.x-p.x)*t/m_,p.y+(q.y-p.y)*t/m_,h) for p,q,(d,h) in zip(a,b,R)])
    loft(Bq+[Bq[0]],'gold',cap=False,bev=.005,ang=20)
    a=[off(sgn*d) for d in(.0,.085)];Bq=[]
    for i in range(N):
        for t in range(3):
            j=(i+1)%N;f=lambda k:(a[k][i].x+(a[k][j].x-a[k][i].x)*t/3,a[k][i].y+(a[k][j].y-a[k][i].y)*t/3);p,q=f(0),f(1);Bq.append([P(*p,-.05),P(*p,-.085),P(*q,-.082),P(*q,-.05)])
    loft(Bq+[Bq[0]],'gold',cap=False,bev=.004,ang=20)
    # 中央の峰：上の飾り板と下の板
    for L in(((161.5,.6),(170,16),(180.5,12.6),(192,12),(206,9),(219,.4)),((391,.4),(397.5,6),(413,6.6),(422,13.5),(434,.4))):
        loft([[D_(q,y,-.01),D_(q*.86,y,.022),D_(0,y,.030),D_(-q*.86,y,.022),D_(-q,y,-.01)] for y,q in L],'navy',bev=.0125,ang=16)
    for g in(-1,1):
        hull([D_(g*x,y,h) for x,y in((16,166),(23,168.5),(17,175),(12.5,181.5),(15,181),(19,173)) for h in(0,.045)],'gold',bev=.005)
        for x,y in((55,194),(57,202.5),(69,244),(66,282),(54,301)):p=D_(g*x,y);lathe(p-n*.012,p+n*.013,[(0,.024),(.7,.024),(1,.017)],'navy2',n=12,bev=0)
    # 鷲の紋章
    E=[[(-.055,.43),(-.02,.475),(.035,.47),(.065,.43),(.07,.36),(.085,.22),(.075,.05),(.04,-.10),(-.005,-.18),(-.05,-.10),(-.085,.05),(-.09,.22),(-.06,.35)],[(-.05,.445),(-.115,.40),(-.10,.375),(-.05,.395)]]
    for g in(-1,1):
        root=[(.075,.30),(.082,.26),(.086,.215),(.086,.17),(.084,.125),(.08,.08)];tip=[(.50,.52),(.52,.40),(.49,.285),(.435,.18),(.36,.09),(.27,.015)]
        for i,((a,b),(x,y)) in enumerate(zip(root,tip)):
            hw=.040-.002*i;dx,dy=x-a,y-b;l=math.hypot(dx,dy);px,py=-dy/l,dx/l;k=lambda t,s:(a+dx*t+px*s,b+dy*t+py*s);E.append([(g*p[0],p[1]) for p in(k(0,.022),k(.45,hw*.95),k(.9,hw),k(1,hw*.15),k(.93,-hw*.75),k(.45,-hw*.62),k(0,-.018))])
        E+=[[(g*x,y) for x,y in L] for L in(((.02,.36),(.10,.335),(.20,.375),(.215,.33),(.17,.19),(.13,.07),(.06,.04),(.02,.1)),((.03,-.06),(.11,-.13),(.16,-.12),(.17,-.145),(.13,-.155),(.165,-.19),(.145,-.205),(.105,-.17),(.10,-.215),(.078,-.21),(.082,-.155),(.02,-.10)),((.0,-.12),(.035,-.09),(.085,-.27),(.045,-.33)))]
    E.append([(-.032,-.12),(.032,-.12),(.035,-.33),(0,-.42),(-.035,-.33)])
    import mathutils.geometry as mg
    for e,poly in enumerate(E):
        poly=[(u*1.14,v*.874+.23) for u,v in poly];bm=bmesh.new();vv=[bm.verts.new((u,v,0)) for u,v in poly];[bm.faces.new([vv[i] for i in t]) for t in mg.tessellate_polygon([[V((u,v,0)) for u,v in poly]])]
        bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=2,use_grid_fill=True);h=.030+.0025*(e%4)+(.008 if e<2 else 0);bm.verts.index_update();r=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]);ups={g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)}
        for v in bm.verts:v.co=P(v.co.x,v.co.y,h if v in ups else -.004)
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=D.meshes.new('e');bm.to_mesh(me);bm.free();finish(me,'gold',bev=0,smooth=30)
    # 裏：補強の骨
    for g in(-1,1):
        for L in(((9,188),(9,208)),((56,189),(33,215)),((72,236),(42,247)),((68,288),(42,279)),((33,304),(36,319),(21,342),(19,362),(35,379)),((36,319),(53,333)),((19,362),(9,386),(8,404)),((10,196),(30,214)),((60,190),(66,215),(72,236),(70,262),(68,288),(58,310),(50,336),(38,372),(26,398),(12,418))):
            sweep([Bk(g*(a[0]+(b[0]-a[0])*t/3),a[1]+(b[1]-a[1])*t/3,.004) for a,b in zip(L,L[1:]) for t in range(3)]+[Bk(g*L[-1][0],L[-1][1],.004)],[-n]*(3*(len(L)-1)+1),.048,.022,'navy2',bev=.005)
        for x,y in((56,190),(71,237),(67,288)):p=Bk(g*x,y,.026);lathe(p+n*.01,p-n*.018,[(0,.034),(.7,.034),(1,.026)],'navy2',n=12,bev=0)
        # 縦の棒（腕の金具を留める所）
        hull([Bk(g*x,y,h) for x,y in((24,221),(27,218),(39,218),(42,221),(42,302),(39,305),(27,305),(24,302)) for h in(-.02,.040)],'gun',bev=.008)
        A=lambda y:Bk(g*32.5,y,.095);lathe(A(231),A(295),[(0,.052),(.02,.058),(.10,.058),(.12,.038),(.79,.038),(.81,.058),(.98,.058),(1,.052)],'gun',n=22)
        for y in(233,293):hull([Bk(g*x,y+q,h) for x in(29,36) for q in(-3,3) for h in(0,.09)],'gun',bev=.005)
    hull([Bk(g*x,y,h) for g in(-1,1) for x,y in((0,164),(16,174),(11,190)) for h in(-.02,.03)],'navy2',bev=.008);hull([Bk(g*x,y,h) for g in(-1,1) for x,y in((6,403),(12,420),(0,433)) for h in(-.02,.03)],'navy2',bev=.008)
    # 剣を収める溝：底の板、左右の壁、金の口と先
    a,d,s,nn_,P0=swf();T=lambda y:2.06-YV(y);H=lambda x,y,h:P0(T(y),x,h)          # x＝横、h＝表の向き
    loft([[H(x,y,h) for x,h in((q,.040),(q,.062),(-q,.062),(-q,.040))] for y,q in((214,.196),(262,.172),(300,.152),(372,.144),(398,.05))],'navy2',bev=.004)
    for g in(-1,1):loft([[H(g*(q+dx),y,h) for dx,h in((0,.062),(0,-.040),(.026,-.040),(.026,.062))] for y,q in((214,.172),(262,.152),(300,.134),(370,.126),(385,.085))],'navy2',bev=.006)
    for g in(-1,1):hull([H(g*x,y,h) for x,y in((.165,205),(.215,205),(.165,218),(.205,218)) for h in(-.050,.066)],'gold',bev=.006);loft([[H(g*x0,y,.066),H(g*x0,y,-.050),H(g*x1,y,-.050),H(g*x1,y,.066)] for y,x0,x1 in((364,.112,.166),(378,.100,.160),(389,.03,.10),(398,-.002,.03))],'gold',bev=.006)
    hull([H(x,y,h) for x,y in((-.21,205),(.21,205),(.12,221),(-.12,221)) for h in(.044,.070)],'gold',bev=.006)
    for y0,y1 in((224,237),(283,295)):hull([H(g*x,y,h) for g in(-1,1) for x in(.245,) for y in(y0,y1) for h in(-.105,-.062)],'gun',bev=.008);[hull([H(g*x,y,h) for x in(.205,.245) for y in(y0,y1) for h in(-.10,.08)],'gun',bev=.006) for g in(-1,1)]
    # 前腕を締める金具（走るときは外す）
    import armp as A;BONE[0]='smount';k0=len(PARTS)
    def RR(u,x0,x1,y,dy):return [A.W(p,q,y+dy*(q-806)/56) for p,q in((-u*.62,x0),(-u,x0+20),(-u,x1-20),(-u*.62,x1),(u*.62,x1),(u,x1-20),(u,x0+20),(u*.62,x0))]
    b_=[RR(48,752,866,566,3),RR(58,742,877,566,3),RR(58,740,872,600,3),RR(48,750,861,600,3)];loft(b_+[b_[0]],'gun',cap=False,bev=.007,ang=25)
    for x in(772,850):hull([A.W(-u,q,y) for u in(55,64) for q in(x-7,x+7) for y in(569,598)],'gun',bev=.006)
    J=lambda k:V(PIV[k+'_R'][0]);TM=M.Scale(-1,4,(1,0,0))@M.Translation(J('fore'))@A.frame(J('fore'),J('hand')).to_4x4()
    for ob in PARTS[k0:]:ob.data.transform(TM);ob.data.flip_normals()
    v0=.19;f0=V(PIV['fore_L'][0]).lerp(V(PIV['hand_L'][0]),(583-392)*A.KF/.935);Rm=M((w,n,z)).transposed();e=P(0,v0,-.335);box(e,(.80,.085,.105),'gun',R=Rm)
    for g in(-1,1):box(P(g*.337,v0,-.215)+n*0,(.085,.16,.10),'gun',R=Rm)
    for g in(-1,1):
        p0=e+w*g*.10;p1=f0+(e-f0).normalized()*.10+w*g*.10;hull([p+z*q+w*t for p in(p0,p1) for q in(-.045,.045) for t in(-.022,.022)],'gun',bev=.006)
    cyl(e-w*.15-n*.075,e+w*.15-n*.075,.036,'steel2',n=16)
