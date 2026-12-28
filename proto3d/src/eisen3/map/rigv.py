"""eisenの骨組みと、ぶつかり調べ用の形（1回作ったら使い回す）"""
import sys,os,pickle,math
sys.path.insert(0,'/home/claude/z/ew');CA='/home/claude/z/xm/rig.pkl'
if not os.path.exists(CA):
    os.chdir('/home/claude/z/ew')
    from model import *
    build('rest');import pose as PO;P={k:(tuple(v[0]),v[1]) for k,v in PO.PIV.items() if k not in('gun','hand_R2','hand_L2','shgrip')}
    G={}
    for o in PARTS:
        if o['bone'] not in P:continue
        g=G.setdefault(o['bone'],[[],[]]);b=len(g[0]);off=V();piv=V(P[o['bone']][0])+off;g[0]+=[tuple(v.co-piv) for v in o.data.vertices];g[1]+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    pickle.dump((P,G),open(CA,'wb'));print('made',len(G),flush=True);os._exit(0)
import bpy
from mathutils import Vector as V,Matrix as M
from mathutils.bvhtree import BVHTree
PIV,GEO=pickle.load(open(CA,'rb'))
