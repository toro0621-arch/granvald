"""走り：前のモデルの run_cal（gait3.py）の足運び・沈み・傾きを、新しい骨組みに合わせる。 python run.py 出力.json"""
import sys,json,re
from model import *
from rig import PIV
src=open('/home/claude/granvald/proto3d/src/gait3.py').read();ns={'math':math}
exec(src[src.index('def curve('):src.index('CF=dict')],ns);curve=ns['curve']
import os,pickle
if os.environ.get('FAST'):FV={q:[V(v) for v in L] for q,L in pickle.load(open(os.path.dirname(os.path.abspath(__file__))+'/rigcache.pkl','rb'))['FV'].items()}   # 形を作らず、骨組みだけ使う
else:
    build();FV={q:[v.co-V(PIV['foot_'+q][0]) for o in PARTS if o['bone']=='foot_'+q for v in o.data.vertices] for q in 'RL'}
J={k:V(v[0]) for k,v in PIV.items()};U=.60   # 前のモデルの高さの単位 → 新しい単位
ST=3.5;OFF=.46;Y0=.58
spd=lambda u:1-.30*(math.exp(-((u-.15)/.12)**2)+math.exp(-((u-1.15)/.12)**2))
acc=[0.]
for i in range(400):acc.append(acc[-1]+spd((i+.5)/400))
def dist(T):
    k=math.floor(T);u=(T-k)*400;i=int(u);return k+(acc[i]+(acc[min(400,i+1)]-acc[i])*(u-i))/acc[-1]
z=curve([(0,-.20),(.15,-.62),(.28,-.35),(.44,.25),(.70,.80)]);nod=curve([(0,-.2),(.20,1.),(.42,.2),(.72,-.4)]);drop=curve([(.04,0.),(.25,1.),(.50,-.1),(.78,-.5)]);side=curve([(0,-.2),(.22,1.),(.60,.2)])
Y1=Y0-dist(OFF)*ST
import os;WALK=os.environ.get('GAIT')=='walk'
if os.environ.get('GAIT')=='map':ST=3.196;Y1=Y0-dist(OFF)*ST   # マップの1マスに歩幅を合わせる（2マスで1周）
if WALK:
    ST=1.598;OFF=1.16;Y0=.88;z=curve([(0,-.16),(.20,-.24),(.60,.02),(.85,-.08)]);nod=curve([(0,-.1),(.25,.4),(.7,-.2)]);drop=curve([(.04,0.),(.25,.45),(.6,-.1)]);Y1=Y0-dist(OFF)*ST
KEY=[(OFF,Y1,.40,46),(.68,Y1-.22,.92,66),(.98,-.72,1.22,62),(1.22,.25,1.18,34),(1.46,1.02,.86,2),(1.74,1.22,.36,-14),(2.,Y0,0,-9)]
if WALK:KEY=[(OFF,Y1,.10,30),(1.34,Y1+.18,.40,36),(1.58,.02,.42,14),(1.82,Y0*.86,.20,-12),(2.,Y0,0,-9)]
def key(T,j):
    P=[(k[0],k[j]) for k in KEY];n=len(P)
    for i in range(n-1):
        if T<=P[i+1][0]:
            h=P[i+1][0]-P[i][0];t=(T-P[i][0])/h;s=lambda q:0 if q in(0,n-1) else(P[q+1][1]-P[q-1][1])/(P[q+1][0]-P[q-1][0])
            return P[i][1]*(2*t**3-3*t*t+1)+h*s(i)*(t**3-2*t*t+t)+P[i+1][1]*(3*t*t-2*t**3)+h*s(i+1)*(t**3-t*t)
    return P[-1][1]
def foot(T):   # 前後・高さ・つま先の角度
    T%=2
    if T<OFF:return Y0-dist(T)*ST,0,((30*((T-.72)/(OFF-.72))**1.4 if T>.72 else 0) if WALK and T>.07 else 46*((T-.20)/(OFF-.20))**1.4 if T>.20 else -9*(1-T/.07) if T<.07 else 0),True
    return key(T,1),max(0,key(T,2)),key(T,3),False
r=math.radians;Rx=lambda a:M.Rotation(r(a),3,'X');Ry=lambda a:M.Rotation(r(a),3,'Y');Rz=lambda a:M.Rotation(r(a),3,'Z')
R3=lambda e:Rz(e[2])@Ry(-e[1])@Rx(e[0])
def fr(a,b,back):
    zz=(a-b).normalized();y=(back-zz*back.dot(zz)).normalized();return M((y.cross(zz),y,zz)).transposed()
def ik(a,t,l1,l2,pole):
    d=t-a;L=max(abs(l1-l2)+.05,min(d.length,(l1+l2)*.9985));u=d.normalized();c=(l1*l1+L*L-l2*l2)/(2*l1*L);q=(pole-u*pole.dot(u)).normalized();return a+u*(l1*c)+q*l1*math.sqrt(max(0,1-c*c)),a+u*L
def fl(a,b,lat):
    """脚の向き。lat＝機体の左右の軸"""
    zz=(a-b).normalized();x=(lat-zz*lat.dot(zz)).normalized();return M((x,zz.cross(x),zz)).transposed()
def ikl(a,t,l1,l2,lat,soft):
    d=t-a;S=l1+l2;L=d.length;da=S*soft
    if L>da:L=S*.9995-(S*.9995-da)*math.exp(-(L-da)/(S*.9995-da))
    L=max(abs(l1-l2)+.05,L);u=d.normalized();c=(l1*l1+L*L-l2*l2)/(2*l1*L);q=u.cross(lat).normalized();q=q if q.y<0 or abs(q.y)<.2 and q.z>0 else -q
    return a+u*(l1*c)+q*l1*math.sqrt(max(0,1-c*c)),a+u*L
L1=(J['thigh_R']-J['shin_R']).length;L2=(J['shin_R']-J['foot_R']).length;BY=V((0,1,0));lg={}
AX_L=V((-.10,-1,-.06)).normalized();WR=[]
RUNS=dict(sn=(.10,-1,.02),su=(0,.06,1),g=(.74,-1.25,3.93),el=(.95,.30,-.70))
def pose(T):
    T%=2;u=T%1;sg=1 if T<1 else -1;s=math.cos(math.pi*(T-.03));n=nod(u);d=drop(u);sw=side(u)*sg;W={};pos={}
    hip=R3((5,-1.5*sw,11*s));W['hip']=hip
    hj=J['foot_R'].z+(L1+L2)*.992+z(u)*U-.02                      # 股関節の高さ
    HP=V((-.10*sw*U,-.03,hj-(hip@(V((0,J['thigh_R'].y,J['thigh_R'].z))-J['hip'])).z));pos['hip']=HP
    bd=hip@R3((4+3*n,2.5*sw,-15*s+4));W['body']=bd;BP=HP+hip@(J['body']-J['hip']);W['head']=bd@R3((-7-1.5*n+3*drop(u-.06),0,8*s-3))
    lift={}
    for q,g in(('R',1),('L',-1)):
        ff,fu,p,gr=foot(T if g==1 else T+1);A=HP+hip@(J['thigh_'+q]-J['hip']);Fo=Rz(g*21)@Rx(p)
        lo=min((Fo@v).z for v in FV[q]);ground=-lo;az=ground if gr else max(ground+.015,J['foot_R'].z+fu)
        t=V((-g*(.36+(.02 if gr else .04)),-ff,az));fw=hip@V((-g*.22,-1,0))*.6+(Fo@V((0,-1,0)))*.4
        XA=V((1,0,0));lat=((hip@XA)*.6+(Fo@XA)*.4+V((0,0,0))).normalized();lat=(lat+(hip@V((0,g*-.12,0)))).normalized();k,t2=ikl(A,t,L1,L2,lat,.965);lg.setdefault(q,[]).append(((t-t2).length,round(az-ground,3)))
        back=-fw;W['thigh_'+q]=fl(A,k,lat)@fl(J['thigh_'+q],J['shin_'+q],Rz(-g*20)@XA).inverted();W['shin_'+q]=fl(k,t2,lat)@fl(J['shin_'+q],J['foot_'+q],Rz(-g*20)@XA).inverted();W['foot_'+q]=Fo
        dl=hip.inverted()@(k-A);lift[q]=math.degrees(math.atan2(-dl.y,-dl.z))   # ＋：前に上がる
        f=max(0,lift[q]*1.45+20);W['fskirt_'+q]=hip@Rx(-min(118,f));b=max(0,-lift[q]-4);W['rskirt_'+q]=hip@Rx(min(45,b*.9));W['sskirt_'+q]=hip@Ry(g*(11+5*max(0,-d)+min(24,max(0,f-20)*.34)))@Rx(-min(14,f*.18))
    W['cskirt']=hip@Rx(-(4+1.1*max(0,max(lift.values()))))
    # 右腕：銃を低く構えて、足と逆に振る
    x=-s;W['shoulder_R']=bd@R3((-8*x-3,-4,0));ua=bd@Ry(18)@Rx(-1-15*x+3*d);W['arm_R']=ua;W['fore_R']=bd@Ry(12)@Rz(-6)@Rx(-50-18*x+5*d);W['hand_R']=W['fore_R']
    # 左腕：走るときは前腕の金具を外し、取っ手だけ握って盾を前に出す
    ey=bd.to_euler('XYZ').z;yb=M.Rotation(ey*.35,3,'Z');W['shoulder_L']=bd@R3((-25,8,0))@Rz(-8);sn=(yb@V(RUNS['sn'])).normalized();up=V(RUNS['su']);up=(up-sn*up.dot(sn)).normalized()
    S0=M((V(SN).cross(V((0,0,1))),V((0,0,1)),V(SN))).transposed();Sh=M((sn.cross(up),up,sn)).transposed()@S0.inverted();W['shield']=Sh
    G=BP+yb@(V(RUNS['g'])-J['body'])+V((0,0,.03*d));A=BP+bd@(J['arm_L']-J['body']);l1=(J['arm_L']-J['fore_L']).length;l2=(J['fore_L']-J['hand_L']).length;pole=(yb@V(RUNS['el'])).normalized()
    ax=(Sh@AX_L).normalized();rel=J['shield']-J['hand_L'];r0=(rel-AX_L*rel.dot(AX_L)).normalized();H0=M((AX_L,r0,AX_L.cross(r0))).transposed();U1=V((0,-1,0))
    for _ in range(6):
        U1=(U1-ax*U1.dot(ax)).normalized();H=M((ax,U1,ax.cross(U1))).transposed()@H0.inverted();h=G-H@rel;e,h2=ik(A,h,l1,l2,pole);U1=(h2-e).normalized()
    if (h-h2).length>.02:print('盾の手がとどかない',round((h-h2).length,3))
    W['hand_L']=H;W['arm_L']=fr(A,e,pole)@fr(J['arm_L'],J['fore_L'],BY).inverted();W['fore_L']=fr(e,h2,pole)@fr(J['fore_L'],J['hand_L'],BY).inverted();a=math.degrees((W['fore_L'].inverted()@H).to_quaternion().angle);WR.append(min(a,360-a))
    return hold(W,pos,'rifle')
def FR(f,u):   # 武器の向き（横・前・上）
    f=V(f).normalized();u=V(u);u=(u-f*u.dot(f)).normalized();return M((f.cross(u),f,u)).transposed()
_g,_f,_dn=HOLD
def HANDF(k):
    """手に持ったとき（立ち姿の手に対する）武器の (原点, 向き)"""
    if k=='sword':ax=(-_dn+_f*.25).normalized();n=V((0,0,1)).cross(ax).normalized();return _g-ax*.455,FR(ax,ax.cross(n))
    return _g-_f*.77-_dn*.27,FR(_f,-_dn)
def STF(k):
    o,f,u=STOW[k];return V(o),FR(f,u)
def hold(W,pos,k):
    """武器をしまう所と手に割りふる。k＝手に持つ武器（None＝手ぶら）"""
    for n in('hopen','hgun','hsword'):W[n]=W['hand_R']
    W['smount']=W['fore_L']
    for w in('rifle','mg','sword'):
        W[w]=W[PIV[w][1]]
        if w==k:
            o,F=HANDF(w);W[w]=W['hand_R']@F@STF(w)[1].inverted();pos[w]=o-J['hand_R']
    return W,pos
def stance(P):
    """止まったポーズ。手・足の位置から関節を計算する"""
    W={};pos={};hip=R3(P['hr']);HP=V(P['hip']);W['hip']=hip;pos['hip']=HP;bd=hip@R3(P['tr']);W['body']=bd;W['head']=bd@R3(P['hd']);BP=HP+hip@(J['body']-J['hip']);lift={};XA=V((1,0,0))
    for q,g in(('R',1),('L',-1)):
        x,y,yaw=P['f'+q];Fo=Rz(-g*yaw+g*27);lo=min((Fo@v).z for v in FV[q]);t=V((x,y,-lo));A=HP+hip@(J['thigh_'+q]-J['hip']);lat=((hip@XA)*.35+(Rz(-g*yaw)@XA)*.65).normalized();k,t2=ikl(A,t,L1,L2,lat,.985)
        if (t-t2).length>.02:print('足がとどかない',q,round((t-t2).length,3))
        W['thigh_'+q]=fl(A,k,lat)@fl(J['thigh_'+q],J['shin_'+q],Rz(-g*20)@XA).inverted();W['shin_'+q]=fl(k,t2,lat)@fl(J['shin_'+q],J['foot_'+q],Rz(-g*20)@XA).inverted();W['foot_'+q]=Fo
        dl=hip.inverted()@(k-A);lift[q]=math.degrees(math.atan2(-dl.y,-dl.z));out_=math.degrees(math.atan2(-g*dl.x,-dl.z));f=max(0,lift[q]*1.16+8);W['fskirt_'+q]=hip@Rx(-min(105,f));W['rskirt_'+q]=hip@Rx(min(40,max(0,-lift[q])*.9));W['sskirt_'+q]=hip@Ry(g*max(0,min(38,out_-10)))@Rx(-min(14,f*.18))
    W['cskirt']=hip@Rx(-(2+.45*max(0,max(lift.values()))))
    # 右腕：武器の向きと、にぎる点から
    k=P['hold'];o,F=HANDF(k);H=FR(P['wd'],P['wu'])@F.inverted();W['hand_R']=H;G=BP+bd@(V(P['gp'])-J['body']);h=G-H@(_g-J['hand_R']);A=BP+bd@(J['arm_R']-J['body']);l1=(J['arm_R']-J['fore_R']).length;l2=(J['fore_R']-J['hand_R']).length;pole=bd@V(P['er']).normalized();e,h2=ik(A,h,l1,l2,pole)
    if (h-h2).length>.03:print('手がとどかない',round((h-h2).length,2))
    W['arm_R']=fr(A,e,pole)@fr(J['arm_R'],J['fore_R'],BY).inverted();W['fore_R']=fr(e,h2,pole)@fr(J['fore_R'],J['hand_R'],BY).inverted()
    a=math.degrees((W['fore_R'].inverted()@H).to_quaternion().angle);print('手首の曲がり',k,round(min(a,360-a)))
    W['shoulder_R']=bd@M.Identity(3).to_quaternion().slerp((bd.inverted()@W['arm_R']).to_quaternion(),P.get('sr',.30)).to_matrix()@Rx(P.get('srx',0))@Rz(P.get('srz',0))
    # 左腕：盾の向きから
    sn=V(P['sn']).normalized();up=V(P['su']);up=(up-sn*up.dot(sn)).normalized();S0=M((V(SN).cross(V((0,0,1))),V((0,0,1)),V(SN))).transposed();W['fore_L']=M((sn.cross(up),up,sn)).transposed()@S0.inverted();W['hand_L']=W['fore_L'];W['shield']=W['fore_L']
    A=BP+bd@(J['arm_L']-J['body']);dv=(bd@V(P['al'])).normalized();pl=(bd@V(P.get('el',(.3,1,0)))).normalized();W['arm_L']=fr(A,A+dv,pl)@fr(J['arm_L'],J['fore_L'],BY).inverted()
    W['shoulder_L']=bd@M.Identity(3).to_quaternion().slerp((bd.inverted()@W['arm_L']).to_quaternion(),P.get('sl',.30)).to_matrix()
    return hold(W,pos,k)
# hip=腰の位置 hr=(前へ倒す,右へ倒す,左へひねる) f=(左右,前後,つま先の開き) gp=にぎる点（胴の立ち姿の座標） wd=銃口・刃の向き wu=上の向き sn=盾の表の向き al=左の上腕の向き
POSE={
 'ready':dict(hold='rifle',hip=(0,0,3.20),hr=(2,0,-10),tr=(2,0,-3),hd=(-3,0,11),fR=(-1.02,.30,32),fL=(.98,-.36,20),gp=(-1.00,-.98,3.78),wd=(.20,-1,-.52),wu=(-.45,-.2,1),er=(-.7,.5,-1),sn=(.62,-1,.05),su=(.05,-.05,1),al=(.62,-.45,-.80)),
 'rifle':dict(hold='rifle',hip=(0,-.02,3.06),hr=(4,0,-24),tr=(3,0,-8),hd=(-5,0,30),fR=(-1.05,.62,42),fL=(.80,-.72,8),gp=(-.86,-1.16,4.42),wd=(.03,-1,-.02),wu=(-.24,0,1),er=(-.25,-.1,-1),sn=(.42,-1,.05),su=(.05,-.05,1),al=(.62,-.62,-.55)),
 'mg':dict(hold='mg',hip=(0,.04,2.78),hr=(9,0,-16),tr=(9,0,-8),hd=(-14,0,22),fR=(-1.22,.62,36),fL=(1.02,-.78,12),gp=(-1.05,-1.15,4.08),wd=(.06,-1,-.22),wu=(-1,0,.8),er=(.1,.6,-1),sn=(.62,-1,.05),su=(.10,-.08,1),al=(.75,-.52,-.55)),
 'sword':dict(hold='sword',sr=.06,srx=6,srz=-8,hip=(0,.02,2.86),hr=(7,0,20),tr=(5,0,14),hd=(-8,0,-26),fR=(-.86,-.80,12),fL=(1.12,.58,38),gp=(-1.30,-.62,3.95),wd=(.18,-.72,.80),wu=(.1,.8,.6),er=(-1,.30,-.75),sn=(.75,-1,.05),su=(.0,-.10,1),al=(.60,-.60,-.60)),
}
POSE['ready1']=dict(POSE['ready'],hip=(0,.004,3.182),tr=(3.4,0,-3),hd=(-4,0,11))
def rest():
    W={n:M.Identity(3) for n in PIV};return W,{'hip':J['hip'].copy()}
def world(W,pos):
    """各部位の (回転, 位置)"""
    out={}
    def go(n):
        if n in out:return out[n]
        p=PIV[n][1]
        if p is None:out[n]=(W[n],pos['hip'])
        else:
            
            if n in pos and n!='hip':a,b=go('hand_R');out[n]=(W[n],b+a@pos[n])
            else:a,b=go(p);out[n]=(W[n],b+a@(J[n]-J[p]))
        return out[n]
    for n in PIV:go(n)
    return out
if __name__=='__main__':
    N=48;O={'n':N,'time':.84,'step':ST,'dist':[round(dist(2*i/N),4) for i in range(N+1)],'hip':[],'q':{n:[] for n in PIV}}
    for i in range(N):
        W,pos=pose(2*i/N);h=pos['hip'];O['hip']+=[round(h.x,4),round(h.z,4),round(-h.y,4)]
        for n,(p,a) in PIV.items():
            q=((W[a].inverted() if a else M.Identity(3))@W[n]).to_quaternion();O['q'][n]+=[round(q.x,4),round(q.z,4),round(-q.y,4),round(q.w,4)]
    Q=lambda m:(lambda q:[round(q.x,4),round(q.z,4),round(-q.y,4),round(q.w,4)])(m.to_quaternion())
    LOC=lambda W:{n:Q((W[a].inverted() if a else M.Identity(3))@W[n]) for n,(p,a) in PIV.items() if n not in('rifle','mg','sword')}
    O['hold']='rifle';O['slot']={};O['pose']={}
    for k in('rifle','mg','sword'):
        o,F=HANDF(k);p=o-J['hand_R'];O['slot'][k]=[round(p.x,4),round(p.z,4),round(-p.y,4)]+Q(F@STF(k)[1].inverted());del O['q'][k]
    for k,P in POSE.items():
        W,p=stance(P);h=p['hip'];O['pose'][k]=dict(hip=[round(h.x,4),round(h.z,4),round(-h.y,4)],q=LOC(W))
    for n,q in O['q'].items():   # 符号をそろえる
        for i in range(4,len(q),4):
            if sum(q[i+k]*q[i-4+k] for k in range(4))<0:
                for k in range(4):q[i+k]=-q[i+k]
    json.dump(O,open(sys.argv[1],'w'),separators=(',',':'))
    print('左手首の曲がり',round(max(WR)));print('とどかない足',max(e[0] for q in lg.values() for e in q),'高さ',[e[1] for e in lg['R']][::3])
