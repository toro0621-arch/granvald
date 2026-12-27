"""斧の柄が体に入らない持ち方を探す。刃の動く道すじと向きはなるべく変えず、手の場所・にぎる高さ・胴のひねりを動かす → bfix.json"""
import os;os.environ['NOFIX']='1'
import sys,random;sys.argv=['x','none'];exec(open('/home/claude/z/zm/zpen.py').read().split("if __name__=='__main__'")[0])
import bpy
from scipy.spatial import ConvexHull
import numpy as np
HULL={}
for k in('body','hip','pack','head','pod','shoulder_L','shoulder_R','thigh_L','thigh_R','cskirt','fskirt_L','fskirt_R','sskirt_L','sskirt_R','rskirt_L','rskirt_R','shin_L','shin_R'):
    h=ConvexHull(np.array(GEO_[k][0]));HULL[k]=np.unique(h.equations.round(5),axis=0)
def hd(k,Q):      # 凸包の中に入った深さ（外は負）
    E=HULL[k];return (-(Q@E[:,:3].T+E[:,3])).min(1)
SM=dict(body=.10,hip=.06,pack=.04,shoulder_R=.06,shoulder_L=.06,cskirt=.03,fskirt_L=.04,fskirt_R=.04,sskirt_L=.04,sskirt_R=.04,rskirt_L=.04,rskirt_R=.04)      # 凸包は実物より少しふくらむので、その分だけ許す
A3=lambda R:np.array([[*r] for r in R])
def cost(p,ref,full=False):
    MISS.clear();W,pos,rf,axe=solve(p);o=skel(W,pos);dz=axe[0]@V((0,0,1));gr,gl=p['gr'],p.get('gl',1.5);free=p.get('free')
    S_=np.linspace(SB,ST-1.0,40);P_=np.array(axe[1])+np.outer(S_-J['axe'].z,np.array(dz));pn=0;D={}
    for k in HULL:
        R,b=o[k];Q=(P_-np.array(b))@A3(R);d=hd(k,Q)+RS-SM.get(k,.03);d=np.clip(d,0,None);m=d.max();pn+=d.sum()*.5+m*2
        if m>.02:D[k]=round(float(m),2)
    c=pn*60
    # 腕が胴に入らない
    R,b=o['body'];for_=[]
    for q,(e,h) in(('R',('fore_R','hand_R')),('L',('fore_L2','hand_L2'))):
        a,e,h=o['arm_'+q][1],o[e][1],o[h][1];pts=np.array([[*(e.lerp(h,t))] for t in(0,.35,.7,1)]+[[*(a.lerp(e,.75))]]);d=np.clip(hd('body',(pts-np.array(b))@A3(R))+.10,0,None);c+=d.sum()*45
        el=math.degrees((a-e).angle(h-e));c+=max(0,62-el)*.9+max(0,el-168)*1.2;for_.append(round(el))
    for q,mi,sw,tw in MISS:
        c+=mi*400+max(0,sw-22)*.8+max(0,abs(tw)-105)*.35
    bl=axe[1]+axe[0]@AXT;hv=(bl-ref['bl']);c+=(abs(hv.z)*13+abs(hv.x)*6+(max(0,-hv.y-2.3)*12+max(0,hv.y)*10+max(0,-hv.y)*.5))*ref.get('pw',1);an=math.degrees(dz.angle(ref['dz']));c+=max(0,an-3)*.75*ref.get('pw',1)
    z_=ref.get('hz')
    if z_:      # 両手は体の前。左手は柄の端のほう、顔の横や頭の後ろへ行かない
        hm=o['body'][0].inverted()
        for q,mx in(('hand_R',z_[0]),('hand_L2',z_[1])):
            if q=='hand_L2' and free:continue
            v=hm@(o[q][1]-o['body'][1]);c+=max(0,v.z-mx)*55+max(0,mx-1.0-v.z)*20+max(0,z_[2]-(-v.y))*60+max(0,abs(v.x)-(.75 if q=='hand_R' else .85))*35
        hdp=np.array(o['head'][1]+o['head'][0]@V((0,0,.5)));c+=max(0,.62-np.linalg.norm(P_-hdp,axis=1).min())*80
        if not free:c+=max(0,gl-.75)*8+max(0,gr-2.5)*5
    ed=axe[0]@V((1,0,0));c+=math.degrees(ed.angle(ref['ed']))*.10
    b0=ref['p']
    for k,wt in(('hR',.8),('tr',.10),('hr',.12),('hip',.9),('eR',.35),('eL',.35)):c+=wt*sum(abs(x-y) for x,y in zip(p[k],b0[k]))
    c+=abs(gr-b0['gr'])*.8+(0 if free else abs(gl-b0.get('gl',1.5))*.8+max(0,.95-(gr-gl))*40)
    return (c,D,list(MISS),for_,[round(v,2) for v in hv],round(an)) if full else c
def refof(p):
    MISS.clear();W,pos,rf,axe=solve(p);return dict(bl=axe[1]+axe[0]@AXT,dz=axe[0]@V((0,0,1)),ed=axe[0]@V((1,0,0)),p=p)
def jit(v,s,lo=None,hi=None):
    w=[x+random.gauss(0,s) for x in v]
    return tuple(max(a,min(b,x)) for x,a,b in zip(w,lo,hi)) if lo else tuple(w)
def opt(p0,ref,n,s0):
    p=dict(p0);c=cost(p,ref);B=(c,p)
    for i in range(n):
        s=s0*(1-i/n)+.03;q=dict(p);r=random.random
        if r()<.65:q['hR']=jit(q['hR'],.35*s,(-1.2,-1.2,-.4),(2.9,3.4,4.9))
        if r()<.45:q['gr']=max(1.5,min(3.6,q['gr']+random.gauss(0,.5*s)))
        if r()<.35 and not q.get('free'):q['gl']=max(.35,min(2.2,q['gl']+random.gauss(0,.4*s)))
        if r()<.35:q['tr']=jit(q['tr'],9*s,(-14,-8,-30),(15,8,30))
        if r()<.3:q['wR']=jit(q['wR'],.14*s)
        if r()<.2:q['hip']=jit(q['hip'],.18*s,(-.3,-1.0,3.5),(.3,1.0,5.3))
        if r()<.3:q['eR']=jit(q['eR'],.35*s)
        if r()<.3 and not q.get('free'):q['eL']=jit(q['eL'],.35*s)
        try:cq=cost(q,ref)
        except Exception:continue
        if cq<c or r()<math.exp((c-cq)/(3.5*s)):
            p,c=q,cq
            if c<B[0]:B=(c,p)
    return B
if __name__=='__main__':
    random.seed(4);N=[f'Bs{i:02d}' for i in range(14) if i not in(6,7)]+['Bk04','Bk05','Bk06','Bk07','Bk08','Bk09','Bk10','Bk11','Bk12','Bk14','Bk15','Bk16'];KEY=['Bs00','Bs03','Bs05','Bs08','Bs09','Bs11','Bs13','Bk04','Bk06','Bk08','Bk10','Bk12','Bk14','Bk16'];EX=os.environ.get('KEYS')
    if EX:KEY=[k for k in KEY if k in EX]
    import subprocess
    out={};R={n:refof(FIG[n]['p']) for n in N};prev=None
    HZ={'Bs01':(1.7,.9,.7),'Bs02':(1.0,.55,.95),'Bs03':(.85,.45,1.0),'Bs04':(.70,.35,1.0),'Bs05':(.35,.35,.85),'Bs06':(.25,.45,.8),'Bs07':(.25,.45,.8),'Bs08':(.30,.35,.85),'Bs09':(.65,.35,1.0),'Bs10':(1.1,.5,.95),'Bs11':(1.7,.9,.8),'Bk06':(1.6,.9,.8),'Bk07':(1.1,.6,.95),'Bk08':(.85,.45,1.0),'Bk09':(.65,.35,1.0),'Bk10':(.45,.25,1.0),'Bk11':(.25,.15,.95),'Bk12':(.05,.1,.9)}
    for n,v in HZ.items():
        if n in R:R[n]['hz']=v
    for n,v in {'Bs04':.6,'Bs05':.3,'Bs08':.4}.items():R[n]['pw']=v
    def seed(n):      # 端のほうを持って、体の前に腕を伸ばした形から探し始める
        p=dict(FIG[n]['p']);h=HZ.get(n)
        if h:p.update(hR=(.55,2.7,2.0+.55*1.7*(h[0]+.1)),gr=1.75,gl=.5,hip=(p['hip'][0],p['hip'][1]-.5,p['hip'][2]))
        return p
    for n in KEY:
        best=None
        for t in range(2 if n in HZ else 1):
            st=seed(n) if t<2 else dict(FIG[n]['p'])
            if t==1 and prev is not None and n in HZ and False and bool(prev.get('free'))==bool(st.get('free')):
                for k in('hR','gr','gl','tr','eR','eL'):
                    if k in st:st[k]=prev[k] if t==1 else(tuple((a+b)/2 for a,b in zip(st[k],prev[k])) if isinstance(st[k],tuple) else (st[k]+prev[k])/2)
            b=opt(st,R[n],2600 if n in HZ else 1200,1. if n in HZ else .4);best=b if best is None or b[0]<best[0] else best
        out[n]=best[1];prev=best[1];r=cost(best[1],R[n],1);print(n,round(r[0],1),r[1:],'gr',round(best[1]['gr'],2),round(best[1].get('gl',0),2),flush=True)
    if EX:json.dump({n:{k:out[n][k] for k in('hR','wR','gr','gl','tr','hip','eR','eL') if k in out[n]} for n in out},open('bfix.json','w'));sys.exit()
    # 間のコマ：前後のコマの中間から始めて、めりこみだけ取る
    for i,n in enumerate(N):
        if n in out:continue
        a=next(m for m in N[i::-1] if m in KEY);b=next(m for m in N[i:] if m in KEY);t=(i-N.index(a))/(N.index(b)-N.index(a));A_,B_=out[a],out[b];o0=FIG[n]['p'];st=dict(o0)
        for k in('hR','gr','gl','tr','eR','eL','hip'):
            if k in st and k in A_ and k in B_:st[k]=tuple(x+(y-x)*t for x,y in zip(A_[k],B_[k])) if isinstance(st[k],tuple) else A_[k]+(B_[k]-A_[k])*t
        rf_=dict(R[n],p=st);b_=opt(st,rf_,1500,.45);out[n]=b_[1];r=cost(b_[1],rf_,1);print(n,round(r[0],1),r[1:],'gr',round(b_[1]['gr'],2),round(b_[1].get('gl',0),2),flush=True)
    json.dump({n:{k:out[n][k] for k in('hR','wR','gr','gl','tr','hip','eR','eL') if k in out[n]} for n in N},open('bfix.json','w'))
