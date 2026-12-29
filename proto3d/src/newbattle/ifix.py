"""アイゼンの両手持ちの直し：手首の折れ・柄や盾のめりこみを減らす持ち方を探して ifix.json に書く。 NOFIX=1 python3 ifix.py [名前…]"""
import sys,random;WANT=sys.argv[1:];sys.argv=['x','eisen','/tmp/ifix_tmp.json'];src=open('/home/claude/z/ub/ub.py').read();exec(src[:src.index('O_={};h3=')])
from scipy.spatial import ConvexHull
HU={k:ConvexHull(GEO[k]*np.float64(.96)+GEO[k].mean(0)*.04).equations for k in('body','head','hip','pack')}
Gs={k:GEO[k][::23] for k in('fore_R','fore_L','shield','arm_L')};sh_=GEO['sword'];SHF=np.array([[STIP.x,STIP.y,z] for z in np.arange(BBOT,3.3,.12)]);SHAFTR=.09
def dep(k,W,o,P):
    R_=np.array(W[k]);L=(P-np.array(o[k][1]))@R_;d=-(L@HU[k][:,:3].T+HU[k][:,3]).max(1);return np.clip(d+(SHAFTR if len(P)<80 else 0),0,None)
def ev(p,p0,full=0):
    MISS.clear();W,pos,X=solve(p);o=world(W,pos);C={};q=X['pos']['sword'];l=V((q[0],-q[2],q[1]));S=o['hand_R'][1]+o['hand_R'][0]@l;shf=SHF@np.array(o['sword'][0]).T+np.array(S)
    C['wr']=max(0,X['wr']-30)**2*.02+max(0,abs(X['tw'])-60)**2*.004;C['wl']=max(0,X['wl']-30)**2*.02+max(0,abs(X['tl'])-70)**2*.004
    # 左手がとどいているか
    hl=o['hand_L'][1]+o['hand_L'][0]@GL;d=np.linalg.norm(shf-np.array(hl),axis=1).min();C['rea']=(max(0,d-.06)*30)**2;hr=o['hand_R'][1];C['reR']=(max(v[1] for v in MISS if v[0]=='R')*25)**2
    pn=0
    for k in HU:
        pn+=dep(k,W,o,shf).max()*(1 if k!='pack' else .7)
        for g_ in Gs:
            P=Gs[g_]@np.array(o[g_][0]).T+np.array(o[g_][1]);pn+=max(0,dep(k,W,o,P).max()-(.10 if g_!='shield' else .0))*(0 if k=='body' and g_=='arm_L' else .8)
    C['pn']=(pn*14)**2
    hd=np.array(o['head'][1]+o['head'][0]@V((0,-.1,.35)));sc=np.array(o['shield'][1]+o['shield'][0]@V(GEO['shield'].mean(0)));fw=(sc-hd);C['face']=(max(0,(1.9 if p0 is NS['KY'].get('w0') else 1.55)-np.linalg.norm(fw))*7)**2
    dv=0;ref=REF[id(p0)];tip=np.array(S+o['sword'][0]@STIP);bl=np.array(o['sword'][0]);C['dir']=(max(0,math.degrees(math.acos(max(-1,min(1,float(bl[:,2]@ref[1][:,2]))))) -9)*.3)**2+(max(0,math.degrees(math.acos(max(-1,min(1,float(-bl[:,1]@-ref[1][:,1])))))-22)*.12)**2;C['tip']=(np.linalg.norm(tip-ref[0])*2.2)**2
    yw=YW.get(p0_n(p0))
    if yw is not None:
        a=math.radians(yw);cd=np.array([-math.sin(a),-math.cos(a),0.]);h_=np.array(o['head'][1]+o['head'][0]@V((0,-.35,.40)));q_=[]
        for g_ in('fore_R','fore_L','shield','arm_R','hand_R'):
            P=GEO[g_][::29]@np.array(o[g_][0]).T+np.array(o[g_][1])-h_;t_=P@cd;d_=np.linalg.norm(P-np.outer(t_,cd),axis=1);q_.append(np.clip(.85-d_[t_>0],0,None).max(initial=0))
        C['cam']=(sum(q_)*18)**2
    C['hi']=(max(0,o['hand_R'][1].z-o['arm_R'][1].z+(.55 if p0 is NS['KY'].get('u2') else .25))*9)**2*(p0 is NS['KY'].get('u2') or p0 is NS['KY'].get('u3'))+(max(0,o['fore_R'][1].z-o['arm_R'][1].z+.2)*9)**2*(p0 is NS['KY'].get('u3'))+(max(0,1.9-abs(float(sc[0]-hd[0]))-abs(float(sc[2]-hd[2])))*5)**2*(p0 is NS['KY'].get('u2'));C['low']=(max(0,.05-shf[:,2].min())*20)**2;C['tr']=sum((a-b)**2 for a,b in zip(p['tr'],p0['tr']))*.004
    return (sum(C.values()),C,X) if full else sum(C.values())
REF={};YW=dict(w0=58,c0=56)
def p0_n(p):return next((k for k,v in NS['KY'].items() if v is p),None)
def ref(p0):
    W,pos,X=solve(p0);o=world(W,pos);q=X['pos']['sword'];l=V((q[0],-q[2],q[1]));S=o['hand_R'][1]+o['hand_R'][0]@l;REF[id(p0)]=(np.array(S+o['sword'][0]@STIP),np.array(o['sword'][0]))
random.seed(4);out=json.load(open('ifix.json')) if os.path.exists('ifix.json') else {};SG=dict(hR=.35,eR=.35,eL=.35,wR=.12,uR=.18,tr=5.)
def rnd_(p,k):
    q=dict(p)
    for n,s in SG.items():
        if random.random()<.45:q[n]=tuple(v+random.gauss(0,s*k) for v in p[n])
    if random.random()<.4:q['gs']=min(2.4,max(-.3,p['gs']+random.gauss(0,.25*k)))
    if random.random()<.4:t=p['two']+random.gauss(0,.3*k);sg=1 if p['two']>0 else -1;q['two']=sg*min(2.0,max(.62,abs(t)))
    return q
import time
for n,p0 in NS['KY'].items():
    if WANT and n not in WANT:continue
    ref(p0);s0,C0,_=ev(p0,p0,1);best=(s0,p0);t0=time.time()
    for st in range(3):
        cur=best if st else (s0,p0);k=1.6
        while time.time()-t0<(st+1)*float(os.environ.get('TT','7')):
            q=rnd_(cur[1],k);c=ev(q,p0)
            if c<cur[0]:cur=(c,q);k=min(1.8,k*1.15)
            else:k=max(.08,k*.992)
        if cur[0]<best[0]:best=cur
    s1,C,X=ev(best[1],p0,1);out[n]={k:best[1][k] for k in('hR','eR','eL','wR','uR','tr','gs','two')};print(n,round(s0),'→',round(s1,1),{k:round(v,1) for k,v in C.items() if v>.5},'手首',X['wr'],X['wl'],'ひねり',X['tw'],X['tl'],flush=True);json.dump(out,open('ifix.json','w'))
