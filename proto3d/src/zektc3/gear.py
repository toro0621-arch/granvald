"""ゼクト・キャノンの追加装備：右肩の大砲と、左腕の盾"""
from lib import *
from skin import *
TAU=2*math.pi;F=V((0,-1,0))
COL.update({'can':(.086,.094,.101),'can2':(.046,.050,.055),'lensb':(.04,.22,.42),'hose':(.060,.057,.052),'grip':(.030,.028,.026)})
# ---- 大砲。x=横の図（左が砲口＝前）、y=高さ、w=横（機体の左が＋）
S=.0078;CX=-.665;AX=V((CX,.69,5.40));LK=.56;PV=V((CX,.69-.35,5.40+math.sqrt(LK**2-.35**2)));TILT=16
def cannon():
    BONE[0]='cannon';k=lambda w,x,y:V((PV.x+w*S,PV.y+(x-640)*S,PV.z-(y-608)*S))
    H=lambda L,m='can',**q:hull([k(*p) for p in L],m,**{'bev':.010,**q})
    sy=lambda L,m='can',**q:hull([k(g*w,x,y) for g in(-1,1) for w,x,y in L],m,**{'bev':.010,**q})
    L_=lambda x0,x1,y,pr,m='can',w=0,**q:lathe(k(w,x0,y),k(w,x1,y),[(t,r*S) for t,r in pr],m,**{'n':44,'bev':0,'smooth':35,**q})
    oc=lambda x,w,y0,y1,c:[(w-c,x,y0),(w,x,y0+c),(w,x,y1-c),(w-c,x,y1)]
    # 砲箱
    b=sy(oc(594,38,511,610,8)+oc(599,42,506,615,9)+oc(713,42,506,615,9)+oc(719,38,511,610,8),bev=.014,seg=3)
    for x in(603,692):o=sy(oc(x,44,503.5,617,10)+oc(x+10,44,503.5,617,10),bev=.008);[rivet(o,k(g*300,x+5,y),(-g,0,0),.018,'can2') for g in(-1,1) for y in(521,594)]
    for g in(-1,1):
        r=(-g,0,0)
        for p in(((621,525),(644,548)),((684,525),(661,548)),((621,588),(644,565)),((684,588),(661,565))):draw(b,[k(g*300,*p[0]),k(g*300,*p[1])],r,.050,.003,'can2',step=.02,bev=.002);draw(b,[k(g*300,*p[0]),k(g*300,*p[1])],r,.026,.0045,'dark',step=.02,bev=0)
        for p in(((644,548),(652,556)),((661,548),(652,556)),((644,565),(652,556)),((661,565),(652,556))):draw(b,[k(g*300,*p[0]),k(g*300,*p[1])],r,.050,.0028,'can2',step=.02,bev=0)
        line(b,[k(g*300,600,512),k(g*300,600,608)],r,.006);line(b,[k(g*300,708,512),k(g*300,708,608)],r,.006);rivet(b,k(g*300,620,601),r,.014,'can2')
        H([(g*w,x,y) for w in(40,45) for x,y in((628,592),(660,592),(660,620),(628,620))],'can2',bev=.006)
        L_(0,0,0,[],) if 0 else None;lathe(k(g*40,640,608),k(g*46.5,640,608),[(0,16*S),(1,16*S)],'can2',n=36,bev=0)
    sy([(19,616,612),(19,664,612),(16,620,622),(16,660,622)],'can2')
    def bolt(w,x,y,d,r=5.5):p=k(w,x,y);lathe(p-d*.01,p+d*.018,[(0,r*S),(.6,r*S),(1,r*.7*S)],'can2',n=24,bev=0);lathe(p+d*.017,p+d*.020,[(0,r*.45*S),(1,r*.45*S)],'dark',n=6,bev=0)
    for g in(-1,1):
        for y in(520,604):bolt(g*28,594,y,V((0,-1,0)));bolt(g*28,719,y,V((0,1,0)))
        for y in(540,578):lathe(k(g*0+0,719,y),k(0,725,y),[(0,.1*S),(1,.1*S)],'can2',n=8,bev=0) if 0 else None
    # 後ろのふた
    BK=V((0,1,0));d=sy([(28,718,532),(28,718,592),(28,721.5,532),(28,721.5,592)],bev=.008);h=sy([(17,720,532),(17,720,550),(17,724,532),(16,724,549)],bev=.006);lathe(k(-18,724,529),k(18,724,529),[(0,2.4*S),(1,2.4*S)],'can2',n=14,bev=0)
    for g in(-1,1):
        H([(g*w,x,y) for w in(10,16) for x,y in((719,525),(727,526),(727,534),(719,536))],'can2',bev=.004);[rivet(d,k(g*24,0,y),-BK,.012,'can2') for y in(538,563,588)]
    H([(-w,x,y) for w in(10,21) for x,y in((720,575),(725,575),(725,599),(720,599))],'can2',bev=.004);H([(-w,x,y) for w in(13,18) for x,y in((724,579),(729,580),(728,597),(724,597))],'gun',bev=.004)
    lathe(k(17,720,581),k(17,727,581),[(0,8.5*S),(.6,8.5*S),(1,7*S),(1,5*S)],'can2',n=30,bev=0);lathe(k(17,720,581),k(17,725.6,581),[(0,4.8*S),(1,4.8*S)],'gun',n=20,bev=0)
    # 砲身
    c1=L_(597,568,567,[(0,22*1.0),(.86,22),(1,20)]);L_(570,503,567,[(0,18.8),(.70,18.8),(.705,18.2),(.72,18.8),(1,18.8)]);c2=L_(506,472,567,[(0,20),(.08,21),(.82,21),(1,18)])
    L_(474,306,567,[(0,16.4),(1,14.6)])
    L_(309,293,567,[(0,14.6),(.35,18.6),(1,18.6),(1,11),(.3,10)]);L_(278,271.5,567,[(0,18.6),(1,18.6),(1,11),(0,11),(0,18.6)]);L_(257,245,567,[(0,18.6),(.72,18.6),(1,17),(1,11.5),(0,10.5),(0,18.6)])
    for a0 in(28,208):   # 上下のつなぎ（横は窓になって向こうが見える）
        R=[]
        for i in range(17):a=math.radians(a0+124*i/16);c,s=math.cos(a),math.sin(a);R.append([k(c*r,x,567-s*r) for x,r in((294,18.6),(256,18.6),(256,11),(294,11))])
        loft(R,'can',bev=.003,ang=50)
    p=k(0,300,567);mesh([p+V((math.cos(t),0,math.sin(t)))*10.6*S for t in [TAU*i/32 for i in range(32)]],[tuple(range(32))],'dark',out=lambda q:F,bev=0)
    for i in range(14):a=TAU*i/14;hull([k(math.cos(a+e)*r,x,567-math.sin(a+e)*r) for e in(-.09,.09) for r in(9.6,11.4) for x in(246,256)],'can2',bev=0)
    # 上と下の駐退器
    sy([(11,571,527),(11,595,527),(13,571,550),(13,595,550)]);L_(573,504,536.5,[(0,6.6),(1,6.6)]);L_(505,490,536.5,[(0,8.6),(1,8.6)]);L_(491,481,536.5,[(0,6.8),(.75,6.8),(1,5.4)]);L_(483,480,536.5,[(0,4.2),(.7,4),(1,2)],'lensb')
    sy([(5,491,540),(5,504,540),(7,491,550),(7,504,550)],'can2',bev=.004)
    sy([(14,569,588),(14,596,588),(14,569,611),(14,596,611),(9,569,617),(9,596,617)]);L_(571,504,604,[(0,10),(1,10)]);L_(505,488,604,[(0,12),(1,12)]);L_(489,462,604,[(0,9.8),(.40,9.8),(.42,8.8),(.50,8.8),(.52,9.8),(.80,9.8),(.90,10),(1,8.4),(1,4),(.7,3)])
    sy([(6,490,586),(6,503,586),(8,490,595),(8,503,595)],'can2',bev=.004)
    for g in(-1,1):
        r=(-g,0,0);[line(c1,[k(g*300,x,561),k(g*300,x,573)],r,.012) for x in(576,580,584,588)];rivet(PARTS[-1],k(g*300,578,538),r,.012,'can2') if 0 else None
    sy([(10,699,608),(10,717,606),(10,700,617),(10,716,615)],'can2',bev=.006)
    for w,x,rr,y0,y1 in((0,708,9.6,612,624),(-20,680,3.6,612,623)):lathe(k(w,x,y0),k(w,x,y1),[(0,rr*S),(.35,rr*S),(.4,rr*1.18*S),(.75,rr*1.18*S),(.8,rr*S),(1,rr*.95*S)],'can',n=30,bev=0)
    n0=[o for o in PARTS if o['bone']=='cannon'];R=M.Translation(PV)@M.Rotation(math.radians(-TILT),4,'X')@M.Translation(-PV)
    for o in n0:o.data.transform(R)
def bar(a,b,x0,x1,r,bone='mnt',m='can'):
    BONE[0]=bone;d=(b-a).normalized();s=V((0,-d.z,d.y));L=[c+(d*sg*math.cos(t)+s*math.sin(t))*r for c,sg in((a,-1),(b,1)) for t in [math.radians(-90+15*i) for i in range(13)]]
    o=hull([V((x,p.y,p.z)) for p in L for x in(x0,x1)],m,bev=.010,seg=3);g=1 if x1>x0 else -1;c=(a+b)/2;l=(b-a).length/2-r*1.05
    sl=lambda q,h:[V((x1+g*h,(c+d*(sx*(l-q)+0)+s*y).y,(c+d*(sx*(l-q))+s*y).z)) for sx,y in((-1,-r*.45),(1,-r*.45),(1,r*.45),(-1,r*.45))];sweep(sl(0,.0),[V((g,0,0))]*4,.018,.012,m,closed=True,bev=.003);hull([V((x1+g*h,p.y,p.z)) for p in sl(.01,0) for h in(-.01,.003)],'can2',bev=0)
    for e in(a,b):p=V((x1,e.y,e.z));n=V((g,0,0));lathe(p-n*.01,p+n*.045,[(0,r*.70),(.6,r*.70),(.8,r*.6),(1,r*.58)],m,n=36,bev=0);lathe(p+n*.044,p+n*.050,[(0,r*.40),(1,r*.36)],'can2',n=28,bev=0)
def mount():
    """背中（後ろ）の台から前へ伸びて、砲箱を下から支える腕"""
    BONE[0]='mnt';s=S
    for g in(-1,1):bar(AX,PV,CX+g*46.8*s,CX+g*55*s,.125)
    BONE[0]='mnt';lathe(V((CX-47*s,AX.y,AX.z)),V((CX+47*s,AX.y,AX.z)),[(0,.082),(1,.082)],'can',n=36,bev=0)
    # 台の板と、軸をはさむ耳
    ZP=5.235;pl=hull([V((x,y,z)) for x in(-1.0,-.335) for y in(.47,.90) for z in(ZP-.045,ZP)]+[],'can',bev=.012);hull([V((x,y,ZP+h)) for x,y in((-.96,.50),(-.375,.50),(-.375,.87),(-.96,.87)) for h in(0,.022)],'can2',bev=.006)
    for x in(-.955,-.38):
        for y in(.505,.865):p=V((x,y,ZP+.02));lathe(p,p+V((0,0,.026)),[(0,.028),(.6,.028),(1,.020)],'can2',n=6,bev=0)
    for g in(-1,1):
        x=[CX+g*w*s for w in(25,36)];hull([V((u,AX.y+a,AX.z+b)) for u in x for a,b in [(.115*math.cos(t),.115*math.sin(t)) for t in [math.radians(15*i) for i in range(-1,14)]]]+[V((u,y,ZP+.02)) for u in x for y in(.53,.85)],'can',bev=.010)
    # バックパックへつなぐ支え（上の面・横の面）
    hull([V((x,y,z)) for x,y,z in((-.30,.44,5.20),(-.50,.44,5.20),(-.30,.72,5.20),(-.50,.72,5.20),(-.335,.47,5.23),(-.6,.47,5.23),(-.335,.80,5.23),(-.6,.80,5.23))],'can2',bev=.006)
    hull([V((x,y,z)) for y in(.52,.60) for x,z in((-.505,4.86),(-.545,4.86),(-.505,5.20),(-.93,5.20),(-.90,5.13))],'can',bev=.008);hull([V((x,y,z)) for x in(-.505,-.535) for y in(.46,.66) for z in(4.80,5.0)],'can',bev=.008)
    for y in(.49,.63):
        for z in(4.835,4.965):p=V((-.533,y,z));lathe(p,p-V((.018,0,0)),[(0,.018),(1,.012)],'can2',n=6,bev=0)
    # 太いホースと細い線
    R=M.Translation(PV)@M.Rotation(math.radians(-TILT),4,'X')@M.Translation(-PV);k=lambda w,x,y:R@V((PV.x+w*S,PV.y+(x-640)*S,PV.z-(y-608)*S))
    # 太いホース：背中の口 → 砲箱の下の口（両はしは口の中まで入れる）
    e,e1,e2=k(0,708,614),k(0,711,627),k(0,722,639)
    P=[V(q) for q in((-.35,.76,4.985),(-.35,.88,4.98),(-.38,1.02,5.00),(-.45,1.12,5.09),(-.55,1.17,5.23))]+[V((-.63,1.13,5.40)),e2,e1,e]
    BONE[0]='hose1';hose(P,.060,'hose',n=22,k=5,rib=.12)
    BONE[0]='mnt';lathe(V((-.35,.77,4.985)),V((-.35,.85,4.98)),[(0,.092),(.7,.092),(.75,.078),(1,.074)],'can',n=32,bev=0)
    # 細い線：台の板 → 砲箱の下
    a=V((-.80,.855,ZP));lathe(a,a+V((0,0,.05)),[(0,.034),(.5,.034),(.55,.027),(1,.025)],'can',n=20,bev=0)
    BONE[0]='hose2';hose([a+V((0,0,.02)),a+V((0,.03,.08)),a+V((-.01,.09,.17)),k(-20,704,638),k(-20,686,629),k(-20,680,616)],.017,'grip',n=12,k=6,rib=0);BONE[0]='mnt'
    for o in PARTS:pass
# ---- 盾。w=正面図の横（中心337）、y=高さ、h=外への高さ
K=.0098
def ears(p):
    """へこみのある多角形を三角に分ける"""
    cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);I=list(range(len(p)));T=[]
    if sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in I)<0:I.reverse()
    while len(I)>3:
        best=None
        for k in range(len(I)):
            a,b,c=I[k-1],I[k],I[(k+1)%len(I)];A=cr(p[a],p[b],p[c])
            if A<=1e-9:continue
            if any(cr(p[a],p[b],p[j])>=0 and cr(p[b],p[c],p[j])>=0 and cr(p[c],p[a],p[j])>=0 for j in I if j not in(a,b,c)):continue
            l=max(math.dist(p[a],p[b]),math.dist(p[b],p[c]),math.dist(p[c],p[a]));q=A/l/l
            if best is None or q>best[0]:best=(q,k,(a,b,c))
        T.append(best[2]);I.pop(best[1])
    return T+[tuple(I)]
def crest(q):
    """盾の鷲（設定画の px をなぞった形）"""
    import mathutils.geometry as mg
    W=[(347,502),(352,504),(356,501),(359,495),(358,488),(368,486),(382,484),(395.5,480),(391,487),(380,491),(366,492.3),(367,493.8),(391.5,493),(387,498.5),(377,500),(363.5,498.2),(364.5,501.2),(386.5,504),(381,509),(371,509.3),(359.5,504.4),(360.5,507.2),(379,514),(373,519),(365,517),(356,509),(356.5,511.6),(366,521),(358,524),(353,519),(350.3,512)]
    L=[(323,491.5),(326,487.5),(333,485.4),(342,486),(344,491),(344.5,497)]+W+[(349,519),(346.5,524),(353.5,531.5),(350,534.8),(344.8,530),(344.6,533),(349.6,547),(347,553),(340.6,541),(343.2,555),(337,563)]
    R=[(674-x,y) for x,y in W+[(349,519),(346.5,524),(353.5,531.5),(350,534.8),(344.8,530),(344.6,533),(349.6,547),(347,553),(340.6,541),(343.2,555)]][::-1]
    pol=[(x-337,y) for x,y in L+R+[(329.5,499),(331.5,495),(328,492.3)]]
    P=[pol]
    for g in(-1,1):
        for tip in((29,535),(29.5,540),(26.5,546),(17.5,546)):
            a=(18.5,535.5);d=(tip[0]-a[0],tip[1]-a[1]);l=math.hypot(*d);n=(-d[1]/l*1.5,d[0]/l*1.5);P.append([(g*x,y) for x,y in((a[0]+n[0],a[1]+n[1]),(tip[0]-d[0]*.2+n[0]*.8,tip[1]-d[1]*.2+n[1]*.8),tip,(tip[0]-d[0]*.2-n[0]*.8,tip[1]-d[1]*.2-n[1]*.8),(a[0]-n[0],a[1]-n[1]))])
        P.append([(g*x,y) for x,y in((13,530),(20,533),(20,538),(15,537))])
    for e_,p in enumerate(P):
        # まん中の折れ目で割れるように、横の線で細かく切ってから貼る
        bm=bmesh.new();vs=[bm.verts.new((x,y,0)) for x,y in p]
        [bm.faces.new([vs[i] for i in t]) for t in ears(p)]
        g_=lambda:list(bm.verts)+list(bm.edges)+list(bm.faces);bmesh.ops.bisect_plane(bm,geom=g_(),plane_co=(0,0,0),plane_no=(1,0,0))
        bm.verts.ensure_lookup_table();bm.verts.index_update();X=[(v.co.x,v.co.y) for v in bm.verts];FC=[tuple(v.index for v in f.verts) for f in bm.faces];E=[(e.verts[0].index,e.verts[1].index) for e in bm.edges if len(e.link_faces)==1];n=len(X);bm.free()
        mesh([q(x,y,.016+.0022*(e_%6)) for x,y in X]+[q(x,y,-.006) for x,y in X],FC+[tuple(n+i for i in f[::-1]) for f in FC]+[(a,b,n+b,n+a) for a,b in E],'gold',bev=0,smooth=20)
def shield(E_,d,o,f,eagle,s=.0042):
    BONE[0]='shield';t0=.0042*150;A=E_+d*t0
    # 前腕をくわえる帯の大きさを、今の前腕の形から決める
    vs=[((v.co-E_).dot(o),(v.co-E_).dot(f),(v.co-E_).dot(d)) for p in PARTS if p['bone']=='fore_L' for v in p.data.vertices];v_=[q for q in vs if abs(q[2]-t0)<.075]
    u0,u1,v0,v1=min(q[0] for q in v_)-.005,max(q[0] for q in v_)+.012,min(q[1] for q in v_)-.012,max(q[1] for q in v_)+.012;print('band',[round(q,3) for q in(u0,u1,v0,v1)])
    P=lambda u,v,t:E_+o*u+f*v+d*(t0+t);T=.034;c=.06
    sec=lambda e,t:[P(u,v,t) for u,v in((u0-e*.45+c,v0-e),(u1+e-c,v0-e),(u1+e,v0-e+c),(u1+e,v1+e-c),(u1+e-c,v1+e),(u0-e*.45+c,v1+e),(u0-e*.45,v1+e-c),(u0-e*.45,v0-e+c))]
    a,b=-.045,.045;loft([sec(0,a),sec(T,a),sec(T,b),sec(0,b),sec(0,a)],'gun',cap=False,bev=.006,ang=30)
    hull([P(u,v1+T+x,t) for x in(-.005,.022) for u in(-.02,.08) for t in(-.06,.06)],'can',bev=.006)
    up=(-d*.55+V((0,0,1))*.45).normalized();ya=math.radians(14);N=V((math.cos(ya),-math.sin(ya),0));N=(N-up*N.dot(up)).normalized();R=(-N).cross(up).normalized()
    O=A+o*(u1+T)+N*.25
    hh=lambda w:.17*(1-abs(w)/82);q=lambda w,y,h=0:O+R*(w*K)+up*((541-y)*K)+N*(h+hh(w));Z=lambda w,y,h:O+R*(w*K)+up*((541-y)*K)+N*h
    ou=[(0,418),(75,437),(81,545),(42,680),(0,707)];inn=[(0,429),(66,445),(70,546),(33,671),(0,693)]
    ring=lambda L:L+[(-w,y) for w,y in L[-2:0:-1]]
    def slab(L,h0,h1,m,**k):
        n=len(L);X=[q(w,y,h1) for w,y in L]+[q(w,y,h0) for w,y in L];half=lambda a:[tuple(a+i for i in range(0,n//2+1)),tuple([a+i for i in range(n//2,n)]+[a])]
        return mesh(X,half(0)+half(n)+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,**k)
    fr=slab(ring(inn),-.03,.0,'navy',bev=.006,ang=8)
    G=[];RO,RI=ring(ou),ring(inn);RI=[(w*.97,y+(1.5 if y<440 else -1.5 if y>690 else 0)) for w,y in RI]
    for (w,y),(a_,b_) in zip(RO+RO[:1],RI+RI[:1]):G.append([q(a_,b_,-.02),q(a_,b_,.026),q(w*.99+a_*.01,y,.026),q(w,y,.012),q(w,y,-.052),q(a_,b_,-.052)])
    loft(G,'gold',cap=False,bev=.007,ang=20)
    hull([q(g*w,y,h) for g in(-1,1) for w,y,h in((18,413.5,.0),(18,413.5,.045),(21.5,420,.0),(21.5,420,.045),(19,425,.055),(11,466,.03),(10,467,.0))]+[q(0,425,.062),q(0,466,.038)],'gold',bev=.010)
    hull([q(g*w,y,h) for g in(-1,1) for w,y,h in((6,651,.0),(6,652,.022),(12.5,690,.034),(12.5,690,.0),(2,707,.0))]+[q(0,652,.034),q(0,706,.034)],'gold',bev=.010)
    crest(q)
    for g in(-1,1):
        for w,y in((58,453),(58,557)):p=q(g*w,y,0);lathe(p,p+N*.022,[(0,5.6*K),(.6,5.6*K),(1,4*K)],'gun',n=26,bev=0);lathe(p+N*.021,p+N*.024,[(0,2.2*K),(1,2.2*K)],'dark',n=12,bev=0)
    # 裏の骨組み
    slab([(w*.985,y) for w,y in ring(inn)],-.055,-.03,'can2',bev=0);bk=-N;Bq=lambda w,y,h=.055:q(w,y,-h)
    st=lambda L,w=.055,t=.030,m='gray',**k:sweep([Bq(*p) for p in L],[bk]*len(L),w,t,m,**{'bev':.004,**k})
    rm=[(0,434),(61,449),(65,546),(30,667),(0,686)];st(ring(rm),.075,.036,closed=True)
    for g in(-1,1):
        st([(g*31,441),(g*31,500)]);st([(g*31,582),(g*31,664)]);st([(g*29,444),(0,468)],.035);st([(g*29,495),(0,468)],.035);st([(g*29,590),(0,618)],.035);st([(g*29,650),(0,618)],.035);st([(g*62,507),(g*38,517)],.06);st([(g*60,573),(g*38,562)],.06);st([(g*31,651),(0,651)],.05)
        for w,y in((55,450),(61,510),(59,573),(31,441),(31,651),(46,618)):p=Bq(g*w,y,.088);lathe(p-bk*.01,p+bk*.010,[(0,4*K),(.7,4*K),(1,2.6*K)],'gun',n=16,bev=0)
    for w,y in((0,468),(0,618),(0,682)):p=Bq(w,y,.08);lathe(p-bk*.01,p+bk*.012,[(0,6*K),(.7,6*K),(1,4*K)],'gray',n=20,bev=0)
    # 取り付けの枠と、2本の持ち手
    zb=-.005;fb=lambda L,h0=-.03,h1=.03,m='can',**k:hull([Z(w,y,zb-h) for w,y in L for h in(h0,h1)],m,**{'bev':.007,**k})
    fb([(-42,500),(-36,493),(36,493),(42,500),(42,517),(-42,517)],-.06);fb([(-42,585),(-36,591),(36,591),(42,585),(42,569),(-42,569)],-.06)
    for g in(-1,1):
        fb([(g*42,500),(g*25,500),(g*25,585),(g*42,585)],-.06)
        for y in(500,585):p=Z(g*34,y,zb-.03);lathe(p,p+bk*.018,[(0,4.5*K),(.6,4.5*K),(1,3*K)],'gun',n=20,bev=0)
        for y in(510,574):hull([Z(g*31+w,y+e,zb-h) for w in(-6,6) for e in(-5,5) for h in(.02,.175)],'can',bev=.010)
        lathe(Z(g*31,512,zb-.125),Z(g*31,572,zb-.125),[(0,4.6*K),(.04,5*K),(.96,5*K),(1,4.6*K)],'grip',n=24,bev=0);[lathe(Z(g*31,y-1.6,zb-.125),Z(g*31,y+1.6,zb-.125),[(0,5*K),(.2,5.7*K),(.8,5.7*K),(1,5*K)],'grip',n=24,bev=0) for y in range(519,567,5)]
    # 帯と枠をつなぐ足
    base=A+o*(u1+T*.5)
    for y in(505,579):
        tq=Z(0,y,zb-.03);z_=(tq-A).dot(up)
        hull([Z(w,y+e,zb-h) for w in(-13,13) for e in(-5,5) for h in(.0,.035)]+[base+f*v+d*t for v in(-.10,.10) for t in((-.045,-.02) if y<541 else (.02,.045))],'can2',bev=.008)
    hull([base+o*x+f*v+d*t for x in(-.01,.035) for v in(-.12,.12) for t in(-.06,.06)],'can',bev=.008)
    # 予備の弾
    for i in range(4):
        for j in range(5):p=Bq(28+ (j-2)*4.6 -10,606+i*7,.08);lathe(p-up*.022,p+up*.022,[(0,1.7*K),(.8,1.9*K),(1,1.2*K)],'gold',n=8,bev=0)
