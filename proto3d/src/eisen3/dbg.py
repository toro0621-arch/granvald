import sys
from lib import *
import head as HD
import numpy as np
orig=HD.carve
def c2(vs,fs,out,solid,cuts,keep=None,even=True):
    if even:return orig(vs,fs,out,solid,cuts,keep,even)
    for nm,cc in [('none',[])]+[(str(i),[c]) for i,c in enumerate(cuts)]:
        for ev in(True,False):
            m=orig(vs,fs,out,solid,cc,None,ev);print('T',nm,ev,len(m.polygons),flush=True)
    bm=bmesh.new();m=orig(vs,fs,out,solid,[],None,True);bm.from_mesh(m);print('T nonman',sum(not e.is_manifold for e in bm.edges),'dup',len(bm.verts)-len({tuple(round(x,5) for x in v.co) for v in bm.verts}),bm.calc_volume(signed=True));raise SystemExit
HD.carve=c2;HD.skull()
