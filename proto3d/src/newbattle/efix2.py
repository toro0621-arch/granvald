"""エーレの両手の構え：銃床が右肩に当たり、目が照準の高さに来て、手首・ひじが自然で、銃・腕・盾が体に入らない形を探す → efix.json の aim"""
import sys,random,time;sys.argv=['x','ehre','/tmp/efix_tmp.json'];src=open('/home/claude/z/ub/ub.py').read();exec(src[:src.index('O_={};h3=')])
from scipy.spatial import ConvexHull
HU={k:ConvexHull(GEO[k]*np.float64(.95)+GEO[k].mean(0)*.05).equations for k in('body','head','hip','thigh_L','thigh_R','sk_L','sk_F','ss_L') if k in GEO}
dep=lambda k,o,P:max(0,float(-(((P-np.array(o[k][1]))@np.array(o[k][0]))@HU[k][:,:3].T+HU[k][:,3]).max(1).min()))
g6=lambda o,k,q=.9:(GEO[k]*np.float64(q)+GEO[k].mean(0)*(1-q))[::13]@np.array(o[k][0]).T+np.array(o[k][1])
Rg=GEO['rifle'][::11];Sg=GEO['shield'][::9]
def ev(p,ref,full=0):
    MISS.clear();W,pos,X=solve(p);o=world(W,pos);C={};PG,Hr=X['gun'];gw=lambda v:PG+Hr@v
    b=o['body'][1]+o['body'][0]@V((-.47,-.56,.70));C['床']=((gw(RBU)-b).length*7)**2;eye=o['head'][1]+o['head'][0]@V((-.12,-.40,.36));d=(Hr@RF);q=eye-gw(RSI);q=q-d*q.dot(d);C['目']=(max(0,abs(q.z)-.10)*8)**2+(max(0,abs(q.x)-.12)*5)**2
    C['手首']=(max(0,abs(X['wr']-45)-22)*.14)**2+(max(0,X['wl']-34)*.14)**2+(max(0,abs(X['tw'])-70)*.05)**2+(max(0,abs(X['tl'])-80)*.05)**2;C['届']=(max([v[1] for v in MISS] or [0])*30)**2
    R_=Rg@np.array(Hr).T+np.array(PG);s=sum(dep(k,o,R_) for k in('body','head','hip'));ps=X['pos']['shield'];sp=o['fore_L'][1]+o['fore_L'][0]@V((ps[0],-ps[2],ps[1]));S=Sg@np.array(W['shield']).T+np.array(sp);s+=.8*sum(dep(k,o,S) for k in HU);C['体']=(s*12)**2
    L=(S-np.array(PG))@np.array(Hr);a,h_,sd=L@np.array(RF),L@np.array(UPg),L@np.array(RF.cross(UPg));m=(a>-1.5)&(a<1.4)&(np.abs(sd)<.13)&(h_>-.60)&(h_<.25);C['盾と銃']=(m.sum()*.15)**2
    C['腕']=((max(0,dep('body',o,g6(o,'fore_R'))-.05)+max(0,dep('body',o,g6(o,'fore_L'))-.05)+max(0,dep('body',o,g6(o,'arm_L'))-.15)+dep('head',o,g6(o,'fore_R')))*12)**2
    C['盾向']=(math.degrees((W['shield']@SN0).angle(V((.88,-.47,-.05))))*.045)**2;up=(o['fore_R'][1].z-o['arm_R'][1].z);C['ひじ']=(max(0,up+.15)*7)**2;C['首']=sum((a_-b_)**2 for a_,b_ in zip(p['hd'],ref['hd']))*.004;C['胴']=sum((a_-b_)**2 for a_,b_ in zip(p['tr'],ref['tr']))*.004;C['地']=(max(0,.05-float(S[:,2].min()))*20)**2
    t=sum(C.values());return (t,{k:round(float(v),1) for k,v in C.items() if v>.05},{k:X[k] for k in('wr','tw','wl','tl')}) if full else t
SG=dict(hR=.3,eR=.4,eL2=.4,sn2=.15,hd=4,tr=3);random.seed(int(os.environ.get('SEED','4')));p0=NS['KY']['aim'];best=(ev(p0,p0),p0);print(round(best[0]));TT=float(os.environ.get('TT','90'));t0=time.time()
for st in range(4):
    cur=best if st else best;k=2.
    while time.time()-t0<TT*(st+1)/4:
        q=dict(cur[1])
        for m,s in SG.items():
            if random.random()<.45:q[m]=tuple(v+random.gauss(0,s*k) for v in q[m])
        for m,s,lo,hi in(('ogx',.10,-.25,.45),('ogt',6,-20,40),('sb',.08,.2,.8),('sd',.12,.0,1.0),('so2',.05,.24,.5)):
            if random.random()<.3:q[m]=max(lo,min(hi,q[m]+random.gauss(0,s*k)))
        c=ev(q,p0)
        if c<cur[0]:cur=(c,q);k=min(2,k*1.2)
        else:k=max(.08,k*.985)
    if cur[0]<best[0]:best=cur
    print(st,*ev(best[1],p0,1),flush=True)
F_='/home/claude/z/ub/efix.json';out=json.load(open(F_));out['aim']={k:best[1][k] for k in(*SG,'ogx','ogt','sb','sd','so2')};json.dump(out,open(F_,'w'))
