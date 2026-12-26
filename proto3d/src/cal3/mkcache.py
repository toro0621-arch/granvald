import sys;sys.argv=['x']
from run import *
import pickle
ext={}
for k in('rifle','mg','sword'):
    o,F=STF(k);f=F.col[1]
    vs=[v.co-J[k] for q in PARTS if q['bone']==k for v in q.data.vertices];d=[v.dot(f) for v in vs]
    print(k,'len',min(d),max(d),'origin',o-J[k]);mx=max(d);tip=[v for v,e in zip(vs,d) if e>mx-.03];ext[k]=dict(tip=tuple(sum(tip,V((0,0,0)))/len(tip)),len=mx,f=tuple(f))
pickle.dump(dict(FV={q:[tuple(v) for v in FV[q]] for q in FV},ext=ext),open('rigcache.pkl','wb'))
print({k:tuple(round(x,3) for x in J[k]) for k in('hip','thigh_R','foot_R','arm_R','fore_R','hand_R','head')},L1,L2,_g,_f,_dn)
