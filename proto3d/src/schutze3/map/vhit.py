"""動きの点検：部品どうしのぶつかり（立ち姿より増えた分）と、急に跳ぶ所"""
import sys
from vrun import *
import itertools
SK=[{'body','head'},{'body','hip'},{'body','pack'},{'arm_L','body'},{'arm_R','body'},{'arm_L','fore_L'},{'arm_R','fore_R'},{'fore_L','hand_L'},{'fore_R','hand_R'},{'fore_L','shield'},{'hand_L','shield'},{'hand_R','sword'},{'foot_L','shin_L'},{'foot_R','shin_R'},{'shin_L','thigh_L'},{'shin_R','thigh_R'},{'hip','sk_F'},{'hip','sk_B'},{'hip','sk_L'},{'hip','sk_R'},{'hip','ss_L'},{'hip','ss_R'},{'hip','cl_L'},{'hip','cl_R'},{'hip','thigh_L'},{'hip','thigh_R'}]
SK+=[{'body','pad_L'},{'body','pad_R'},{'arm_L','pad_L'},{'arm_R','pad_R'},{'flap','pad_L'},{'body','scarf'},{'head','scarf'},{'flap','scarf'},{'cape','scarf'},{'cape','flap'},{'cape','body'},{'cape','pack'},{'pack','gun'},{'body','buckle'},{'buckle','scarf'},{'hip','ban_F'},{'hip','ban_B'},{'sk_F','ban_F'},{'sk_B','ban_B'},{'hip','hol_L'},{'hip','hol_R'},{'arm_L','flap'},{'body','flap'}]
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
