import json,struct,numpy as np,pickle
def load():
    b=open('/home/claude/granvald/proto3d/pages/zektschutze/zektschutze.glb','rb').read();l=struct.unpack('<I',b[12:16])[0];G=json.loads(b[20:20+l]);B=b[28+l:];out={}
    CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32};N=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4)
    def acc(i):
        a=G['accessors'][i];v=G['bufferViews'][a['bufferView']];d=np.dtype(CT[a['componentType']]);n=N[a['type']];st=v.get('byteStride') or d.itemsize*n;o=v.get('byteOffset',0)+a.get('byteOffset',0)
        r=np.frombuffer(B,np.uint8,count=st*(a['count']-1)+d.itemsize*n,offset=o);r=np.lib.stride_tricks.as_strided(r,(a['count'],d.itemsize*n),(st,1)).copy().view(d).reshape(a['count'],n)
        return r/np.iinfo(d).max if a.get('normalized') else r
    def walk(i,T,name):
        q=G['nodes'][i];S=np.array(q.get('scale',[1,1,1]));t=np.array(q.get('translation',[0,0,0]));R=q.get('rotation',[0,0,0,1]);x,y,z,w=R;M=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
        A=T[0]@M*S;o=T[0]@t+T[1]
        if 'mesh' in q:
            for p in G['meshes'][q['mesh']]['primitives']:
                v=acc(p['attributes']['POSITION'])@A.T+o;v=np.stack([v[:,0],-v[:,2],v[:,1]],1);out.setdefault(q['name'],[]).append((v,acc(p['indices']).reshape(-1,3)))
        for c in q.get('children',[]):walk(c,(A,o),q['name'])
    for i in G['scenes'][0]['nodes']:walk(i,(np.eye(3),np.zeros(3)),'')
    return out,G
def comps(v,f):
    k,inv=np.unique(np.round(v,4),axis=0,return_inverse=True);inv=inv.ravel();import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
    F=inv[f];m=sp.coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(len(k),)*2);n,l=cc(m,directed=False);return n,l[inv]
