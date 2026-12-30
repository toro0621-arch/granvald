"""カラドリウスの両手持ち：両手が柄に届き、手首・ひじが自然で、剣と腕が体に入らない形を探して tfix.json に書く。 TT=秒 python3 tfix.py [名前…]"""
import sys,random,time,os;WANT=sys.argv[1:];sys.argv=['x','/tmp/tf.json'];src=open('/home/claude/cal3d/battle.py').read();exec(src[:src.index("O={}\nfor n,f")])
import numpy as np;from scipy.spatial import ConvexHull;import pickle as pk
G=pk.load(open('/home/claude/cal3d/geo.pkl','rb'));sh=lambda v,k:v*k+v.mean(0)*(1-k)
OB=('body','head','hip','thigh_R','thigh_L','shin_R','shin_L','shoulder_R','shoulder_L','sskirt_R','fskirt_R','fskirt_L','sskirt_L','rskirt_R');HU={k:ConvexHull(sh(G[k].astype(float),.95)).equations for k in OB+('fore_R','fore_L','arm_R','arm_L')}
SW=G['sword'];SW=SW[(SW[:,2]<-.75)][::11];AR={k:sh(G[k].astype(float),.8)[::41] for k in('fore_R','fore_L','arm_L','arm_R')}
def dep(X,k,P):R,p=X[k];L=(P-np.array(p))@np.array(R);return max(0,float(-(L@HU[k][:,:3].T+HU[k][:,3]).max(1).min()))
def ev(p,ref,full=0):
    with contextlib.redirect_stdout(io.StringIO()):W,pos,X=solve(p)
    I=dict(INF);C={};w=lambda k,V_:V_@np.array(X[k][0]).T+np.array(X[k][1]);S=w('sword',SW)
    C['届']=((max(0,I['mR']-.01)+max(0,I['mL']-.01))*60)**2;C['手首']=(max(0,I['sR']-22)*.16)**2+(max(0,I['sL']-22)*.16)**2+(max(0,abs(I['tR'])-60)*.05)**2+(max(0,abs(I['tL'])-60)*.05)**2
    C['ひじ']=sum((max(0,I[k]-112)*.15)**2+(max(0,8-I[k])*.2)**2 for k in('eR','eL'));C['剣']=(sum(dep(X,k,S) for k in OB+('arm_L','arm_R','fore_R','fore_L'))*14)**2
    C['腕']=(sum(max(0,dep(X,b,w(a,AR[a]))-t) for a,b,t in(('fore_R','body',.02),('fore_L','body',.02),('arm_L','body',.10),('fore_L','fore_R',.02),('fore_R','head',0),('fore_L','head',0),('arm_L','head',0),('fore_L','arm_R',0),('fore_R','hip',0),('fore_L','hip',0)))*12)**2
    C['動']=sum((a-b)**2 for a,b in zip(p['hR'],ref['hR']))*2.2;C['向']=(math.degrees(V(p['wR']).angle(V(ref['wR'])))*.09)**2;t=sum(C.values());return (t,{k:round(v,1) for k,v in C.items()},{k:round(v,2) for k,v in I.items()}) if full else t
random.seed(3);F_='/home/claude/cal3d/tfix.json';out=json.load(open(F_)) if os.path.exists(F_) else {};TT=float(os.environ.get('TT','12'))
for n,p0 in NS['KT'].items():
    if WANT and n not in WANT:continue
    best=(ev(p0,p0),p0);a0=best[0];t0=time.time()
    for st_ in range(3):
        cur=best if st_ else best;k=2.
        while time.time()-t0<TT*(st_+1)/3:
            q=dict(cur[1])
            for m,s in(('hR',.3),('eR',.4),('eL2',.4),('wR',.10)):
                if random.random()<.55:q[m]=tuple(v+random.gauss(0,s*k) for v in q[m])
            c=ev(q,p0)
            if c<cur[0]:cur=(c,q);k=min(2,k*1.2)
            else:k=max(.1,k*.98)
        if cur[0]<best[0]:best=cur
    out[n]={k:[round(x,4) for x in best[1][k]] for k in('hR','eR','eL2','wR')};print(n,round(a0,1),'→',*ev(best[1],p0,1),flush=True);json.dump(out,open(F_,'w'))
