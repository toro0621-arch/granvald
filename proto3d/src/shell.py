"""曲面の装甲板。面を式（u,v → 点）で作り、厚み・金のふち・溝・リベットを面に沿って付ける"""
import math
from mech import *
def smooth(ob,a=32):
    ob.data.polygons.foreach_set('use_smooth',[True]*len(ob.data.polygons)); ob.data.set_sharp_from_angle(angle=math.radians(a)); return ob
def catm(P,t):
    n=len(P)-1; t=max(0,min(1,t))*n; i=min(n-1,int(t)); f=t-i; a,b=P[i],P[i+1]; p=P[i-1] if i else [2*x-y for x,y in zip(a,b)]; q=P[i+2] if i<n-1 else [2*y-x for x,y in zip(a,b)]
    return [.5*(2*b0+(c0-a0)*f+(2*a0-5*b0+4*c0-d0)*f*f+(3*b0-a0-3*c0+d0)*f**3) for a0,b0,c0,d0 in zip(p,a,b,q)]
class Srf:
    def __init__(S,f,ref): S.f=f; S.ref=V(ref) if not callable(ref) else ref
    def p(S,u,v): return V(S.f(u,v))
    def n(S,u,v):
        e=.004; a=S.p(min(1,u+e),v)-S.p(max(0,u-e),v); b=S.p(u,min(1,v+e))-S.p(u,max(0,v-e)); n=a.cross(b); p=S.p(u,v); r=S.ref(p) if callable(S.ref) else S.ref
        n.normalize(); return n if n.dot(p-r)>=0 else -n
    def slab(S,s,k,m,u0,u1,v0,v1,lo,hi,nu,nv,line=.024,bevel=.018,ang=32):
        U=[u0+(u1-u0)*i/nu for i in range(nu+1)]; W=[v0+(v1-v0)*j/nv for j in range(nv+1)]; A=[];B=[]
        for v in W:
            for u in U: p=S.p(u,v); n=S.n(u,v); A.append(tuple(p+n*hi)); B.append(tuple(p+n*lo))
        c=nu+1; N=len(A); F=[]
        for j in range(nv):
            for i in range(nu): a=j*c+i; F+=[(a,a+1,a+c+1,a+c),(N+a,N+a+c,N+a+c+1,N+a+1)]
        R=[i for i in range(c)]+[j*c+nu for j in range(1,nv+1)]+[nv*c+i for i in range(nu-1,-1,-1)]+[j*c for j in range(nv-1,0,-1)]
        for a,b in zip(R,R[1:]+R[:1]): F.append((a,N+a,N+b,b))
        return smooth(s.add(k,A+B,F,m,bevel=bevel,line=line),ang)
    def ln(S,u0,v0,u1,v1): 
        q=[S.p(u0+(u1-u0)*i/6,v0+(v1-v0)*i/6) for i in range(7)]; return max(.05,sum((a-b).length for a,b in zip(q,q[1:])))
    def plate(S,s,k,m,nu=10,nv=6,t=.08,Y=None,trim='',w=.07,rv=(),lines=(),line=.026,bevel=.02,J=None,ang=32,th=.032):
        import cal_hd; w=w*cal_hd.TW**.75; th=th*cal_hd.TW**.3; J=J or MATS['joint']; S.slab(s,k,m,0,1,0,1,-t,0,nu,nv,line,bevel,ang)
        for e in trim:
            if e in 'bt': d=w/S.ln(.5,0,.5,1); v0,v1=(1-d,1) if e=='b' else (0,d); S.slab(s,k,Y,0,1,v0,v1,-.01,th,nu*2,1,.012,.012,ang)
            else: d=w/S.ln(0,.5,1,.5); u0,u1=(0,d) if e=='l' else (1-d,1); S.slab(s,k,Y,u0,u1,0,1,-.01,th,1,nv*2,.012,.012,ang)
        for u,v in rv: S.rivet(s,k,J,u,v)
        for l in lines: S.groove(s,k,J,l)
        return S
    def rivet(S,s,k,J,u,v,r=1.):
        p=S.p(u,v); e=S.n(u,v).to_track_quat('Z','Y').to_euler(); s.lathe(k,J,[(0,.034*r),(.016,.032*r),(.026,.018*r)],10,loc=tuple(p),rot=[math.degrees(x) for x in e],bevel=0,line=.008)
    def groove(S,s,k,J,l,w=.0095):
        for (a,b),(c,d) in zip(l,l[1:]):
            n=6; A=[]
            for i in range(n+1):
                u=a+(c-a)*i/n; v=b+(d-b)*i/n; p=S.p(u,v); q=S.n(u,v); g=(S.p(min(1,u+(c-a)*.02),min(1,v+(d-b)*.02))-S.p(max(0,u-(c-a)*.02),max(0,v-(d-b)*.02))).normalized(); x=q.cross(g)*w; A+=[tuple(p-x+q*.004),tuple(p+x+q*.004)]
            s.add(k,A,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],J,bevel=0,line=0)
def tube_s(st,a0,a1,p=3.,g=1):
    """縦の筒の一部。st=[(z,横半径,前後半径,中心x,中心y)]、角度0=正面、+=外側"""
    def f(u,v):
        z,rx,ry,cx,cy=catm(st,v); a=math.radians(a0+(a1-a0)*u); s_,c_=math.sin(a),math.cos(a); q=2/p
        return (g*(cx+rx*math.copysign(abs(s_)**q,s_)),cy-ry*math.copysign(abs(c_)**q,c_),z)
    return Srf(f,lambda P:V((g*st[0][3],st[0][4],P.z)))
def grid_s(R,ref,hu=False,hv=False):
    """制御点の表（行=v、列=u）をなめらかにつなぐ"""
    lerp=lambda P,t:(lambda n,i,f:[a+(b-a)*f for a,b in zip(P[i],P[i+1])])(len(P)-1,*(lambda x:(min(len(P)-2,int(x)),x-min(len(P)-2,int(x))))(max(0,min(1,t))*(len(P)-1)))
    fu=lerp if hu else catm; fv=lerp if hv else catm; return Srf(lambda u,v:fv([fu(r,u) for r in R],v),ref)
