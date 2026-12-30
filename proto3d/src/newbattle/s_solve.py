# ゼクト・シュッツェ（ニーナ）：背中の狙撃銃・右腰の拳銃。手の形は shand.py（open＝だらん met＝にぎる sup＝下から支える）
HJ=json.load(open('/home/claude/z/ub/sp/schutze/hands.json'));AXR=(J['hand_R']-J['fore_R']).normalized();AXL=(J['hand_L']-J['fore_L']).normalized();HS_=.0030
def swtw(Fo,H,ax):
    q=(Fo.inverted()@H).to_quaternion();return math.degrees(ax.angle(q.to_matrix()@ax)),(math.degrees(2*math.atan2(V((q.x,q.y,q.z)).dot(ax),q.w))+180)%360-180
def twist(W,q,H,k,ax):
    fo=W['fore_'+q];dq=(fo.inverted()@H).to_quaternion();tw=2*math.atan2(V((dq.x,dq.y,dq.z)).dot(ax),dq.w);tw=(tw+math.pi)%(2*math.pi)-math.pi;W['fore_'+q]=fo@M.Rotation(tw*k,3,ax)
HA={q:{k:V(HJ[q][k]) for k in 'WUBO'} for q in 'RL'};GC={q:HA[q]['O']+(HA[q]['U']*85-HA[q]['B']*57)*HS_ for q in 'RL'};HB_={q:fu(HA[q]['W'],HA[q]['U']) for q in 'RL'}
GN={k:V(v) for k,v in HJ['gun'].items()};PS={k:V(v) for k,v in HJ['pist'].items()};GAX=(GN['gtop']-GN['gbot']).normalized();REST_G=J['gun']-J['pack'];SGp=.23*.0108
# 手の向き（親指の側＝軸 W・指先の向き U）を、にぎる軸 ax と前 f に合わせる
hor_=lambda q,ax,f:fu(ax,f)@HB_[q].inverted()
GB=fu(GN['W'],GN['Up']);PB=fu(PS['bar'],PS['up']);HRG=fu(GAX,GN['W'])@HB_['R'].inverted();HRP=fu(PS['ax'],PS['bar'])@HB_['R'].inverted()      # 銃・拳銃を基準にした右手の向き
sl=lambda a,b,t:a.to_quaternion().slerp(b.to_quaternion(),t).to_matrix();b3=lambda l:[round(l.x,4),round(l.z,4),round(-l.y,4)]
def qt3(m):q=m.to_quaternion();return[round(q.x,5),round(q.z,5),round(-q.y,5),round(q.w,5)]
def solve_kn(p,W,bd,BP,at,w,PR,PL,X,HP,hip):
    X['pos']={};X['vis']={};X['hn']={'R':'open','L':'open'};ab=lambda v:Pv(V(v));PK=BP+bd@(J['pack']-J['body']);jp=lambda q:BP+bd@(J['arm_'+q]-J['body'])
    def hj(q):return jp(q)+W['arm_'+q]@(J['fore_'+q]-J['arm_'+q])+W['fore_'+q]@(J['hand_'+q]-J['fore_'+q])
    gk,rk,lk=p.get('gk',0.),p.get('rk',0.),p.get('lk',0.)
    # 銃：gk 0＝背中 → 1＝構え（gg＝にぎりの位置、gd＝銃口の向き、gu＝上。どれも機体の前を基準にした向き）
    Wg=fu(ab(p.get('gd',(0,1,0))),ab(p.get('gu',(0,0,1))))@GB.inverted();Pg=BP+hip@Pv(V(p.get('gg',(1.2,1.2,1.6))))*1.-Wg@GN['grip']
    k=gk*gk*(3-2*gk);P0=PK+bd@REST_G;Pc=BP+bd@Pv(V(p.get('gc',(2.2,.1,1.6))));PG=P0*(1-gk)**2+Pc*2*gk*(1-gk)+Pg*gk*gk;WG=sl(bd,Wg,k);W['gun']=WG;X['pos']['gun']=b3(bd.inverted()@(PG-PK));X['gw']=(PG,WG)
    # 右手
    fr_=at(p['hR']);pi=p.get('pi',0.);
    if pi>0:      # 拳銃：pi 0→1＝腰から抜いて構える（wR＝銃口の向き uR＝上）
        hb=hip@Ry(6);HB0=HP+hip@(J['hol_R']-J['hip']);T1=fu(ab(p['wR']),ab(p.get('uR',(0,0,1))))@PB.inverted();pk=max(0,min(1,(pi-.25)/.75));pk=pk*pk*(3-2*pk);TP=sl(hb,T1,pk);G0=HB0+hb@PS['grip'];G1=at(p['pR']);Gm=G0.lerp(G1,.5)+bd@Pv(V((.5,.5,0)));gp=G0*(1-pk)**2+Gm*2*pk*(1-pk)+G1*pk*pk
        H=TP@HRP;arm(W,bd,BP,'R',gp,PR,Hf=H,grip=GC['R']);hp=hj('R');Pp=hp+H@GC['R']-TP@PS['grip'];X['pw']=dict(p=b3(H.inverted()@(Pp-hp)),q=qt3(H.inverted()@TP));X['pp']=(Pp,TP);X['hn']['R']='met'
    else:
        H=WG@HRG;tg=PG+WG@GN['grip'];Ho=None
        bt=p.get('bt',0.)
        if p.get('bp',0.)>0:X['bp']=round(p['bp'],3)
        if bt>0:      # 右手をボルトの取っ手へ（bt＝手が移った度合い、bp＝引いた量）
            t=bt*bt*(3-2*bt);kn=GN['eject']+GN['W']*(-.33-.40*p.get('bp',0.))+GN['Rt']*.09-GN['Up']*.12;H2=WG@fu(-GN['Rt']*.8+GN['Up']*.6,GN['W']+GN['Up']*.25)@HB_['R'].inverted();H=sl(H,H2,t);tg=tg.lerp(PG+WG@kn,t)+(WG@GN['Rt'])*.30*math.sin(math.pi*t)
        if rk>0:
            arm(W,bd,BP,'R',tg,PR,Hf=H,grip=GC['R'])
            if rk<1:h1=hj('R');arm(W,bd,BP,'R',fr_.lerp(h1,rk*rk*(3-2*rk)),PR);H=sl(W['fore_R'],H,rk);W['hand_R']=H
            X['hn']['R']='met' if rk>.6 else 'open'
        else:arm(W,bd,BP,'R',fr_,PR);H=W['fore_R']
    s,t=swtw(W['fore_R'],H,AXR);X['wr'],X['tw']=round(s),round(t);twist(W,'R',H,.7,AXR);W['hand_R']=H
    # 左手：前の握りを下から（ogx＝銃身にそった場所 px、ogt＝手の向き）
    fl_=at(p['hL'],'L');H=None
    if lk>0:
        ua=WG@GN['W'];up=WG@GN['Up'];rt=WG@GN['Rt'];a=math.radians(p.get('ogt',0));fi=(rt*math.cos(a)-ua*math.sin(a)).normalized();H=hor_('L',ua*math.cos(a)+rt*math.sin(a),fi);tg=PG+WG@(GN['fore']+GN['W']*(p.get('ogx',1060)-1060)*SGp)+up*(57-24)*HS_
        arm(W,bd,BP,'L',tg,PL,Hf=H,grip=GC['L'])
        if lk<1:h1=hj('L');arm(W,bd,BP,'L',fl_.lerp(h1,lk*lk*(3-2*lk)),PL);H=sl(W['fore_L'],H,lk)
        X['hn']['L']='sup' if lk>.4 else 'open'
    else:arm(W,bd,BP,'L',fl_,PL);H=W['fore_L']
    s,t=swtw(W['fore_L'],H,AXL);X['wl'],X['tl']=round(s),round(t);twist(W,'L',H,.7,AXL);W['hand_L']=H
    for q in 'RL':W['pad_'+q]=bd@sl(I3,bd.inverted()@W['arm_'+q],.24)
    W['flap']=W['pad_L'];W['buckle']=W['scarf']=bd;W['cape']=bd@Rx(p.get('cp',5.))@Rz(p.get('cz',0.))
    c=p.get('cl',0);W['ban_F']=W['ban_F']@Rx(-c*.6);W['ban_B']=W['ban_B']@Rx(c)
def points_kn(pts,w,O,f,X):
    pts.update(head=w('head',V((0,-.46,.36))),chest=w('body',V((0,-.70,.75))),pk=w('pack',V((-.3,.35,-.5))),pq=w('pack',V((.3,.35,-.5))));Yw=M.Rotation(r(f['yaw']),3,'Z')
    if X.get('pp'):a,b=X['pp'];k=lambda v:Yw@(a+b@v)*KS;pts['tip']=k(PS['muz']);pts['base']=k(PS['muz']-PS['bar']*.35)
    else:a,b=X['gw'];k=lambda v:Yw@(a+b@v)*KS;pts['tip']=k(GN['muz']);pts['base']=k(GN['muz']-GN['W']*1.6);pts['ej']=k(GN['eject']);pts['sc']=k(GN['scope'])
