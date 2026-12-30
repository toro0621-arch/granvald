"""戦闘アニメのハウンド・ゴルム改・ゼクト・キャノン。前のモデルのポーズ指定（src/bfig.py）を、新しいモデル（pages/*.glb）の骨組みで解き直す。 python3 ub.py hound|golm|cannon 出力.json"""
import sys,json,math,struct,os,pickle
who,OUTJ=sys.argv[1],sys.argv[2];R_='/home/claude/granvald/proto3d/'
GLB=dict(hound='pages/hound/hound.glb',golm='pages/golm/golm.glb',cannon='pages/zektc/zektc.glb',wolf='pages/grauwolf/grauwolf.glb',ehre='pages/zektehre/zektehre.glb',acker='pages/acker/acker.glb',lance='pages/zektlance/zektlance.glb',eisen='pages/eisenwacht/eisenwacht.glb',schutze='pages/zektschutze/zektschutze.glb')[who];MAPD=dict(hound=('hm','hound3/map/hrun.py','righ'),golm=('gm','golm3/map/grun.py','rigg'),cannon=('km','zektc3/map/krun.py','rigk'),wolf=('vm','grauwolf3/map/vrun.py','rigv'),ehre=('','newbattle/erun.py','rige'),acker=('','newbattle/arun.py','riga'),lance=('','newbattle/lrun.py','rigl'),eisen=('','eisen3/map/vrun.py','rigv'),schutze=('','schutze3/map/vrun.py','rigv'))[who]
import numpy as np,bpy
from mathutils import Vector as V,Matrix as M
# ---- モデルから関節と形を取り出す ----
b=open(R_+GLB,'rb').read();l=struct.unpack('<I',b[12:16])[0];G=json.loads(b[20:20+l]);BIN=b[28+l:]
def acc(i):
    a=G['accessors'][i];v=G['bufferViews'][a['bufferView']];ty={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']];n={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']];st=v.get('byteStride') or np.dtype(ty).itemsize*n;o=v.get('byteOffset',0)+a.get('byteOffset',0);raw=np.frombuffer(BIN,np.uint8,offset=o,count=st*(a['count']-1)+np.dtype(ty).itemsize*n)
    x=np.lib.stride_tricks.as_strided(raw,(a['count'],np.dtype(ty).itemsize*n),(st,1)).copy().view(ty).reshape(-1,n).astype(float)
    if a.get('normalized'):x=np.maximum(x/{'i1':127,'u1':255,'<i2':32767,'<u2':65535}[ty],-1)
    return x
PIV={};GEO={}
def walk(i,off,par):
    q=G['nodes'][i];t=np.array(q.get('translation',[0,0,0]),float);p=off+t
    if 'mesh' in q:
        s=np.array(q.get('scale',[1,1,1]),float);assert 'rotation' not in q
        for pr in G['meshes'][q['mesh']]['primitives']:x=acc(pr['attributes']['POSITION'])*s+p;x=np.stack([x[:,0],-x[:,2],x[:,1]],1);GEO.setdefault(par,[]).append(x-np.array(PIV[par][0]))
    if q.get('children') :
        if 'mesh' not in q:PIV[q['name']]=((p[0],-p[2],p[1]),par);par=q['name']
        for c in q['children']:walk(c,p,par)
for i in G['scenes'][0]['nodes']:walk(i,np.zeros(3),None)
GEO={k:np.concatenate(v) for k,v in GEO.items()}
class _R:pass
rig=type(sys)(MAPD[2]);rig.PIV={k:v for k,v in PIV.items() if who!='eisen' or k not in('gun','hand_R2','hand_L2','shgrip')};rig.GEO={k:[v[::7].tolist() if 'foot' in k else [],[]] for k,v in GEO.items()};rig.V=V;rig.M=M;rig.BVHTree=None;rig.math=math;sys.modules[MAPD[2]]=rig
av=sys.argv;sys.argv=['x','run' if who in('wolf','ehre','lance','eisen','schutze') else 'walk'];src_=open('/home/claude/z/ub/'+MAPD[1][10:] if MAPD[1][:3]=='new' else R_+'src/'+MAPD[1]).read();GE_=GEO;exec(src_[:src_.index("if __name__=='__main__'")]);MAIN_=src_[src_.index("if __name__=='__main__'"):];sys.argv=['x',MODE,f'/home/claude/z/ub/sp/{who}/run.json'];(exec(MAIN_) if os.environ.get('RUNJ') else 0);sys.argv=av;GEO=GE_
KS=dict(hound=1.56,golm=1.90,cannon=1.70,wolf=1.58,ehre=1.70,acker=1.50,lance=1.70,eisen=1.62,schutze=1.70)[who];U_=1/KS;LEG=L1+L2;BY=V((0,1,0));SHO=V((2.72,.30,2.75)) if who=='wolf' else V((1.72,0,2.0));I3=M.Identity(3)
Pv=lambda v,sg=1:V((-v[0]*sg,-v[1],v[2]))
def fr3(a,b,c):return M((a,b,c)).transposed()
def fr(a,b,back):zz=(a-b).normalized();y=back-zz*back.dot(zz);y=y.normalized() if y.length>1e-4 else zz.orthogonal().normalized();return M((y.cross(zz),y,zz)).transposed()
def ik(a,t,l1,l2,pole):
    d=t-a;L=max(abs(l1-l2)+.05,min(d.length,(l1+l2)*.9985));u=d.normalized();c=(l1*l1+L*L-l2*l2)/(2*l1*L);q=(pole-u*pole.dot(u)).normalized();return a+u*(l1*c)+q*l1*math.sqrt(max(0,1-c*c)),a+u*L
def fu(f,u):f=V(f).normalized();u=V(u);u=(u-f*u.dot(f)).normalized();return fr3(f.cross(u),f,u)
MISS=[]
RP=dict(R=V((0,.70,-.72)).normalized(),L=BY) if who=='eisen' else dict(R=BY,L=BY);END={'R':'drill' if who=='hound' else 'gat' if who=='wolf' else 'hand_R','L':'hand_L'};PALM={}
for q in ('L' if who=='wolf' else 'RL'):
    if who not in('hound','ehre','acker','lance','eisen','schutze'):PALM[q]=V(GEO['hand_'+q].mean(0))*.95
def arm(W,bd,BP,q,G_,pole,Hf=None,grip=None):
    """手首（ハウンドの右はドリルの付け根）を G_ へ。Hf＝手の向き、grip＝手首から見た、にぎる点"""
    A=BP+bd@(J['arm_'+q]-J['body']);e_=END[q];l1=(J['arm_'+q]-J['fore_'+q]).length;l2=(J['fore_'+q]-J[e_]).length;h=V(G_)-(Hf@grip if grip else V())
    e,h2=ik(A,h,l1,l2,pole);MISS.append((q,round((h-h2).length,2)))
    W['arm_'+q]=fr(A,e,pole)@fr(J['arm_'+q],J['fore_'+q],RP[q]).inverted();Fo=fr(e,h2,pole)@fr(J['fore_'+q],J[e_],RP[q]).inverted();W['fore_'+q]=Fo;W['hand_'+q]=Hf or Fo;return e,h2
tipv=lambda n,d:V(max(GEO[n].tolist(),key=lambda v:V(v).dot(d)))
def ends(n,d,r=.12):
    """部品 n の、向き d のいちばん先（先端の断面のまん中）"""
    g=GEO[n];s=g@np.array(d);m=g[s>s.max()-r];return V(m.mean(0))
if who=='hound':
    DRA=(V(ends('drill',V((-.24,-.42,-1)).normalized(),.05))).normalized();GD=(J['hand_L']-J['fore_L']).normalized();g=GEO['gun'];x=g-g.mean(0);GD2=V(np.linalg.svd(x[::5],full_matrices=False)[2][0]);GD=GD2 if GD2.dot(GD)>0 else -GD2;TIPD,TIPG=ends('drill',DRA,.05),ends('gun',GD)
if who=='golm':
    g=GEO['hammer'];c=g.mean(0);ax=V(np.linalg.svd((g-c)[::7],full_matrices=False)[2][0]);s=g@np.array(ax);sp=lambda lo,hi:np.ptp(g[(s>=lo)&(s<=hi)]@np.array(ax.orthogonal().normalized()));lo,hi=s.min(),s.max()
    if sp(hi-.3,hi)<sp(lo,lo+.3):ax=-ax;s=-s;lo,hi=-hi,-lo
    HB=float(lo);HT=float(hi);hd=g[s>hi-.45];hc=hd.mean(0);y=hd-hc;y=y-np.outer(y@np.array(ax),np.array(ax));ED=V(np.linalg.svd(y[::3],full_matrices=False)[2][0]);HAX=ax;print('槌：柄の向き',[round(v,2) for v in ax],'柄の下',round(HB,2),'頭の先',round(HT,2),'打つ面',[round(v,2) for v in ED]);HTIP=V(hc);GRP=J['hammer']-J['hand_R']
    CB=(ends('cannon',V((0,-1,0)))+J['cannon'])-J['pack'];CB0=CB+V((0,1.2,0))
if who=='cannon':
    K_=pickle.load(open('/home/claude/z/zm/consts.pkl','rb'));RF,RU=V(K_['R']['f']),V(K_['R']['u']);R0=fu(RF,RU);g=GEO['rifle'];print('銃の向き',[round(v,2) for v in RF],'先端',[round(v,2) for v in ends('rifle',RF)]);RT=ends('rifle',RF);GRP=J['rifle']-J['hand_R'];SX=V(GEO['shield'].mean(0));SX.z=0;SX.y=0;SX=SX.normalized()
    c=GEO['cannon'];cy=c[c[:,1]<-.9];CD=V(np.linalg.svd((cy-cy.mean(0))[::5],full_matrices=False)[2][0]);CD=CD if CD.y<0 else -CD;CT=ends('cannon',CD);print('砲の向き',[round(v,2) for v in CD],'先端',[round(v,2) for v in CT])
if who=='wolf':
    g=GEO['gat'];GAX=V(np.linalg.svd((g-g.mean(0))[::7],full_matrices=False)[2][0]);GAX=GAX if GAX.z<0 else -GAX;GTIP=ends('gat',GAX,.06);GC0=V(g.mean(0));GSP=GC0-GAX*(GC0.dot(GAX))       # 砲身の軸（回転の中心を通る線）
    g=GEO['sword'];gm=g.mean(0);_,_,vt=np.linalg.svd((g-gm)[::3],full_matrices=False);SAX=V(vt[0]);SAX=SAX if SAX.z>0 else -SAX;SED=V(vt[1]);SED=SED if SED.x>0 else -SED;STIP=ends('sword',SAX,.10);GRL=J['sword']-J['hand_L'];s_=g@np.array(SAX);w_=g@np.array(SED);print('大鉈の軸',[round(v,2) for v in SAX],'刃の側',[round(v,2) for v in SED],'長さ',round(s_.min(),2),round(s_.max(),2),'幅',round(w_.min(),2),round(w_.max(),2),'砲身の軸',[round(v,2) for v in GAX],'砲口',[round(v,2) for v in GTIP])
if who in('ehre','acker','lance','eisen','schutze'):exec(open('/home/claude/z/ub/'+('ei_solve.py' if who=='eisen' else 's_solve.py' if who=='schutze' else 'kn_solve.py')).read())
AK={q:((J['arm_'+q]-J['fore_'+q]).length+(J['fore_'+q]-J[END[q]]).length)/(3.3 if who=='wolf' else 2.88) for q in 'RL'}
def solve(p):
    W={};hip=R3(p['hr']);HP=V((-p['hip'][0]*U_,-p['hip'][1]*U_,J['foot_R'].z+(p['hip'][2]-.78)/HZ*LEG-(J['thigh_R'].z-J['hip'].z)));bd=hip@R3(p['tr']);W.update(hip=hip,body=bd,pack=bd,head=bd@R3(p['hd'] if who!='hound' else tuple(v*.6 for v in p['hd'])));F={}
    for q,g in(('R',1),('L',-1)):x,y,up,yaw,pt=p['f'+q];F[q]=(-g*max(WD,abs(x)*U_*.92),-y*U_*YS,max(0,up)*U_,pt,yaw,up<=0.02,-.08)
    if 'gait' in p:        # 走り：足運び・腰・胸は、マップの走り（vrun.py）のまま
        W,ps=pose(p['gait']);hip,bd,HP=W['hip'],W['body'],ps['hip'].copy()
        if 'tr' in p and p.get('lean'):bd=bd@R3(p['lean']);W['body']=W['pack']=bd
        W['head']=bd@R3(p['hd'])
    else:legs(W,hip,HP,F)
    BP=HP+hip@(J['body']-J['hip']);at=lambda v,q='R':BP+bd@(J['arm_'+q]-J['body'])+bd@Pv(V(v)-SHO,1 if q=='R' else -1)*AK[q];w=lambda v,g=1:(bd@Pv(v,g)).normalized();PR=w(p['eR']);PL=w(p['eL'],-1);X={}
    if who=='hound':
        arm(W,bd,BP,'R',at(p['hR']),PR);W['drill']=W['fore_R']@M.Rotation(p.get('spin',0),3,DRA);arm(W,bd,BP,'L',at(p['hL'],'L'),PL);W['gun']=W['fore_L'];W.pop('hand_R',None)
    if who=='golm':
        d,u=w(p['wR']),w(p['uR']);P=at(p['hR']);best=None
        for sg in(1,-1):      # 槌の頭は表裏が同じなので、手首の曲がりが小さいほうの握りを選ぶ
            H=fu(d,u*sg)@fu(HAX,ED).inverted();arm(W,bd,BP,'R',P,PR,Hf=H,grip=GRP);c=math.degrees((W['fore_R'].inverted()@H).to_quaternion().angle);c=min(c,360-c)
            if best is None or c<best[0]:best=(c,H,sg)
        H=best[1];arm(W,bd,BP,'R',P,PR,Hf=H,grip=GRP);W['hammer']=H;X['wr']=round(best[0]*best[2])
        # 実際に届いた所を、柄の位置にする
        fo=W['fore_R'];A=BP+bd@(J['arm_R']-J['body']);e=A+W['arm_R']@(J['fore_R']-J['arm_R']);hp=e+fo@(J['hand_R']-J['fore_R']);G_=hp+H@GRP
        if 'two' in p:
            s=max(HB+.18,-.62);t=G_+d*s;pL=PALM['L'];zz=d;f=(t-(BP+bd@(J['arm_L']-J['body']))).normalized();f=(f-zz*f.dot(zz)).normalized();H2=fr3(zz,f,zz.cross(f))@fr3(V((1,0,0)),V((0,-.35,-1)).normalized(),V((1,0,0)).cross(V((0,-.35,-1)).normalized())).inverted();arm(W,bd,BP,'L',t,PL,Hf=H2,grip=pL)
        else:arm(W,bd,BP,'L',at(p['hL'],'L'),PL)
        c=p.get('cn',-8);X['cn']=max(0,min(1,(c+8)/80));W['mt1']=W['mt2']=W['cannon']=bd
    if who=='wolf':
        # 左手：大鉈。wL＝切っ先の向き、uL＝刃の向き（振る方向）。手首は曲がりにくい向きへ、ひじを回して合わせる
        d,u=w(p['wL'],-1),w(p['uL'],-1);P=at(p['hL'],'L');best=None
        if p.get('gw',0)>.5:        # 切っ先を地面につける：横の向きはそのまま、下げる角度だけ合わせる
            h_=V((d.x,d.y,0)).normalized();Lb=STIP.dot(SAX);sn_=max(-1,min(.6,(p['gnd']-P.z)/Lb));d=h_*math.sqrt(1-sn_*sn_)+V((0,0,sn_))
        for sg in((1,-1) if p.get('flip',1) else (1,)):
            H=fu(d,u*sg)@fu(SAX,SED).inverted();arm(W,bd,BP,'L',P,PL,Hf=H,grip=GRL);c=math.degrees((W['fore_L'].inverted()@H).to_quaternion().angle);c=min(c,360-c)
            if best is None or c<best[0]-25:best=(c,H,sg)
        H=best[1];arm(W,bd,BP,'L',P,PL,Hf=H,grip=GRL);W['sword']=H;X['wr']=round(best[0]*best[2])
        # 前腕は手首のひねりの半分だけついていく
        fo=W['fore_L'];ax=(J['hand_L']-J['fore_L']).normalized();dq=(fo.inverted()@H).to_quaternion();tw=2*math.atan2(V((dq.x,dq.y,dq.z)).dot(ax),dq.w);tw=(tw+math.pi)%(2*math.pi)-math.pi;W['fore_L']=fo@M.Rotation(tw*.45,3,ax)
        # 右腕：ガトリング。wR＝砲身の向き
        d=w(p['wR']);l1=(J['arm_R']-J['fore_R']).length;A=BP+bd@(J['arm_R']-J['body']);up_=bd@V((0,0,1)) if abs(d.z)<.85 else bd@V((0,-1,0));r0=V((0,0,1)) if abs(GAX.z)<.85 else V((0,-1,0));Fo=fu(d,up_)@fu(GAX,r0).inverted();tg=at(p['hR']);e=tg-Fo@(J['gat']-J['fore_R'])+PR*.25;dd=(e-A).normalized();lim=p.get('up',.35);out=bd@V((-1,0,0))
        if dd.dot(out)<.10:dd=(dd+out*(.10-dd.dot(out))).normalized()
        e=A+dd*l1;W['arm_R']=fr(A,e,PR)@fr(J['arm_R'],J['fore_R'],BY).inverted();W['fore_R']=Fo;W['gat']=Fo@M.Rotation(p.get('spin',0),3,GAX);W['hand_R']=Fo
    if who=='cannon':
        H=fu(w(p['wR']),w(p['uR']))@R0.inverted();arm(W,bd,BP,'R',at(p['hR']),PR,Hf=H,grip=GRP);W['rifle']=H;arm(W,bd,BP,'L',at(p['hL'],'L'),PL)
        fo=W['fore_L'];ax=(J['hand_L']-J['fore_L']).normalized();wa=(fo@ax).normalized();n=w(p['sn'],1);n=(n-wa*n.dot(wa));sx=fo@SX;sx=sx-wa*sx.dot(wa)
        if n.length>.05:
            a=math.atan2(wa.dot(sx.cross(n)),sx.dot(n));fo=M.Rotation(a,3,wa)@fo
        W['fore_L']=W['hand_L']=W['shield']=fo
        for q in 'RL':W['shoulder_'+q]=bd@I3.to_quaternion().slerp((bd.inverted()@W['arm_'+q]).to_quaternion(),.24).to_matrix()
        W.update(mnt=bd,hose1=bd,hose2=bd);cw=bd@CD;el=0
        if p.get('lv') is not None:
            f=V((bd@V((0,-1,0))));f.z=0;now=math.degrees(math.asin(max(-1,min(1,cw.z))));el=p['lv']-now;el=max(-24,min(p.get('emax',16),el))
        W['cannon']=bd@Rx(-el);X['el']=el
    if who in('ehre','acker','lance','eisen','schutze'):solve_kn(p,W,bd,BP,at,w,PR,PL,X,HP,hip)
    for q in 'RL':     # ひじの曲がり（0＝まっすぐ）
        if 'hand_'+q in J and 'fore_'+q in W:X['eb'+q]=round(math.degrees((W['arm_'+q]@(J['fore_'+q]-J['arm_'+q])).angle(W['fore_'+q]@(J[END[q]]-J['fore_'+q]))))
    for k in PIV:
        if k not in W:W[k]=W[PIV[k][1]]
    return W,{'hip':HP},X
WD=dict(hound=.62,golm=.78,cannon=.50,wolf=.90,ehre=.48,acker=.62,lance=.50,eisen=.66,schutze=.60)[who];HZ=dict(hound=5.02,golm=4.98,cannon=5.04,wolf=4.35,ehre=5.04,acker=5.04,lance=5.04,eisen=5.04,schutze=5.04)[who];YS=1.
# ---- ポーズ（前のモデルの指定を読む） ----
b_=open('/home/claude/proto/bfig.py').read();m_=open('/home/claude/proto/mech.py').read();a_=open('/home/claude/proto/anim.py').read()
def mix(a,b,t):
    o={}
    for k in {**a,**b}:
        x,y=a.get(k,b.get(k)),b.get(k,a.get(k));o[k]=tuple(i+(j-i)*t for i,j in zip(x,y)) if isinstance(x,tuple) else x+(y-x)*t if isinstance(x,(int,float)) else (y if t>=.5 else x)
    return o
NS=dict(math=math,json=json,os=os,V=V,mix=mix,MG=None,who=who,out='/nonexist');exec(m_[m_.index('IDLE_C=dict('):m_.index('\n',m_.index('IDLE_Z=dict('))],NS)
i=m_.index('IDLE_H=dict(');exec(m_[i:m_.index('\n',m_.index('IDLE_G=dict('))],NS);exec('STAND_C=dict(IDLE_C);STAND_Z=dict(IDLE_Z);ONLY=None',NS);sys.path.insert(0,'/home/claude/proto')
i=b_.index('SIDE=dict(');exec(b_[i:b_.index("if who=='cal':")],NS);T=lambda *a:tuple(a)
if who in('wolf','ehre','acker','lance','eisen','schutze'):exec(open('/home/claude/z/ub/'+dict(schutze='sposes.py',eisen='iposes.py',wolf='wposes.py',ehre='eposes.py',acker='aposes.py',lance='lposes.py')[who]).read(),NS)
elif who!='cannon':
    h_=type(sys)('hound_anim');h_.IDLE_H=NS['IDLE_H'];sys.modules['hound_anim']=h_;q=type(sys)('mech');q.__dict__.update({k:v for k,v in NS.items() if k[:2]!='__'});q.__dict__.update(K=lambda a,**k:dict(a,**k),r=r);sys.modules['mech']=q
    k="elif who=='%s':"%who;i=b_.index(k)+len(k);j=b_.index('\nelif who==',i);s=b_[i:j];import textwrap;exec(textwrap.dedent(s),NS)
else:exec(open('/home/claude/z/ub/cposes.py').read(),NS)
FIG=NS['FIG']
P_=f'/home/claude/z/ub/{who}_fix.py'
if os.path.exists(P_):exec(open(P_).read())
def camera(f,O,pos,X):
    c=f['cam'];Y=M.Rotation(r(f['yaw']),3,'Z');w=lambda k,v:Y@(O[k][1]+O[k][0]@V(v))*KS;W=O;pts={}
    if who=='hound':
        hc=(V((-.43,-.52,5.63))-J['head']);pts.update(head=w('head',hc),chest=w('body',V((0,-.75,.75))));dr=f.get('drill',c.get('drill') or n[0] in 'wfg' and n!='front' or n[:4]=='dash')
        k,t,a=('drill',TIPD,DRA) if dr else ('gun',TIPG,GD);pts['tip']=w(k,t);pts['base']=w(k,t-a*(1.3 if dr else 1.0))
    if who=='golm':
        pts.update(head=w('head',V((0,-.67,5.70))-J['head']),chest=w('body',V((0,-.70,.60))))
        if n in('aim','rec','front','k2'):pts['tip']=w('pack',CB);pts['base']=w('pack',CB0)
        else:pts['tip']=w('hammer',HTIP);pts['base']=w('hammer',V())
    if who=='cannon':
        pts.update(head=w('head',V((0,-.47,5.42))-J['head']),chest=w('body',V((0,-.55,.65))))
        if n[0]=='m':pts['tip']=w('rifle',RT);pts['base']=w('rifle',RT-RF*1.2)
        else:pts['tip']=w('cannon',CT);pts['base']=w('cannon',CT-CD*1.4)
    if who=='wolf':
        pts.update(eye=w('head',V((0,-1.27,5.95))-J['head']),head=w('head',V((0,-1.33,5.62))-J['head']),chest=w('body',V((0,-1.15,.95))))
        if n[:3] in('aim','rec','fro'):pts['tip']=w('gat',GTIP);pts['base']=w('gat',GTIP-GAX*1.2)
        else:pts['tip']=w('sword',STIP);pts['base']=w('sword',STIP-SAX*(STIP.dot(SAX))*.72)
    if who in('ehre','acker','lance','eisen','schutze'):points_kn(pts,w,O,f,X)
    if 'muz' in c:
        a,b=pts['tip'],pts['base'];d=(a-b).normalized();r_=d.cross(V((0,0,1))).normalized();u=r_.cross(d);q=c['muz'];lo=a+d*q[0]+r_*q[1]+u*q[2];tg=a.lerp(pts['head'],c['look'][1])+r_*c['look'][0]+u*c['look'][2];vh=36/c['lens'];sh=roll=0
    else:x=c.get('x',0);lo=V((x,-c['d'],c['z']));tg=V((x,0,c.get('t',c['z'])));vh=c['h']/c['d'];sh=c.get('shift',0)/c['h'];roll=c.get('roll',0)
    Rm=(tg-lo).to_track_quat('-Z','Y').to_matrix()
    if roll:Rm=Rm@M.Rotation(r(roll),3,'Z')
    pr={}
    for k,v in pts.items():l=Rm.inverted()@(v-lo);z=max(.05,-l.z);pr[k]=[round(.5+l.x/z/vh*1000/800,4),round(.5-(l.y/z/vh-sh),4)]
    q=lambda v:[round(v.x,4),round(v.z,4),round(-v.y,4)]
    if 'eye' in pr:pr['head']=pr.pop('eye')      # 目の光は、Tの字の横棒に置く（縦棒の下だと口が光って見える）。カメラは前のまま
    return dict(eye=q(lo),up=q(Rm.col[1]),to=q(lo-Rm.col[2]*10),vh=round(vh,5),sh=round(sh,5)),pr
O_={};h3=lambda h:[round(h.x,4),round(h.z,4),round(-h.y,4)]
for n,f in FIG.items():
    MISS.clear();W,pos,X=solve(f['p']);cam,pr=camera(f,world(W,pos),pos,X);O_[n]=dict(hip=h3(pos['hip']),q=LOC(W),yaw=f['yaw'],cam=cam,pt=pr,**X)
    (fixq(f['p'],O_[n]) if who=='eisen' else [O_[n].pop(k,0) for k in('gw','pp','gun')] if who in('schutze','ehre') else 0);m=[v for v in MISS if v[1]>.25]
    if m:print(n,'届かない',m)
json.dump(dict(k=KS,w=who,f=O_),open(OUTJ,'w'));print(who,len(O_),'足',round(max(GAP),2))
