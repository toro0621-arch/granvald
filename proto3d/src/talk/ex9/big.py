import sys,os; sys.path.insert(0,'/home/claude/proto/talk'); from up import up; import cv2,numpy as np,pickle
R=pickle.load(open('fixed.pkl','rb')); os.makedirs('out',exist_ok=True)
for n,L in R.items():
    d=None
    for i,(c,a,_) in enumerate(L):
        h,w=a.shape; k=960/h; t=a[:int(h*.22)].astype(float).sum(0); hx=(t*np.arange(w)).sum()/t.sum()
        if d is None: d=hx-w/2
        cx=hx-d
        # 左右のまっすぐ切れた所はなだらかに消す
        al=a.astype(np.float32); xs=np.where((a>128).any(0))[0]; f=int(w*.09); x=np.arange(w)
        if (a[int(h*.75):,xs[0]+1:xs[0]+4]>128).mean()>.3: al*=np.clip((x-xs[0])/f,0,1)**1.3
        if (a[int(h*.75):,xs[-1]-3:xs[-1]]>128).mean()>.3: al*=np.clip((xs[-1]-x)/f,0,1)**1.3
        u=up(c[...,::-1].copy())[...,::-1]; W=round(w*k); u=cv2.resize(u,(W,960),interpolation=cv2.INTER_AREA); A=np.clip(cv2.resize(al,(W,960),interpolation=cv2.INTER_CUBIC),0,255)
        A=np.clip((A-20)*255/225,0,255); o=np.dstack([u,A]).astype(np.uint8); cx*=k; half=int(max(cx,W-cx))+2; l=int(half-cx); o=np.pad(o,((0,0),(l,2*half-W-l),(0,0)))
        if n=='ernst': o=o[:,::-1]
        cv2.imwrite(f'out/p_{n}{i}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,86]); print(n,i,o.shape,flush=True)
print('ALL')
