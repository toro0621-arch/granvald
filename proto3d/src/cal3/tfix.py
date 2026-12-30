"""カラドリウスの両手持ち：両手が柄に届き、手首・ひじが自然で、剣と腕が体に入らない形を探して tfix.json に書く。 TT=秒 python3 tfix.py [名前…]"""
import sys,random,time,os;WANT=sys.argv[1:];sys.argv=['x','/tmp/tf.json'];src=open('/home/claude/cal3d/battle.py').read();exec(src[:src.index("O={}\n")])
import numpy as np;from scipy.spatial import ConvexHull;import pickle as pk
G=pk.load(open('/home/claude/cal3d/geo.pkl','rb'));sh=lambda v,k:v*k+v.mean(0)*(1-k)
OB=('body','head','hip','thigh_R','thigh_L','shin_R','shin_L','shoulder_R','shoulder_L','sskirt_R','fskirt_R','fskirt_L','sskirt_L','rskirt_R');HU={k:ConvexHull(sh(G[k].astype(float),.95)).equations for k in OB+('fore_R','fore_L','arm_R','arm_L')}
SW=G['sword'];SW=SW[(SW[:,2]<-.75)][::11];SHV={k:G[k].astype(float)[::23] for k in('shoulder_R','shoulder_L')};AR={k:sh(G[k].astype(float),.8)[::41] for k in('fore_R','fore_L','arm_L','arm_R')}
def dep(X,k,P):R,p=X[k];L=(P-np.array(p))@np.array(R);return max(0,float(-(L@HU[k][:,:3].T+HU[k][:,3]).max(1).min()))
PAIR=[(a,'shoulder_'+q) for q in 'RL' for a in('arm_'+q,'fore_'+q,'head','body','fore_'+('L' if q=='R' else 'R'))];KEY=('hR','eR','eL2','wR','sl2','sa','sb','sr','ra','rb')
def arm_(X,w):return {(a,b):dep(X,a,w(b,SHV[b])) for a,b in PAIR}
with contextlib.redirect_stdout(io.StringIO()):W_,pos_,X_=solve(dict(NS['IC']))
B0=arm_(X_,lambda k,V_:V_@np.array(X_[k][0]).T+np.array(X_[k][1]));print('もとの重なり',{k:round(v,2) for k,v in B0.items()})
ax_=lambda R0,R1:math.degrees((np.clip((np.trace(np.array(R0).T@np.array(R1))-1)/2,-1,1)).__float__() and math.acos(max(-1,min(1,(np.trace(np.array(R0).T@np.array(R1))-1)/2))))
def EL_(X,q):v=np.array(X['body'][0]).T@np.array(X['shoulder_'+q][0])@np.array([1. if q=='L' else -1.,0,0]);return math.degrees(math.asin(max(-1,min(1,v[2]))))
E0={q:-14. for q in 'RL'};print('肩の外側の高さ',{q:round(EL_(X_,q)) for q in 'RL'})
def ev(p,ref,full=0):
    with contextlib.redirect_stdout(io.StringIO()):W,pos,X=solve(p)
    I=dict(INF);C={};w=lambda k,V_:V_@np.array(X[k][0]).T+np.array(X[k][1]);S=w('sword',SW)
    C['届']=((max(0,I['mR']-.01)+max(0,I['mL']-.01))*60)**2;C['手首']=(max(0,I['sR']-25)*.16)**2+(max(0,I['sL']-25)*.16)**2+(max(0,abs(I['tR'])-60)*.05)**2+(max(0,abs(I['tL'])-60)*.05)**2
    C['ひじ']=sum((max(0,I[k]-105)*.15)**2+(max(0,12-I[k])*.2)**2 for k in('eR','eL'));C['剣']=(sum(dep(X,k,S) for k in OB+('arm_L','arm_R','fore_R','fore_L'))*14)**2
    C['腕']=(sum(max(0,dep(X,b,w(a,AR[a]))-t) for a,b,t in(('fore_R','body',.02),('fore_L','body',.02),('arm_L','body',.10),('arm_R','body',.10),('fore_L','fore_R',.02),('fore_R','head',0),('fore_L','head',0),('arm_L','head',0),('fore_L','arm_R',0),('fore_R','arm_L',0),('fore_R','hip',0),('fore_L','hip',0),('fore_R','thigh_R',0),('fore_L','thigh_L',0)))*12)**2
    a=arm_(X,w);C['肩']=(sum(max(0,a[k]-(.15 if k[0][:3]=='arm' else min(B0[k],.12))-.01) for k in a)*14)**2
    for q in 'RL':      # ひじは肩より下。肩アーマーは体から離れすぎない
        z=float(X['fore_'+q][1][2]-X['arm_'+q][1][2]);C['肘高'+q]=(max(0,z+.25)*6)**2
        C['肩向'+q]=(max(0,ax_(W['body'],W['shoulder_'+q])-38)*.12)**2
    for q in 'RL':C['めくれ'+q]=(max(0,EL_(X,q)-E0[q]-9)*.11)**2      # 肩アーマーの外側が上へめくれない（中の空洞が見える）
    C['極']=sum((V(p[k]).normalized()-V(ref[k]).normalized()).length**2*.5 for k in('eR','eL2'))
    C['動']=sum((a-b)**2 for a,b in zip(p['hR'],ref['hR']))*1.4;C['向']=(math.degrees(V(p['wR']).angle(V(ref['wR'])))*.07)**2;C['肩回']=((p['sa']/45)**2+(p['sb']/45)**2+(p['ra']/45)**2+(p['rb']/45)**2)*.4;t=sum(C.values());return (t,{k:round(v,1) for k,v in C.items() if v>.05},{k:round(v,2) for k,v in I.items()}) if full else t
random.seed(3);F_='/home/claude/cal3d/tfix.json';out=json.load(open(F_)) if os.path.exists(F_) else {};TT=float(os.environ.get('TT','12'))
for n,p0 in NS['KT'].items():
    if WANT and n not in WANT:continue
    best=(ev(p0,p0),p0);a0=best[0];t0=time.time()
    for st_ in range(3):
        cur=best if st_ else best;k=2.
        while time.time()-t0<TT*(st_+1)/3:
            q=dict(cur[1])
            for m,s in(('hR',.3),('eR',.35),('eL2',.35),('wR',.10),('sl2',.15),('sr',.15),('sa',14),('sb',14),('ra',14),('rb',14)):
                if random.random()<.4:
                    v=q[m]
                    if isinstance(v,tuple):
                        v=tuple(x+random.gauss(0,s*k) for x in v)
                        if m[0] in 'ew':v=tuple(V(v).normalized())
                    else:v=v+random.gauss(0,s*k);v=max(0,min(1,v)) if m[:2] in('sl','sr') else max(-70,min(70,v))
                    q[m]=v
            c=ev(q,p0)
            if c<cur[0]:cur=(c,q);k=min(2,k*1.2)
            else:k=max(.1,k*.98)
        if cur[0]<best[0]:best=cur
    out[n]={k:[round(x,4) for x in best[1][k]] if isinstance(best[1][k],tuple) else round(best[1][k],4) for k in KEY};print(n,round(a0,1),'→',*ev(best[1],p0,1),flush=True);json.dump(out,open(F_,'w'))
