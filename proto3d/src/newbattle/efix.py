"""エーレの右手の直し：手首の折れ・ひねり・めりこみを減らす持ち方を探して efix.json に書く。 NOFIX=1 python3 efix.py [名前…]"""
import sys,random,time;WANT=sys.argv[1:];sys.argv=['x','ehre','/tmp/efix_tmp.json'];src=open('/home/claude/z/ub/ub.py').read();exec(src[:src.index('O_={};h3=')])
from scipy.spatial import ConvexHull
HU={k:ConvexHull(GEO[k]*np.float64(.96)+GEO[k].mean(0)*.04).equations for k in('body','head','hip','pack','shield') if k in GEO}
def dep(k,o,P):
    L=(P-np.array(o[k][1]))@np.array(o[k][0]);return max(0,-(L@HU[k][:,:3].T+HU[k][:,3]).max(1).min())
g6=lambda o,k,q=None:GEO[k][::17]@np.array(o[k][0]).T+np.array(o[k][1])
def held(o,X,k,par):q=X['pos'][k];l=V((q[0],-q[2],q[1]));b=o[par][1]+o[par][0]@l;return GEO[k][::17]@np.array(o[k][0]).T+np.array(b)
def ev(p,ref,full=0):
    MISS.clear();W,pos,X=solve(p);o=world(W,pos);C={};gun=p.get('sw')=='plant' and p.get('rb',0)<.5
    C['wr']=(max(0,X['wr']-20)**2 if not gun else max(0,abs(X['wr']-55)-20)**2)*.02;C['tw']=max(0,abs(X['tw'])-(80 if gun else 50))**2*.004;C['re']=(max([v[1] for v in MISS if v[0]=='R'] or [0])*30)**2
    if gun:   # 銃の上を向く側は、上（構え）か敵のいない後ろ側（立てたとき）。さかさまにしない
        d=V(p['wR']).normalized();u=V(p['uR']);u=(u-d*u.dot(d)).normalized();w=V(ref['uR']);w=(w-d*w.dot(d)).normalized();C['up']=(max(0,math.degrees(u.angle(w))-12)*.3)**2
    S=held(o,X,'rifle','pack') if gun else held(o,X,'sword','hand_R');pn=0
    for k in HU:
        if p.get('rb',0)<.5:pn+=dep(k,o,S)*(.4 if gun and k=='pack' else 1)
        pn+=max(0,dep(k,o,g6(o,'fore_R'))-.08)+max(0,dep(k,o,g6(o,'hand_R'))-.05)
    C['pn']=(pn*14)**2;C['mv']=sum((a-b)**2 for a,b in zip(p['hR'],ref['hR']))*3.
    a,b=V(p['wR']).normalized(),V(ref['wR']).normalized();C['dir']=(max(0,math.degrees(a.angle(b))-(0 if gun else 8))*.35)**2
    C['ext']=((max(0,X.get('ebR',40)-46)*.35)**2 if gun and p.get('_aim') else 0);C['eb']=(max(0,X.get('ebR',40)-105)*.15)**2+(max(0,12-X.get('ebR',40))*.15)**2;up=(o['fore_R'][1].z-o['arm_R'][1].z);C['el']=(max(0,up+.25)*7)**2
    return (sum(C.values()),C,X) if full else sum(C.values())
SG=dict(hR=.3,eR=.4,wR=.08,uR=.5);random.seed(3);F_='/home/claude/z/ub/efix.json';out=json.load(open(F_)) if os.path.exists(F_) else {}
for n,p0 in NS['KY'].items():
    if WANT and n not in WANT:continue
    gun=p0.get('sw')=='plant' and p0.get('rb',0)<.5;s0,C0,X0=ev(p0,p0,1);best=(s0,p0);t0=time.time()
    for st in range(3):
        cur=best;k=1.8
        while time.time()-t0<(st+1)*float(os.environ.get('TT','6')):
            q=dict(cur[1])
            for m,s in SG.items():
                if random.random()<.5 and not(gun and m=='wR'):q[m]=tuple(v+random.gauss(0,s*k) for v in q[m])
            c=ev(q,p0)
            if c<cur[0]:cur=(c,q);k=min(1.8,k*1.2)
            else:k=max(.08,k*.985)
        if cur[0]<best[0]:best=cur
    s1,C,X=ev(best[1],p0,1);out[n]={k:best[1][k] for k in SG};print(n,round(s0),'→',round(s1,1),{k:round(float(v),1) for k,v in C.items() if v>.5},'手首',X0['wr'],'→',X['wr'],'ひねり',X0['tw'],'→',X['tw'],'ひじ',X.get('ebR'),flush=True);json.dump(out,open(F_,'w'))
