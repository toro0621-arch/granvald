# ゼクト・エーレ（右手に長剣・左手に盾・背中のライフル）とアッカー（右手に猟銃をくくり付け・左手は爪）
def wang(Fo,H):c=math.degrees((Fo.inverted()@H).to_quaternion().angle);return min(c,360-c)
def swtw(Fo,H,ax):      # 手首の曲がり（前腕の軸から手がどれだけ折れるか）と、ひねり
    q=(Fo.inverted()@H).to_quaternion();return math.degrees(ax.angle(q.to_matrix()@ax)),(math.degrees(2*math.atan2(V((q.x,q.y,q.z)).dot(ax),q.w))+180)%360-180
AXR=(J['hand_R']-J['fore_R']).normalized()
def grip_(p,W,bd,BP,P,PR,d,u,free):
    """剣をにぎる手の向き。free＝構えや走り：刃の向きは決めず、手首がいちばん楽な向きをえらぶ。切るときは刃の向きを守り、裏表だけえらぶ"""
    best=None
    for a in(range(0,360,15) if free else(0,180)):
        H=fu(d,M.Rotation(math.radians(a),3,d)@u)@fu(SAX,SED).inverted();arm(W,bd,BP,'R',P,PR,Hf=H,grip=GRS);s,t=swtw(W['fore_R'],H,AXR);c=s+.30*abs(t)
        if best is None or c<best[0]:best=(c,H,s,t)
    arm(W,bd,BP,'R',P,PR,Hf=best[1],grip=GRS);return best[1:]
def twist(W,q,H,k=.45):      # 前腕も手首のひねりの半分だけついていく
    fo=W['fore_'+q];ax=(J['hand_'+q]-J['fore_'+q]).normalized();dq=(fo.inverted()@H).to_quaternion();tw=2*math.atan2(V((dq.x,dq.y,dq.z)).dot(ax),dq.w);tw=(tw+math.pi)%(2*math.pi)-math.pi;W['fore_'+q]=fo@M.Rotation(tw*k,3,ax)
if who in('ehre','lance'):
    g=GEO['sword'];gm=g.mean(0);_,_,vt=np.linalg.svd((g-gm)[::3],full_matrices=False);SAX=V(vt[0]);SAX=SAX if SAX.y<0 else -SAX;w_=[g[(g@np.array(SAX))>1.2]@np.array(V(a)) for a in vt[1:]];SED=V(vt[1]) if np.ptp(w_[0])>np.ptp(w_[1]) else V(vt[2]);STIP=ends('sword',SAX,.10);GRS=J['sword']-J['hand_R']
    print('剣と前腕の角（もと）',round(math.degrees(SAX.angle((J['hand_R']-J['fore_R'])))),'剣の軸',[round(v,2) for v in SAX],'刃の側',[round(v,2) for v in SED],'幅',round(np.ptp(w_[0]),2),round(np.ptp(w_[1]),2),'先',round(STIP.dot(SAX),2))
    if who=='lance':SAX=SAX if ends('sword',SAX,.05).length>ends('sword',-SAX,.05).length else -SAX;STIP=ends('sword',SAX,.05);print('槍',[round(v,2) for v in SAX],'先',round(STIP.dot(SAX),2),'石突き',round((g@np.array(SAX)).min(),2),'盾の面',[round(v,2) for v in np.linalg.svd((GEO['shield']-GEO['shield'].mean(0))[::3],full_matrices=False)[2][2]])
    DW=V((.035,.060,-1)).normalized();UPg=V((1,0,0));UPg=(UPg-DW*UPg.dot(DW)).normalized();RF=-DW;RG=(DW*285-UPg*190)*.00232;RT=DW*-2.404;REST_R=J.get('rifle',J['pack'])-J['pack'];REST_S=J['sword']-J['hand_R']
    SN0=V((.96,-.28,.014) if who=='ehre' else (.88,-.47,.02)).normalized();SGR=V((0,0,0))
if who=='acker':
    GAX=V((-.10,-.20,-.975)).normalized();GN=V((0,-1,0));GN=(GN-GAX*GN.dot(GAX)).normalized();GTIP=ends('gun',GAX,.05);GRG=J['gun']-J['hand_R'];print('銃口',[round(v,2) for v in GTIP])
PSW=None
if who=='ehre':      # 銃を持つときの手（ehand.py）：右＝グリップをにぎる、左＝下から支える
    EH=json.load(open('/home/claude/z/ub/sp/ehre/hands.json'));HS_=.0030;AXL=(J['hand_L']-J['fore_L']).normalized();HA={q:{k:V(EH[q][k]) for k in 'WUBO'} for q in 'RL'};GCH={q:HA[q]['O']+(HA[q]['U']*85-HA[q]['B']*57)*HS_ for q in 'RL'};HBI={q:fu(HA[q]['W'],HA[q]['U']).inverted() for q in 'RL'}
    SHM=V(((GEO['shield'].max(0)+GEO['shield'].min(0))/2).tolist());RGC=RF*-.645+UPg*-.40;RGA=(RF*.24+UPg).normalized();RFO=RF*.50+UPg*-.20;RBU=RF*-1.56+UPg*-.20;RSI=RF*-.40+UPg*.24
sl_=lambda a,b,t:a.to_quaternion().slerp(b.to_quaternion(),t).to_matrix()
def solve_kn(p,W,bd,BP,at,w,PR,PL,X,HP,hip):
    X['vis']={};X['pos']={}
    if who=='acker':
        d,u=w(p['wR']),w(p['uR']);H=fu(d,u)@fu(GAX,GN).inverted();arm(W,bd,BP,'R',at(p['hR']),PR,Hf=H,grip=V());X['wr']=round(wang(W['fore_R'],H));twist(W,'R',H);W['gun']=H
        arm(W,bd,BP,'L',at(p['hL'],'L'),PL);o=p.get('op',0)
        for k,a in(('cw_A_L',1),('cw_B_L',1),('cw_T_L',-1)):W[k]=W['hand_L']@Ry(-a*o)
        for k in('cano','crate'):W[k]=bd
        W['cano']=bd@Rx(p.get('ca',0));W['crate']=bd@Rx(p.get('cr',0));W['pilot']=bd@Rx(p.get('pl',0))
        for k in PIV:
            if k[:2]=='p_':W[k]=W['pilot']
        return
    sw=p.get('sw','hand')        # 剣：hand＝右手／plant＝地面に立てる
    if sw=='hand':
        d,u=w(p['wR']),w(p['uR']);P=at(p['hR']);best=None
        if 'wW' in p:d=Pv(V(p['wW'])).normalized()      # 走っていても、穂先の向きは変えない
        if p.get('gw',0)>.5:h_=V((d.x,d.y,0)).normalized();sn_=max(-1,min(.6,(p.get('gnd',.05)-P.z)/STIP.dot(SAX)));d=h_*math.sqrt(1-sn_*sn_)+V((0,0,sn_))
        H,sw_,tw_=grip_(p,W,bd,BP,P,PR,(-d if p.get('rv') else d).normalized(),u,p.get('fr'));X['wr']=round(sw_);X['tw']=round(tw_);twist(W,'R',H,.7);W['sword']=H if not p.get('rv') else H@M.Rotation(math.pi,3,SED)      # rv＝逆手（刃が小指の側）
    elif p.get('rb',0)>.5:        # 剣は地面、銃はまだ背中。右手だけが動く
        d,u=w(p['wR']),w(p['uR']);H,sw_,tw_=grip_(p,W,bd,BP,at(p['hR']),PR,d,u,1);X['wr']=round(sw_);X['tw']=round(tw_);twist(W,'R',H,.7)
        A=BP+bd@(J['arm_R']-J['body']);hp=A+W['arm_R']@(J['fore_R']-J['arm_R']);hp=hp+W['fore_R']@(J['hand_R']-J['fore_R']);W['rifle']=bd;X['pos']['rifle']=[round(REST_R.x,4),round(REST_R.z,4),round(-REST_R.y,4)]
        q=p['plant'];S_=fu(V(q[3:6]).normalized(),V(q[6:9]))@fu(SAX,SED).inverted();Sp=V((-q[0]*U_,-q[1]*U_,q[2]*U_))-S_@STIP;W['sword']=S_;l=H.inverted()@(Sp-hp);X['pos']['sword']=[round(l.x,4),round(l.z,4),round(-l.y,4)]
    else:                         # ライフルを右手に。手は、剣の柄をにぎる形のまま銃のにぎりへ
        lk=max(0,min(1,p.get('lk',0.)));gm=lk*lk*(3-2*lk)
        d,u=w(p['wR']),w(p['uR']);Hr=fu(d,u)@fu(RF,UPg).inverted()
        if gm>0:Hr=sl_(Hr,fu(Pv(V(p['gd'])),Pv(V(p.get('gu',(0,0,1)))))@fu(RF,UPg).inverted(),gm)      # 構えたときの銃口は、体のひねりに関係なく前を向く
        H=Hr@fu(RGA,RF)@HBI['R'];P=at(p['hR']);arm(W,bd,BP,'R',P,PR,Hf=H,grip=GCH['R']);s_,t_=swtw(W['fore_R'],H,AXR);X['wr']=round(s_);X['tw']=round(t_);twist(W,'R',H,.7);X['hn']={'R':'met'}
        A=BP+bd@(J['arm_R']-J['body']);hp=A+W['arm_R']@(J['fore_R']-J['arm_R']);hp=hp+(W['fore_R'])@(J['hand_R']-J['fore_R']);G_=hp+H@GCH['R'];W['rifle']=Hr;pk=BP+bd@(J['pack']-J['body']);PGn=G_-Hr@RGC;X['gun']=(PGn,Hr)
        l=bd.inverted()@(PGn-pk);X['pos']['rifle']=[round(l.x,4),round(l.z,4),round(-l.y,4)]
        # 剣は、すぐ横の地面に突き立てておく
        q=p['plant'];S_=fu(V(q[3:6]).normalized(),V(q[6:9]))@fu(SAX,SED).inverted();tip=V((-q[0]*U_,-q[1]*U_,q[2]*U_));Sp=tip-S_@STIP;W['sword']=S_;l=H.inverted()@(Sp-hp);X['pos']['sword']=[round(l.x,4),round(l.z,4),round(-l.y,4)]
    if who=='lance':      # spin＝槍を軸で回す／off＝槍を手放したあと／only＝槍だけ／gz＝地面より下を描かない
        if p.get('spin'):W['sword']=W['sword']@M.Rotation(math.radians(p['spin']),3,SAX)
        X['vis']['sword']=0 if p.get('off',0)>.5 else 1;X['only']='sword' if p.get('only') else '';X['gz']=1 if p.get('gz') else 0
    if who=='lance':q_=REST_S+SAX*p.get('gs',0);X['pos']['sword']=[round(q_.x,4),round(q_.z,4),round(-q_.y,4)]      # gs＝柄の後ろのほうを握る
    elif 'rifle' not in X['pos']:W['rifle']=bd;X['pos']['rifle']=[round(REST_R.x,4),round(REST_R.z,4),round(-REST_R.y,4)];X['pos']['sword']=[round(REST_S.x,4),round(REST_S.z,4),round(-REST_S.y,4)]
    # 盾：sa があれば、取っ手だけを持って前へ出す（盾の縦の向き sa・面の向き sn）。なければ前腕についたまま、面の向きだけ合わせる
    if 'sa' in p:
        n=w(p['sn'],1);H=fu(w(p['sa'],1),n)@fu(V((0,0,1)),SN0).inverted();arm(W,bd,BP,'L',at(p['hL'],'L'),PL,Hf=H,grip=V());twist(W,'L',H,.6);W['hand_L']=W['shield']=H;X['wl']=round(wang(W['fore_L'],H));o_=J['hand_L']-J['fore_L']+W['fore_L'].inverted()@H@(J['shield']-J['hand_L']+SN0*p.get('so',.08));X['pos']['shield']=[round(o_.x,4),round(o_.z,4),round(-o_.y,4)]
    else:
        arm(W,bd,BP,'L',at(p['hL'],'L'),PL);fo=W['fore_L'];ax=(J['hand_L']-J['fore_L']).normalized();wa=(fo@ax).normalized();n=w(p['sn'],1);n=n-wa*n.dot(wa);sx=fo@SN0;sx=sx-wa*sx.dot(wa)
        if n.length>.05:a=math.atan2(wa.dot(sx.cross(n)),sx.dot(n));H=M.Rotation(a,3,wa)@fo;W['fore_L']=M.Rotation(a*.7,3,wa)@fo;W['hand_L']=W['shield']=H
    if who=='ehre' and p.get('lk',0)>0 and X.get('gun'):      # 左手で銃の前を下から支える。盾は前腕にとめたまま、少しひじ寄りへずらす
        lk=min(1,p['lk']);t=lk*lk*(3-2*lk);PG,Hr=X['gun'];jl=lambda:BP+bd@(J['arm_L']-J['body'])+W['arm_L']@(J['fore_L']-J['arm_L'])
        f0,h0,s0=W['fore_L'].copy(),W['hand_L'].copy(),W['shield'].copy();e0=jl();p0=e0+f0@(J['hand_L']-J['fore_L']);ps=X['pos'].get('shield');o0=V((ps[0],-ps[2],ps[1])) if ps else J['shield']-J['fore_L'];sw0=e0+f0@o0
        ua,up,rt=Hr@RF,Hr@UPg,(Hr@RF).cross(Hr@UPg);an_=math.radians(p.get('ogt',0));H=fu(ua*math.cos(an_)+rt*math.sin(an_),rt*math.cos(an_)-ua*math.sin(an_))@HBI['L'];tg=PG+Hr@(RFO+RF*p.get('ogx',0.))+up*(33*HS_)
        pl=w(p.get('eL2',p['eL']),-1);arm(W,bd,BP,'L',tg,pl,Hf=H,grip=GCH['L'])
        if t<1:h1=jl()+W['fore_L']@(J['hand_L']-J['fore_L']);arm(W,bd,BP,'L',p0.lerp(h1,t),PL.lerp(pl,t).normalized());H=sl_(h0,H,t)
        sw_l,tw_l=swtw(W['fore_L'],H,AXL);X['wl'],X['tl']=round(sw_l),round(tw_l);twist(W,'L',H,.7);W['hand_L']=H
        fo=W['fore_L'];n=Pv(V(p.get('sn2',(-1,.3,-.05)))).normalized();vz=Pv(V(p.get('sa2',(0,-.12,1)))).normalized();S1=fu(vz,n)@fu(V((0,0,1)),SN0).inverted();e1=jl();ml=(J['fore_L']-J['hand_L']).length;s1=e1+fo@(AXL*ml*p.get('sb',.5))+n*p.get('so2',.30)-vz*p.get('sd',.35)-S1@SHM
        W['shield']=sl_(s0,S1,t);o_=fo.inverted()@(sw0.lerp(s1,t)-e1);X['pos']['shield']=[round(o_.x,4),round(o_.z,4),round(-o_.y,4)];X['hn']['L']='sup' if lk>.45 else 'open'
    c=p.get('cl',0)
    for q in 'RL':W['cl_'+q]=W['cl_'+q]@Rx(c)
def points_kn(pts,w,O,f,X):
    if who in('ehre','lance'):
        pts.update(head=w('head',V((0,-.40,5.30 if who=='ehre' else 5.47))-J['head']),chest=w('body',V((0,-.75,.65))),pk=w('pack',V((-.34,.60,-.70))),pkd=w('pack',V((-.40,1.22,-1.48))),pq=w('pack',V((.34,.60,-.70))),pqd=w('pack',V((.40,1.22,-1.48))),sh=w('shield',V((.30,-.08,-.1))))
        if f['p'].get('sw')=='plant':        # 銃の位置は、手から直した所
            q=X['pos']['rifle'];l=V((q[0],-q[2],q[1]));o=O['pack'][1]+O['pack'][0]@l;Y=M.Rotation(r(f['yaw']),3,'Z');k=lambda v:Y@(o+O['rifle'][0]@v)*KS;pts['tip']=k(RT);pts['base']=k(RT-RF*1.4)
        else:pts['tip']=w('sword',STIP);pts['base']=w('sword',STIP-SAX*(STIP.dot(SAX))*.80)
    else:pts.update(head=w('pilot',V((0,-.20,.42))),chest=w('body',V((0,-.75,.75))),tip=w('gun',GTIP),base=w('gun',GTIP-GAX*1.3))
