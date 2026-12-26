import sys;exec(open('ub.py').read().split('class _R')[0].replace("GEO={k:np.concatenate(v) for k,v in GEO.items()}","pass"))
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
def comps(bone):
    nd=[q for q in G['nodes'] if q['name']=='m_'+bone or ('mesh' in q and q['name'].startswith('m_'+bone))][0];s=np.array(nd.get('scale',[1]*3));t=np.array(nd.get('translation',[0]*3));out=[]
    for pr in G['meshes'][nd['mesh']]['primitives']:
        x=acc(pr['attributes']['POSITION'])*s+t;i=acc(pr['indices']).astype(int).ravel();_,u=np.unique(np.round(x*3000).astype(int),axis=0,return_inverse=True);u=u.ravel();f=u[i].reshape(-1,3);n=u.max()+1
        c,l=connected_components(coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),(n,n)),directed=False);lv=l[u]
        for k in range(c):v=x[lv==k];out.append((len(v),v.min(0).round(2),v.max(0).round(2)))
    return sorted(out,key=lambda a:-a[0])
print({k:[round(v,2) for v in p[0]] for k,p in PIV.items()})
for b_ in sys.argv[3].split(','):
    C=comps(b_);print(b_,len(C))
    for c in C:
        if abs((c[1][0]+c[2][0])/2)>float(sys.argv[4]) and c[0]>60:print('  ',c)
