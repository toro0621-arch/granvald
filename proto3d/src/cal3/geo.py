"""web/caladrius.glb から骨ごとの頂点（骨の中心から。Blenderの向き）を取り出す → geo.pkl"""
import json,struct,numpy as np,pickle
b=open('/home/claude/cal3d/web/caladrius.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];g=json.loads(b[20:20+n]);bn=b[28+n:];N=g['nodes'];D={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5126:np.float32}
def rd(i):
    a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];t=np.dtype(D[a['componentType']]);st=v.get('byteStride',t.itemsize*3);o=v.get('byteOffset',0)+a.get('byteOffset',0);r=np.frombuffer(bn,np.uint8,(a['count']-1)*st+t.itemsize*3,o);x=np.stack([np.frombuffer(r[k*st:k*st+t.itemsize*3].tobytes(),t) for k in range(a['count'])]).astype(np.float32);return x/32767 if a.get('normalized') and t==np.int16 else x
from scipy.spatial.transform import Rotation as R
def loc(o):return np.float32(o.get('scale',[1,1,1])),R.from_quat(o.get('rotation',[0,0,0,1])),np.float32(o.get('translation',[0,0,0]))
O={}
for q in N:
    L=[]
    for c in q.get('children',[]):
        c=N[c]
        if 'mesh' not in c:continue
        s,r_,t=loc(c)
        for p in g['meshes'][c['mesh']]['primitives']:x=r_.apply(rd(p['attributes']['POSITION'])*s)+t;L.append(np.stack([x[:,0],-x[:,2],x[:,1]],1))
    if L:O[q['name']]=np.concatenate(L)
pickle.dump(O,open('/home/claude/cal3d/geo.pkl','wb'));[print(k,v.min(0).round(2),v.max(0).round(2)) for k,v in O.items()]
