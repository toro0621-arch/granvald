"""カラドリウスの頭と襟（設定画 docs/ref/caladrius-head-sheet.jpg の四面図の画素から）
点は (u,v,d)：u＝正面図の中心からの横のずれ、v＝図の高さ、d＝側面図の横の位置（左＝前）"""
from lib import *
S=.0028;EY=-.145;EZ=5.375
def Q(u,v,d,g=1):return V((u*S*g,EY+(d-525)*S,EZ-(v-383)*S))
def ip(T,x):
    if x<=T[0][0]:return T[0][1]
    for (a,p),(b,q) in zip(T,T[1:]):
        if x<=b:return p+(q-p)*(x-a)/(b-a)
    return T[-1][1]
def cr(T,x,n=0):
    """なめらかな補間（キャットマル）"""
    X=[t[0] for t in T];x=max(X[0],min(X[-1],x))
    for i in range(len(T)-1):
        if x<=X[i+1]:break
    a,b=T[i],T[i+1];h=b[0]-a[0];t=(x-a[0])/h;sl=lambda j:(T[min(j+1,len(T)-1)][1]-T[max(j-1,0)][1])/(T[min(j+1,len(T)-1)][0]-T[max(j-1,0)][0])
    return (2*t**3-3*t*t+1)*a[1]+(t**3-2*t*t+t)*h*sl(i)+(-2*t**3+3*t*t)*b[1]+(t**3-t*t)*h*sl(i+1)
def nrm(F,u,v,out):
    e=.6;c=abs(u)<.01;w=(0 if c else e);n=(F(u+e,v)-F(u-w,v)).cross(F(u,v+e)-F(u,v-e)).normalized();n=n if n.dot(out)>0 else -n
    if c:k=max(.45,(n.y*n.y+n.z*n.z)**.5);n=V((0,n.y,n.z)).normalized()/k      # まんなかの折れ目：左右の板がぴったり合う向き
    return n
def slab(G,N,t0,t1,m,cut=None,**k):
    """点の並び G（行×列）と向き N から、t0〜t1 の厚みの板"""
    r,c=len(G),len(G[0]);vs=[G[j][i]+N[j][i]*t for t in(t0,t1) for j in range(r) for i in range(c)];o=r*c;fs=[]
    for j in range(r-1):
        for i in range(c-1):
            a=j*c+i;fs+=[(a,a+1,a+c+1,a+c),(o+a,o+a+c,o+a+c+1,o+a+1)]
    for j in range(r-1):
        for a in(j*c,j*c+c-1):fs.append((a,a+c,o+a+c,o+a))
    for i in range(c-1):
        for a in(i,(r-1)*c+i):fs.append((a,a+1,o+a+1,o+a))
    if not cut:return mesh(vs,fs,m,**k)
    me=D.meshes.new('m');me.from_pydata([tuple(v) for v in vs],[],fs);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();ob=D.objects.new('t',me);C.scene.collection.objects.link(ob)
    for q in cut:
        w=ob.modifiers.new('b','BOOLEAN');w.object=q;w.operation='DIFFERENCE';w.solver='EXACT'
    C.view_layer.update();n=D.meshes.new_from_object(ob.evaluated_get(C.evaluated_depsgraph_get()));D.objects.remove(ob)
    for q in cut:D.objects.remove(q)
    n.materials.clear();return finish(n,m,**k)
def prism(L,N,a,b):
    n=len(L);vs=[p+q*t for t in(a,b) for p,q in zip(L,N)];me=D.meshes.new('c');me.from_pydata([tuple(v) for v in vs],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();o=D.objects.new('c',me);C.scene.collection.objects.link(o);return o
def capsule(a,b,w,n=6):
    (x0,y0),(x1,y1)=a,b;t=math.atan2(y1-y0,x1-x0);w/=2;L=[]
    for (cx,cy),o in(((x1,y1),t-math.pi/2),((x0,y0),t+math.pi/2)):
        for i in range(n+1):q=o+math.pi*i/n;L.append((cx+w*math.cos(q),cy+w*math.sin(q)))
        ex,ey=(x0-x1,y0-y1) if cx==x1 and cy==y1 else (x1-x0,y1-y0);bx,by=L[-1];L+=[(bx+ex*q/5,by+ey*q/5) for q in range(1,5)]
    return L
class Skin:
    """(u,v) の面。左右対称は g で"""
    def __init__(s,d,g,out):s.d=d;s.g=g;s.out=lambda u:V((g*.4 if out is None else out[0]*g,-1 if out is None else out[1],.0 if out is None else out[2]))
    def P(s,u,v):return Q(u,v,s.d(u,v),s.g)
    def N(s,u,v):return nrm(s.P,u,v,s.out(u))
    def grid(s,UV):return [[s.P(*p) for p in r] for r in UV],[[s.N(*p) for p in r] for r in UV]
    def patch(s,UV,t0,t1,m,cut=None,**k):return slab(*s.grid(UV),t0,t1,m,cut,**k)
    def poly(s,L,t0,t1,m,**k):
        """輪郭だけの小さな板"""
        n=len(L);A=[s.P(*p)+s.N(*p)*t0 for p in L];B=[s.P(*p)+s.N(*p)*t1 for p in L];return mesh(A+B,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,**k)
    def hole(s,a,b,w):return prism([s.P(*p) for p in capsule(a,b,w)],[s.N(*p) for p in capsule(a,b,w)],-.06,.03)
    def rim(s,a,b,w,back=.0155):
        L=capsule(a,b,w+1.3);sweep([s.P(*p) for p in L],[s.N(*p) for p in L],.0038,.0022,'edge',closed=True,inset=.004,bev=0)
        L=capsule(a,b,w+5);q=s.poly(L,-back-.004,-back,'dark',bev=0)
    def bolt(s,u,v,r=.0095):
        p=s.P(u,v);n=s.N(u,v);sweep([p+(a*math.cos(t)+b*math.sin(t))*r*1.32 for a,b,_ in[frame(n)] for t in[2*math.pi*i/16 for i in range(16)]],[n]*16,.0035,.0016,'dark',closed=True,bev=0)
        lathe(p-n*.004,p+n*.0065,[(0,r),(.6,r),(1,r*.7)],'navy2',n=14,bev=0);a,b,_=frame(n);sweep([p+n*.0066-a*r*.5,p+n*.0066+a*r*.5],[n,n],r*.26,.001,'dark',bev=0)
def dense(L,st):
    o=[]
    for a,b in zip(L,L[1:]):
        k=max(1,round(math.dist(a,b)/st));o+=[tuple(p+(q-p)*i/k for p,q in zip(a,b)) for i in range(k)]
    return o+[L[-1]]
def inset2(L,w,side):
    """(u,v) の折れ線を side の側へ w だけずらす（角は留め継ぎ）"""
    o=[]
    for i,p in enumerate(L):
        a=V((L[i][0]-L[i-1][0],L[i][1]-L[i-1][1])) if i else None;b=V((L[i+1][0]-p[0],L[i+1][1]-p[1])) if i<len(L)-1 else None
        na=[V((-q.y,q.x)).normalized()*side for q in(a,b) if q is not None];n=(na[0]+na[-1]).normalized();W=w(i/(len(L)-1)) if callable(w) else w;n=n*(W/max(.5,n.dot(na[0])));n=V((0,abs(W)*(1 if n.y>0 else -1)/max(.5,abs(na[0].y)))) if abs(p[0])<.01 else n;o.append((p[0]+n.x,p[1]+n.y))
    return o
def head():
    BONE[0]='head'
    # ---- 頭の丸い部分
    cd,cv=508,362;RX,RY,RU=100,103,94
    def el(a,b,k=1):   # a＝前後まわり（0＝前 90＝上 180＝後ろ）、b＝横への傾き
        return V((RU*k*math.sin(b),cv-RY*k*math.cos(b)*math.sin(a),cd-RX*k*math.cos(b)*math.cos(a)))
    n=48;rg=[]
    for j in range(15):
        z=math.sin(math.pi/2*j/14);r=max(.012,math.cos(math.pi/2*j/14));rg.append([Q(RU*r*math.cos(t),cv-RY*z,cd+RX*r*math.sin(t)) for t in [2*math.pi*i/n for i in range(n)]])
    lo=[[Q(RU*k*math.cos(t),v,cd+RX*k*math.sin(t)) for t in [2*math.pi*i/n for i in range(n)]] for v,k in((425,.86),(395,.95),(375,.995))]
    VT=[(0,288),(20,302),(46,320),(65,331.5),(80,343),(90,348),(100,356)]
    def tuck(p):      # 顔の前は、バイザーの裏へ引っこめる（目のおくが見えるように）
        u=abs(p.x)/S;v=383+(EZ-p.z)/S;d=525+(p.y-EY)/S;t=max(0,min(1,(v-ip(VT,u)-20)/12));t=t*t*(3-2*t)
        return V((p.x*(1-.12*t if d<512 else 1),p.y+max(0,516-d)*S*t,p.z)) if d<516 else p
    dome=loft([[tuck(p) for p in q] for q in lo+rg],'fnavy',bev=0,ang=60,smooth=60)
    ep=lambda p:Q(*p);en=lambda a,b:(ep(el(a,b,1.02))-ep(el(a,b,1))).normalized()
    D2=math.radians
    # まんなかの盛り上がった帯
    A=[D2(38+i*5) for i in range(27)];B=[D2(-13+26*i/6) for i in range(7)]
    slab([[ep(el(a,b)) for b in B] for a in A],[[en(a,b) for b in B] for a in A],-.02,.011,'fnavy',bev=.012,ang=40)
    def groove(L,w=.0062):sweep([ep(el(a,b)) for a,b in L],[en(a,b) for a,b in L],w,.0012,'dark',bev=0,inset=.003)
    def ridge(L):
        return
        sweep([ep(el(a,b)) for a,b in L],[en(a,b) for a,b in L],.0035,.0018,'edge',bev=0,inset=.003)
    for g in(-1,1):
        L=[(D2(35+i*4),g*D2(40)) for i in range(31)];groove(L);ridge([(a,b+g*D2(1.6)) for a,b in L])
        L=[(D2(62+18*q),g*D2(13+66*q)) for q in[i/16 for i in range(17)]];groove(L);ridge([(a+D2(1.8),b) for a,b in L])
    # 額の横のすき間（2本ずつ）
    for g in(-1,1):
        def inv(v,d):    # 側面図の位置から、丸い面の上の点
            y=(cv-v)/RY;x=(cd-d)/RX;return Q(RU*math.sqrt(max(.001,1-x*x-y*y)),v,d,g)
        c0=ep(V((0,cv,cd)))
        for a,b in(((447,327),(467,309)),((464,336),(480,322))):
            L=[inv(v,d) for d,v in capsule(a,b,6.2)];N=[(p-c0).normalized() for p in L];mid=sum(L,V((0,0,0)))/len(L);n_=(mid-c0).normalized()
            w0=[(d,v) for d,v in capsule(a,b,6.2)];mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
            rr_=[[inv(my+(v-my)*q,mx+(d-mx)*q) for d,v in w0] for q in(1,.75,.5,.25,.02)];nl=len(w0);vs=[p+(p-c0).normalized()*.0022 for r in rr_ for p in r]
            mesh(vs,[(j*nl+i,j*nl+(i+1)%nl,(j+1)*nl+(i+1)%nl,(j+1)*nl+i) for j in range(4) for i in range(nl)]+[tuple(range(4*nl,5*nl))],'dark',out=lambda f:n_,bev=0)
            L=[inv(v,d) for d,v in capsule(a,b,7.6)];sweep(L,[(p-c0).normalized() for p in L],.004,.005,'fnavy',closed=True,bev=.001);L=[inv(v,d) for d,v in capsule(a,b,9)];sweep(L,[(p-c0).normalized() for p in L],.0020,.0016,'edge',closed=True,bev=0)
        p=inv(342,497);n_=(p-c0).normalized();lathe(p-n_*.004,p+n_*.007,[(0,.0095),(.6,.0095),(1,.0065)],'navy2',n=14,bev=0)
    # ---- 額の立ち飾り（まんなかで折れた三角の板）
    R_=[(0,239,450),(0,250,436),(0,268,420),(0,284,409),(0,302,401)];E_=[(1.2,240,451),(11,254,455.5),(20.5,271,464),(20.5,287,446),(19,306,428)]
    for g in(-1,1):
        G=[[Q(*[a+(b-a)*t for a,b in zip(r,e)],g) for t in(0,.33,.66,1)] for r,e in zip(R_,E_)];N=[]
        for j in range(5):
            a=G[min(j+1,4)][0]-G[max(j-1,0)][0];b=G[max(j,1)][3]-G[max(j,1)][0];q=a.cross(b).normalized();q=q if q.dot(V((g,-.6,0)))>0 else -q;N.append([q]*4)
        slab(G,N,-.016,0,'fnavy',bev=.004)
        fr=[[p[0],p[0]+(p[3]-p[0]).normalized()*min(.0105,(p[3]-p[0]).length)] for p in G];slab(fr,[r[:2] for r in N],-.004,.0075,'fgold',bev=.002)
        e=[[p[3],p[3]+(p[0]-p[3]).normalized()*min(.0085,(p[3]-p[0]).length)] for p in G[:3]];slab(e,[r[:2] for r in N[:3]],-.004,.0075,'fgold',bev=.002)
    import face;face.face()
    # ---- 耳の丸い部分とアンテナ
    for g in(-1,1):
        ax=lambda u:Q(u,383.5,526,g);k=lambda u0,u1,pr,m,**kw:lathe(ax(u0),ax(u1),pr,m,n=44,**kw)
        k(78,101,[(0,36*S),(.72,36*S),(.90,34*S),(1,31.5*S)],'fnavy',bev=.004);k(100,103.2,[(0,29.5*S),(1,29.5*S)],'dark',bev=0);k(100,111,[(0,26.5*S),(.55,26.5*S),(.85,25*S),(1,22.5*S)],'fnavy',bev=.003)
        k(96,103,[(0,33*S),(.7,32.2*S),(1,30.5*S),(1,29.3*S),(0,29.3*S)],'navy2',bev=.0015)
        o=ax(111)
        for a,b in(((534,376),(542,367)),((513,400),(521,392))):sweep([Q(111.2,a[1],a[0],g),Q(111.2,b[1],b[0],g)],[V((g,0,0))]*2,.011,.0015,'dark',bev=0)
        for d,v in((516,368),(538,398),(507,384),(545,386)):lathe(Q(110,v,d,g),Q(112.4,v,d,g),[(0,.0055),(1,.0045)],'gun',n=12,bev=0)
        # アンテナ：根元と、先のとがった羽
        A_=lambda u,v,d:Q(u,v,d,g)
        hull([A_(u,v,d) for u0,u1,v,d in((94,104,364,527),(94,104,366,548),(95,104.5,340,537),(95,104.5,346,555)) for u in(u0,u1)],'gun',bev=.004)
        hull([A_(u,v,d) for u0,u1,v,d in((94.5,105,340,536.5),(94.5,105,346.5,556),(109,113.5,274,570.5),(109,113.5,278,579.5),(109.6,112.8,270,574.5)) for u in(u0,u1)],'fnavy',bev=.0125)
        sweep([A_(105.4,342,539),A_(105.4,347.5,554.5)],[V((g,0,.15))]*2,.004,.0015,'dark',bev=0)
    # ---- 後ろ頭の板（首をおおう、すそが開いた板）
    TH=[-90+i*7.5 for i in range(25)]
    def ring(U,d0,d1,vs_,vc,p=1):
        o=[]
        for t in TH:
            c=abs(math.cos(D2(t)));sgn=1 if t>0 else -1;s_=abs(math.sin(D2(t)));o.append((U*s_**.8*sgn,vc+(vs_-vc)*(s_**p),d0+(d1-d0)*c**.9))
        return o
    ra=ring(92,541,611,381,353,2);rb=ring(87.5,535,600.5,432,417,2);rc=ring(91,543,615,467,451,2)
    G=[]
    for A,B in((ra,rb),(rb,rc)):
        for q in range(4):G.append([Q(*[a+(b-a)*q/4 for a,b in zip(x,y)]) for x,y in zip(A,B)])
    G.append([Q(*x) for x in rc]);c_=Q(0,400,520)
    # 前のはしの下の角を落とす
    N=[]
    for j,r in enumerate(G):
        o=[]
        for i in range(len(r)):
            q=(G[min(j+1,len(G)-1)][i]-G[max(j-1,0)][i]).cross(r[min(i+1,len(r)-1)]-r[max(i-1,0)]).normalized();o.append(q if q.dot((r[i]-c_)*1)>0 else -q)
        N.append(o)
    slab(G,N,-.014,.006,'fnavy',bev=.005,ang=40);bg=PARTS[-1]
    fold=[p+n_*.0055 for p,n_ in zip(G[4],N[4])];sweep(fold,N[4],.004,.0016,'dark',bev=0);sweep([p-V((0,0,.005)) for p in fold],N[4],.0034,.0018,'edge',bev=0)
    gs=lambda P,I,M,w:slab([[p,p+(i-p).normalized()*w] for p,i in zip(P,I)],[[m,m] for m in M],-.016,.0125,'fgold',bev=.0025)
    gs(G[-1],G[-3],N[-1],.0165)
    for e in(0,-1):gs([r[e] for r in G[4:]],[r[1 if e==0 else -2] for r in G[4:]],[r[e] for r in N[4:]],.013)
    T_=bvh(bg)
    def bb_(x,v,r=.0095):
        h=T_.ray_cast(Q(x,v,800),V((0,-1,0)));
        if h[0]is None:print('BB',x,v);return
        q=h[1] if h[1].y>0 else -h[1];lathe(h[0]-q*.004,h[0]+q*.0065,[(0,r),(.6,r),(1,r*.7)],'navy2',n=14,bev=0)
    for x,v in((-59,374),(59,374),(54,411),):bb_(x,v)
    draw(bg,[Q(-34,403,800),Q(-57,407,800),Q(-55,419,800),Q(-32,415,800)],(0,-1,0),.0035,.003,'edge',closed=True,step=.01,bev=0,far=3)
    for q in range(3):draw(bg,[Q(-35.5,406+q*3.7,800),Q(-54.5,409.4+q*3.7,800)],(0,-1,0),.0075,.0012,'dark',step=.01,bev=0,far=3)
    for g in(-1,1):
        for d,v in((570,391),(583,419),(545,447)):
            h=T_.ray_cast(Q(200,v,d,g),V((-g,0,0)))
            if h[0] is None:continue
            q=h[1] if h[1].x*g>0 else -h[1];lathe(h[0]-q*.004,h[0]+q*.0065,[(0,.0085),(.6,.0085),(1,.006)],'navy2',n=14,bev=0)
    plume()
def plume():
    a=Q(0,272,526);b=Q(0,243,532);ax=(b-a).normalized()
    lathe(a,b,[(0,24*S),(.22,24*S),(.30,20.5*S),(1,18.5*S)],'gun',n=36);lathe(b-ax*.012,b+ax*.010,[(0,19.5*S),(.2,21.5*S),(.8,21.5*S),(1,19*S)],'fgold',n=36,bev=.003)
    for g in(-1,1):
        p=Q(17.5,256,538,g);q=V((g*.8,.6,0)).normalized();lathe(p-q*.01,p+q*.012,[(0,.008),(1,.006)],'navy2',n=12,bev=0)
    rn=random.Random(11);s,u,_=frame(ax);base=b+ax*.006
    def lock(P,w,th,tw=0):
        n=22;rg=[];up=V((1,0,0))
        for i in range(n+1):
            t=i/n;c0=bez(P,t);tg=(bez(P,min(1,t+.02))-bez(P,max(0,t-.02))).normalized();sd=(up-tg*up.dot(tg));sd=(sd if sd.length>.15 else V((0,1,0))-tg*tg.y).normalized();n_=sd.cross(tg).normalized();q=tw*t;sd,n_=sd*math.cos(q)+n_*math.sin(q),n_*math.cos(q)-sd*math.sin(q)
            k=(.30+.70*min(1,t*3.2)**.8)*min(1,(1-t)*2.6)**.85+.004
            rg.append([c0+sd*math.cos(e)*w*k+n_*math.sin(e)*th*k for e in [2*math.pi*e/8 for e in range(8)]])
        return loft(rg,'white',bev=0,smooth=80)
    j=lambda q:rn.uniform(-q,q)
    def L(e,f,tip,w,th,tw=0,fw=0):
        """e＝左右 f＝0 外がわの長い毛〜1 内がわ。側面図の流れに沿わせる"""
        o=base+u*((.5-f)*.052)*-1+s*(e*.040)
        c1=Q(e*34+j(5),198+26*f+fw+j(5),508+52*f+j(4));c2=Q(e*54+j(6),138+92*f+24*e*e+j(8),588+18*f+j(6));c3=Q(e*48+j(6),205+88*f+16*e*e+j(9),668-36*f+j(6));c4=Q((e*40+tip[0])/2,max(300,tip[1]-62),min(tip[2],672)-26-10*f)
        lock([o,c1,c2,c3,c4,Q(*tip)],w,th,tw)
    # 本体のたば（下へ流れる）
    for i in range(54):
        f=rn.random();e=rn.uniform(-1,1);q=rn.random()**.7;v=305+q*(132-20*f)+j(8);d=686-58*f+(8 if q>.6 else 0)+j(9);L(e,f,(e*34*(1.2-1.0*q)+j(6),v,d+14*q),rn.uniform(.046,.074),rn.uniform(.018,.030),j(.6))
    # はねる毛先（外がわ）
    for e,f,t,w in((.1,0,(4,436,706),.055),(-.25,.05,(-10,421,690),.05),(.35,.1,(16,402,694),.05),(-.5,.05,(-24,370,690),.05),(.55,.0,(32,343,707),.05),(-.1,-.05,(0,262,708),.05),(.7,.0,(52,254,694),.045),(-.75,.1,(-48,300,688),.045),(.2,-.1,(12,344,708),.05),(-.35,.8,(-16,410,634),.04),(.4,.9,(18,390,626),.04),(0,1,(2,330,606),.038)):L(e,f,t,w,.022)
    for P,w in(([base,Q(4,190,502),Q(6,168,560),Q(8,190,625),Q(6,177,669)],.050),([base,Q(-6,196,505),Q(-4,172,535),Q(2,172,560),Q(4,150,576)],.040),([base,Q(-14,210,500),Q(-26,190,506),Q(-30,182,515),Q(-34,168,525)],.030),([base,Q(26,205,512),Q(50,176,545),Q(72,190,575),Q(88,172,590)],.036),([base,Q(-30,206,512),Q(-56,190,535),Q(-60,215,560),Q(-66,262,560)],.036),([base,Q(36,205,520),Q(66,190,548),Q(76,225,570),Q(92,262,575)],.036),([base,Q(-24,200,515),Q(-50,175,540),Q(-58,185,560),Q(-52,168,575)],.030)):lock(P,w,.020)
    # 根元をうめる
    for i in range(16):
        t=2*math.pi*i/16;o=base+(s*math.cos(t)+u*math.sin(t))*.042;e=math.cos(t);lock([o,o+ax*.10+s*e*.05,Q(e*48,186+j(6),540+12*math.sin(t)),Q(e*56,196+j(10),600+j(10)),Q(e*52,250+j(20),640+j(14))],.044,.022)
ZC=.0019;Z0=EZ-(500-383)*S+.050
def K(u,v,d,g=1):
    d=min(d,560)+max(0,d-560)*.8;return V((u*S*g,EY+(d-525)*S-.012,Z0-(v-500)*ZC))
def neck():
    """首と襟。全身の首は設定画の頭部図より短いので、高さだけ詰める"""
    BONE[0]='body'
    core=loft([[K(u*q,v,d0+(dd)*q) for u,dd in((30,-46),(46,-26),(48,10),(36,30),(-36,30),(-48,10),(-46,-26),(-30,-46))] for v,q,d0 in((420,.92,538),(500,.96,532),(560,1.05,522),(625,1.15,515))],'inner',bev=.008)
    # 前の重なった板
    for v0,v1,w,d in((478,520,25,488),(512,548,28,482),(540,578,30,475)):
        hull([K(x*g,v,dd) for g in(-1,1) for x,v,dd in((w,v0,d+10),(w,v1-13,d),(w-10,v1,d-3),(0,v0,d+4),(0,v1,d-5),(w,v0,d+22),(w-8,v1,d+18))],'navy2',bev=.0125)
    for g in(-1,1):
        for v0,v1 in((470,500),(504,532)):hull([K(u,v,d,g) for u,v,d in((44,v0,512),(44,v1,506),(48,v0+3,528),(49,v1,522),(46,v0,545),(47,v1,540),(36,v0,520),(36,v1,520))],'gun',bev=.006)
        # 油圧の棒
        a=K(45,452,506,g);b=K(27,586,466,g);lathe(a,b,[(0,9*S),(.40,9*S),(.42,7*S),(.46,7*S),(.47,8.5*S),(.52,8.5*S),(.53,4.8*S),(.84,4.8*S),(.85,7.5*S),(1,7.5*S)],'gun',n=20,bev=.0015);lathe(a+(b-a)*.53,a+(b-a)*.84,[(0,5*S),(1,5*S)],'steel2',n=18,bev=0)
        a=K(33,450,560,g);b=K(34,520,575,g);lathe(a,b,[(0,8*S),(.6,8*S),(.62,9*S),(.8,9*S),(.82,8*S),(1,8*S)],'gun',n=18,bev=.0015)
    loft([[K(u*q*math.cos(t),v,528+dd*q*math.sin(t)) for t in [2*math.pi*i/24 for i in range(24)]] for v,q,u,dd in((542,.94,66,62),(556,1.04,66,62),(612,1.04,66,62))],'inner',bev=.004)
    # ---- 襟：前の板
    top=[(0,585,431),(22,581,442),(43,575.5,455)];bot=[(0,632,409),(26,625,428),(51,617,449)]
    for g in(-1,1):
        G=[[K(*[a+(b-a)*q/4 for a,b in zip(t,b_)],g) for q in range(5)] for t,b_ in zip(top,bot)];G.append([K(*[a+(b-a)*q/4 for a,b in zip((50,588,459),(58,603,456))],g) for q in range(5)])
        n0=(G[2][0]-G[0][0]).cross(G[0][4]-G[0][0]).normalized();n0=n0 if n0.y<0 else -n0;N=[[n0]*5 for _ in G]
        slab(G[:3],N[:3],-.024,.006,'fnavy',bev=.0125,ang=24);hull([p+n0*t for p in(G[2][0],G[2][4],G[3][0],G[3][4]) for t in(-.022,.005)],'fnavy',bev=.0125)
        slab([[r[0],r[0]+(r[4]-r[0]).normalized()*.0135] for r in G[:3]],[r[:2] for r in N[:3]],-.02,.0135,'fgold',bev=.0025)
        c=G[0];e=(G[2][0]-G[0][0]).normalized();dn=(c[4]-c[0]).normalized();slab([[c[0]+dn*t,c[0]+dn*t+e*w] for t,w in((.008,.036),(.020,.020),(.032,.010),(.046,.001))],[[n0,n0]]*4,-.004,.0125,'fgold',bev=.0015)
        for r in((42,583.5,451),(46,606,449)):
            p=K(*r,g)+n0*.004;lathe(p-n0*.006,p+n0*.006,[(0,.0092),(.6,.0092),(1,.006)],'navy2',n=14,bev=0)
    # 襟：左右の板（開いた口のふちが金）
    A=[(43,502,601),(62,506.5,579),(75,514,553),(79,523,529),(74,538,503),(62,551,480),(52,560,463),(50.5,581,458),(62,604,454)]
    M_=[(53,525,612),(79,526,592),(92,530,556),(96,537,529),(92,550,503),(84,561,484),(76,569,472),(70,585,464),(64,606,455)]
    E2=[(63,551,618),(97,561,592),(111,549,560),(111,552,530),(107,563,508),(101,577,494),(94,589,482),(82,599,468),(66,608,456)]
    for g in(-1,1):
        G=[]
        for a,m,e in zip(A,M_,E2):
            G.append([K(*q,g) for q in(a,tuple((x+y)/2 for x,y in zip(a,m)),m,tuple((x+y)/2 for x,y in zip(m,e)),e)])
        cc=K(0,560,525);N=[]
        for j,r in enumerate(G):
            o=[]
            for i in range(5):
                q=(G[min(j+1,8)][i]-G[max(j-1,0)][i]).cross(r[min(i+1,4)]-r[max(i-1,0)]);q=q.normalized() if q.length>1e-9 else V((0,-.3,1)).normalized();w=V((g*.5,-.2,1));o.append(q if q.dot(w)>0 else -q)
            N.append(o)
        N[8]=N[7]
        slab(G,N,-.020,.004,'fnavy',bev=.0125,ang=30,smooth=30);pl=PARTS[-1]
        # 外がわの、下へ折れたふち
        sk=[r[4] for r in G];slab([[p+V((0,0,.002)),p+V((-g*.006,0,-.034 if 0<i<8 else -.016))] for i,p in enumerate(sk)],[[V((p.x*1.2,p.y+.1,0)).normalized()]*2 for p in sk],-.012,.005,'navy2',bev=.004)
        slab([[r[0],r[0]+(r[1]-r[0]).normalized()*.0135] for r in G],[r[:2] for r in N],-.022,.0115,'fgold',bev=.0025)
        for j,i,q in((6,1,.6),(7,2,.3),(3,2,.0),(1,2,0)):
            p=G[j][i].lerp(G[j][i+1],q)+N[j][i]*.003;n0=N[j][i];lathe(p-n0*.006,p+n0*.006,[(0,.0092),(.6,.0092),(1,.006)],'navy2',n=14,bev=0)
    # 襟：後ろの板
    G=[[K(u*q,v,d-abs(q)*dd) for q in(-1,-.6,-.2,.2,.6,1)] for u,v,d,dd in((44,501,604,5),(53,522,612,5),(62,545,621,6),(58,560,623,6))];n0=lambda p:V((p.x*1.5,1,.35)).normalized()
    slab(G,[[n0(p) for p in r] for r in G],-.018,.007,'fnavy',bev=.0125,ang=30);sweep([p+V((0,-.004,.0)) for p in G[0]],[V((0,.3,1)).normalized()]*6,.016,.009,'fgold',bev=.002)
