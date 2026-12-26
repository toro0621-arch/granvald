"""動きの点検：部品どうしのぶつかり（立ち姿より増えた分）と、急に跳ぶ所"""
import sys
from grun import *
PR=[(a+q,b+w) for a,b in(('shin_','shin_'),('foot_','shin_'),('foot_','foot_'),('thigh_','thigh_')) for q,w in(('R','L'),('L','R'))]+[(a,b) for a in('hammer','hand_R','fore_R') for b in('thigh_R','shin_R','foot_R','hip','ss_R','sf_R','sb_R','body')]+[(a,b) for a in('hand_L','fore_L') for b in('thigh_L','shin_L','hip','ss_L','sf_L','sb_L','body')]+[(a+q,b+q) for a in('sf_','ss_','sb_') for b in('thigh_','shin_') for q in'RL']+[('sf_R','ss_R'),('sb_R','ss_R'),('arm_L','mt1')]+[('fore_R','arm_R'),('fore_L','arm_L'),('body','hip'),('body','thigh_R'),('body','thigh_L'),('pack','thigh_R'),('pack','thigh_L'),('hip','thigh_R')]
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
        for n in('shin_R','foot_R','fore_R','body'):
            d=(X[n][1]-pv[n][1]).length*4;a=math.degrees(X[n][0].to_quaternion().rotation_difference(pv[n][0].to_quaternion()).angle);a=min(a,360-a)*4
            if d>.45 or a>30:print('跳び',round(2*i/192,2),n,round(d,2),round(a))
    pv=X
