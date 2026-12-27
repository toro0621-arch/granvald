import sys;sys.argv=['x']
from run import *
for o in PARTS:
    if o['bone']=='hgun':o['bone']='hand_R'
PARTS[:]=[o for o in PARTS if o['bone'] not in('hopen','hsword')]
G={}
for o in PARTS:
    g=G.setdefault(o['bone'],[[],[]]);b=len(g[0]);g[0]+=[v.co-J[o['bone']] for v in o.data.vertices];g[1]+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
PAIR=[(a,b) for a in('shield','rifle','sword','mg','shoulder_R','shoulder_L') for b in('thigh_R','thigh_L','shin_R','shin_L','foot_R','foot_L','head','fskirt_R','fskirt_L','sskirt_R','sskirt_L','rskirt_R','rskirt_L','cskirt','arm_L','arm_R','body','hip')]+[('cskirt','thigh_R'),('cskirt','thigh_L'),('cskirt','fskirt_R'),('cskirt','fskirt_L'),('shield','rifle'),('sword','fore_L'),('sword','hand_L'),('sword','shield'),('mg','fore_R'),('shin_R','shin_L'),('foot_R','shin_L'),('foot_L','shin_R'),('foot_R','foot_L'),('thigh_R','thigh_L')]+[(k+q,t+q) for q in'RL' for k in('fskirt_','sskirt_','rskirt_') for t in('thigh_','shin_')]+[('fore_R','sskirt_R'),('hand_R','sskirt_R'),('hand_R','thigh_R'),('fore_R','body'),('shin_R','rskirt_R'),('foot_R','rskirt_R'),('foot_R','thigh_R'),('fore_R','shoulder_R')]
def test(W,pos):
    X=world(W,pos);T={}
    def tr(n):
        if n not in T:R,p=X[n];T[n]=BVHTree.FromPolygons([R@v+p for v in G[n][0]],G[n][1])
        return T[n]
    return {pr:len(tr(pr[0]).overlap(tr(pr[1]))) for pr in dict.fromkeys(PAIR)}
PAIR+=[('head','body'),('head','shoulder_R'),('head','shoulder_L'),('head','arm_L')];EX=[(a,b) for a in('rifle','mg','sword') for b in('hand_L','fore_L','fore_R','hand_R','shoulder_L','shoulder_R','shield','rifle','mg')if a!=b]+[('shield','body'),('shield','arm_L'),('shield','shoulder_L')]
PAIR+=[p for p in EX if p not in PAIR and p[::-1] not in PAIR]
PAIR+=[('shoulder_R','rifle'),('shoulder_R','head'),('shoulder_L','head'),('shoulder_L','rifle')];
import numpy as np
from mathutils import Vector as V
# 腕の装甲が、肩アーマーの外の面より外へ出ている量（外向きの面までの距離）
def out(W,pos,q):
    X=world(W,pos);R,p=X['shoulder_'+q];T=BVHTree.FromPolygons([R@v+p for v in G['shoulder_'+q][0]],G['shoulder_'+q][1]);R2,p2=X['arm_'+q];c=R@V(((-.86 if q=='R' else .86),0,4.86))-R@J['shoulder_'+q]+p;n=0;m=0
    for v in G['arm_'+q][0]:
        w=R2@v+p2;l=R.inverted()@(w-c);d=(w-c);L=d.length
        if l.z<-.05:continue
        h=T.ray_cast(c,d.normalized())
        far=None;o=c.copy()
        for _ in range(12):
            h=T.ray_cast(o,d.normalized())
            if h[0] is None:break
            far=(h[0]-c).length;o=h[0]+d.normalized()*1e-4
        if far and L>far+.003:n+=1;m=max(m,L-far)
    return n,round(m,3)
for i in range(0,12,2):print('run',i,out(*pose(2*i/12),'L'),out(*pose(2*i/12),'R'))
for n in POSE:print(n,out(*stance(POSE[n]),'L'),out(*stance(POSE[n]),'R'))
