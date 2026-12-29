"""シュッツェの構えの直し：銃床を右肩に、目を照準器の高さに、手首を楽に、めりこみを減らす → sfix.json。 python3 sfix.py [名前…]"""
import sys,random,time;WANT=sys.argv[1:];sys.argv=['x','schutze','/tmp/sfix_tmp.json'];src=open('/home/claude/z/ub/ub.py').read();exec(src[:src.index('O_={};h3=')])
from scipy.spatial import ConvexHull
HU={k:ConvexHull(GEO[k]*np.float64(.96)+GEO[k].mean(0)*.04).equations for k in('body','head','hip','pack')}
def deps(k,o,P):L=(P-np.array(o[k][1]))@np.array(o[k][0]);return max(0,float(-(L@HU[k][:,:3].T+HU[k][:,3]).max(1).min()))
LIM=lambda n:n
def ev(p,p0,nm,full=0):
    MISS.clear();W,pos,X=solve(p);o=world(W,pos);C={};mr=lambda q:max([v[1] for v in MISS if v[0]==q] or [0])
    C['reR']=(mr('R')*30)**2;C['reL']=(mr('L')*30)**2 if p.get('lk',0)>0 else 0
    C['wr']=max(0,X['wr']-28)**2*.02+max(0,abs(X['tw'])-55)**2*.004;C['wl']=(max(0,X['wl']-35)**2*.02+max(0,abs(X['tl'])-60)**2*.004) if p.get('lk',0)>0 else 0
    if p.get('gk',0)>=1:
        PG,WG=X['gw'];g=GEO['gun'][::25]@np.array(WG).T+np.array(PG);pn=sum(deps(k,o,g)*(1.5 if k=='head' else 1) for k in HU)
        if nm!='low':
            sh=o['arm_R'][1]+o['body'][0]@V((.30,-.52,.02));bt=PG+WG@GN['butt'];C['butt']=((bt-sh).length*7)**2
            hd=o['head'][1];ey=hd+o['head'][0]@V((-.12,-.50,.50));sc=PG+WG@GN['scope'];ax=WG@GN['W'];rel=ey-sc;al=rel.dot(ax);C['eye']=((rel-ax*al).length*8)**2+(max(0,abs(al+.30)-.15)*5)**2
        C['dir']=0
    else:
        a,b=X['pp'];g=GEO['hol_R'][::25]*0+0;pn=0
    for q in 'RL':
        for k in('fore_'+q,'hand_'+q):P=GEO[k][::19]@np.array(o[k][0]).T+np.array(o[k][1]);pn+=max(0,deps('body',o,P)-.06)+max(0,deps('head',o,P)-.03)+max(0,deps('hip',o,P)-.06)
    C['pn']=(pn*14)**2;C['mv']=sum((x-y)**2 for k in('tr','hd') for x,y in zip(p[k],p0[k]))*.0022
    C['eb']=(max(0,X.get('ebR',40)-125)*.12)**2+(max(0,X.get('ebL',40)-125)*.12)**2;C['roll']=(p['hd'][1]*.12)**2+(p['tr'][1]*.15)**2;C['hx']=(max(0,abs(p['hd'][2])-55)*.3)**2
    return (sum(C.values()),C,X) if full else sum(C.values())
SG=dict(gg=.18,eR=.4,eL=.4,tr=5.,hd=5.);random.seed(5);F_='/home/claude/z/ub/sfix.json';out=json.load(open(F_)) if os.path.exists(F_) else {}
for n,p0 in NS['KY'].items():
    if WANT and n not in WANT:continue
    G=dict(SG) if p0.get('gk',0)>=1 else dict(pR=.15,eR=.4,tr=4.,wR=.0);s0,C0,_=ev(p0,p0,n,1);best=(s0,p0);t0=time.time()
    for st in range(4):
        cur=best;k=2.
        while time.time()-t0<(st+1)*float(os.environ.get('TT','8')):
            q=dict(cur[1])
            for m,s in G.items():
                if random.random()<.4:q[m]=tuple(v+random.gauss(0,s*k) for v in q[m])
            if p0.get('lk',0)>0:
                if random.random()<.4:q['ogx']=min(1200,max(870,q['ogx']+random.gauss(0,40*k)))
                if random.random()<.4:q['ogt']=min(70,max(-50,q['ogt']+random.gauss(0,12*k)))
            c=ev(q,p0,n)
            if c<cur[0]:cur=(c,q);k=min(2.,k*1.2)
            else:k=max(.06,k*.988)
        if cur[0]<best[0]:best=cur
    s1,C,X=ev(best[1],p0,n,1);out[n]={**out.get(n,{}),**{k:best[1][k] for k in list(G)+(['ogx','ogt'] if p0.get('lk',0)>0 else [])}};print(n,round(s0),'→',round(s1,1),{k:round(float(v),1) for k,v in C.items() if v>.4},'手首',X['wr'],X['wl'],'ひねり',X['tw'],X['tl'],'ひじ',X.get('ebR'),X.get('ebL'),{k:[round(x,2) for x in v] if isinstance(v,tuple) else round(v) for k,v in out[n].items()},flush=True);json.dump(out,open(F_,'w'))
