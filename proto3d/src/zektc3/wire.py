"""配線の点検：両はしが口の中に入っているか、ほかの部品にめり込んでいないか（砲を上げた形・水平の形）"""
from model import *
build()
def geo(b,f=lambda v:v):
    vs=[];fs=[]
    for o in PARTS:
        if o['bone']==b:k=len(vs);vs+=[f(v.co.copy()) for v in o.data.vertices];fs+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(vs,fs),vs
Z={'hose1':(5.10,5.56),'hose2':(5.30,5.56)}
for an in(0,8,16):
    rot=lambda v,w:GE.PV+M.Rotation(math.radians(an)*w,3,'X')@(v-GE.PV);C_=geo('cannon',lambda v:rot(v,1))
    for h,(a,b) in Z.items():
        ss=lambda z:(lambda t:t*t*(3-2*t))(min(1,max(0,(z-a)/(b-a))));T=geo(h,lambda v:rot(v,ss(v.z)))
        for n,g in(('cannon',C_),('mnt',geo('mnt')),('pack',geo('pack')),('head',geo('head')),('shoulder_R',geo('shoulder_R'))):
            o=T[0].overlap(g[0])
            if o:c=sum((V(T[1][T_]) for T_ in {i for i,_ in o} if T_<len(T[1])),V())/max(1,len({i for i,_ in o}));print(an,h,n,len(o))
