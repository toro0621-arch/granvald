"""モデルを三角形にして書き出す： python3 dump.py <作業フォルダ> <出力.npz> [cloth]"""
import sys,os
d,out=sys.argv[1],os.path.abspath(sys.argv[2]);cl=len(sys.argv)>3;os.chdir(d);sys.path.insert(0,d);sys.argv=['x']
import numpy as np
from model import *
n=os.path.basename(d)
if n=='ln':build()
elif n=='ew':build('rest')
else:build(cl)
dg=C.evaluated_depsgraph_get();T=[];B=[];K=[];names=[];
for o in PARTS:
    if o['bone']=='buckle' and cl or o['bone'] in('hand_R2','hand_L2'):continue
    e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();co=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',co);co=co.reshape(-1,3);M_=np.array(o.matrix_world);co=co@M_[:3,:3].T+M_[:3,3]
    t=np.empty(len(m.loop_triangles)*3,int);m.loop_triangles.foreach_get('vertices',t);T.append(co[t.reshape(-1,3)]);b=o['bone']
    if b not in names:names.append(b)
    B+= [names.index(b)]*(len(t)//3);c=COL.get(o.data.materials[0].name,(.1,.1,.1)) if o.data.materials else (.1,.1,.1);K+=[c]*(len(t)//3);e.to_mesh_clear()
np.savez_compressed(out,T=np.concatenate(T).astype('f4'),B=np.array(B,'i2'),K=np.array(K,'f4'),names=np.array(names));print(n,sum(map(len,T)),names)
