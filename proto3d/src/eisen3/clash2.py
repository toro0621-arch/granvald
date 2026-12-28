import sys
from model import *
import itertools
PO.bracket=lambda:None;build(sys.argv[-1]);bs=sorted({o['bone'] for o in PARTS if not o.hide_render});T={}
for b in bs:
    vs=[];fs=[]
    for o in PARTS:
        if o['bone']==b:k=len(vs);vs+=[v.co.copy() for v in o.data.vertices];fs+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]
    T[b]=(BVHTree.FromPolygons(vs,fs),vs,fs)
for a,b in itertools.combinations(bs,2):
    o=T[a][0].overlap(T[b][0])
    if o:
        c=[sum((T[a][1][i] for i in T[a][2][x]),V())/len(T[a][2][x]) for x,_ in o];lo=[min(q[i] for q in c) for i in range(3)];hi=[max(q[i] for q in c) for i in range(3)];print(a,b,len(o),[round(x,2) for x in lo],[round(x,2) for x in hi])
