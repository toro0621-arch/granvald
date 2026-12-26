"""動きの点検：部品どうしのぶつかり（立ち姿より増えた分）と、急に跳ぶ所"""
import sys
from krun import *
PR=[(a+q,b+w) for a,b in(('shin_','shin_'),('foot_','shin_'),('foot_','foot_'),('thigh_','thigh_')) for q,w in(('R','L'),('L','R'))]+[(k+q,t+q) for q in 'RL' for k in('fskirt_','sskirt_','rskirt_') for t in('thigh_','shin_')]+[('cskirt','thigh_R'),('cskirt','thigh_L'),('cskirt','fskirt_R')]+[('rifle',b) for b in('thigh_R','shin_R','foot_R','sskirt_R','fskirt_R','fore_R','body')]+[('fore_R','sskirt_R'),('fore_R','fskirt_R'),('hand_R','sskirt_R'),('hand_R','thigh_R'),('fore_L','sskirt_L'),('hand_L','sskirt_L'),('hand_L','fskirt_L'),('hand_L','thigh_L'),('fore_R','arm_R'),('fore_L','arm_L'),('shoulder_R','body'),('shoulder_L','body'),('shoulder_R','arm_R'),('head','body'),('pack','shoulder_L'),('mnt','shoulder_R'),('cannon','head'),('cannon','shoulder_R')]+[('shield',b) for b in('body','shoulder_L','arm_L','hip','sskirt_L','fskirt_L','rskirt_L','thigh_L','shin_L','foot_L')]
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
        for n in('shin_R','foot_R','hand_R','cskirt'):
            d=(X[n][1]-pv[n][1]).length*4;a=math.degrees(X[n][0].to_quaternion().rotation_difference(pv[n][0].to_quaternion()).angle);a=min(a,360-a)*4
            if d>.45 or a>30:print('跳び',round(2*i/192,2),n,round(d,2),round(a))
    pv=X
