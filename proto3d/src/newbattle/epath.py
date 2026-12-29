"""アイゼンの銃を背中から出す道すじ：銃と腕が体・頭・盾を通らない途中の3点（位置と回転）を探して epath.json に書く"""
import sys,random,time;sys.argv=['x','eisen','/tmp/ep.json'];src=open('/home/claude/z/ub/ub.py').read();exec(src[:src.index('O_={};h3=')])
from scipy.spatial import ConvexHull
NAMES=('body','head','hip','pack','pad_R','pad_L','arm_L','fore_L','shield','arm_R')
HU={k:ConvexHull(GEO[k]*np.float64(.94)+GEO[k].mean(0)*.06).equations for k in NAMES}
def deps(k,o,P):L=(P-np.array(o[k][1]))@np.array(o[k][0]);return max(0,float(-(L@HU[k][:,:3].T+HU[k][:,3]).max(1).min()))
Gn=GEO['gun'][::23];Fr=[f'r{i:02d}' for i in range(14,26)];PP=[NS['FIG'][n]['p'] for n in Fr]
def ev(E,full=0):
    global EP_;EP_=E;c=0;D=[];pv=None
    for i,p in enumerate(PP):
        MISS.clear();W,pos,X=solve(p);o=world(W,pos);PG,WG=X['gunw'];g=Gn@np.array(WG).T+np.array(PG);d={}
        for k in HU:
            q=deps(k,o,g)
            if k in('fore_L','arm_R','pad_R','shield') and i>=9:q*=.15
            d[k]=q
        a={k:max(deps('body',o,GEO[k][::31]@np.array(o[k][0]).T+np.array(o[k][1]))-.10,0)+max(deps('head',o,GEO[k][::31]@np.array(o[k][0]).T+np.array(o[k][1]))-.03,0) for k in('fore_R','fore_L')}
        s=(sum(d.values()) if i>0 else 0)+sum(a.values());c+=(s*12)**2+(X['rchR']*10)**2+(X['rchL']*6)**2;D.append((round(s,2),X['rchR'],{k:round(v,2) for k,v in {**d,**a}.items() if v>.03}))
        t=np.array(PG+WG@GTIP_)
        if pv is not None:c+=(np.linalg.norm(t-pv[0])*1.1)**2+(np.linalg.norm(np.array(PG)-pv[1])*1.4)**2
        pv=(t,np.array(PG))
    return (c,D) if full else c
random.seed(int(os.environ.get('SEED','1')));B=None;T0=time.time();TT=float(os.environ.get('TT','300'))
S0=[[[-.6,.8,1.7,0,0,0],[-1.8,.4,1.7,0,0,0],[-1.8,-.9,.9,0,0,0]],[[-.4,.7,1.9,0,.3,0],[-1.5,.2,2.2,0,.5,0],[-1.9,-1.0,1.2,0,.2,0]],[[-1.0,.9,1.2,0,-.3,0],[-2.2,.1,1.0,0,-.3,0],[-1.7,-1.3,.6,0,0,0]]]
for si,s0 in enumerate(S0):
    cur=(ev(s0),s0);k=1.5
    while time.time()-T0<TT*(si+1)/3:
        q=[list(x) for x in cur[1]]
        for x in q:
            if random.random()<.6:
                for j in range(6):
                    if random.random()<.5:x[j]+=random.gauss(0,(.22 if j<3 else .20)*k)
        c=ev(q)
        if c<cur[0]:cur=(c,q);k=min(1.6,k*1.2)
        else:k=max(.12,k*.985)
    print(si,round(cur[0],1),flush=True)
    if B is None or cur[0]<B[0]:B=cur
c,D=ev(B[1],1);json.dump(B[1],open('/home/claude/z/ub/epath.json','w'));print(round(c,1));[print(n,*d) for n,d in zip(Fr,D)]
