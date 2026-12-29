"""銃の置き場所と、銃を構える姿勢。どちらも、基本の形からの動き（4x4の行列）で持つ"""
from lib import *
import weapon as WP,legs as LG
from body import Q as _q
MT={'rest':{},'aim':{}};PIV={}
T_=M.Translation
def rot(ax,deg,c):return T_(c)@M.Rotation(math.radians(deg),4,ax)@T_(-V(c))
def fr(x,y):   # X,Y から正しい向きの行列（列が X,Y,Z）
    x=V(x).normalized();y=V(y);y=(y-x*y.dot(x)).normalized();z=x.cross(y);return M((x,y,z)).transposed()
G0=fr(WP.GX,WP.GY)
def gunat(x,y,at,px):
    """銃口の向き x・上の向き y・銃の座標 px が at に来る"""
    R=(fr(x,y)@G0.inverted()).to_4x4();return T_(at)@R@T_(-WP.GP(*px))
def mini(a,b):return V(a).normalized().rotation_difference(V(b).normalized()).to_matrix().to_4x4()
def setup(pv):
    P={k:V(v) for k,v in pv.items() if k[0]!='U'}
    PIV.update({'hip':(V(LG.HP),None)});PIV['hip'][0].x=0;PIV['hip'][0].y=0
    PIV['body']=(Q(0,528,352),'hip');PIV['head']=(Q(0,530,212),'body');PIV['pack']=(Q(0,470,266),'body');PIV['sk_B']=(Q(0,478,378),'hip');PIV['sk_F']=(Q(0,582,376),'hip');PIV['cl_B']=(Q(0,480,378),'hip')
    m=lambda v,s:V((v.x*(1 if s=='R' else -1),v.y,v.z))
    for s in 'RL':
        g=-1 if s=='R' else 1;PIV['ss_'+s]=(Q(g*66,526,366),'hip');PIV['pad_'+s]=(P['pad_'+s],'body');PIV['lam_'+s]=(P['lam_'+s],'body');PIV['arm_'+s]=(P['arm_'+s],'body');PIV['fore_'+s]=(P['fore_'+s],'arm_'+s);PIV['hand_'+s]=(P['hand_'+s],'fore_'+s)
        PIV['thigh_'+s]=(m(LG.HP,s),'hip');PIV['shin_'+s]=(m(LG.KN,s),'thigh_'+s);PIV['foot_'+s]=(m(LG.AN,s),'shin_'+s)
    PIV['sword']=(P['sword'],'hand_R');PIV['shield']=(P['shield'],'fore_L');PIV['shgrip']=(P['shield'],'shield');PIV['gun']=(V(WP.GO),'pack')
    PIV['hand_R2']=(P['hand_R2'],'gun');PIV['hand_L2']=(P['hand_L2'],'gun')
    I=M.Identity(4);rest={k:I.copy() for k in PIV}
    # しまう所：背中に斜め。銃口は機体の右上、床尾は左下（全身の資料の背面）
    ma,mb=Q(-82,433,112),Q(45,416,447);la,lb=WP.GP(140,105),WP.GP(1190,188);bk=V((0,1,0))
    R=(fr(ma-mb,bk)@fr(la-lb,WP.GZ).inverted()).to_4x4();rest['gun']=T_((ma+mb)/2)@R@T_(-(la+lb)/2)
    rest['hand_R2']=rest['hand_L2']=rest['gun']
    MT['rest']=rest;aim(P,rest,pv)
PL=(.45,-.95,-.1);YAW=-52;PIT=3;GU=-90;GXp=547;GYp=342;PR=(-1.65,.14,-.06);GD=.035
def ik(S,E,Wp,T,pole):
    """肩 S から T へ手首を届かせる。戻り値＝上腕と前腕の行列"""
    a=(E-S).length;b=(Wp-E).length;d=T-S;L=d.length;print('届く距離 %.2f / %.2f'%(L,a+b));L=min(L,(a+b)*.998);d=d.normalized();c=(a*a-b*b+L*L)/(2*L);h=math.sqrt(max(0,a*a-c*c));p=V(pole);p=(p-d*p.dot(d)).normalized();return S+d*c+p*h,S+d*L
def aim(P,rest,pv):
    A={k:v.copy() for k,v in rest.items()};c=PIV['body'][0];B=rot('Z',YAW,c)
    for k in('body','pack','pad_R','pad_L'):A[k]=B.copy()
    A['head']=rot('Z',-4,PIV['head'][0])
    # 銃：右わきの下に床尾をはさむ。前へまっすぐ、ほんの少し上向き
    x=V((GD,-1,math.sin(math.radians(PIT))));g=gunat(x,(0,0,1),Q(GU,GXp,GYp),(937,142,2));A['gun']=g
    for k in('hand_R2','hand_L2'):A[k]=g.copy()
    for s,pole in(('R',PR),('L',PL)):
        S,E,W=[P[k+s] for k in('arm_','fore_','hand_')];u=(g.to_3x3()@V(pv['U_'+s+'2'])).normalized();o=g@V(P['hand_'+s+'2']);T=o-u*.035;S1=B@S
        e1,w1=ik(S,E,W,T,pole) if 0 else ik(S1,E,W,T,pole) if 0 else ik_(S1,(E-S).length,(W-E).length,T,pole)
        A['arm_'+s]=T_(S1)@mini(B.to_3x3()@(E-S),e1-S1)@B.to_3x3().to_4x4()@T_(-S)   # 肩の板のかたむき用
        hq=B.to_3x3().to_quaternion().slerp(A['arm_'+s].to_3x3().to_quaternion(),.42);A['lam_'+s]=T_(S1)@hq.to_matrix().to_4x4()@T_(-S);hq=B.to_3x3().to_quaternion().slerp(A['arm_'+s].to_3x3().to_quaternion(),.22);A['pad_'+s]=T_(S1)@hq.to_matrix().to_4x4()@T_(-S)
        # 腕の「ひじの軸」を、曲がる面にそろえる（ひじの円盤とひじ当てが横を向かないように）
        import arms as AR_;MX=M.Diagonal((-1,1,1)) if s=='L' else M.Identity(3);rf=lambda d,f:MX@AR_.rb(MX@V(d),MX@V(f)).to_3x3()@MX
        r0=lambda D,F:MX@AR_.rb(D[s],F[s]).to_3x3()@MX;ua,fa=(e1-S1).normalized(),(w1-e1).normalized()
        fit=lambda R,v,to:mini(R@v,to)@R.to_4x4()                     # 最後に、手首・ひじの位置へぴったり向ける
        A['arm_'+s]=T_(S1)@fit(rf(ua,fa)@r0(AR_.DU,AR_.FU).inverted(),E-S,ua)@T_(-S);R1=fit(rf(fa,-ua)@r0(AR_.DF,AR_.FF).inverted(),W-E,fa);A['fore_'+s]=T_(e1)@R1@T_(-E);A['hand_'+s]=A['fore_'+s].copy()
    # 盾は背中、斧槍は横の地面に立てる
    A['shield']=A['shgrip']=SHB(P,B);A['sword']=T_(Q(-196,588,0)-V((P['sword'].x,P['sword'].y,Q(0,0,0).z)));MT['aim']=A
TW=[0,0];RE=[]
def ik_(S,a,b,T,pole):
    d=T-S;L=d.length;RE.append(L/(a+b));L=min(L,(a+b)*.998);d=d.normalized();c=(a*a-b*b+L*L)/(2*L);h=math.sqrt(max(0,a*a-c*c));p=V(pole);p=(p-d*p.dot(d)).normalized();return S+d*c+p*h,S+d*L
def SHB(P,B):
    n=V((0,1,.02)).normalized();import arms
    f0=arms.SHF;R0=fr(f0[1],f0[2]);R1=fr((0,0,-1),(-1,0,0));   # 盾：下の向き・前の向き
    z0=R0.col[2];z1=n
    if z0.dot(f0[3])*V((0,0,-1)).cross(V((-1,0,0))).dot(n)<0:R1=fr((0,0,-1),(1,0,0))
    return B@T_(Q(0,414,282))@(R1@R0.inverted()).to_4x4()@T_(-f0[0])
def bracket():
    """背中の箱のまん中から出て、銃の機関部のすぐ前をはさむ金具。左右のタンクには触れない"""
    BONE[0]='pack';m=MT['rest']['gun'];g=lambda x,y,z:m@WP.GP(x,y,z);zs=1 if (g(600,120,10)-g(600,120,-10)).y<0 else -1;x=700
    hull([g(x+a,y,zs*z) for a in(-7,7) for y in(90,148) for z in(27,33)],'met',bev=.008)
    for y0,y1 in((77,84.5),(156,163.5)):hull([g(x+a,y,zs*z) for a in(-6,6) for y in(y0,y1) for z in(-13,33)],'met',bev=.007)
    c=g(x,119,zs*31);hull([c+V((a*FS,0,b*FS)) for a in(-5,5) for b in(-5,5)]+[V(((c.x/FS+a)*FS,Q(0,449,0).y,c.z+b*FS)) for a in(-7,7) for b in(-7,7)],'met2',bev=.008)
    for y,d in((77,-1),(163.5,1)):dome_(g(x,y,zs*8),g(x,y+d*5,0)-g(x,y,0),.016)
def apply(st):
    for p in PARTS:
        b=p['bone'];p.data.transform(MT[st][b])
        p.hide_render=b in(('hand_R2','hand_L2') if st=='rest' else('hand_R','hand_L','shgrip'))
def local(st,k):
    """部品の入れ子での位置と向き"""
    p,par=PIV[k];w=MT[st][k]@T_(p)
    if par:w=(MT[st][par]@T_(PIV[par][0])).inverted()@w
    return w
