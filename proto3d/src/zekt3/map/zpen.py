"""斧の柄が体に入っていないかを測る：python3 zpen.py 名前の正規表現   （zbattle.py の形をそのまま使う）"""
import sys,re,os,io,contextlib
_a=sys.argv[1:]
src=open('/home/claude/z/zm/zbattle.py').read();src=src[:src.index('\nO={};')];sys.argv=['x','/tmp/o.json'];exec(src);sys.argv=['x']+_a
from mathutils.bvhtree import BVHTree
GEO_=pickle.load(open(CA,'rb'))[1];PARTS_=[k for k in GEO_ if k not in('axe','rifle') and not k.startswith('foot')]
AV=[V(v) for v in GEO_['axe'][0]];SB=min(v.z for v in AV)+J['axe'].z;ST=max(v.z for v in AV)+J['axe'].z
TREE={k:BVHTree.FromPolygons([V(v) for v in GEO_[k][0]],[tuple(int(i) for i in f) for f in GEO_[k][1]]) for k in PARTS_}
DIRS=[V((.3,.2,.93)).normalized(),V((-.8,.5,.33)).normalized(),V((.1,-.97,.2)).normalized()]
def inside(t,q):
    c=0
    for d in DIRS:
        n=0;o=q.copy()
        for _ in range(40):
            h=t.ray_cast(o,d)
            if h[0] is None:break
            n+=1;o=h[0]+d*1e-4
        c+=n&1
    return c>=2
def skel(W,pos):
    o={}
    def go(k):
        if k not in o:
            a=PIV[k][1]
            if a is None:o[k]=(W[k],pos['hip'])
            else:R,b=go(a);o[k]=(W[k],b+R@(J[k]-J[a]))
        return o[k]
    for k in PIV:
        if k not in W and k not in('axe','rifle'):W[k]=W.get('arm_L',M.Identity(3))
    for k in PIV:
        if k not in('axe','rifle'):go(k)
    return o
RS=.075      # 柄の半径
SKIP=('hand_R','hand_L','hand_L2','fore_L','elb_L')
def pen(p,detail=False):
    """(めりこみの合計, 部位ごとの深さ, W, axe)。柄（刃より下）に沿って点をとり、部位ごとの形の中に入った深さを足す"""
    MISS.clear();W,pos,rf,axe=solve(p);o=skel(W,pos);dz=axe[0]@V((0,0,1));tot=0;D={};gr,gl=p.get('gr',3.9),p.get('gl',2.35)
    n=34;S_=[SB+(ST-1.15-SB)*i/n for i in range(n+1)]
    for k in PARTS_:
        if k in SKIP or k not in o:continue
        R,b=o[k];Ri=R.inverted();t=TREE[k];m=0
        for s in S_:
            if k=='fore_R' and abs(s-gr)<.45 or k=='fore_L2' and abs(s-gl)<.45:continue
            q=Ri@(axe[1]+dz*(s-J['axe'].z)-b);h=t.find_nearest(q,2.0)
            if h[0] is None:continue
            d=h[3]
            if inside(t,q):v=d+RS
            else:v=max(0,RS-d)
            m=max(m,v);tot+=v
        if m>.02:D[k]=round(m,2)
    return tot,D,W,axe,[tuple(x) for x in MISS],o
if __name__=='__main__':
    for n in FIG:
        if re.fullmatch(_a[0],n):
            t,D,*_,ms,o=pen(FIG[n]['p']);print(n,round(t,2),D,ms)
