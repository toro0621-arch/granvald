"""部品づくりの道具。単位は設定画の100px＝1。正面は -Y、機体の左が +X、上が +Z"""
import bpy,bmesh,math,random
from mathutils import Vector as V,Matrix as M
from mathutils.bvhtree import BVHTree
D=bpy.data;C=bpy.context
bpy.ops.wm.read_factory_settings(use_empty=True)
PARTS=[];BONE=['body']
COL={'navy':(.112,.150,.184),'navy2':(.070,.093,.114),'gray':(.049,.055,.062),'gray2':(.032,.036,.041),'white':(.50,.54,.55),'gold':(.72,.40,.05),'gun':(.062,.066,.070),'dark':(.004,.004,.005),'rifle':(.040,.043,.047),'rifle2':(.026,.028,.031),'steel':(.40,.41,.42),'axe':(.082,.088,.095),'glass':(.10,.006,.004),'glow':(1,.45,.16),'inner':(.028,.028,.030)}
def mat(n):
    if n not in D.materials: m=D.materials.new(n); m.diffuse_color=(*COL[n],1)
    return D.materials[n]
# ---- 設定画の座標（切り抜き画像の px）→ 寸法
# 設定画の拡大図 a(正面上) b(正面下) k(背面) s(横) h(頭) の座標 → 寸法。368px=1
A=lambda x,y,Y=0:V(((x-616)/368,Y,(2480-y)/368))
B_=lambda x,y,Y=0:V(((x-736)/368,Y,(1200-y)/368))
K_=lambda x,y,Y=0:V((-(x-602)/368,Y,(2440-y)/368))
S_=lambda x,y,X=0:V((X,(x-480)/368,(2440-y)/368))
H_=lambda x,y,Y=0:V(((x-540)/920,Y,(5600-y)/920))
def finish(me,m,bev=.012,seg=2,ang=24,solid=0,name='p',smooth=38,sub=0,even=True):
    ob=D.objects.new(name,me);C.scene.collection.objects.link(ob)
    if not me.materials: me.materials.append(mat(m))
    if solid: s=ob.modifiers.new('s','SOLIDIFY');s.thickness=solid;s.offset=-1;s.use_even_offset=even
    if sub: s=ob.modifiers.new('u','SUBSURF');s.levels=sub
    if bev: b=ob.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=math.radians(ang);b.use_clamp_overlap=True;b.miter_outer='MITER_ARC';ob.data.materials.append(ob.data.materials[0]);b.material=1
    ob.modifiers.new('t','TRIANGULATE')
    dg=C.evaluated_depsgraph_get();n=D.meshes.new_from_object(ob.evaluated_get(dg));ob.modifiers.clear();ob.data=n
    if bev:   # 角を丸めた面に印をつける（塗装ハゲ用）
        q=[p.material_index for p in n.polygons];at=n.attributes.new('edge','FLOAT','FACE');at.data.foreach_set('value',[float(i==1) for i in q]);n.polygons.foreach_set('material_index',[0]*len(q));n.materials.pop(index=1)
    for p in n.polygons:p.use_smooth=True
    n.set_sharp_from_angle(angle=math.radians(smooth))
    w=ob.modifiers.new('w','WEIGHTED_NORMAL');w.keep_sharp=True;w.weight=80
    ob['bone']=BONE[0];PARTS.append(ob);return ob
def mesh(vs,fs,m,out=None,raw=False,**k):
    me=D.meshes.new('m');me.from_pydata([tuple(v) for v in vs],[],fs);bm=bmesh.new();bm.from_mesh(me);0 if raw else bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if out and sum(out(f.calc_center_median()).dot(f.normal)*f.calc_area() for f in bm.faces)<0:bmesh.ops.reverse_faces(bm,faces=bm.faces)
    bm.to_mesh(me);bm.free();return finish(me,m,**k)
def hull(pts,m='navy',bev=.014,**k):
    bm=bmesh.new();[bm.verts.new(p) for p in pts];r=bmesh.ops.convex_hull(bm,input=bm.verts)
    bmesh.ops.delete(bm,geom=list({e for e in r['geom_interior']+r['geom_unused'] if isinstance(e,bmesh.types.BMVert)}),context='VERTS')
    bmesh.ops.dissolve_limit(bm,angle_limit=math.radians(3),verts=bm.verts,edges=bm.edges);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=D.meshes.new('h');bm.to_mesh(me);bm.free();return finish(me,m,bev=bev,**k)
def plate(pts,back,m='navy',**k):
    """輪郭 pts（3D）を back の向きに押し出した板（へこんだ輪郭でもよい）"""
    n=len(pts);pts=[V(p) for p in pts];back=V(back);vs=pts+[p+back for p in pts]
    return mesh(vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,**k)
def loft(rings,m='navy',cap=True,closed=True,**k):
    n=len(rings[0]);vs=[p for r in rings for p in r];fs=[]
    for j in range(len(rings)-1):
        for i in range(n if closed else n-1):a=j*n+i;b=j*n+(i+1)%n;fs.append((a,b,b+n,a+n))
    if cap and closed:fs+=[tuple(range(n)),tuple(range(len(vs)-n,len(vs)))]
    return mesh(vs,fs,m,**k)
def frame(d,up=(0,0,1)):
    d=V(d).normalized();up=V(up)
    if abs(d.dot(up.normalized()))>.98:up=V((0,1,0))
    s=d.cross(up).normalized();return s,s.cross(d).normalized(),d
def lathe(p0,p1,prof,m='gun',n=28,**k):
    """p0→p1 を軸に回す。prof=[(0〜1の位置, 半径)…]"""
    p0,p1=V(p0),V(p1);s,u,d=frame(p1-p0);return loft([[p0+(p1-p0)*t+(s*math.cos(a)+u*math.sin(a))*r for a in [2*math.pi*i/n for i in range(n)]] for t,r in prof],m,**{'bev':.006,'ang':35,**k})
def cyl(p0,p1,r,m='gun',r2=None,**k):return lathe(p0,p1,[(0,r),(1,r2 or r)],m,**k)
def box(c,sz,m='navy',R=None,taper=1,**k):
    c=V(c);x,y,z=[q/2 for q in sz];R=R or M.Identity(3)
    return hull([c+R@V((a*x*(taper if e>0 else 1),b*y*(taper if e>0 else 1),e*z)) for a in(-1,1) for b in(-1,1) for e in(-1,1)],m,**k)
def octo(x0,x1,y0,y1,z,ch=.28,dz=None):
    """8角の断面。dz(x,y) で高さを変える"""
    cx=(x1-x0)*ch;cy=(y1-y0)*ch;p=[(x0+cx,y0),(x1-cx,y0),(x1,y0+cy),(x1,y1-cy),(x1-cx,y1),(x0+cx,y1),(x0,y1-cy),(x0,y0+cy)]
    return [V((x,y,z+(dz(x,y) if dz else 0))) for x,y in p]
def bvh(obs):
    vs=[];fs=[]
    for o in obs if isinstance(obs,(list,tuple)) else [obs]:
        b=len(vs);vs+=[v.co.copy() for v in o.data.vertices];fs+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(vs,fs)
def sweep(ps,ns,w,t,m,closed=False,inset=.004,bev=.004,miss=None):
    """道すじ ps・面の向き ns の上に、幅 w・高さ t の帯をのせる（角は留め継ぎ）"""
    n=len(ps);vs=[];fs=[]
    for i in range(n):
        a=ps[i]-ps[i-1] if(i or closed) else ps[1]-ps[0];b=ps[(i+1)%n]-ps[i] if(i<n-1 or closed) else ps[-1]-ps[-2]
        a=a.normalized();b=b.normalized();W=w(i/(n-1)) if callable(w) else w;N=ns[i].normalized();sa=a.cross(N).normalized();sb_=b.cross(N).normalized();s=(sa+sb_).normalized();s=s/max(.45,s.dot(sa));u=N
        vs+=[ps[i]-s*W/2-u*inset,ps[i]-s*W/2+u*t,ps[i]+s*W/2+u*t,ps[i]+s*W/2-u*inset]
    for i in range(n if closed else n-1):
        a=i*4;b=((i+1)%n)*4
        for q in range(4):fs.append((a+q,a+(q+1)%4,b+(q+1)%4,b+q))
    if not closed:fs+=[(3,2,1,0),(4*n-4,4*n-3,4*n-2,4*n-1)]
    k=0
    for i in range(n if closed else n-1):   # 表の面（高さ t の側）が外を向くように、まわる向きをそろえる
        f=fs[i*4+1];k+=(vs[f[1]]-vs[f[0]]).cross(vs[f[2]]-vs[f[0]]).dot(ns[i])
    if k<0:fs=[f[::-1] for f in fs]
    return mesh(vs,fs,m,raw=True,bev=bev,seg=1,ang=50)
def draw(obs,pts,ray,w=.045,t=.014,m='gold',closed=False,step=.035,far=20,bev=.004):
    """設定画の線 pts を ray の向きに面へ投影して、帯として描く"""
    T=bvh(obs);ray=V(ray).normalized();pts=[V(p) for p in pts];q=pts+([pts[0]] if closed else []);P=[];N=[]
    for a,b in zip(q,q[1:]):
        k=max(1,int((b-a).length/step))
        for i in range(k):P.append(a+(b-a)*i/k)
    if not closed:P.append(q[-1])
    out=[]
    for p in P:
        h=T.ray_cast(p-ray*far,ray)
        if h[0] is not None:out.append(h[0]);N.append(h[1] if h[1].dot(ray)<0 else -h[1])
    if len(out)<2:print('MISS',pts[0]);return
    # 面の向きをなめらかに
    k=len(N);N=[(N[i-1 if i or closed else 0]+N[i]*2+N[(i+1)%k if i<k-1 or closed else i]).normalized() for i in range(k)]
    return sweep(out,N,w,t,m,closed,bev=bev)
def line(obs,pts,ray,w=.0062,closed=False):return draw(obs,pts,ray,w,.004,'dark',closed,step=.02,bev=0)
def slot(obs,a,b,ray,w=.022):return draw(obs,[a,b],ray,w,.0045,'dark',step=.012,bev=0)
def rivet(obs,p,ray,r=.020,m='rivet'):
    h=bvh(obs).ray_cast(V(p)-V(ray).normalized()*20,V(ray).normalized())
    if h[0] is None:print('RIV',p);return
    n=h[1] if h[1].dot(V(ray))<0 else -h[1];lathe(h[0]-n*.005,h[0]+n*.009,[(0,r),(.7,r),(1,r*.75)],m,n=12,bev=0)
    s,u,d=frame(n);sweep([h[0]+n*.0092-s*r*.55,h[0]+n*.0092+s*r*.55],[n,n],r*.28,.0012,'dark',bev=0)
def mirror(obs):
    out=[]
    for o in obs:
        me=o.data.copy();me.transform(M.Scale(-1,4,(1,0,0)));me.flip_normals();q=D.objects.new('m',me);C.scene.collection.objects.link(q)
        w=q.modifiers.new('w','WEIGHTED_NORMAL');w.keep_sharp=True;w.weight=80;b=o['bone'];q['bone']=b[:-2]+'_L' if b.endswith('_R') else b;PARTS.append(q);out.append(q)
    return out
class both:
    """この中で作った部品（機体の右側）を左にも写す"""
    def __enter__(s):s.n=len(PARTS)
    def __exit__(s,*a):
        if a[0] is None:mirror(PARTS[s.n:])
def bez(p,t):
    p=[V(q) for q in p]
    while len(p)>1:p=[a+(b-a)*t for a,b in zip(p,p[1:])]
    return p[0]
COL.update({'yel':(.49,.226,.025),'yel2':(.37,.160,.019),'met':(.135,.122,.106),'met2':(.062,.057,.051),'pipe':(.180,.150,.118),'red':(.30,.022,.014),'redp':(.24,.050,.036),'lampo':(.95,.36,.06),'lampw':(.62,.60,.50),'lensb':(.030,.060,.075),'rub':(.040,.026,.022),'steel':(.42,.42,.42)})

# グラウヴォルフの色（yel=青灰の装甲 met=黒っぽい鉄）
def spike(p,t,r,col='yel',cr=1.35,ch=.10,n=24):
    """とげ。p=根もと t=先 r=根もとの太さ"""
    p,t=V(p),V(t);d=(t-p).normalized();L=(t-p).length
    if col:lathe(p-d*r*.7,p+d*r*.42,[(0,r*cr*1.05),(.55,r*cr),(.9,r*cr*.92),(1,r*1.0)],col,n=n,bev=0)
    lathe(p-d*r*.5,t,[(0,r),(r*.75/(L+r*.5),r*.97),(.60,r*.47),(.97,r*.06),(1,.0015)],'pipe',n=n,bev=0,smooth=50)
COL.update({'mount':(.235,.240,.245),'yel':(.142,.0135,.019),'yel2':(.090,.009,.012),'met':(.066,.065,.062),'met2':(.030,.030,.030),'pipe':(.135,.128,.115),'rivet':(.215,.145,.075),'red':(.42,.022,.018),'redp':(.50,.30,.055),'rub':(.045,.044,.041),'gold':(.285,.180,.062),'steel':(.40,.40,.39),'cloth':(.112,.013,.026),'wrap':(.110,.056,.034),'pouch':(.105,.070,.036),'glow':(1,.45,.16),'lensb':(.10,.006,.004),'inner':(.022,.022,.023)})
TAU=2*math.pi
def cr(P):
    """なめらかにつなぐ補間。P=[(y, 値…)…]"""
    P=sorted(P);X=[p[0] for p in P];Y=[p[1:] for p in P];n=len(P)
    def f(x):
        x=min(X[-1],max(X[0],x));i=0
        while i<n-2 and x>X[i+1]:i+=1
        h=X[i+1]-X[i];t=(x-X[i])/h;o=[]
        for k in range(len(Y[0])):
            s=lambda j:(Y[j+1][k]-Y[j-1][k])/(X[j+1]-X[j-1]) if 0<j<n-1 else ((Y[1][k]-Y[0][k])/(X[1]-X[0]) if j==0 else (Y[-1][k]-Y[-2][k])/(X[-1]-X[-2]))
            a,b=Y[i][k],Y[i+1][k];o.append((2*t**3-3*t*t+1)*a+(t**3-2*t*t+t)*h*s(i)+(-2*t**3+3*t*t)*b+(t**3-t*t)*h*s(i+1))
        return o
    return f
spw=lambda v,e:math.copysign(abs(v)**(2/e),v)
def shell(q,prof,top,bot,m='yel',n=72,rows=14,e=2.15,solid=.03,bev=.006,fs=-1,ang=30,cut=None,**k):
    """樽の形の殻。prof(y)=(横の中心, 前後の中心, 横の半径, 前後の半径) top/bot(角度)=上と下のふち。角度は 0=正面、＋=外がわ"""
    vs=[]
    for i in range(n):
        a=TAU*i/n;t,b=top(a),bot(a)
        for j in range(rows+1):y=t+(b-t)*j/rows;cu,cx,ru,rx=prof(y);vs.append(q(cu+ru*spw(math.sin(a),e),cx+fs*rx*spw(math.cos(a),e),y))
    r=rows+1;fs_=[(i*r+j,i*r+j+1,((i+1)%n)*r+j+1,((i+1)%n)*r+j) for i in range(n) for j in range(rows)];c=sum(vs,V())/len(vs)
    if cut:fs_=[f for f in fs_ if not cut(sum((vs[i] for i in f),V())/4)]
    return mesh(vs,fs_,m,out=lambda p:V((p.x-c.x,p.y-c.y,0)),solid=solid,bev=bev,ang=ang,**k)
def edge_pts(q,prof,f,n=72,e=2.15,fs=-1,g=0,a0=0,a1=TAU):
    o=[]
    for i in range(n):
        a=a0+(a1-a0)*i/(n if abs(a1-a0-TAU)<1e-6 else n-1);y=f(a);cu,cx,ru,rx=prof(y);o.append(q(cu+(ru+g)*spw(math.sin(a),e),cx+fs*(rx+g)*spw(math.cos(a),e),y))
    return o
def tubel(P,r,m='yel',n=12,closed=True,rib=0,sq=1,**k):
    """点の並びにそった丸い棒（closed で輪）。rib で節"""
    N=len(P);R=[];U=None
    for i,p in enumerate(P):
        a=P[i-1] if (i or closed) else P[0];b=P[(i+1)%N] if (i<N-1 or closed) else P[-1];d=(b-a).normalized()
        U=(U-d*U.dot(d)).normalized() if U else frame(d)[1];s=d.cross(U);rr=(r(i/(N-1)) if callable(r) else r)*(1-(rib if i%2 else 0));R.append([p+(s*math.cos(t)+U*math.sin(t)*sq)*rr for t in [TAU*j/n for j in range(n)]])
    if not closed:return loft(R,m,**{'bev':0,'smooth':50,**k})
    vs=[p for r_ in R for p in r_]
    # 閉じるときのねじれを消す
    best=min(range(n),key=lambda o:sum((R[-1][j]-R[0][(j+o)%n]).length for j in range(n)))
    fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(N-1) for j in range(n)]+[((N-1)*n+j,(N-1)*n+(j+1)%n,(j+1+best)%n,(j+best)%n) for j in range(n)]
    c=V();me=None
    return mesh(vs,fs,m,**{'bev':0,'smooth':50,**k})
def decal(obs,L,R,ray,m='redp',h=.004,n=14,k=4):
    """面にはりつく、細長いキズ・印。L,R=左右の輪郭"""
    T=bvh(obs);ray=V(ray).normalized();vs=[]
    def at(P,t):
        P=[V(p) for p in P];ln=[(b-a).length for a,b in zip(P,P[1:])];s=t*sum(ln)
        for a,b,l in zip(P,P[1:],ln):
            if s<=l+1e-9:return a+(b-a)*(s/l)
            s-=l
        return P[-1]
    for i in range(n+1):
        a,b=at(L,i/n),at(R,i/n)
        for j in range(k+1):
            p=a.lerp(b,j/k);r=T.ray_cast(p-ray*20,ray)
            if r[0] is None:vs.append(None);continue
            nn=r[1] if r[1].dot(ray)<0 else -r[1];vs.append(r[0]+nn*h)
    fs=[f for f in [(i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j) for i in range(n) for j in range(k)] if all(vs[q] is not None for q in f) and max((vs[f[0]]-vs[f[2]]).length,(vs[f[1]]-vs[f[3]]).length)<.35]
    if not fs:return print('DECAL MISS',L[0])
    us=sorted({q for f in fs for q in f});ix={q:i for i,q in enumerate(us)};return mesh([vs[q] for q in us],[tuple(ix[q] for q in f) for f in fs],m,out=lambda p:-ray,bev=0,smooth=60)
def claw(obs,q,a,b,w,ray,bend=.12,**k):
    """爪あと1本。a→b、いちばん太い所の幅 w。q=設定画の座標→立体"""
    A,B=V((*a,0)),V((*b,0));d=B-A;s=V((d.y,-d.x,0)).normalized();rn=random.Random(int(a[0]*7+a[1]));L=[];R=[]
    for i in range(9):t=i/8;c=A+d*t+s*w*bend*4*math.sin(t*math.pi);h=w/2*(1-abs(2*t-1)**2.2)*(1+rn.uniform(-.18,.18));L.append(q(*(c-s*h).xy));R.append(q(*(c+s*h).xy))
    return decal(obs,L,R,ray,**k)
def link(c,d,u,L,w,r,m='chain'):
    """くさりの輪1つ。d=長い向き u=平らな面の向き"""
    d=V(d).normalized();u=V(u);u=(u-d*u.dot(d)).normalized();s=d.cross(u);h=(L-w)/2;P=[]
    for g,a0 in((1,-90),(-1,90)):
        for i in range(8):a=math.radians(a0+180*i/7);P.append(V(c)+d*(g*h+math.cos(a)*(w/2-r))+s*math.sin(a)*(w/2-r))
    return tubel(P,r,m,n=8)
def chain(P,L,w,r,nrm,roll=0):
    """点の並びにそって、くさりをならべる。nrm(点)=外の向き"""
    P=[V(p) for p in P];ln=[0]
    for a,b in zip(P,P[1:]):ln.append(ln[-1]+(b-a).length)
    st=L-2.35*r;N=max(1,round((ln[-1]-L)/st)+1);st=(ln[-1]-L)/max(1,N-1)
    def at(s):
        for i in range(len(P)-1):
            if s<=ln[i+1] or i==len(P)-2:return P[i]+(P[i+1]-P[i])*((s-ln[i])/(ln[i+1]-ln[i]))
    for i in range(N):
        s=L/2+st*i;c=at(s);d=(at(min(ln[-1],s+L*.4))-at(max(0,s-L*.4))).normalized();n=V(nrm(c));sd=d.cross(n).normalized();a=math.radians(roll+(28 if i%2 else -52));link(c,d,n*math.cos(a)+sd*math.sin(a),L,w,r)
def cloth(q,us,top,hem,off,m='cloth',rows=22,solid=.022):
    """ぼろ布。us=横の並び hem(u)=すその高さ off(u,t)=前後のゆれ"""
    mid=(us[0]+us[-1])/2;vs=[q(mid+(u-mid)*(1+.05*t*math.sin(t*3+.4)),off(u,t),top(u)+(hem(u)-top(u))*t) for u in us for t in [j/rows for j in range(rows+1)]];r=rows+1
    return mesh(vs,[(i*r+j,i*r+j+1,(i+1)*r+j+1,(i+1)*r+j) for i in range(len(us)-1) for j in range(rows)],m,solid=solid,bev=0,smooth=70)
def saw(P):
    def f(u):
        for (a,ya),(b,yb) in zip(P,P[1:]):
            if a<=u<=b:return ya+(yb-ya)*(u-a)/(b-a)
        return P[-1][1]
    return f
def dome(q,C_,R,hem,clip,m='yel',n=96,rows=16,solid=.03):
    """肩の丸い装甲。hem(u,x)=下のふちの高さ clip=内がわで平らに切る位置。もどり値=（部品, ふちの点）"""
    cu,cx,cy=C_;ru,rx,ry=R;vs=[];rim=[]
    def pt(a,t):
        u=cu+ru*math.sin(t)*math.sin(a);x=cx+rx*math.sin(t)*math.cos(a);return min(u,clip) if clip>cu else max(u,clip),x,cy-ry*math.cos(t)
    for i in range(n):
        a=TAU*i/n;lo,hi=.02,math.pi*.95
        for _ in range(40):
            mi=(lo+hi)/2;u,x,y=pt(a,mi)
            if y>hem(u,x):hi=mi
            else:lo=mi
        for j in range(rows+1):vs.append(q(*pt(a,lo*(j/rows)**.9 if j else .012)))
        rim.append(vs[-1])
    r=rows+1;fs=[(i*r+j,i*r+j+1,((i+1)%n)*r+j+1,((i+1)%n)*r+j) for i in range(n) for j in range(rows)]+[tuple(i*r for i in range(n))];c=q(*C_)
    return mesh(vs,fs,m,out=lambda p:p-c,solid=solid,bev=0,smooth=35),rim
def hose(P,r,m='gun',n=14,k=5,rib=.10,rings=None):
    """節のある管"""
    Q=[]
    for a,b in zip(P,P[1:]):
        for i in range(k):Q.append(V(a).lerp(V(b),i/k))
    Q.append(V(P[-1]));N=len(Q)
    for _ in range(3):Q=[Q[0]]+[(Q[i-1]+Q[i]*2+Q[i+1])/4 for i in range(1,N-1)]+[Q[-1]]
    R=[]
    for i,p in enumerate(Q):
        d=(Q[min(N-1,i+1)]-Q[max(0,i-1)]).normalized();s,u,_=frame(d,(0,.2,1))
        for off,kk in((-.30,1),(.30,1),(.36,1-rib),(.64,1-rib)) if i<N-1 else ((0,1),):
            pp=p+(Q[i+1]-p)*max(0,off) if i<N-1 else p
            if off<0:pp=p
            R.append([pp+(s*math.cos(a)+u*math.sin(a))*r*kk for a in [2*math.pi*j/n for j in range(n)]])
    return loft(R,m,bev=0,smooth=50)
# ゼクト・ランスの色（yel=紺の装甲 met=黒っぽい鉄）
_n,_g=(.074,.103,.133),(.041,.0445,.048)
COL.update({'navy':_n,'yel':_n,'navy2':(.060,.080,.108),'yel2':(.060,.080,.108),'gray':_g,'met':_g,'gray2':(.032,.033,.034),'met2':(.024,.0255,.027),'pipe':(.105,.107,.108),'rivet':(.060,.060,.060),'gold':(.300,.195,.070),'redp':(.560,.330,.035),'steel':(.36,.37,.385),'grip':(.075,.074,.070),'glass':(.10,.006,.004),'glow':(1,.45,.16),'inner':(.020,.020,.021),'belt':(.036,.030,.024)})
# アイゼンヴァハトの色（yel=鉄の装甲 met=黒っぽい鉄 gold=真ちゅう）
COL.update({'yel':(.128,.132,.137),'yel2':(.082,.086,.093),'met':(.056,.058,.062),'met2':(.027,.028,.030),'pipe':(.125,.125,.125),'rivet':(.200,.150,.092),'gold':(.250,.158,.066),'steel':(.27,.275,.285),'cloth':(.112,.0105,.0100),'emb':(.270,.150,.036),'wrap':(.052,.029,.020),'belt':(.056,.027,.018),'wood':(.086,.037,.018),'glow':(1,.42,.09),'glass':(.09,.03,.008),'inner':(.013,.013,.014),'mount':(.085,.074,.066),'navy':(.118,.124,.134)})
COL.update({'hm':(.150,.153,.152),'hr':(.215,.218,.215)})   # 兜の鉄と、そのふち
# エスタ隊長機の色（yel=青みの濃い灰色の装甲 gold=茶がかった真ちゅう redp=だいだい色の紋）
COL.update({'yel':(.094,.100,.119),'yel2':(.076,.081,.097),'met':(.098,.100,.104),'met2':(.026,.027,.030),'pipe':(.125,.122,.115),'rivet':(.115,.112,.105),'gold':(.225,.160,.084),'redp':(.58,.170,.022),'steel':(.40,.42,.45),'mount':(.150,.125,.085),'gun':(.052,.054,.057),'gun2':(.026,.027,.029),'grip':(.046,.041,.032),'mag':(.062,.065,.068),'lensb':(.015,.095,.075),'wrap':(.040,.034,.026),'saya':(.034,.031,.028),'samekawa':(.30,.25,.18),'belt':(.090,.045,.024),'cloth':(.66,.19,.022),'glass':(.012,.050,.018),'glow':(.18,1,.22),'inner':(.012,.013,.014),'mark':(.33,.21,.06),'steelh':(.62,.65,.68)})
FS=.0175                                   # 全身の資料の 1px
X0=450;G0Y=638.5
def Q(u,f,y):return V((u*FS,-f*FS,(G0Y-y)*FS))   # 全身の資料の px。u=中心から（機体の左が＋） f=前へ y=高さ
F=(0,1,0);BK=(0,-1,0);RS=(1,0,0);LS=(-1,0,0)
def bolt(p,n,r,m='rivet',slot_=True,h=.020):
    p,n=V(p),V(n).normalized();lathe(p-n*.012,p+n*h,[(0,r),(.45,r),(.60,r*.86),(.62,r*.72),(1,r*.66)],m,n=26,bev=0)
    if slot_:s,u,_=frame(n);s=(s+u).normalized();sweep([p+n*(h+.0004)-s*r*.5,p+n*(h+.0004)+s*r*.5],[n,n],r*.18,.0012,'dark',bev=0)
def dome_(p,n,r,m='rivet',h=.62):
    """丸い頭の鋲"""
    p,n=V(p),V(n).normalized();lathe(p-n*r*.3,p+n*r*h,[(0,r),(.33,r),(.50,r*.93),(.70,r*.74),(.88,r*.45),(1,r*.05)],m,n=14,bev=0,smooth=60)
def riv(o,L,ray,r=.020,m='rivet',q=None):
    T=bvh(o);d=V(ray).normalized()
    for p in L:
        p=V(p);h=T.ray_cast(p-d*20,d)
        if h[0] is None:print('RIV',p);continue
        n=h[1] if h[1].dot(d)<0 else -h[1];n=n if n.dot(d)<-.45 else (n*.4-d).normalized();dome_(h[0],n,r,m)
def ell(C_,ru,rx,q=Q,n=48,e=2.0,a0=0,a1=TAU):
    """横断面のだ円。C_=(u,x,y) 角度0=正面、＋=外"""
    return [q(C_[0]+ru*spw(math.sin(a),e),C_[1]+rx*spw(math.cos(a),e),C_[2]) for a in [a0+(a1-a0)*i/(n if abs(a1-a0-TAU)<1e-6 else n-1) for i in range(n)]]
def ribbon_(o,P,ray,w,m='redp',h=.005,closed=False):
    """塗りの線：ray の向きから見た折れ線 P を、幅 w の帯にして面にはりつける"""
    P=[V(p) for p in P];r=V(ray).normalized();n=len(P);L=[];R=[]
    for i,p in enumerate(P):
        a=(P[i]-P[i-1]) if i else P[1]-P[0];b=(P[i+1]-P[i]) if i<n-1 else P[-1]-P[-2]
        a=(a-r*a.dot(r)).normalized();b=(b-r*b.dot(r)).normalized();s=(a.cross(r)+b.cross(r)).normalized();s=s/max(.5,s.dot(a.cross(r)));L.append(p-s*w/2);R.append(p+s*w/2)
    k=len(P);out=[]
    for i in range(k-1):ln=(P[i+1]-P[i]).length;out.append(decal(o,[L[i],L[i+1]],[R[i],R[i+1]],ray,m,h,n=max(3,int(ln/.05)),k=3))
    return out
