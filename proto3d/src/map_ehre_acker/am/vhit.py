"""動きの点検：部品どうしのぶつかり（立ち姿より増えた分）と、急に跳ぶ所"""
import sys
from vrun import *
import itertools
SK=[{'body','hip'},{'arm_L','body'},{'arm_R','body'},{'arm_L','fore_L'},{'arm_R','fore_R'},{'fore_L','hand_L'},{'fore_R','hand_R'},{'fore_R','gun'},{'hand_R','gun'},{'foot_L','shin_L'},{'foot_R','shin_R'},{'shin_L','thigh_L'},{'shin_R','thigh_R'},{'hip','cl_F'},{'body','cano'},{'body','crate'},{'body','pilot'},{'hip','thigh_L'},{'hip','thigh_R'},{'hand_L','cw_A_L'},{'hand_L','cw_B_L'},{'hand_L','cw_T_L'}]+[{a,b} for a in PIV for b in PIV if a!=b and (a=='pilot' or a[:2]=='p_') and (b=='pilot' or b=='body' or b[:2]=='p_')]
PR=[(a,b) for a,b in itertools.combinations(sorted(PIV),2) if {a,b} not in SK]
PR=[p for p in PR if p[0] in PIV and p[1] in PIV]
def test(W,p):
    X=world(W,p);T={}
    def tr(n):
        if n not in T:R,o=X[n];T[n]=BVHTree.FromPolygons([R@V(v)+o for v in GEO[n][0]],GEO[n][1])
        return T[n]
    return {k:len(tr(k[0]).overlap(tr(k[1]))) for k in PR}
b=test(*rest());H={}
for i in range(12):
    for k,v in test(*pose(2*i/12)).items():
        if v-b[k]>12:H.setdefault(k,[]).append((i,v-b[k]))
for k,v in test(*stance()).items():
    if v-b[k]>12:H.setdefault(k,[]).append(('stand',v-b[k]))
for k,v in H.items():print(*k,v)
pv=None
for i in range(193):
    W,p=pose(2*i/192);X=world(W,p)
    if pv:
        for n in PIV:
            d=(X[n][1]-pv[n][1]).length*4;a=math.degrees(X[n][0].to_quaternion().rotation_difference(pv[n][0].to_quaternion()).angle);a=min(a,360-a)*4
            if d>.45 or a>30:print('跳び',round(2*i/192,2),n,round(d,2),round(a))
    pv=X
