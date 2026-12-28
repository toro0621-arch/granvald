from model import *
import itertools,numpy as np,time,random as rd
build(None);pv=AR.PV;P={k:V(v) for k,v in pv.items() if k[0]!='U'}
need=['body','pack','head','gun','arm_R','fore_R','pad_R','hand_R2','arm_L','fore_L','hip','ss_R','ss_L','sk_F']
G={}
for b in need:
    vs=[];fs=[]
    for o in PARTS:
        if o['bone']==b:k=len(vs);vs+=[v.co.copy() for v in o.data.vertices];fs+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]
    G[b]=(np.array([list(v) for v in vs]),fs)
pairs=[('body','fore_R',1),('gun','fore_R',1),('pad_R','fore_R',1),('body','gun',1),('pack','arm_R',1),('gun','arm_R',1),('gun','hip',1),('gun','ss_R',1),('gun','sk_F',.5),('fore_R','ss_R',1),('fore_L','body',1),('arm_R','pad_R',.15),('fore_L','gun',1),('fore_L','ss_L',1),('fore_R','fore_L',1),('head','pad_L',1) if 0 else ('fore_L','ss_R',1),('arm_R','body',.05)]
def cost():
    A=PO.MT['aim'];B={}
    def bv(b):
        if b not in B:m=np.array(A[b]);v=G[b][0]@m[:3,:3].T+m[:3,3];B[b]=BVHTree.FromPolygons(v.tolist(),G[b][1])
        return B[b]
    d={}
    for a,b,w in pairs:n=len(bv(a).overlap(bv(b)));d[a+'-'+b]=n
    return sum(d[a+'-'+b]*w for a,b,w in pairs),d
rd.seed(5);best=[];t=time.time();n=0
cur=None
while time.time()-t<330:
    if cur and rd.random()<.6:q=[c+rd.gauss(0,s) for c,s in zip(cur,(5,.02,6,8,6,.15,.15,.15))]
    else:q=[rd.uniform(-70,-25),rd.uniform(-.1,.3),rd.uniform(-125,-80),rd.uniform(570,625),rd.uniform(290,325),rd.uniform(-1,-.6),rd.uniform(-.3,.6),rd.uniform(-.8,.4)]
    PO.YAW,PO.GD,PO.GU,PO.GXp,PO.GYp=q[:5];PO.PR=tuple(q[5:]);PO.RE.clear();PO.aim(P,PO.MT['rest'],pv);n+=1
    if max(PO.RE)>.985:continue
    c,d=cost();c+=abs(q[1])*300+abs(q[0]+45)*3
    if not best or c<best[0][0]:best=[(c,q,{k:v for k,v in d.items() if v},list(PO.RE))];cur=q;print(n,round(c),[round(x,2) for x in q],best[0][2],[round(x,2) for x in PO.RE],flush=True)
