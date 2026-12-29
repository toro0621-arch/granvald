"""姿勢：立ち（rest）・銃を構える（aim）・刀を抜く（draw）。どれも基本の形からの動き（4x4の行列）"""
from lib import *
import weapon as WP,legs as LG
MT={};PIV={}
T_=M.Translation
def rot(ax,deg,c):return T_(c)@M.Rotation(math.radians(deg),4,ax)@T_(-V(c))
def fr(x,y):
    x=V(x).normalized();y=V(y);y=(y-x*y.dot(x)).normalized();return M((x,y,x.cross(y))).transposed()
def mini(a,b):return V(a).normalized().rotation_difference(V(b).normalized()).to_matrix().to_4x4()
def setup(pv):
    global P
    P={k:V(v) for k,v in pv.items() if k[0] not in 'UGB'}
    m=lambda v,s:V((v.x*(1 if s=='R' else -1),v.y,v.z))
    PIV['hip']=(Q(0,0,LG.HP.z*0+411),None);PIV['body']=(Q(0,0,372),'hip');PIV['head']=(Q(0,3,293),'body');PIV['pack']=(Q(0,-20,320),'body');PIV['sk_F']=(Q(0,36,384),'hip');PIV['sk_B']=(Q(0,-34,384),'hip')
    for s in 'RL':
        g=-1 if s=='R' else 1;PIV['sf_'+s]=(Q(g*20,30,384),'hip');PIV['sb_'+s]=(Q(g*20,-26,384),'hip');PIV['ss_'+s]=(Q(g*31,0,384),'hip');PIV['pad_'+s]=(P['pad_'+s],'body');PIV['arm_'+s]=(P['arm_'+s],'body');PIV['fore_'+s]=(P['fore_'+s],'arm_'+s);PIV['hand_'+s]=(P['handO_'+s],'fore_'+s)
        PIV['thigh_'+s]=(m(LG.HP,s),'hip');PIV['shin_'+s]=(m(LG.KN,s),'thigh_'+s);PIV['foot_'+s]=(m(LG.AN,s),'shin_'+s)
    PIV['gun']=(P['gun'],'hand_R');PIV['shield']=(P['shield'],'fore_L');PIV['saya']=(WP.SP(338,0,0),'ss_L');PIV['sword']=(WP.SP(402,0,0),'saya');PIV['hand_R2']=(P['hand_R2'],'sword');PIV['hand_L2']=(P['hand_L2'],'gun')
    I=M.Identity(4);MT['rest']={k:I.copy() for k in PIV};aim(pv);draw(pv)
def ik_(S,a,b,T,pole):
    d=T-S;L=d.length;REACH.append(round(L/(a+b),3));L=min(L,(a+b)*.995);d=d.normalized();c=(a*a-b*b+L*L)/(2*L);h=math.sqrt(max(0,a*a-c*c));p=V(pole);p=(p-d*p.dot(d)).normalized();return S+d*c+p*h,S+d*L
REACH=[]
def arm(A,B,s,T,pole,roll=0):
    """手首を T へ。ひじは pole のほうへ曲げる"""
    import arms as AR
    S,E,W=[P[k+s] for k in('arm_','fore_','hand_')];S1=B@S;e1,w1=ik_(S1,(E-S).length,(W-E).length,T,pole)
    MX=M.Diagonal((-1,1,1)) if s=='L' else M.Identity(3);rf=lambda d,f:MX@AR.rb(MX@V(d),MX@V(f)).to_3x3()@MX;r0=lambda D_,F_:MX@AR.rb(D_[s],F_[s]).to_3x3()@MX;ua,fa=(e1-S1).normalized(),(w1-e1).normalized()
    fit=lambda R,v,to:mini(R@v,to)@R.to_4x4()
    A['arm_'+s]=T_(S1)@fit(rf(ua,fa)@r0(AR.DU,AR.FU).inverted(),E-S,ua)@T_(-S);R1=fit(rf(fa,-ua)@r0(AR.DF,AR.FF).inverted(),W-E,fa)
    if roll:R1=M.Rotation(math.radians(roll),4,fa)@R1
    A['fore_'+s]=T_(e1)@R1@T_(-E);A['hand_'+s]=A['fore_'+s].copy();hq=B.to_3x3().to_quaternion().slerp(A['arm_'+s].to_3x3().to_quaternion(),.30);A['pad_'+s]=T_(S1)@hq.to_matrix().to_4x4()@T_(-S);return e1,w1
AY=-40;GU,GF,GY_=-50,53,348;GD=(.16,-1,.035);PR,PL=(-1,.5,-.35),(.75,-.35,-.8);RL=0
def base(yaw,head):
    A={k:v.copy() for k,v in MT['rest'].items()};B=rot('Z',yaw,PIV['body'][0])
    for k in('body','pack','pad_R','pad_L'):A[k]=B.copy()
    A['head']=B@rot('Z',head-yaw,PIV['head'][0]);return A,B
WG=.045
def aim(pv):
    A,B=base(AY,-3);g=T_(Q(GU,GF,GY_))@(fr(GD,(0,0,1))@fr(pv['GX'],pv['GY']).inverted()).to_4x4()@T_(-P['gun']);A['gun']=g
    for s,k,pole in(('R','handO_R',PR),('L','hand_L2',PL)):
        u=(g.to_3x3()@V(pv['U_R' if s=='R' else 'U_L2'])).normalized();o=g@P[k];arm(A,B,s,o-u*WG,pole,RL if s=='L' else 0)
    A['hand_R']=g.copy();A['hand_L2']=g.copy();A['shield']=A['fore_L'].copy();MT['aim']=A
SU,SF,SY=-72,104,318;SD=(.34,-.80,.62);SB=(-1,-.2,.15);DR,DL=(-1,.2,-.6),(.9,.3,-.5);LT_=(44,76,352)
def draw(pv):
    A,B=base(22,3)
    # 刀：手の場所・刃先の向き・刃の向き
    x0,y0=WP.S_['X'],-WP.S_['Y'];ax=(WP.SP(400,0)-WP.SP(440,0)).normalized();ed=V((.35,-.62,-.75));R=fr(SD,ed)@fr(ax,y0).inverted();g=T_(Q(SU,SF,SY))@R.to_4x4()@T_(-WP.SP(402,0,0));A['sword']=g;A['hand_R2']=g.copy()
    u=(g.to_3x3()@V(pv['U_R2'])).normalized();o=g@P['hand_R2'];arm(A,B,'R',o-u*WG,DR);arm(A,B,'L',Q(*LT_),DL);A['shield']=A['fore_L'].copy();A['gun']=A['hand_R'].copy();A['hand_L2']=A['gun'].copy();MT['draw']=A
HIDE={'rest':('hand_R2','hand_L2'),'aim':('hand_R2','hand_L'),'draw':('hand_R','hand_L2','gun')}
def apply(st):
    for p in PARTS:
        b=p['bone'];p.data.transform(MT[st][b]);p.hide_render=b in HIDE[st]
def local(st,k):
    p,par=PIV[k];w=MT[st][k]@T_(p)
    if par:w=(MT[st][par]@T_(PIV[par][0])).inverted()@w
    return w
