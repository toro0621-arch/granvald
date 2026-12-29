"""ライフルの両手の構えを探す：手首・ひじ・めりこみ・とどくか・顔が隠れないか。 python3 zsup.py ポーズ名 [秒] → zsup.json"""
import sys,random,time,os
NM=sys.argv[1];TT=float(sys.argv[2]) if len(sys.argv)>2 else 60;sys.argv=['x','/tmp/zsup_tmp.json'];os.environ.pop('TZOOM',None);os.environ['NOSUP']='1'
s=open('/home/claude/z/zm/zbattle.py').read();exec(s[:s.index('O={};h3=')])
import numpy as np
from scipy.spatial import ConvexHull
from geo import load
g_,_=load();VX={k[2:]:np.concatenate([a[0] for a in v]) for k,v in g_.items() if k.startswith('m_')}
oz=np.load('ohand.npz');OH=(oz['P']@oz['E'].T+oz['Gc'])[::9]
HU={k:ConvexHull(VX[k]).equations for k in('body','head','fore_R','fore_L2','arm_L','arm_R','shoulder_L','shoulder_R')}
SM={k:VX[k][::13] for k in('rifle','fore_L2','fore_R','hand_R')}
rs=np.array(RF.cross(RU))
def xf(W,pos,rf):
    o={}
    def go(k):
        if k not in o:
            a=PIV[k][1]
            if a is None:o[k]=(W[k],pos['hip'])
            else:R,b=go(a);o[k]=(W[k],b+R@(J[k]-J[a]))
        return o[k]
    for k in PIV:
        if k in W and k not in('axe','rifle'):
            try:go(k)
            except KeyError:pass
    o['rifle']=rf;return o
def pts(k,o,V_):R,b=o[k];return (V_-np.array(J[k]))@np.array(R).T+np.array(b)
def dep(P,k,o):R,b=o[k];L=(P-np.array(b))@np.array(R)+np.array(J[k]);return np.clip(-(L@HU[k][:,:3].T+HU[k][:,3]).max(1),0,None)
YAW=FIG[NM]['yaw'];LV=NM in('aim','rec','front')
def cost(p,full=0):
    MISS.clear();W,pos,rf,axe=solve(p);o=xf(W,pos,rf);C={};mR=[m for m in MISS if m[0]=='R'][0];mL=[m for m in MISS if m[0]=='L'][0]
    C['届']=(max(0,mL[1]-.01)*40)**2+(max(0,mR[1]-.01)*40)**2
    C['手首']=max(0,mL[2]-28)**2*.02+max(0,mR[2]-28)**2*.02+max(0,abs(mL[3])-50)**2*.006+max(0,abs(mR[3])-50)**2*.006
    rp=pts('rifle',o,SM['rifle']);pn=0
    for k,w_ in(('body',1),('head',1.5),('fore_L2',1),('arm_L',1),('shoulder_L',1),('shoulder_R',.35),('arm_R',.6),('fore_R',.4)):pn+=max(0,dep(rp,k,o).max()-.03)*w_
    fl=pts('fore_L2',o,SM['fore_L2']);pn+=max(0,dep(fl,'body',o).max()-.05)+max(0,dep(fl,'fore_R',o).max()-.04);fr_=pts('fore_R',o,SM['fore_R']);pn+=max(0,dep(fr_,'body',o).max()-.05)
    C['めりこみ']=(pn*16)**2
    R=np.array(rf[0]);b=np.array(rf[1]);d=R@np.array(RF);u=R@np.array(RU);O_=b+R@np.array(RO-J['rifle'])
    # 開いた手が弾倉や右手に当たらない
    hl=pts('hand_L2',o,OH);q=hl-O_;s_=q@d;up=q@u;sd=q@(R@rs);C['弾倉']=(max(0,((s_>1.2)&(s_<1.6)&(up<.0)&(up>-.46)&(abs(sd)<.11)).sum()-6)*.12)**2
    # 銃床は右胸の前（肩の下）に寄せる。銃は前へ
    Bm=np.array(o['body'][0]);bb=np.array(o['body'][1]);sl=(O_-bb)@Bm;S0=np.array(J['arm_R']-J['body']);tg=S0+np.array([.42,-.62,-.12]);C['銃床']=np.sum(((sl-tg)*np.array([2.2,2.2,2.6]))**2)*1.2
    dv=w0;C['向き']=(math.degrees(math.acos(max(-1,min(1,float(d@dv)))))*.5)**2;C['傾き']=(math.degrees(math.asin(max(-1,min(1,float(abs((R@rs)[2]))))))*.12)**2
    # カメラから顔
    a=math.radians(YAW);cd=np.array([-math.sin(a),-math.cos(a),0.]);hd=np.array(o['head'][1])+np.array(o['head'][0])@np.array([0,-.42,.32]);f_=0
    for P in(rp,fl,fr_,hl):
        z=P-hd;t=z@cd;e=np.linalg.norm(z-np.outer(t,cd),axis=1);f_+=np.clip(.42-e[t>0],0,None).max(initial=0)
    C['顔']=(f_*12)**2;eb=np.array(o['fore_L2'][1]);eR=np.array(o['fore_R'][1]);C['ひじ']=(max(0,eb[2]-np.array(o['arm_L'][1])[2]+.35)*4)**2+(max(0,eR[2]-np.array(o['arm_R'][1])[2]+.52)*4)**2
    fw=np.array(o['head'][0])@np.array([0,-1,0.]);ca=(fw[0]*w0[0]+fw[1]*w0[1])/math.hypot(fw[0],fw[1])/math.hypot(w0[0],w0[1]);C['首']=(max(0,math.degrees(math.acos(max(-1,min(1,ca))))-14)*.12)**2+(max(0,abs(p['hd'][2])-42)*.3)**2+((p['tr'][0]-p0['tr'][0])*.25)**2
    if REF:C['近く']=sum((a-b)**2 for a,b in zip(p['hR'],REF['hR']))*.6+((p['tr'][2]-REF['tr'][2])*.05)**2
    return (sum(C.values()),C,(mR,mL)) if full else sum(C.values())
p0=dict(FIG[NM]['p']);p0.pop('sup',None);p0.update(og=1.80,ogt=20);REF=None
if os.environ.get('REF'):
    REF=json.load(open('zsup_aim.json'));p0.update({k:(tuple(v) if isinstance(v,list) else v) for k,v in REF.items() if k!='tr'});p0['tr']=(p0['tr'][0],0,REF['tr'][2])
W,pos,rf,axe=solve(dict(FIG[NM]['p']));w0=np.array(rf[0]@RF);w0[2]=0 if LV else w0[2];w0/=np.linalg.norm(w0)
SG=dict(hR=.3,eR=.35,eL=.4,wR=.08,uR=.06);random.seed(7)
def mut(p,k):
    q=dict(p)
    for n,s in SG.items():
        if random.random()<.45:q[n]=tuple(v+random.gauss(0,s*k) for v in p[n])
    if random.random()<.4:t=p['tr'];q['tr']=(max(0,min(14,t[0]+random.gauss(0,3*k))),t[1],max(-45,min(45,t[2]+random.gauss(0,9*k))))
    if random.random()<.35:h=p['hd'];q['hd']=(h[0],h[1],h[2]+random.gauss(0,9*k))
    if random.random()<.4:q['og']=max(1.74,min(1.90,p['og']+random.gauss(0,.05*k)))
    if random.random()<.4:q['ogt']=max(-10,min(32,p['ogt']+random.gauss(0,8*k)))
    return q
best=None;t0=time.time()
for st in range(5):
    q=mut(mut(p0,2.5),2.5) if st else p0;cur=(cost(q),q);k=1.6
    while time.time()-t0<(st+1)*TT/5:
        q=mut(cur[1],k);c=cost(q)
        if c<cur[0]:cur=(c,q);k=min(1.8,k*1.15)
        else:k=max(.06,k*.992)
    print(st,round(cur[0],1),flush=True)
    if best is None or cur[0]<best[0]:best=cur
c,C,m=cost(best[1],1);print(NM,round(c,1),{k:round(float(v),1) for k,v in C.items()},m);out=json.load(open(os.environ.get('OUTF','zsup.json'))) if os.path.exists(os.environ.get('OUTF','zsup.json')) else {}
out[NM]={k:best[1][k] for k in('hR','eR','eL','wR','uR','tr','hd','og','ogt')};print({k:([round(x,2) for x in v] if isinstance(v,tuple) else round(v,2)) for k,v in out[NM].items()});json.dump(out,open(os.environ.get('OUTF','zsup.json'),'w'))
