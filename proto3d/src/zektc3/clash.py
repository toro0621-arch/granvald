from model import *
build()
def big(b,f=None):
    vs=[];fs=[]
    for o in PARTS:
        if o['bone']!=b:continue
        k=len(vs);vs+=[(f@v.co) if f else v.co.copy() for v in o.data.vertices];fs+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(vs,fs)
bs=sorted({o['bone'] for o in PARTS});T={b:big(b) for b in bs};print(bs)
for a in('cannon','mnt','shield','rifle','arm_L','fore_L','hand_L'):
    for b in bs:
        if a!=b:
            o=T[a].overlap(T[b])
            if o:print('rest',a,b,len(o))
for an in(8,16):
    f=M.Translation(GE.PV)@M.Rotation(math.radians(an),4,'X')@M.Translation(-GE.PV);c=big('cannon',f)
    for b in bs:
        if b!='cannon':
            o=c.overlap(T[b])
            if o:print('下げ',an,b,len(o))
