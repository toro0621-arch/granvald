"""戦闘アニメの新しいカラドリウス。前のモデルの動きの指定（src/bfig.py の書き方）を、新しい骨組みに合わせて解く。
FAST=1 python3 battle.py 出力.json"""
import os;os.environ['FAST']='1'
import sys;OUTJ=sys.argv[1] if len(sys.argv)>1 else 'bt.json';sys.argv=['x']
from run import *
import io,contextlib
CA=pickle.load(open('/home/claude/cal3d/rigcache.pkl','rb'));KS=1.80;U_=1/KS
Pv=lambda v,sg=1:V((-v[0]*sg,-v[1],v[2]))
_g,_f,_dn=HOLD
SHO=V((1.72,0,2.0));LEG=L1+L2
ang=lambda A,B:(lambda a:min(a,360-a))(math.degrees((A.inverted()@B).to_quaternion().angle))
AXR=(J['hand_R']-J['fore_R']).normalized()
def st(Fo,H):
    """手首の曲がり（曲げ・ひねり）"""
    q=(Fo.inverted()@H).to_quaternion();sw=math.degrees(AXR.angle(q.to_matrix()@AXR));v=V((q.x,q.y,q.z)).dot(AXR);tw=math.degrees(2*math.atan2(v,q.w));return sw,(tw+180)%360-180
EDU=int(os.environ.get('EDU','1'))
mir=lambda v:V((-v.x,v.y,v.z))
GL,FL_,DL=mir(_g),mir(_f),mir(_dn);AXL=(J['hand_L']-J['fore_L']).normalized();JF=FR(FL_,-DL)
def two(p,W,pos,bd,BP):
    """盾を手放した左手で、銃の先台の下の縦の握りをにぎる。握りは丸い棒なので、手首がいちばん楽な回し方を選ぶ。t＝1でにぎる、0は hL の所"""
    X=world(W,pos);o,F=HANDF('mg');Hr=W['hand_R'];gf=(Hr@F@V((0,1,0))).normalized();gu=(Hr@F@V((0,0,1))).normalized();G=X['hand_R'][1]+Hr@(o-J['hand_R'])+gf*1.86-gu*.27
    A=BP+bd@(J['arm_L']-J['body']);l1=(J['arm_L']-J['fore_L']).length;l2=(J['fore_L']-J['hand_L']).length;pole=(bd@Pv(p.get('eL2',(1,-.2,-.9)),-1)).normalized();best=None
    for a in range(-80,81,5):
        ro=M.Rotation(math.radians(a),3,gu);f=ro@gf;tl=M.Rotation(math.radians(p.get('lt',16)),3,f.cross(gu));H=FR(tl@f,tl@gu)@JF.inverted();h=G-H@(GL-J['hand_L']);e,h2=ik(A,h,l1,l2,pole);fo=fr(e,h2,pole)@fr(J['fore_L'],J['hand_L'],BY).inverted()
        q=(fo.inverted()@H).to_quaternion();sw=math.degrees(AXL.angle(q.to_matrix()@AXL));v=V((q.x,q.y,q.z)).dot(AXL);tw=(math.degrees(2*math.atan2(v,q.w))+180)%360-180;c=sw+.3*abs(tw)+300*(h-h2).length
        if best is None or c<best[0]:best=(c,H,e,h2,(h-h2).length,sw,tw,a)
    _,H,e,h2,miss,sw,tw,a=best;t=p['two']
    if t<1:
        g0=A+bd@Pv(V(p['hL'])-SHO,-1)*U_*1.1;e0,q0=ik(A,g0,l1,l2,pole);H0=fr(e0,q0,pole)@fr(J['fore_L'],J['hand_L'],BY).inverted();h=q0.lerp(h2,t);H=H0.to_quaternion().slerp(H.to_quaternion(),t).to_matrix();e,h2=ik(A,h,l1,l2,pole)
    W['hand_L']=H;W['arm_L']=fr(A,e,pole)@fr(J['arm_L'],J['fore_L'],BY).inverted();W['fore_L']=fr(e,h2,pole)@fr(J['fore_L'],J['hand_L'],BY).inverted()@M.Rotation(math.radians(tw*.6*t),3,AXL);W['smount']=W['fore_L'];W['shield']=H
    W['shoulder_L']=bd@M.Identity(3).to_quaternion().slerp((bd.inverted()@W['arm_L']).to_quaternion(),p.get('sl2',.24)).to_matrix()@R3((float(os.environ.get('SA',p.get('sa',0))),float(os.environ.get('SB',p.get('sb',0))),float(os.environ.get('SC_',p.get('sc',0)))))
    ua=(e-A).normalized();print('　左手首',round(sw),round(tw),'届かない' if miss>.03 else '',round(miss,2),'ひじ',round(180-math.degrees((A-e).angle(h2-e)) if 0 else math.degrees((A-e).angle(h2-e))),end='')
AXS=(-_dn+_f*.25).normalized();AXM=mir(AXS);FM=FR(AXM,V((0,0,1)));SSL=.05;SPC=.37;INF={}
def two_s(p,W,pos,bd,BP):
    """剣の両手持ち（盾を手放したあと）。右手はつばのすぐ下、左手は柄の後ろのほう。柄は丸いので、手首がいちばん楽な回し方を選ぶ"""
    X=world(W,pos);Hr=W['hand_R'];d=(Hr@AXS).normalized();G=X['hand_R'][1]+Hr@(_g-J['hand_R'])-d*SPC
    A=BP+bd@(J['arm_L']-J['body']);l1=(J['arm_L']-J['fore_L']).length;l2=(J['fore_L']-J['hand_L']).length;pole=(bd@Pv(p.get('eL2',(1,-.2,-.9)),-1)).normalized();best=None
    s=V((0,0,1)) if abs(d.z)<.9 else V((0,1,0));u0=(s-d*s.dot(d)).normalized()
    for a in range(0,360,10):
        H=FR(d,M.Rotation(math.radians(a),3,d)@u0)@FM.inverted();h=G-H@(GL-J['hand_L']);e,h2=ik(A,h,l1,l2,pole);fo=fr(e,h2,pole)@fr(J['fore_L'],J['hand_L'],BY).inverted()
        q=(fo.inverted()@H).to_quaternion();sw=math.degrees(AXL.angle(q.to_matrix()@AXL));v=V((q.x,q.y,q.z)).dot(AXL);tw=(math.degrees(2*math.atan2(v,q.w))+180)%360-180;c=sw+.35*abs(tw)+300*(h-h2).length
        if best is None or c<best[0]:best=(c,H,e,h2,(h-h2).length,sw,tw)
    _,H,e,h2,miss,sw,tw=best;t=p['two']
    if t<1:
        g0=A+bd@Pv(V(p['hL'])-SHO,-1)*U_*1.1;pl0=(bd@Pv(p['eL'],-1)).normalized();e0,q0=ik(A,g0,l1,l2,pl0);H0=fr(e0,q0,pl0)@fr(J['fore_L'],J['hand_L'],BY).inverted();h=q0.lerp(h2,t);H=H0.to_quaternion().slerp(H.to_quaternion(),t).to_matrix();pole=pl0.lerp(pole,t).normalized();e,h2=ik(A,h,l1,l2,pole)
    W['hand_L']=H;W['arm_L']=fr(A,e,pole)@fr(J['arm_L'],J['fore_L'],BY).inverted();W['fore_L']=fr(e,h2,pole)@fr(J['fore_L'],J['hand_L'],BY).inverted()@M.Rotation(math.radians(tw*.6*t),3,AXL);W['smount']=W['fore_L'];W['shield']=H
    W['shoulder_L']=bd@M.Identity(3).to_quaternion().slerp((bd.inverted()@W['arm_L']).to_quaternion(),p.get('sl2',.24)).to_matrix()@R3((float(os.environ.get('SA',p.get('sa',0)))*t,float(os.environ.get('SB',p.get('sb',0)))*t+(1-t)*-23,0))
    INF.update(mL=miss,sL=sw,tL=tw,eL=math.degrees((e-A).angle(h2-e)));print('　左手首',round(sw),round(tw),'届かない' if miss>.03 else '',round(miss,2),'ひじ',round(INF['eL']),end='')
def solve(p):
    W={};pos={};wp=p['wp'];hx,hy,hz=p['hip'];hr=p['hr'];hip=R3(hr);W['hip']=hip
    zj=J['foot_R'].z+(hz-.1-.68)/5.04*LEG                      # 股関節の高さ
    HP=V((-hx*U_,-hy*U_,zj-(J['thigh_R'].z-J['hip'].z)));pos['hip']=HP
    bd=hip@R3(p['tr']);W['body']=bd;W['head']=bd@R3(p['hd']);BP=HP+hip@(J['body']-J['hip']);lift={};XA=V((1,0,0))
    for q,g in(('R',1),('L',-1)):
        x,y,up,yaw,pt=p['f'+q];Fo=Rz(-g*yaw+g*21)@Rx(pt);lo=min((Fo@v).z for v in FV[q]);t=V((-x*U_*1.12,-y*U_,-lo+max(0,up)*U_))   # x は右がプラス。左足はもともとマイナス
        A=HP+hip@(J['thigh_'+q]-J['hip']);lat=((hip@XA)*.35+(Rz(-g*yaw)@XA)*.65).normalized();kn,t2=ikl(A,t,L1,L2,lat,.985)
        if (t-t2).length>.05:print('　足',q,round((t-t2).length,2),end='')
        W['thigh_'+q]=fl(A,kn,lat)@fl(J['thigh_'+q],J['shin_'+q],Rz(-g*20)@XA).inverted();W['shin_'+q]=fl(kn,t2,lat)@fl(J['shin_'+q],J['foot_'+q],Rz(-g*20)@XA).inverted();W['foot_'+q]=Fo
        dl=hip.inverted()@(kn-A);lift[q]=math.degrees(math.atan2(-dl.y,-dl.z));ou=math.degrees(math.atan2(-g*dl.x,-dl.z));f=max(0,lift[q]*1.16+8);W['fskirt_'+q]=hip@Rx(-min(105,f));W['rskirt_'+q]=hip@Rx(min(40,max(0,-lift[q])*.9));W['sskirt_'+q]=hip@Ry(g*max(0,min(38,ou-10)))@Rx(-min(14,f*.18))
    W['cskirt']=hip@Rx(-(2+.45*max(0,max(lift.values()))))
    # 左腕と盾
    A=BP+bd@(J['arm_L']-J['body']);l1=(J['arm_L']-J['fore_L']).length;l2=(J['fore_L']-J['hand_L']).length;h=A+bd@Pv(V(p['hL'])-SHO,-1)*U_*1.1;pole=(bd@Pv(p['eL'],-1)).normalized();e,h2=ik(A,h,l1,l2,pole)
    sn=(bd@Pv(p['sn'],1)).normalized();up=V(p['su']) if p.get('sw_') else bd@Pv(p.get('su',(0,0,1)));fd=(e-h2).normalized();up=(up.normalized()*(1-p.get('sf',.35))+fd*p.get('sf',.35));up=(up-sn*up.dot(sn)).normalized();S0=M((V(SN).cross(V((0,0,1))),V((0,0,1)),V(SN))).transposed()
    Sh=M((sn.cross(up),up,sn)).transposed()@S0.inverted();W['fore_L']=W['hand_L']=W['shield']=Sh
    W['arm_L']=fr(A,e,pole)@fr(J['arm_L'],J['fore_L'],BY).inverted();W['shoulder_L']=bd@M.Identity(3).to_quaternion().slerp((bd.inverted()@W['arm_L']).to_quaternion(),float(os.environ.get('SL',p.get('sl',.15)))).to_matrix()@R3((float(os.environ.get('SX','0')),float(os.environ.get('SY',p.get('sy',-23))),0))
    sho=e+Sh@(J['shield']-J['fore_L'])                       # 盾の軸の位置
    # 右腕
    A=BP+bd@(J['arm_R']-J['body']);l1=(J['arm_R']-J['fore_R']).length;l2=(J['fore_R']-J['hand_R']).length;pole=(bd@Pv(p['eR'])).normalized()
    pull=p.get('pull')
    if pull is not None:     # 盾の裏の剣をにぎって、まっすぐ引き抜く
        o,F=HANDF('sword');So,SF=STF('sword');ax=Sh@V((0,0,1));best=None
        for fl_ in(0,180):        # 剣は裏表が同じなので、楽なほうの握りを選ぶ
            H=(Sh@SF@M.Rotation(math.radians(fl_),3,'Y'))@F.inverted();G=sho+Sh@(So-J['shield'])+H@(_g-o)+ax*pull;h=G-H@(_g-J['hand_R']);e,h2=ik(A,h,l1,l2,pole);fo=fr(e,h2,pole)@fr(J['fore_R'],J['hand_R'],BY).inverted();sw_,tw_=st(fo,H);c=sw_+.35*abs(tw_)
            if best is None or c<best[0]:best=(c,H,e,h2,(h-h2).length)
        _,H,e,h2,miss=best;pb=p.get('pb',1)
        if pb<1:
            G0=A+bd@Pv(V(p['hR'])-SHO)*U_*1.1;e0,h0=ik(A,G0,l1,l2,pole);H0=fr(e0,h0,pole)@fr(J['fore_R'],J['hand_R'],BY).inverted();h=h0.lerp(h2,pb);H=H0.to_quaternion().slerp(H.to_quaternion(),pb).to_matrix();e,h2=ik(A,h,l1,l2,pole)
    else:
        G=A+bd@Pv(V(p['hR'])-SHO)*U_*1.1
        if wp in('rifle','mg'):
            o,F=HANDF(wp);H=FR(bd@Pv(p['wR']),bd@Pv(p['uR']))@F.inverted();h=G-H@(_g-J['hand_R']);e,h2=ik(A,h,l1,l2,pole);miss=(h-h2).length
        elif wp=='none':
            e,h=ik(A,G,l1,l2,pole);H=fr(e,h,pole)@fr(J['fore_R'],J['hand_R'],BY).inverted();h2=h;miss=0
        else:                 # 剣は、刃の軸まわりの向きを手首がいちばん楽な所にする
            o,F=HANDF('sword');d=(bd@Pv(p['wR'])).normalized();best=None;s=V((0,0,1)) if abs(d.z)<.9 else V((0,1,0));u0=(s-d*s.dot(d)).normalized();ed=(bd@Pv(p['uR'])).normalized()
            for a in range(0,360,12):
                u=M.Rotation(math.radians(a),3,d)@u0;H=FR(d,u)@F.inverted();h=G-H@(_g-J['hand_R']);e,h2=ik(A,h,l1,l2,pole);fo=fr(e,h2,pole)@fr(J['fore_R'],J['hand_R'],BY).inverted();sw_,tw_=st(fo,H);c=sw_+.35*abs(tw_)+p.get('ed',0)*400*(1-abs((u if EDU else d.cross(u)).dot((ed-d*ed.dot(d)).normalized())))      # ed＝刃を uR（刃の平らな面の向き）にそろえる強さ
                if best is None or c<best[0]:best=(c,H,e,h2,(h-h2).length)
            _,H,e,h2,miss=best
    if miss>.12:print('　手',round(miss,2),end='')
    W['hand_R']=H;W['arm_R']=fr(A,e,pole)@fr(J['arm_R'],J['fore_R'],BY).inverted();W['fore_R']=fr(e,h2,pole)@fr(J['fore_R'],J['hand_R'],BY).inverted();sw_,tw_=st(W['fore_R'],H);W['fore_R']=W['fore_R']@M.Rotation(math.radians(tw_*.6),3,AXR);print('　手首',round(sw_),round(tw_),end='')
    W['shoulder_R']=bd@M.Identity(3).to_quaternion().slerp((bd.inverted()@W['arm_R']).to_quaternion(),p.get('sr',.24)).to_matrix()@R3((p.get('ra',0.),p.get('rb',0.),0.))
    if pull is None:hold(W,pos,wp if wp in('rifle','mg','sword') else None)
    else:hold(W,pos,'sword' if p.get('grab',1) else None)
    if p.get('two') is not None and wp=='mg' and p['two']:two(p,W,pos,bd,BP)
    if wp=='sword' and p.get('two') is not None:
        pos['sword']=pos['sword']-AXS*SSL*p.get('ss',1.);INF.update(mR=miss,sR=sw_,tR=tw_,eR=math.degrees((e-A).angle(h2-e)));two_s(p,W,pos,bd,BP)
    X=world(W,pos)
    return W,pos,X
Q4=lambda m:(lambda q:[round(q.x,4),round(q.z,4),round(-q.y,4),round(q.w,4)])(m.to_quaternion())
def T(*a):return tuple(a)
NS=dict(math=math,json=json,os=os,V=V);exec(open('/home/claude/cal3d/bposes.py').read(),NS);FIG,stag,YT,IC=(NS[k] for k in('FIG','stag','YT','IC'))
def camera(f,X):
    c=f['cam'];Y=M.Rotation(math.radians(f['yaw']),3,'Z');w=lambda k,v:Y@(X[k][1]+X[k][0]@V(v))*KS
    pts=dict(eye=w('head',(.11,-.32,.355)),head=w('head',(0,-.42,.42)),chest=w('body',(0,-.45,.75)),jet=w('body',(0,.62,.40)),jet2=w('body',(0,2.2,-.55)))
    wp=f['p']['wp'];wp=wp if wp in CA['ext'] else 'sword';t=CA['ext'][wp];ax=V(t['f']);pts['tip']=w(wp,t['tip']);pts['base']=w(wp,ax*(t['len']*(.30 if wp=='sword' else .45)) if wp=='sword' else V(t['tip'])-ax*(t['len']*.45))
    if 'muz' in c:
        a,b=pts['tip'],pts['base'];d=(a-b).normalized();r_=d.cross(V((0,0,1))).normalized();u=r_.cross(d);q=c['muz'];lo=a+d*q[0]+r_*q[1]+u*q[2];tg=a.lerp(pts['head'],c['look'][1])+r_*c['look'][0]+u*c['look'][2];vh=36/c['lens'];sh=0;roll=0
    elif 'hd' in c:h_=pts['head'];q=c['hd'];lo=h_+V(q[:3]);tg=h_+V(q[3:6]);vh=q[6];sh=0;roll=c.get('roll',0)
    elif 'eyeto' in c:lo,tg=(V(v) for v in c['eyeto']);vh=c['vh'];sh=roll=0
    else:x=c.get('x',0);lo=V((x,-c['d'],c['z']));tg=V((x,0,c.get('t',c['z'])));vh=c['h']/c['d'];sh=c.get('shift',0)/c['h'];roll=c.get('roll',0)
    R_=(tg-lo).to_track_quat('-Z','Y').to_matrix()
    if roll:R_=R_@M.Rotation(math.radians(roll),3,'Z')
    pr={}
    for k,v in pts.items():
        l=R_.inverted()@(v-lo);z=max(.05,-l.z);pr[k]=[round(.5+l.x/z/vh*1000/800,4),round(.5-(l.y/z/vh-sh),4)]
    pr['head']=pr.pop('eye')      # 目の光は、画面に見えている左の目に置く（カメラは前のまま）
    q=lambda v:[round(v.x,4),round(v.z,4),round(-v.y,4)]
    return dict(eye=q(lo),up=q(R_.col[1]),to=q(lo-R_.col[2]*10),vh=round(vh,5),sh=round(sh,5)),pr
O={}
SHC=V((.33,-.30,.44))      # 盾のまん中（盾の軸から）
for n,f in FIG.items():
    print(n,end='');W,pos,X=solve(f['p'])
    if n=='t09':TH0=(X['shield'][0].copy(),X['shield'][1].copy())
    if 'thr' in f:
        q_=M.Rotation(-math.radians(f['thr']),3,V((.30,-.25,1)).normalized())@TH0[0];c_=TH0[1]+TH0[0]@SHC-q_@SHC;f['gr']=[round(c_.x,4),round(c_.z,4),round(-c_.y,4)]+Q4(q_)
    cam,pr=camera(f,X);h=pos['hip'];wp=f['p']['wp'];pl=f['p'].get('pull')
    held=None if(pl is not None and not f['p'].get('grab',1))or wp not in('rifle','mg','sword') else wp
    O[n]=dict(hip=[round(h.x,4),round(h.z,4),round(-h.y,4)],q={k:Q4((W[a].inverted() if a else M.Identity(3))@W[k]) for k,(p,a) in PIV.items() if k not in('rifle','mg','sword')},hold=held,fist=1 if wp in('none','sword') else 0,yaw=f['yaw'],two=1 if f['p'].get('two') is not None else 0,gr=f.get('gr'),only=f.get('only'),ss=[round(v,4) for v in(lambda q:(q.x,q.z,-q.y))(-AXS*SSL*f['p'].get('ss',1.))] if wp=='sword' and f['p'].get('two') is not None else None,cam=cam,pt=pr,wind=f['p'].get('ws',.3),ph=f['p'].get('ph',0));print()
o,F=0,0;SL={}
for k in('rifle','mg','sword'):
    o,F=HANDF(k);p=o-J['hand_R'];SL[k]=[round(p.x,4),round(p.z,4),round(-p.y,4)]+Q4(F@STF(k)[1].inverted())
json.dump(dict(k=KS,f=O,slot=SL,R=[stag(t,IC)[1] for t in YT]),open(OUTJ,'w'))
