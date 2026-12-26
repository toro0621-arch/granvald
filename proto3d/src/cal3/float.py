import sys;sys.path.insert(0,'.')
from model import *
build()
B=[];
for o in PARTS:
    vs=[v.co for v in o.data.vertices];lo=[min(v[i] for v in vs) for i in range(3)];hi=[max(v[i] for v in vs) for i in range(3)];B.append((bvh(o),lo,hi))
n=len(B);p=list(range(n))
def f(i):
    while p[i]!=i:p[i]=p[p[i]];i=p[i]
    return i
for i in range(n):
    for j in range(i):
        if f(i)!=f(j) and all(B[i][1][k]<=B[j][2][k] and B[j][1][k]<=B[i][2][k] for k in range(3)):
            # 交差、または片方が中に入っている
            if B[i][0].overlap(B[j][0]):p[f(i)]=f(j)
G={}
for i in range(n):G.setdefault(f(i),[]).append(i)
gs=sorted(G.values(),key=len,reverse=True);main=gs[0]
print('groups',len(gs),'main',len(main),{PARTS[i]['bone'] for i in main})
for g in gs[1:]:
    best=(9,None)
    for i in g:
        for v in PARTS[i].data.vertices:
            for j in range(n):
                if f(j)!=f(i):
                    q=B[j]
                    if all(q[1][k]-best[0]<=v.co[k]<=q[2][k]+best[0] for k in range(3)):
                        r=q[0].find_nearest(v.co,best[0])
                        if r[0] is not None:best=(r[3],PARTS[j]['bone'])
    print("  parts",[(PARTS[i].data.materials[0].name,[round(B[i][1][k],2) for k in range(3)],[round(B[i][2][k],2) for k in range(3)]) for i in g if PARTS[i]["bone"]=="shield"][:60]) if len(g)>20 else 0
    lo=[round(min(B[i][1][k] for i in g),2) for k in range(3)];hi=[round(max(B[i][2][k] for i in g),2) for k in range(3)]
    print(len(g),PARTS[g[0]]['bone'],PARTS[g[0]].data.materials[0].name,lo,hi,'gap',round(best[0],3),best[1])
