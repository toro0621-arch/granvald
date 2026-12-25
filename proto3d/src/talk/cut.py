# 拡大した人物（up/）の背景を抜いて、会話用の立ち絵 p_<名前>.webp にする
import cv2,numpy as np,sys,glob,os
from scipy import ndimage as ndi
OUT='/home/claude/proto/e2page/talk/'
def cut(n):
    a=cv2.imread(f'up/{n}.png').astype(np.float32); a=a[:-12] if n in('boltz','clara','kasper','mattias','bruno','otto') else a; H,W=a.shape[:2]; k=960/H
    if k<1: a=cv2.resize(a,(round(W*k),960),interpolation=cv2.INTER_AREA)
    H,W=a.shape[:2]; blue=(a[...,0]-a[...,2]>75)&(a[...,2]<120) if not n.startswith('ernst') else np.zeros((H,W),bool)
    # 札の角の白いふちも消す
    if blue[:H//4].any(): blue=cv2.dilate(blue.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)&(np.arange(H)[:,None]<H*.3)|(blue&(np.arange(H)[:,None]<H*.3))
    z=np.concatenate([a[int(H*.06):int(H*.5),int(W*.02):int(W*.12)].reshape(-1,3),a[int(H*.06):int(H*.5),int(W*.88):int(W*.98)].reshape(-1,3)])
    z=z[(z.min(1)>150)&(z[:,0]>=z[:,2]-6)]; q8=(z//6).astype(int); key=q8[:,0]*10000+q8[:,1]*100+q8[:,2]; u,c=np.unique(key,return_counts=True); ref=np.median(z[key==u[c.argmax()]],0)
    d=np.sqrt(((a-ref)**2).sum(-1)); tol=26 if not n.startswith('ernst') else 22
    mn=a.min(-1);ch=a.max(-1)-mn;bg=(d<tol)|blue|((mn>ref.min()-6)&(ch<26)); lab,m=ndi.label(bg); b=set(np.unique(np.concatenate([lab[0],lab[:int(H*.9),0],lab[:int(H*.9),-1]])))-{0}; sz=np.bincount(lab.ravel()); b|={i for i in np.where(sz>H*W*.006)[0] if i and np.median(d[lab==i])<9}; M=np.isin(lab,list(b))
    med=ndi.maximum(d,lab,np.arange(m+1)) if m else None
    nr=cv2.dilate(M.astype(np.uint8),np.ones((45,45),np.uint8)).astype(bool); M0=M.copy()
    for i,s in enumerate(ndi.find_objects(lab)):
        if i+1 in b or s is None or sz[i+1]<160 or s[0].start>H*.75 or n in NOP: continue
        r=lab[s]==i+1; md=np.median(d[s][r])
        # 髪のすき間：背景とほぼ同じ色のかたまり（輪郭のすぐ内側なら少し白くても抜く）
        if (md<9 and sz[i+1]>900) or (md<(24 if n in WH else 90) and nr[s][r].mean()>.6 and sz[i+1]<9000): M[s]|=r
    if n=='clara':
        for i,s in enumerate(ndi.find_objects(lab)):
            if s and sz[i+1]>1500 and s[1].start>W*.5 and s[0].stop<H*.72 and s[0].start>H*.2 and np.median(ch[s][lab[s]==i+1])<26: M[s]|=lab[s]==i+1
    if n=='marianne': t=int(H*.3); M[:t]=~(cv2.morphologyEx((~M[:t]).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(61,61))).astype(bool)&(np.abs(np.arange(W)-W*.47)<W*.14)[None])&M[:t]
    fg=~M; l2,_=ndi.label(fg); c=np.bincount(l2.ravel()); c[0]=0; fg=l2==c.argmax()
    # ふち：背景との差で半透明にして、背景の色を差し引く
    near=cv2.dilate((~fg).astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)&fg
    al=fg.astype(np.float32); al[near]=np.clip((d[near]-8)/110,0,1); al=cv2.GaussianBlur(al,(0,0),.7)*cv2.dilate(fg.astype(np.uint8),np.ones((3,3),np.uint8))
    A=np.clip(al,.12,1)[...,None]; c=np.where(al[...,None]<.98,np.clip((a-ref*(1-A))/A,0,255),a)
    # 左右で切れているところはなだらかに消す
    w=int(W*.09); x=np.arange(W); 
    if fg[int(H*.4):,2:6].mean()>.12: al*=np.clip(x/w,0,1)**1.3
    if fg[int(H*.4):,-6:-2].mean()>.12: al*=np.clip((W-1-x)/w,0,1)**1.3
    al[:,:8]*=np.linspace(0,1,8);al[:,-8:]*=np.linspace(1,0,8);al[al<.06]=0
    ys=np.where(al.max(1)>.3)[0]; t=max(0,ys[0]-4); o=np.dstack([c,al*255]).round().astype(np.uint8)[t:]
    cv2.imwrite(f'{OUT}p_{n}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,86]); return o
NOP={'marianne'}
WH={'elder','zarg','stahl','werner','emperor','julius','comrade_mother','villager','baron','penal'}
if __name__=='__main__':
    ns=sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob('up/*.png')); T=[]
    for n in ns:
        o=cut(n); h=min(300,int(308*o.shape[0]/o.shape[1])); q=cv2.resize(o,(min(308,round(o.shape[1]*h/o.shape[0])),h),interpolation=3).astype(np.float32); al=q[...,3:]/255; v=(q[...,:3]*al+np.array([170,40,170])*(1-al)).astype(np.uint8); v=np.pad(v,((300-v.shape[0],0),(0,310-v.shape[1]),(0,0))); cv2.putText(v,n,(4,14),0,.45,(255,255,255),1); T.append(v)
    while len(T)%6: T.append(np.zeros_like(T[0]))
    for i in range(0,len(T),18): cv2.imwrite(f'cs{i//18}.png',np.vstack([np.hstack(T[j:j+6]) for j in range(i,min(len(T),i+18),6)]))
