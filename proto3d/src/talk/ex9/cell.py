import cv2,numpy as np
from scipy import ndimage as ndi
N=['ernst','bruno','otto','mattias','clara','kasper','boltz','leo','nina']
def matte(n):
    m=cv2.imread(n+'.png',cv2.IMREAD_UNCHANGED)
    if m.shape[2]==4 and (m[...,3]<10).mean()>.15: return m[...,:3].copy(),m[...,3].copy(),'alpha'
    m=m[...,:3]; f=m.astype(int); ch=f.max(-1)-f.min(-1); mn=f.min(-1)
    bg=(ch<16)&(mn>(118 if n=='bruno' else 232)); lab,k=ndi.label(bg); b=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}; sz=np.bincount(lab.ravel()); M=np.isin(lab,list(b))
    for i,s in enumerate(ndi.find_objects(lab)):
        if i+1 in b or s is None or sz[i+1]<120: continue
        r=lab[s]==i+1
        if n=='bruno': continue
        if n!='bruno' and np.median(mn[s][r])>250 and sz[i+1]>150: M[s]|=r
    if n=='bruno':
        nr=cv2.dilate(M.astype(np.uint8),np.ones((13,13),np.uint8)).astype(bool)
        for i,q in enumerate(ndi.find_objects(lab)):
            if i+1 in b or q is None or sz[i+1]<=6: continue
            r=lab[q]==i+1
            if sz[i+1]>1300 and m[q][r].std()>18: M[q]|=r; continue
            if sz[i+1]>=500: continue
            if nr[q][r].mean()>.5: M[q]|=r
        lt=(ch<26)&(mn>105)
        for _ in range(5): M|=lt&cv2.dilate(M.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)
    a=np.where(M,0,255).astype(np.uint8)
    if n=='bruno': a=cv2.erode(cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((3,3),np.uint8))
    a=cv2.GaussianBlur(a,(0,0),.7); return m.copy(),a,'色'
def cells(n):
    c,a,how=matte(n); lab,k=ndi.label(a>100); sz=np.bincount(lab.ravel()); sz[0]=0; ids=np.argsort(-sz)[:5]; ob=ndi.find_objects(lab); R=[]
    for i in ids:
        s=ob[i-1]; near=cv2.dilate((lab==i).astype(np.uint8),np.ones((5,5),np.uint8)); R.append((s[0].start//300,s[1].start,s,near))
    R.sort(key=lambda r:(r[0]>0,r[1])); out=[]
    for _,_,s,near in R:
        y0,y1,x0,x1=max(0,s[0].start-3),s[0].stop,max(0,s[1].start-2),s[1].stop+2; A=(a*near)[y0:y1,x0:x1]; C=c[y0:y1,x0:x1].copy()
        idx=ndi.distance_transform_edt(A<235,return_distances=False,return_indices=True); C=C[idx[0],idx[1]]; out.append((C,A,(x0,y0)))
    return out,how
if __name__=='__main__':
    T=[]
    for n in N:
        o,how=cells(n); print(n,how,[(c.shape[1],c.shape[0]) for c,_,_ in o])
        row=[]
        for c,a,_ in o:
            al=a[...,None]/255; v=(c*al+np.array([170,40,170])*(1-al)).astype(np.uint8); v=cv2.resize(v,None,fx=.42,fy=.42,interpolation=3)[:215,:275]; row.append(np.pad(v,((0,215-v.shape[0]),(0,275-v.shape[1]),(0,0))))
        T.append(np.hstack(row))
    cv2.imwrite('c1.png',np.vstack(T[:5])); cv2.imwrite('c2.png',np.vstack(T[5:]))
