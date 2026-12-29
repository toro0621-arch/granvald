# アイゼンヴァハト（ディートリヒ）：右手に斧槍・左腕に丸い盾・背中にマスケット銃
PO_=json.load(open('/home/claude/z/ub/eisen_po.json'))
def swtw(Fo,H,ax):
    q=(Fo.inverted()@H).to_quaternion();return math.degrees(ax.angle(q.to_matrix()@ax)),(math.degrees(2*math.atan2(V((q.x,q.y,q.z)).dot(ax),q.w))+180)%360-180
AXR=(J['hand_R']-J['fore_R']).normalized();AXL=(J['hand_L']-J['fore_L']).normalized()
g=GEO['sword'];SAX=V((0,0,1));STIP=ends('sword',SAX,.05);hd_=g[(g[:,2]>1.5)&(g[:,2]<2.6)];c_=hd_[:,:2]-hd_[:,:2].mean(0);print('斧槍の上',[round(v,2) for v in STIP],'下',round(g[:,2].min(),2),'刃の広がり x',round(np.ptp(hd_[:,0]),2),'y',[round(v,2) for v in (hd_[:,1].min(),hd_[:,1].max())]);SED=V((0,-1,0))
i_=np.argmin(g[:,1]);BLD=V(g[i_]);BBOT=float(g[:,2].min());print('刃の先',[round(v,2) for v in BLD]);GRS=J['sword']-J['hand_R'];REST_S=GRS.copy();AXY=V((STIP.x,STIP.y,0))
GL=V(GEO['hand_L'].mean(0))*1.0;GLX=V((0,-1,0));GLX=(GLX-AXL*GLX.dot(AXL)).normalized()
SN0=V(GEO['shield'].mean(0));SN0=SN0-AXL*SN0.dot(AXL);SN0=SN0.normalized();print('盾の向き',[round(v,2) for v in SN0])
UP_=('body','head','pack','pad_R','arm_R','fore_R','hand_R','pad_L','arm_L','fore_L','hand_L','shield','shgrip','gun','hand_R2','hand_L2')
def twist(W,q,H,k,ax):
    fo=W['fore_'+q];dq=(fo.inverted()@H).to_quaternion();tw=2*math.atan2(V((dq.x,dq.y,dq.z)).dot(ax),dq.w);tw=(tw+math.pi)%(2*math.pi)-math.pi;W['fore_'+q]=fo@M.Rotation(tw*k,3,ax)
def m3(q):x,y,z,w_=q;from mathutils import Quaternion as Qt;return Qt((w_,x,-z,y)).to_matrix()      # three.js（上がy） → blender（上がz）
EP_=(json.load(open('/home/claude/z/ub/epath.json')) if os.path.exists('/home/claude/z/ub/epath.json') else None)
def gpath(g,p0,p1,q0,q1):
    """銃の道すじ：背中 → 上へ抜く → 右肩の外を回る → 構え。体や腕を通らない途中の点は epath.py で探した"""
    from mathutils import Quaternion as Qt
    E=EP_ or [[-.55,.75,1.5,0,0,0],[-1.75,.35,1.5,0,0,0],[-1.7,-.9,.9,0,0,0]];K=[(p0,q0)]
    for i,e in enumerate(E):t=(i+1)/(len(E)+1);K.append((V(e[:3]),q0.slerp(q1,t)@M.Rotation(1,3,V((1,0,0))).to_quaternion().__class__(V(e[3:]).normalized() if V(e[3:]).length>1e-6 else V((1,0,0)),V(e[3:]).length)))
    K.append((p1,q1));n=len(K)-1;x=max(0,min(n-1e-6,g*n));i=int(x);t=x-i;a,b,c,d=(K[max(0,min(n,j))][0] for j in(i-1,i,i+1,i+2));P=(b*2+(c-a)*t+(a*2-b*5+c*4-d)*t*t+(b*3-a-c*3+d)*t**3)*.5
    qa,qb=K[i][1],K[i+1][1].copy();qb.negate() if qa.dot(qb)<0 else 0;return P,qa.slerp(qb,t).to_matrix()
v3=lambda p:V((p[0],-p[2],p[1]));b3=lambda l:[round(l.x,4),round(l.z,4),round(-l.y,4)]
def solve_kn(p,W,bd,BP,at,w,PR,PL,X,HP,hip):
    ai=p.get('sw')=='aim';X['pos']={};X['vis']=dict(hand_R2=ai,hand_L2=ai,m_hand_R=not ai,m_hand_L=not ai,m_shgrip=0 if ai or 'two' in p else 1);X['ai']=ai
    if ai and 'ak' in p:       # 背中の銃を取って、構えるまでの途中（ak＝体の向き・gk＝銃の動き 0背中→1構え・rk/lk＝右手/左手が銃をつかんだ度合い）
        A=PO_['aim'];R_=PO_['rest'];sl=lambda a,b,t:a.to_quaternion().slerp(b.to_quaternion(),t).to_matrix();ak,gk,rk,lk=(max(0,min(1,p[k])) for k in('ak','gk','rk','lk'));sm_=lambda a,b,x:(lambda q:q*q*(3-2*q))(max(0,min(1,(x-a)/(b-a))));ak,lk=max(ak,sm_(.30,.97,gk)),(sm_(.80,.995,gk) if 0<gk<1 else lk)
        W['body']=W['hip']@sl(R3(p['tr']),Rx(p.get('bp',0))@m3(A['body'][3:])@R3(p.get('bt',(0,0,0))),ak);W['head']=W['body']@sl(R3(p['hd']),m3(A['head'][3:])@R3(p.get('ht',(0,0,0))),ak);b_=W['body'];BP=HP+W['hip']@(J['body']-J['hip'])
        at=lambda v,q='R':BP+b_@(J['arm_'+q]-J['body'])+b_@Pv(V(v)-SHO,1 if q=='R' else -1)*AK[q]
        # 今の体のまま、すっかり構えた形（腕と銃）
        PP=dict(gun='pack',hand_R2='gun',hand_L2='gun',shgrip='shield');Wa={'body':b_};Pa={'body':BP}
        for k in UP_[2:]:pk=PP.get(k) or PIV[k][1];Wa[k]=Wa[pk]@m3(A[k][3:]);Pa[k]=Pa[pk]+Wa[pk]@v3(A[k][:3])
        for k in('pack','pad_R','pad_L','lam_R','lam_L','shield','shgrip'):
            if k in Wa:W[k]=Wa[k]
        W['pack']=b_;g0,g1=v3(R_['gun'][:3]),v3(A['gun'][:3]);gm=V(p.get('gc',(-1.9,.7,1.3)));gp,gr=gpath(gk,g0,g1,m3(R_['gun'][3:]).to_quaternion(),m3(A['gun'][3:]).to_quaternion());PG=Pa['pack']+b_@gp;WG=b_@gr;W['gun']=WG
        qt=gr.to_quaternion();X['qq']=dict(gun=[round(qt.x,5),round(qt.z,5),round(-qt.y,5),round(qt.w,5)]);X['gunw']=(PG,WG)
        for q,k,hv,ev_ in(('R',rk,'hR','eR'),('L',lk,'hL','eL')):
            tg=PG+WG@(Wa['gun'].inverted()@(Pa['hand_'+q]-Pa['gun']));fr_=at(p[hv],q);c=k*k*(3-2*k);t=fr_.lerp(tg,c);pa=(Pa['fore_'+q]-(Pa['arm_'+q]+Pa['hand_'+q])/2).normalized();pole=((w(p[ev_],1 if q=='R' else -1))*(1-c)+pa*c)
            arm(W,b_,BP,q,t,pole);X['rch'+q]=MISS[-1][1];e=max(0,(gk-.55)/.45)*c;W['arm_'+q]=sl(W['arm_'+q],Wa['arm_'+q],e**3);W['fore_'+q]=sl(W['fore_'+q],Wa['fore_'+q],e**3);W['hand_'+q]=W['fore_'+q]
            W['pad_'+q]=b_@I3.to_quaternion().slerp((b_.inverted()@W['arm_'+q]).to_quaternion(),.24).to_matrix();W['lam_'+q]=b_@I3.to_quaternion().slerp((b_.inverted()@W['arm_'+q]).to_quaternion(),.44).to_matrix()
        W['hand_R2']=WG@m3(A['hand_R2'][3:]);W['hand_L2']=WG@m3(A['hand_L2'][3:]);sh=Wa['fore_L'].inverted()@Wa['shield'];W['shield']=W['fore_L']@sl(I3,sh,lk);W['shgrip']=W['shield']
        X['pos']['shield']=[round(a+(b-a)*lk,4) for a,b in zip(R_['shield'][:3],A['shield'][:3])];X['pos']['gun']=b3(gp)
        for k in('hand_R2','hand_L2'):X['pos'][k]=A[k][:3]
        X['vis']=dict(hand_R2=rk>.5,hand_L2=lk>.5,m_hand_R=rk<=.5,m_hand_L=lk<=.5,m_shgrip=1 if lk<=.5 else 0)
        A0=BP+b_@(J['arm_R']-J['body']);hp=A0+W['arm_R']@(J['fore_R']-J['arm_R']);hp=hp+W['fore_R']@(J['hand_R']-J['fore_R'])
        q=p['plant'];S_=fu(V(q[3:6]).normalized(),V((0,-1,0)))@fu(SAX,SED).inverted();Sp=V((-q[0]*U_,-q[1]*U_,q[2]*U_))-S_@V((0,0,BBOT));W['sword']=S_;X['pos']['sword']=b3(W['hand_R'].inverted()@(Sp-hp));return
    if ai:       # 銃を構える：マップ用モデルの「構える」の形のまま（腰から上）
        A=PO_['aim'];WP={}
        W['body']=W['hip']@Rx(p.get('bp',0))@m3(A['body'][3:])@R3(p.get('bt',(0,0,0)));W['head']=W['body']@m3(A['head'][3:])@R3(p.get('ht',(0,0,0)))
        PP=dict(gun='pack',hand_R2='gun',hand_L2='gun',shgrip='shield')
        for k in UP_[2:]:W[k]=W[PP.get(k) or PIV[k][1]]@m3(A[k][3:])
        P={'hip':HP}
        for k in('body','pack','arm_R','fore_R','hand_R','gun'):b=PP.get(k) or PIV[k][1];P[k]=P[b]+W[b]@v3(A[k][:3])
        X['gunw']=(P['gun'],W['gun']);q=p['plant'];S_=fu(V(q[3:6]).normalized(),V((0,-1,0)))@fu(SAX,SED).inverted();Sp=V((-q[0]*U_,-q[1]*U_,q[2]*U_))-S_@V((0,0,BBOT));W['sword']=S_;X['pos']['sword']=b3(W['hand_R'].inverted()@(Sp-P['hand_R']));X['swW']=(Sp,S_)
        for k in('shield','gun','hand_R2','hand_L2'):X['pos'][k]=A[k][:3]
        return
    RQ=PO_['rest'];X['pos'].update({k:RQ[k][:3] for k in('shield','gun','hand_R2','hand_L2')})
    d,u=w(p['wR']),w(p['uR']);P=at(p['hR'])
    if 'wW' in p:d=Pv(V(p['wW'])).normalized()
    gs=p.get('gs',0.)
    if p.get('gw',0)>.5:       # 石突きを地面につける：手の高さから、握る位置を決める
        d=d if d.z>0 else -d;gs=-(P.z-p.get('gnd',.0))/d.z-BBOT
    best=None
    for a in(range(0,360,15) if p.get('fr') else(0,)):
        H=fu(d,M.Rotation(math.radians(a),3,d)@u)@fu(SAX,SED).inverted();arm(W,bd,BP,'R',P,PR,Hf=H,grip=GRS);s,t=swtw(W['fore_R'],H,AXR);c=s+.30*abs(t)
        if best is None or c<best[0]:best=(c,H,s,t)
    H=best[1];arm(W,bd,BP,'R',P,PR,Hf=H,grip=GRS);X['wr']=round(best[2]);X['tw']=round(best[3])
    A=BP+bd@(J['arm_R']-J['body']);hp=A+W['arm_R']@(J['fore_R']-J['arm_R']);hp=hp+W['fore_R']@(J['hand_R']-J['fore_R']);G_=hp+H@GRS;twist(W,'R',H,.7,AXR);W['sword']=H
    if p.get('gw',0)>.5:gs=-(G_.z-p.get('gnd',.0))/d.z-BBOT
    X['pos']['sword']=b3(REST_S+SAX*gs)
    if 'two' in p:             # 左手も柄をにぎる（two＝右手からの距離。マイナスは石突きの側）
        t=G_+d*p['two']+H@V((STIP.x,STIP.y,0))*0;best=None
        for sg in(1,-1):
            for a in range(0,360,15):
                f=M.Rotation(math.radians(a),3,d)@d.orthogonal().normalized();H2=fu(f,d*sg)@fu(AXL,GLX).inverted();arm(W,bd,BP,'L',t,PL,Hf=H2,grip=GL);s,tw=swtw(W['fore_L'],H2,AXL);c=s+.35*abs(tw)
                if best is None or c<best[0]:best=(c,H2,s,tw)
        H2=best[1];arm(W,bd,BP,'L',t,PL,Hf=H2,grip=GL);X['wl']=round(best[2]);X['tl']=round(best[3]);twist(W,'L',H2,.6,AXL);W['hand_L']=H2;W['shield']=W['shgrip']=W['fore_L']
        if 'sn' in p and p.get('snk',0):pass
    else:                      # 盾は前腕につけたまま。面の向き sn だけ、前腕をひねって合わせる
        arm(W,bd,BP,'L',at(p['hL'],'L'),PL);fo=W['fore_L'];wa=(fo@AXL).normalized();n=w(p['sn'],1);n=n-wa*n.dot(wa);sx=fo@SN0;sx=sx-wa*sx.dot(wa)
        if n.length>.05:a=math.atan2(wa.dot(sx.cross(n)),sx.dot(n));X['ts']=round(math.degrees(a));fo=M.Rotation(a,3,wa)@fo
        W['fore_L']=W['hand_L']=W['shield']=W['shgrip']=fo
    W['gun']=bd
    for q in 'RL':
        e=(bd.inverted()@W['arm_'+q]).to_quaternion();W['pad_'+q]=bd@I3.to_quaternion().slerp(e,.24).to_matrix();W['lam_'+q]=bd@I3.to_quaternion().slerp(e,.44).to_matrix()
    c=p.get('cl',0);W['cl_B']=W['cl_B']@Rx(c);W['sk_F']=W['sk_F']@Rx(-c*.0)
def fixq(p,o):
    A=PO_['aim' if o.pop('ai',0) else 'rest']
    for k in('gun','hand_R2','hand_L2'):o['q'][k]=A[k][3:]
    o['q'].update(o.pop('qq',{}))
    o['q']['shgrip']=[0,0,0,1]
    o.pop('gunw',0);o.pop('swW',0)
    o['vis']={k:int(v) for k,v in o['vis'].items()}
gv=GEO['gun'];gm_=gv.mean(0);GDIR_=V(np.linalg.svd((gv-gm_)[::3],full_matrices=False)[2][0])
if (m3(PO_['aim']['body'][3:])@m3(PO_['aim']['gun'][3:])@GDIR_).y>0:GDIR_=-GDIR_
GTIP_=ends('gun',GDIR_,.05);print('銃口',[round(v,2) for v in GTIP_],'向き',[round(v,2) for v in m3(PO_['aim']['body'][3:])@m3(PO_['aim']['gun'][3:])@GDIR_])
def points_kn(pts,w,O,f,X):
    pts.update(head=w('head',V((0,-.40,5.99))-J['head']),chest=w('body',V((0,-.75,.75))),pk=w('pack',V((-.34,.40,-.45))),pq=w('pack',V((.34,.40,-.45))),pkd=w('pack',V((-.38,.75,-1.35))),pqd=w('pack',V((.38,.75,-1.35))),sh=w('shield',V(GEO['shield'].mean(0))+SN0*.25))
    Y=M.Rotation(r(f['yaw']),3,'Z')
    if X.get('ai'):
        a,b=X['gunw'];k=lambda v:Y@(a+b@v)*KS;pts['tip']=k(GTIP_);pts['base']=k(GTIP_-GDIR_*1.6)
    else:
        q=X['pos']['sword'];l=V((q[0],-q[2],q[1]));S=O['hand_R'][1]+O['hand_R'][0]@l;k=lambda v:Y@(S+O['sword'][0]@v)*KS;pts['tip']=k(STIP);pts['bl']=k(BLD);pts['base']=k(V((STIP.x,STIP.y,1.35)));pts['butt']=k(V((STIP.x,STIP.y,BBOT)))
