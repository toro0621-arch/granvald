"""ニーナの表情5枚（2回目の絵。背景は市松模様の描き込み）を切り抜いて、会話用 p_nina0〜4.webp とマップの顔 nina.png を作る。
使い方: python nina.py <元の絵> <出力>（up.py＝絵を大きくするモデル がいる）"""
import cv2,numpy as np,sys,os
from scipy import ndimage as ndi
sys.path.insert(0,'/home/claude/proto/talk'); from up import up
src,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True)
m=cv2.imread(src)[...,:3]; f=m.astype(int); ch=f.max(-1)-f.min(-1); mn=f.min(-1)
rb=f[...,2]-f[...,0]; bg=(ch<20)&(mn>186)&(rb<11)      # 肌は赤みがあるので、背景と分けられる
EYE=[(168,170,325,246),(664,176,828,240),(1176,168,1335,238),(1230,238,1335,300),(345,698,480,762),(1034,698,1176,762)]  # 白目・口・汗は背景ではない
keep=np.zeros(bg.shape,bool)
for a,b,c,d in EYE: keep[b:d,a:c]=1
lab,k=ndi.label(bg); B=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}; M=np.isin(lab,list(B)); sz=np.bincount(lab.ravel())
for i,s in enumerate(ndi.find_objects(lab)):
    r=lab[s]==i+1
    if i+1 in B or sz[i+1]<5 or keep[s][r].mean()>.5 or s[0].start%512>330: continue
    if mn[s][r].mean()>205: M[s]|=r
M[508:514]=1; M[1010:]=1
# ふち：線が黒いので、明るさから透明度を決める
M|=(ch<26)&(rb<9)&(mn>150)&~keep&(ndi.distance_transform_edt(~M)<10)&((np.arange(m.shape[0])%512)[:,None]<330)   # 毛先のすき間に残る白い点
near=ndi.distance_transform_edt(~M)<=3.2; a=np.where(M,0,1.).astype(np.float32); e=near&~M&(ch<40)&(rb<12); a[e]=np.minimum(a[e],np.clip((196-mn[e])/120,0,1)); a=cv2.GaussianBlur(a,(0,0),.45)*~M+0*a
lab,k=ndi.label(a>.4); z=np.bincount(lab.ravel()); z[0]=0; ids=np.argsort(-z)[:5]; ob=ndi.find_objects(lab); R=sorted([(ob[i-1][0].start//300,ob[i-1][1].start,ob[i-1],i) for i in ids]); L=[]
for q,(_,_,s,i) in enumerate(R):
    y0,y1,x0,x1=max(0,s[0].start-3),s[0].stop,max(0,s[1].start-2),s[1].stop+2; nb=cv2.dilate((lab==i).astype(np.uint8),np.ones((7,7),np.uint8))[y0:y1,x0:x1]; A=a[y0:y1,x0:x1]*nb; C=m[y0:y1,x0:x1].copy()
    ix=ndi.distance_transform_edt(A<.93,return_distances=False,return_indices=True); C=C[ix[0],ix[1]]
    if q==4: C,A=C[:,::-1].copy(),A[:,::-1].copy()      # 5枚目だけ逆向きに描いてあるので、ほかとそろえる（最後に全部を右向きにする）
    L.append((C,A))
S=[]; d=None
for i,(c,A) in enumerate(L):
    h,w=A.shape; k=960/h; t=A[:int(h*.22)].sum(0); hx=(t*np.arange(w)).sum()/t.sum(); d=hx-w/2 if d is None else d; cx=hx-d; al=A.copy()*255; xs=np.where((A>.5).any(0))[0]; F=int(w*.09); x=np.arange(w)
    if (A[int(h*.75):,xs[0]+1:xs[0]+4]>.5).mean()>.3: al*=np.clip((x-xs[0])/F,0,1)**1.3
    if (A[int(h*.75):,xs[-1]-3:xs[-1]]>.5).mean()>.3: al*=np.clip((xs[-1]-x)/F,0,1)**1.3
    u=up(c[...,::-1].copy())[...,::-1]; W=round(w*k); u=cv2.resize(u,(W,960),interpolation=cv2.INTER_AREA); o_=np.clip(cv2.resize(al,(W,960),interpolation=cv2.INTER_CUBIC),0,255); o_=cv2.GaussianBlur(o_.astype(np.float32),(0,0),1.1); o_=np.clip((o_-40)*255/170,0,255)
    o=np.dstack([u,o_]).astype(np.uint8); cx*=k; half=int(max(cx,W-cx))+2; l=int(half-cx); o=np.pad(o,((0,0),(l,2*half-W-l),(0,0))); o=o[:,::-1].copy(); cv2.imwrite(f'{out}/p_nina{i}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,86]); S.append(o); print(i,o.shape,flush=True)
# マップの顔（128px）と、戦闘のセリフ用の顔
o=S[0]; h,w=o.shape[:2]; t=o[:200,:,3].astype(float).sum(0); hx=int((t*np.arange(w)).sum()/t.sum())+20; n=770; p=np.pad(o,((14,0),(n,n),(0,0)))[:n,hx+n-n//2:hx+n+n//2]; al=p[...,3:]/255.
b=np.linspace(0,1,n)[:,None,None]; B_=np.array([236,226,218])*(1-b)+np.array([232,222,212])*b; cv2.imwrite(out+'/nina.png',cv2.resize((p[...,:3]*al+B_*(1-al)).astype(np.uint8),(128,128),interpolation=cv2.INTER_AREA))
q=cv2.resize(o,(round(w*520/h),520),interpolation=cv2.INTER_AREA); x=(q.shape[1]-433)//2; cv2.imwrite(out+'/face_nina.webp',q[:,x:x+433],[cv2.IMWRITE_WEBP_QUALITY,88])
