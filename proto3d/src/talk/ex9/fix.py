# 5枚の体の位置・大きさを1枚目にそろえ、付いたり消えたりする飾りを1枚目から写す
import cv2,numpy as np,pickle
from cell import cells,N
sift=cv2.SIFT_create(4000)
def reg(c1,a1,c,a,y0):
    def f(c,a):
        g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY); m=((a>200)*255).astype(np.uint8); m[:int(len(m)*y0)]=0; return sift.detectAndCompute(g,m)
    k1,d1=f(c1,a1); k,d=f(c,a); M=[p for p,q in cv2.BFMatcher().knnMatch(d1,d,k=2) if p.distance<.8*q.distance]
    A,inl=cv2.estimateAffinePartial2D(np.float32([k1[m.queryIdx].pt for m in M]),np.float32([k[m.trainIdx].pt for m in M]),ransacReprojThreshold=6); return A,int(inl.sum()),len(M)
P={'ernst':([(60,382),(98,380),(134,412),(140,502),(72,502)],[1,3,4]),'clara':([(0,470),(60,470),(100,488),(106,508),(0,508)],[1,2,3,4])}
R={}
for n in N:
    o,_=cells(n); c1,a1,_=o[0]; L=[]
    for i,(c,a,_) in enumerate(o):
        A=np.float32([[1,0,0],[0,1,0]]) if i==0 else None
        if i:
            A,k,t=reg(c1,a1,c,a,.62); s=float(np.hypot(A[0,0],A[1,0])); print(n,i,'一致',k,'/',t,'倍率',round(s,3),'回転',round(float(np.degrees(np.arctan2(A[1,0],A[0,0]))),1),'ずれ',A[:,2].round())
            if n in P and i in P[n][1]:
                if n=='clara' and i==4: A=A.copy(); A[1,2]-=18
                m=np.zeros(a1.shape,np.uint8); cv2.fillPoly(m,[np.int32(P[n][0])],255); h,w=a.shape; src=np.dstack([c1,a1])
                ws=cv2.warpAffine(src,A,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); wm=cv2.GaussianBlur(cv2.warpAffine(m,A,(w,h)),(0,0),1.5)[...,None]/255
                # 赤い所（飾り）だけを写す。まわりは少しだけ
                f=ws[...,:3].astype(int); red=((f[...,2]-f[...,1]>26)&(wm[...,0]>.4)).astype(np.uint8); red=cv2.morphologyEx(red,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); red=cv2.dilate(red,np.ones((5,5),np.uint8)); q=cv2.GaussianBlur(red.astype(np.float32),(0,0),1)[...,None]*wm
                c=(ws[...,:3]*q+c*(1-q)).astype(np.uint8)
        L.append((c,a,A))
    R[n]=L
pickle.dump(R,open('fixed.pkl','wb'))
T=[]
for n in('ernst','clara','bruno'):
    row=[]
    for c,a,_ in R[n]:
        al=a[...,None]/255; v=(c*al+np.array([170,40,170])*(1-al)).astype(np.uint8); v=cv2.resize(v,None,fx=.6,fy=.6,interpolation=3)[:310,:390]; row.append(np.pad(v,((0,310-v.shape[0]),(0,390-v.shape[1]),(0,0))))
    T.append(np.hstack(row))
cv2.imwrite('c3.png',np.vstack(T))
