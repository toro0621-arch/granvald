from model import *
import itertools,time
build();bs=sorted({o['bone'] for o in PARTS});print(MT)
def big(b,f=None):
    vs=[];fs=[]
    for o in PARTS:
        if o['bone']!=b:continue
        k=len(vs);vs+=[(f@v.co) if f else v.co.copy() for v in o.data.vertices];fs+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(vs,fs),vs
T={b:big(b)[0] for b in bs}
skip=[{'thigh_R','shin_R'},{'thigh_L','shin_L'},{'shin_R','foot_R'},{'shin_L','foot_L'},{'hand_R','hammer'}]
def pr(n,T2,L):
    for a,b in L:
        if {a,b} in skip:continue
        o=T[a].overlap(T2[b])
        if o:print(n,a,b,len(o))
pr('rest',T,itertools.combinations(bs,2))
# 背負いの形
p0=V(MT['pivot']);p1=p0+V((0,.78,-.05));f=M.Translation(p1)@M.Rotation(math.radians(-10),4,'X')@M.Translation(-p0)
t2={'cannon':big('cannon',f)[0]};pr('stow',t2,[(b,'cannon') for b in bs if b not in('cannon','mt1','mt2')])
v=big('cannon',f)[1];m=min(v,key=lambda q:q.y);print('muzzle',m)
