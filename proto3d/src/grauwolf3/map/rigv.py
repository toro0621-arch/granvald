"""グラウヴォルフの骨組みと、ぶつかり調べ用の形（1回作ったら使い回す）"""
import sys,os,pickle,math
sys.path.insert(0,'/home/claude/z/wz');CA='/home/claude/z/vm/rig.pkl'
if not os.path.exists(CA):
    os.chdir('/home/claude/z/wz')
    from model import *
    build();s=open('/home/claude/z/wz/export.py').read();i=s.index("PIV={'body'");j=s.index('names=list(PIV)');ns=dict(globals());s=s[i:j];s=s[:s.index('import json;ax')]+s[s.index('\n',s.index('import json;ax')):] if 0 else s;ns.update(out='/tmp',t=lambda v:tuple(v));exec(s,ns);P={k:(tuple(v[0]),v[1]) for k,v in ns['PIV'].items()}
    G={}
    for o in PARTS:
        g=G.setdefault(o['bone'],[[],[]]);b=len(g[0]);off=V();piv=V(P[o['bone']][0])+off;g[0]+=[tuple(v.co-piv) for v in o.data.vertices];g[1]+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    pickle.dump((P,G),open(CA,'wb'));print('made',len(G),flush=True);os._exit(0)
import bpy
from mathutils import Vector as V,Matrix as M
from mathutils.bvhtree import BVHTree
PIV,GEO=pickle.load(open(CA,'rb'))
