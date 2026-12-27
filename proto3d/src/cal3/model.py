"""カラドリウス（設定資料の四面図どおり）"""
from lib import *
from rig import STOW,SN,SW,SC
F=(0,1,0);BK=(0,-1,0);RS=(1,0,0)   # 正面から・背面から・機体の右から見る向き
def trim(E,I,cen,w,t=.018,inset=.02,sub=2,m='gold',bev=.005):
    """E＝縁の頂点、I＝その縁から面の内側へ向かう先の頂点。帯の外側を縁にぴったり合わせる"""
    E=[V(p) for p in E];I=[V(p) for p in I];cen=V(cen);N=[];Q=[];ww=w if callable(w) else (lambda q:w);k_=len(E)-1
    for i,(a,b) in enumerate(zip(E,I)):Q.append(a+(b-a).normalized()*ww(i/k_)*.5)
    for i in range(len(E)):
        n=V((0,0,0))
        for j in(i-1,i):
            if 0<=j<len(E)-1:
                f=(E[j+1]-E[j]).cross(I[j]-E[j]);f=f.normalized() if f.length>1e-6 else V((0,0,0));o=(E[j]+E[j+1])/2-cen;n+=f if f.dot(o)>0 else -f
        N.append(n.normalized())
    P=[];M_=[]
    for a,b,c,d in zip(Q,Q[1:],N,N[1:]):
        for q in range(sub):P.append(a.lerp(b,q/sub));M_.append(c.lerp(d,q/sub).normalized())
    return sweep(P+[Q[-1]],M_+[N[-1]],w,t,m,inset=inset,bev=bev)
def tile(obs,pts,ray,h=.012,m='navy',gap=.008):
    """面に貼りつく小さな板。まわりに黒い溝がつく"""
    T_=bvh(obs);ray=V(ray).normalized();P=[];n=V((0,0,0))
    for p in pts:
        q=T_.ray_cast(V(p)-ray*6,ray)
        if q[0] is None:print('TILE',p);return
        P.append(q[0]);n+=q[1] if q[1].dot(ray)<0 else -q[1]
    n=n.normalized();c=sum(P,V((0,0,0)))/len(P);draw(obs,[c+(p-c)*(1+gap/(p-c).length) for p in P],ray,gap*1.6,.004,'dark',closed=True,step=.02,bev=0)
    return hull([p-n*.02 for p in P]+[c+(p-c)*.97+n*h for p in P],m,bev=.0125)
from head3 import head,neck
def hinge(a,b,root,r=.036,m='gun'):
    """ちょうつがい：a→b が軸。root=(腰の側へ向かうずれ)。外の筒2つと中の筒1つ、腰から出る腕2本"""
    a,b,root=V(a),V(b),V(root);d=b-a;keep=BONE[0]
    lathe(a+d*.30,a+d*.70,[(0,r*.90),(.08,r),(.92,r),(1,r*.90)],m,n=20)      # アーマーの側の筒
    BONE[0]='hip';cyl(a-d*.05,b+d*.05,r*.45,'steel2',n=14)                          # 軸
    for t in(.14,.86):
        c=a+d*t;h=d*.115;lathe(c-h,c+h,[(0,r*.92),(.12,r*1.06),(.88,r*1.06),(1,r*.92)],m,n=20)
        u=root.cross(d).normalized()*r*.72;hull([p+e*h*.9+f*u for p in(c,c+root) for e in(-1,1) for f in(-1,1)],m,bev=.006)
    BONE[0]=keep
def torso():
    import body3;body3.torso()
def skirt():
    import body3;body3.skirt()
def arm():
    import body3;body3.shoulder()
    import armp;armp.arm();BONE[0]='fore_R'
    import hand as Hn;Hn.cuff(V((-1.157,-.068,3.150)),(-.05,-.05,-1),(-1,-.1,0));cyl((-1.155,-.065,3.30),(-1.155,-.065,3.17),.085,'inner',n=28)
def hands():
    """右手は3つの形（何も持たない・銃・剣）を作って、画面の側で切りかえる。左手は盾の取っ手をにぎる"""
    import hand as Hn;g,f,dn=HOLD;S=Hn.S
    def neck(p,O):
        p=V(p);O=V(O);sub=bpy.ops.mesh.primitive_uv_sphere_add;n=14
        lathe(p-V((0,0,.085)),p+V((0,0,.085)),[((1-math.cos(math.pi*q/n))/2,max(.004,.085*math.sin(math.pi*q/n))) for q in range(n+1)],'inner',n=28,bev=0);cyl(p,O,.060,'gun',n=24)
    def grip(o,ax,B,shape,pv):
        # 棒を軸に手を回して、手首が関節の位置に来る向きにする
        W=V(ax).normalized();o=V(o);t=o-V(pv);t=(t-W*t.dot(W)).normalized();B=V(B);n=(B-W*B.dot(W)-t*B.dot(t)).normalized();a=math.atan2(46,88);U=t*math.cos(a)+n*math.sin(a);B=n*math.cos(a)-t*math.sin(a)
        O=o-U*88*S+B*46*S;print('手首のずれ',shape,round((O-V(pv)).length,3));Hn.hand(O,W,U,B,shape);neck(pv,O+U*.03)
    PV=(-1.165,-.10,3.10)
    BONE[0]='hgun';grip(g,-dn+f*.25,(-1,0,0),'gun',PV);BONE[0]='hsword';grip(g,-dn+f*.25,(-1,0,0),'sword',PV)
    BONE[0]='hopen';Hn.hand((-1.185,-.095,3.085),(.28,-1,.0),(-.09,-.06,-1),(-1,-.28,.09),'open');neck(PV,(-1.187,-.097,3.05))
    BONE[0]='hand_L';grip(V((1.075,-.12,2.86)),(-.10,-1,-.06),(1,0,0),'sword',(1.165,-.10,3.10))
def leg():
    import leg as L;L.leg()
def gun(O,fwd,up,mag='box',scope=False):
    """O=銃床の端の、銃身の軸の点。x=横 y=銃口の向き z=上"""
    f=V(fwd).normalized();u=V(up);u=(u-f*u.dot(f)).normalized();s=f.cross(u);P=lambda x,y,z:V(O)+s*x+f*y+u*z
    def B(y0,y1,z0,z1,w,m='rifle',b=.008,w2=None):return hull([P(g*(w if y==y0 else(w2 or w))/2,y,z) for g in(-1,1) for y in(y0,y1) for z in(z0,z1)],m,bev=b)
    def H(L,w,m='rifle',b=.008):return hull([P(g*w/2,y,z) for g in(-1,1) for y,z in L],m,bev=b)
    c=lambda y0,y1,r,m='rifle',z=0,**k:lathe(P(0,y0,z),P(0,y1,z),k.pop('prof',[(0,r),(1,r)]),m,**k)
    # 銃床（三角のぬけ）
    H([(0,.10),(.07,.10),(0,-.27),(.07,-.27),(.0,-.2)],.105,'rifle2');H([(.05,.10),(.56,.09),(.05,.0),(.56,-.05)],.095);H([(.06,-.27),(.13,-.27),(.40,-.03),(.46,-.03),(.06,-.20)],.075);H([(.30,-.09),(.42,-.16),(.52,-.04),(.40,-.03)],.06)
    c(.54,.72,.052);c(.60,.66,.066,'rifle2')
    # 本体
    r=B(.70,1.42,-.02,.105,.125);r2=H([(.70,.0),(1.42,.0),(.72,-.10),(.80,-.13),(1.42,-.13)],.115);B(.72,1.40,.10,.132,.062,'rifle2',.005)
    H([(.72,-.10),(.90,-.10),(.64,-.36),(.79,-.41),(.62,-.32)],.085,'rifle2',.018)
    sweep([P(0,.90,-.13),P(0,.94,-.21),P(0,1.08,-.21),P(0,1.13,-.13)],[-u,-u,-u,-u],.03,.014,'rifle2');H([(.98,-.12),(1.01,-.12),(.99,-.19),(1.0,-.19)],.02,'dark',0)
    for g in(-1,1):
        rv=s*-g;q=lambda y,z:P(g*3,y,z);slot(r,q(1.02,.045),q(1.22,.045),rv,.05);line(r2,[q(.86,-.02),q(1.14,-.02),q(1.14,-.11)],rv);rivet(r2,q(.80,-.05),rv,.016,'rifle2');rivet(r2,q(1.32,-.03),rv,.016,'rifle2')
    c(.76,.86,.03,'rifle2',.0) if 0 else None
    for y in range(17):B(.735+y*.039,.755+y*.039,.13,.150,.075,'rifle2',0)
    # 弾倉
    if mag=='box':
        k=[(1.13,-.12),(1.40,-.12),(1.12,-.30),(1.385,-.28),(1.06,-.50),(1.31,-.46)]
        for a in(0,2):mg=H(k[a:a+4],.085,'rifle2')
        for g in(-1,1):
            for d in(.05,.12,.19):line(mg,[P(g*3,1.13+d-.01,-.31),P(g*3,1.06+d,-.46)],s*-g,.012)
    else:
        H([(1.13,-.12),(1.40,-.12),(1.13,-.22),(1.40,-.22)],.10,'rifle2');n=36
        loft([[P(.19*q*math.cos(t),y,-.40+.185*q*math.sin(t)) for t in [2*math.pi*i/n for i in range(n)]] for y,q in((1.12,.90),(1.14,1),(1.355,1),(1.36,1.05),(1.40,1.05),(1.42,.95))],'olive',bev=.006,ang=50)
        for y in(1.19,1.25,1.31):sweep([P(.19*math.cos(t),y,-.40+.185*math.sin(t)) for t in [2*math.pi*i/n for i in range(n)]],[s*math.cos(t)+u*math.sin(t) for t in [2*math.pi*i/n for i in range(n)]],.022,.007,'olive',closed=True,bev=0)
    # 先台
    hg=loft([[P(.083*a,y,.083*b) for a,b in((1,.45),(.45,1),(-.45,1),(-1,.45),(-1,-.45),(-.45,-1),(.45,-1),(1,-.45))] for y in(1.42,2.13)],'rifle',bev=.008)
    for g in(-1,1):
        for y in(1.50,1.64,1.78,1.92):slot(hg,P(g*3,y,.0),P(g*3,y+.09,.0),s*-g,.034)
    for z,q in((.080,1),(-.104,-1)):
        for i in range(18):B(1.435+i*.038,1.457+i*.038,z,z+.026,.07,'rifle2',0)
    H([(1.80,-.10),(1.92,-.10),(1.82,-.15),(1.90,-.15)],.07,'rifle2');lathe(P(0,1.86,-.13),P(0,1.86,-.40),[(0,.042),(.2,.036),(.8,.042),(.93,.046),(1,.03)],'rifle2')
    # 銃身・照星・銃口
    c(2.10,2.62,.034);c(2.13,2.19,.055,'rifle2');H([(2.17,.03),(2.33,.03),(2.23,.19),(2.26,.19)],.035,'rifle2');H([(2.17,-.03),(2.33,-.03),(2.20,-.09),(2.30,-.09)],.05,'rifle2');mz=c(2.58,2.86,.05,'rifle2',prof=[(0,.044),(.1,.052),(.18,.052),(.2,.044),(.28,.044),(.3,.054),(1,.054),(1,.03),(.8,.028)])
    for i in range(6):
        a=math.pi/3*i;n=s*math.cos(a)+u*math.sin(a);sweep([P(0,2.71,0)+n*.054,P(0,2.81,0)+n*.054],[n,n],.018,.0015,'dark',bev=0)
    if scope:
        B(.98,1.10,.13,.19,.06,'rifle2');B(1.22,1.30,.13,.19,.06,'rifle2');c(.90,1.40,.05,'rifle2',.235,prof=[(0,.062),(.18,.066),(.22,.048),(.62,.048),(.70,.072),(1,.074),(1,.058),(.95,.055)]);lathe(P(0,1.13,.24),P(0,1.13,.32),[(0,.03),(1,.028)],'rifle2')
def sword():
    import arms;arms.sword()
def shield():
    import arms;arms.shield()
_f=V((-.285,.06,-.957)).normalized();_d=V((.55,.83,.0)).normalized();HOLD=(V((-1.10,-.215,2.86)),_f,(_d-_f*_d.dot(_f)).normalized())   # 右手：にぎる点・銃口の向き・銃の下の向き
def marks():
    T21=lambda p:V((-.80,0,p[2]))
    f=lambda x,y:V(((x-271.3)/100,0,(692-y)/100));sd=lambda x,y:V((-1,(535-x)/100,(693-y)/100));bk=lambda x,y:V((-abs(x-796)/100,0,(692-y)/100))
    pass
def build():
    head();neck()
    torso();skirt()
    with both():arm();leg()
    hands()
    BONE[0]='rifle';gun(*STOW['rifle'],'box',True);BONE[0]='mg';gun(*STOW['mg'],'drum')
    import mounts;mounts.rifle();mounts.mg()
    BONE[0]='hand_L';h=V((1.075,-.12,2.86));ax=V((-.10,-1,-.06)).normalized()
    BONE[0]='shield';n=V((math.cos(math.radians(27)),-math.sin(math.radians(27)),0))
    lathe(h-ax*.235,h+ax*.235,[(0,.05),(.06,.066),(.13,.066),(.15,.054),(.85,.054),(.87,.066),(.94,.066),(1,.05)],'gun',n=20)
    for q in(-.215,.215):
        a=h+ax*q;b=a+n*(.39 if q>0 else .55);hull([p+(n.cross(V((0,0,1)))*x+V((0,0,1))*zz) for p in(a-n*.045,b) for x in(-.030,.030) for zz in(-.036,.036)],'gun',bev=.008);hull([b+n*q+n.cross(V((0,0,1)))*x+V((0,0,1))*zz for q in(-.05,.02) for x in(-.06,.06) for zz in(-.10,.10)],'gun',bev=.010)
    sword();shield();marks()
    return PARTS
