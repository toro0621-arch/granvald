"""整備車両の道具。横の図（3倍）の px で書く：x=前後（左が前）、y=高さ（下が地面 913）、X=左右（機体の左が＋）"""
from lib import *
S=.005;TAU=2*math.pi
COL.update({'body':(.066,.067,.068),'bodyD':(.066,.067,.068),'body2':(.045,.046,.047),'iron':(.066,.060,.054),'under':(.040,.038,.036),'tire':(.026,.0255,.025),'rim':(.052,.049,.045),'hub':(.075,.062,.050),'gun':(.054,.055,.057),'oliv':(.092,.098,.044),'wood':(.150,.062,.034),'pane':(.050,.066,.074),'wire':(.052,.050,.046),'orng':(.80,.27,.025),'whit':(.40,.41,.40),'redl':(.50,.030,.018),'chrom':(.42,.42,.42),'hose':(.017,.017,.018),'brass':(.26,.14,.045),'pipe':(.105,.074,.054),'tank':(.080,.072,.064),'dark':(.006,.006,.007),'lens':(.02,.05,.045),'ylw':(.50,.26,.030)})
P=lambda x,y,X=0:V((X*S,(x-950)*S,(913-y)*S))
def ex(L,X0,X1,m='body',**k):
    """横の輪郭 L を X0→X1 に押し出す（へこみ可）"""
    k.setdefault('bev',.010);return plate([P(x,y,X0) for x,y in L],((X1-X0)*S,0,0),m,**k)
def bx(x0,x1,y0,y1,X0,X1,m='body',**k):
    k.setdefault('bev',.010);return hull([P(x,y,X) for x in(x0,x1) for y in(y0,y1) for X in(X0,X1)],m,**k)
def rr(x0,x1,y0,y1,r=10,n=3):
    o=[]
    for cx,cy,a in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):
        for i in range(n+1):t=math.radians(a+90*i/n);o.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return o
def cy(a,b,r,m='iron',r2=None,**k):k.setdefault('n',24);return lathe(P(*a),P(*b),[(0,r*S),(1,(r2 or r)*S)],m,**k)
def la(a,b,prof,m='iron',**k):return lathe(P(*a),P(*b),[(t,r*S) for t,r in prof],m,**k)
def smooth(Q,it=2,closed=False):
    Q=[V(q) for q in Q]
    for _ in range(it):
        o=[] if closed else [Q[0]]
        for i in range(len(Q) if closed else len(Q)-1):a,b=Q[i],Q[(i+1)%len(Q)];o+=[a.lerp(b,.25),a.lerp(b,.75)]
        Q=o if closed else o+[Q[-1]]
    return Q
def tube(L,r,m='iron',n=12,it=2,closed=False,sq=False):
    """点の並びにそった管。L は (x,y,X)"""
    Q=smooth([P(*p) for p in L],it,closed);N=len(Q);rs=[];s=None
    for i in range(N):
        d=(Q[(i+1)%N]-Q[i-1]) if closed or 0<i<N-1 else (Q[1]-Q[0] if i==0 else Q[-1]-Q[-2]);d.normalize()
        if s is None:s=frame(d)[0]
        s=(s-d*s.dot(d)).normalized();u=s.cross(d);rs.append([Q[i]+(s*math.cos(a)+u*math.sin(a))*r*S for a in [TAU*(j+(.5 if sq else 0))/n for j in range(n)]])
    if closed:
        # ねじれをもどす
        k=min(range(n),key=lambda j:(rs[0][j]-rs[-1][0]).length);rs.append(rs[0][k:]+rs[0][:k]);return loft(rs,m,cap=False,bev=0,smooth=50)
    return loft(rs,m,bev=0,smooth=50)
class Batch:
    """小さい部品を1つのメッシュにまとめる"""
    def __init__(s,m):s.v=[];s.f=[];s.m=m
    def prism(s,c,d,r,h,n=6,r2=None,rot=0):
        c=V(c);a,b,d=frame(d);k=len(s.v);r2=r if r2 is None else r2
        for q,(R,H) in enumerate(((r,0),(r,h*.75),(r2*.86,h))):s.v+=[c+d*H+(a*math.cos(TAU*i/n+rot)+b*math.sin(TAU*i/n+rot))*R for i in range(n)]
        for j in(0,1):s.f+=[(k+j*n+i,k+j*n+(i+1)%n,k+j*n+n+(i+1)%n,k+j*n+n+i) for i in range(n)]
        s.f.append(tuple(k+2*n+i for i in range(n)))
    def bar(s,a,b,w,h,up):
        a,b=V(a),V(b);d=(b-a).normalized();u=V(up).normalized();t=d.cross(u).normalized();k=len(s.v)
        for p in(a,b):s.v+=[p+t*w/2-u*h/2,p+t*w/2+u*h/2,p-t*w/2+u*h/2,p-t*w/2-u*h/2]
        s.f+=[(k+i,k+(i+1)%4,k+4+(i+1)%4,k+4+i) for i in range(4)]+[(k+3,k+2,k+1,k),(k+4,k+5,k+6,k+7)]
    def solid(s,top,bot):
        k=len(s.v);n=len(top);s.v+=[V(p) for p in top]+[V(p) for p in bot];s.f+=[tuple(range(k,k+n))]+[(k+i,k+n+i,k+n+(i+1)%n,k+(i+1)%n) for i in range(n)]
    def done(s,**k):
        if s.v:
            me=D.meshes.new('b');me.from_pydata([tuple(v) for v in s.v],[],s.f);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return finish(me,s.m,**{'bev':0,'smooth':30,**k})
def bolts(L,d,r=4,h=3,m='iron',n=6):
    b=Batch(m)
    for p in L:b.prism(P(*p),d,r*S,h*S,n)
    return b.done()
def seam(L,X,w=2.2,closed=True,m='dark',g=1):
    """側面の合わせ目"""
    q=[P(x,y,X) for x,y in L];q=q+[q[0]] if closed else q;b=Batch(m)
    for a,c in zip(q,q[1:]):b.bar(a,c,w*S,.8*S,(g,0,0))
    return b.done()
def ringp(L,X0,X1,w,m='body',**k):
    """側面の枠（輪郭 L を内側へ w だけ細くした枠）"""
    n=len(L);cx=sum(p[0] for p in L)/n;cy_=sum(p[1] for p in L)/n;I=[]
    for i in range(n):
        a,b,c=[V((*L[(i+j)%n],0)) for j in(-1,0,1)];u=(b-a).normalized();v=(c-b).normalized();nn=V((-u.y,u.x,0))+V((-v.y,v.x,0));nn.normalize();
        if nn.dot(V((cx,cy_,0))-b)<0:nn=-nn
        I.append(b+nn*w/max(.5,abs(nn.dot(V((-u.y,u.x,0))))))
    I=[(p.x,p.y) for p in I];R=[[P(x,y,X) for x,y in q] for q,X in((L,X0),(L,X1),(I,X1),(I,X0))];R.append(R[0]);k.setdefault('bev',.006);return loft(R,m,cap=False,**k),I
def grid(poly,f,nx,ny,w,m='wire',up=(1,0,0)):
    """多角形 poly（2D）の中に金網。f(x,y)→3D"""
    xs=[p[0] for p in poly];ys=[p[1] for p in poly];b=Batch(m);n=len(poly)
    def clip(k,v):
        o=[]
        for i in range(n):
            a,c=poly[i],poly[(i+1)%n]
            if (a[k]-v)*(c[k]-v)<0:t=(v-a[k])/(c[k]-a[k]);o.append(a[1-k]+(c[1-k]-a[1-k])*t)
        return (min(o),max(o)) if len(o)>1 else None
    for i in range(1,nx):
        x=min(xs)+(max(xs)-min(xs))*i/nx;r=clip(0,x)
        if r:b.bar(f(x,r[0]),f(x,r[1]),w*S,w*S,up)
    for i in range(1,ny):
        y=min(ys)+(max(ys)-min(ys))*i/ny;r=clip(1,y)
        if r:b.bar(f(r[0],y),f(r[1],y),w*S,w*S,up)
    return b.done()
