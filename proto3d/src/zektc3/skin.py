"""折れ目の線（たての曲線）をならべて、フチの高さが場所ごとに違う殻を作る"""
from lib import *
import numpy as np
class Col:
    def __init__(s,P,top,hem):
        s.top,s.hem=top,hem;P=sorted(P);y=np.array([p[0] for p in P],float);s.c=(y.min()+y.max())/2;s.w=(y.max()-y.min())/2;k=min(4,len(P)-1);s.r=(y.min()-4,y.max()+4)
        s.f=[np.polyfit((y-s.c)/s.w,np.array([p[i] for p in P],float),k) for i in(1,2)]
    def at(s,y):y=min(s.r[1],max(s.r[0],y));return[float(np.polyval(f,(y-s.c)/s.w)) for f in s.f]
def skin(q,cols,front,back,mid,solid=.03,rows=14,m='navy',bev=.010):
    """cols=正面のはじ→横→後ろのはじ（片側）。front/back=[(まん中0〜はじ1, 上, 下)…]"""
    def strip(c,t,h,k=1):return [(c.at(t+(h-t)*j/rows)[0]*k,c.at(t+(h-t)*j/rows)[1],t+(h-t)*j/rows) for j in range(rows+1)]
    half=[strip(cols[0],t,h,k) for k,t,h in front if k>0]+[strip(c,c.top,c.hem) for c in cols]+[strip(cols[-1],t,h,k) for k,t,h in back[::-1] if k>0]
    f0=strip(cols[0],front[0][1],front[0][2],0);b0=strip(cols[-1],back[0][1],back[0][2],0)
    loop=[f0]+half+[b0]+[[(-u,x,y) for u,x,y in s] for s in half[::-1]]
    n=len(loop);k=rows+1;vs=[q(*p) for s in loop for p in s];fs=[(i*k+j,i*k+j+1,((i+1)%n)*k+j+1,((i+1)%n)*k+j) for i in range(n) for j in range(rows)]
    cy=q(0,mid[0],0).y;return mesh(vs,fs,m,out=lambda p:V((p.x,p.y-cy,0)),solid=solid,bev=bev,seg=2,ang=9,smooth=30)
def tk(o,p,ray,l=.05,w=.012):p=V(p);return slot(o,p+V((0,0,l/2)),p-V((0,0,l/2)),ray,w)
def ovl(o,p,ray,r=.015):
    ray=V(ray);sd=ray.cross(V((0,0,1))).normalized();return line(o,[V(p)+sd*r*.8*math.cos(a)+V((0,0,r*1.25*math.sin(a))) for a in [2*math.pi*i/14 for i in range(14)]],ray,.006,closed=True)
def cap_(o,p,ray,w=.13,rows=2,seed=1):
    """白い小さな注意書き"""
    rn=random.Random(seed);ray=V(ray).normalized();sd=ray.cross(V((0,0,1))).normalized();up=sd.cross(ray).normalized()
    for j in range(rows):
        W=w*rn.uniform(.72,1);x=-W/2
        while x<W/2-.006:
            l=min(rn.uniform(.010,.026),W/2-x);draw(o,[V(p)+sd*x-up*j*.0175,V(p)+sd*(x+l)-up*j*.0175],ray,.0085,.002,'white',step=.012,bev=0);x+=l+.005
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
