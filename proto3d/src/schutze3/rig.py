"""関節の位置（回す中心と、つながる先）"""
from lib import *
def PIV():
    import legs as LG,arms as AR
    P={k:V(v) for k,v in AR.PV.items()};m=lambda v,s:V((v.x*(1 if s=='R' else -1),v.y,v.z));hp=V(LG.HP);hp.x=0;hp.y=0
    R={'hip':(hp,None),'body':(Q(0,525,342),'hip'),'head':(Q(0,533,192),'body'),'pack':(Q(0,455,240),'body'),'gun':(Q(-36,427,240),'pack'),'buckle':(Q(0,580,200),'body'),'scarf':(Q(0,535,200),'body'),'cape':(Q(30,455,196),'body'),'sk_F':(Q(0,585,362),'hip'),'sk_B':(Q(0,480,358),'hip'),'ban_F':(Q(0,600,362),'hip'),'ban_B':(Q(0,470,368),'hip')}
    for s in 'RL':
        g=-1 if s=='R' else 1;R['pad_'+s]=(P['pad_'+s],'body');R['arm_'+s]=(P['arm_'+s],'body');R['fore_'+s]=(P['fore_'+s],'arm_'+s);R['hand_'+s]=(P['hand_'+s],'fore_'+s)
        R['thigh_'+s]=(m(LG.HP,s),'hip');R['shin_'+s]=(m(LG.KN,s),'thigh_'+s);R['foot_'+s]=(m(LG.AN,s),'shin_'+s)
        R['sk_'+s]=(Q(g*48,590,356),'hip');R['ss_'+s]=(Q(g*68,520,355),'hip');R['cl_'+s]=(Q(g*47,480,356),'hip');R['hol_'+s]=(Q(g*70,520,340),'hip')
    R['flap']=(P['pad_L'],'pad_L');return R
