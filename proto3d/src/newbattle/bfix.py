"""アイゼンの盾打ち：盾の面が狙いの向きになり、斧槍・盾が体を通らない腕の形を探して bfix.json に書く"""
import sys,random,time;WANT=sys.argv[1:];sys.argv=['x','eisen','/tmp/bf.json'];src=open('/home/claude/z/ub/ub.py').read();exec(src[:src.index('O_={};h3=')])
from scipy.spatial import ConvexHull
HU={k:ConvexHull(GEO[k]*np.float64(.95)+GEO[k].mean(0)*.05).equations for k in('body','head','hip','pad_R','arm_L','thigh_R','thigh_L','shin_R','shin_L') if k in GEO};print(list(GEO))
def dep(k,o,P):
    if k not in o:return 0
    L=(P-np.array(o[k][1]))@np.array(o[k][0]);return max(0,-(L@HU[k][:,:3].T+HU[k][:,3]).max(1).min())
def held(o,X,k,par):
    q=X['pos'].get(k);b=o[par][1]+o[par][0]@v3(q) if q else o[k][1];return GEO[k][::13]@np.array(o[k][0]).T+np.array(b)
def ev(p,ref,full=0):
    MISS.clear();W,pos,X=solve(p);o=world(W,pos);C={};n=W['shield']@SN0;t=V(ref['sn']);Yb=W['hip']@I3;t=w_(ref['sn']);C['sn']=(math.degrees(n.angle(t))*.35)**2
    S=held(o,X,'sword','hand_R');H=held(o,X,'shield','fore_L');s=sum(dep(k,o,S) for k in HU)+dep('body',o,H)*.7+dep('head',o,H);C['pn']=(s*12)**2;C['re']=(max([v[1] for v in MISS] or [0])*25)**2
    C['mv']=sum((a-b)**2 for a,b in zip(p['hL'],ref['hL']))*5+sum((a-b)**2 for a,b in zip(p['hR'],ref['hR']))*3;C['wr']=(max(0,X['wr']-35)*.12)**2;C['dw']=(math.degrees(V(p['wR']).angle(V(ref['wR'])))*.05)**2
    return (sum(C.values()),{k:round(float(v),1) for k,v in C.items()}) if full else sum(C.values())
w_=lambda v:Pv(V(v)).normalized()
SG=dict(hL=.25,eL=.4,hR=.25,eR=.3,wR=.12);random.seed(5);F_='/home/claude/z/ub/bfix.json';out=json.load(open(F_)) if os.path.exists(F_) else {}
for n,p0 in NS['KB'].items():
    if WANT and n not in WANT:continue
    best=(ev(p0,p0),p0);a0=ev(p0,p0,1);t0=time.time()
    for st in range(3):
        cur=best;k=1.8
        while time.time()-t0<(st+1)*float(os.environ.get('TT','6')):
            q=dict(cur[1])
            for m,s in SG.items():
                if random.random()<.5:q[m]=tuple(v+random.gauss(0,s*k) for v in q[m])
            c=ev(q,p0)
            if c<cur[0]:cur=(c,q);k=min(1.8,k*1.2)
            else:k=max(.08,k*.985)
        if cur[0]<best[0]:best=cur
    out[n]={k:best[1][k] for k in SG};print(n,a0,'→',ev(best[1],p0,1),flush=True);json.dump(out,open(F_,'w'))
