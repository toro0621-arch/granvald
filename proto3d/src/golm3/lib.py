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
def finish(me,m,bev=.012,seg=2,ang=24,solid=0,name='p',smooth=38,sub=0):
    ob=D.objects.new(name,me);C.scene.collection.objects.link(ob)
    if not me.materials: me.materials.append(mat(m))
    if solid: s=ob.modifiers.new('s','SOLIDIFY');s.thickness=solid;s.offset=-1;s.use_even_offset=True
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
def mesh(vs,fs,m,out=None,**k):
    me=D.meshes.new('m');me.from_pydata([tuple(v) for v in vs],[],fs);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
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
    if not closed:fs+=[(0,1,2,3),(4*n-1,4*n-2,4*n-3,4*n-4)]
    return mesh(vs,fs,m,bev=bev,seg=1,ang=50)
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
def rivet(obs,p,ray,r=.020,m='pipe'):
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

# ゴルム改の色（名前はハウンドと共通：yel=赤い装甲 met=灰色の装甲）
COL.update({'yel':(.285,.027,.021),'yel2':(.20,.020,.017),'met':(.120,.108,.090),'met2':(.050,.046,.041),'pipe':(.175,.158,.135),'redp':(.285,.027,.021),'rub':(.062,.038,.024),'gold':(.55,.31,.06),'steel':(.42,.42,.42),'lensb':(.05,.12,.20)})
def spike(p,t,r,col='yel',cr=1.35,ch=.10,n=24):
    """とげ。p=根もと t=先 r=根もとの太さ"""
    p,t=V(p),V(t);d=(t-p).normalized();L=(t-p).length
    if col:lathe(p-d*r*.7,p+d*r*.42,[(0,r*cr*1.05),(.55,r*cr),(.9,r*cr*.92),(1,r*1.0)],col,n=n,bev=0)
    lathe(p-d*r*.5,t,[(0,r),(r*.75/(L+r*.5),r*.97),(.60,r*.47),(.97,r*.06),(1,.0015)],'pipe',n=n,bev=0,smooth=50)
