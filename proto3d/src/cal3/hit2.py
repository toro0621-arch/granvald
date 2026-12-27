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
PAIR+=[('shoulder_R','rifle'),('shoulder_R','head'),('shoulder_L','head'),('shoulder_L','rifle')];base=test(*hold(*rest(),None));H={}
for i in range(12):
    for k,v in test(*pose(2*i/12)).items():
        if v>base[k]*1.5+8:H.setdefault(k,{})[i]=v
for n in POSE:
    for k,v in test(*stance(POSE[n])).items():
        if v>base[k]*1.5+8:H.setdefault(k,{})[n]=v
print('BASE',{'-'.join(k):v for k,v in base.items() if v})
for k,v in H.items():print('HIT',k,v)
