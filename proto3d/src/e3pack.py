"""24×28マスのマップ（e3.py）をページ用にまとめる。機体の meta はそのまま残す。python3 e3pack.py"""
import json,math,numpy as np
from PIL import Image,ImageFilter
Image.MAX_IMAGE_PIXELS=None
LW,LH,CX,CY=4800,2650,-4.4,75.4; PX=640/17.5/2; SN=math.sin(math.radians(22)); CS=math.cos(math.radians(22))
W,H=5760,3180; G=np.zeros((H,W,4),'uint8')
for ty in range(2):
    for tx in range(3):
        a=np.asarray(Image.open(f'e3_full_{tx}{ty}.png').convert('RGBA')); X,Y=tx*W//3,ty*H//2; ox,oy=X-max(0,X-24),Y-max(0,Y-24); w,h=W//3,H//2; oy=a.shape[0]-h if ty else 0; ox=a.shape[1]-w if tx==2 else ox; assert abs(a.shape[1]-(w+24+(24 if 0<tx<2 else 0)))<2,a.shape
        G[Y:Y+h,X:X+w]=a[oy:oy+h,ox:ox+w]
H,W=G.shape[:2]; Q=W/LW
G[...,:3]=np.clip(255*np.power(np.arange(256)/255,.90),0,255).astype('uint8')[G[...,:3]]
X0=300+CX*PX-LW/2; Y0=403-CY*SN*PX-2.654*CS*PX-LH/2
f=(np.clip((-560-(Y0+np.arange(H)/Q))/900,0,1)**1.1*.58).astype('f4')      # 奥ほど空の色に霞ませる
for y in np.nonzero(f)[0]: G[y,:,:3]=(G[y,:,:3]*(1-f[y])+np.array([176,197,216],'f4')*f[y]).astype('uint8')
g=Image.fromarray(G[...,:3]); g.save('e2page/ground.webp',quality=82,method=5)
g.resize((round(W*.72),round(H*.72)),Image.LANCZOS).save('e2page/ground_s.webp',quality=80,method=5)
g.resize((280,round(280*LH/LW)),Image.LANCZOS).save('e2page/mini.jpg',quality=82)
ids=np.load('e3_ids.npy'); J=json.load(open('e3_ids.json')); it=[]; assert ids.shape==(H,W)
order=np.argsort(ids,axis=None,kind='stable'); fl=ids.ravel()[order]
for i,(k,y) in enumerate(J['ids'],1):
    a,b=np.searchsorted(fl,[i,i+1])
    if b-a<30: continue
    p=order[a:b]; ys,xs=p//W,p%W; x0,x1,y0,y1=max(0,xs.min()-2),xs.max()+3,max(0,ys.min()-2),ys.max()+3
    m=Image.fromarray(((ids[y0:y1,x0:x1]==i)*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.6)); im=Image.fromarray(G[y0:y1,x0:x1].copy()); im.putalpha(m); it.append((im,int(x0),int(y0),k,y))
it.sort(key=lambda f:-f[0].height)
def pack(ims,MW,out,q):
    x=y=h=0; pos=[]
    for im in ims:
        if x+im.width>MW: x=0;y+=h+2;h=0
        pos.append([x,y,im.width,im.height]); x+=im.width+2; h=max(h,im.height)
    s=Image.new('RGBA',(MW,y+h)); [s.paste(a,(p[0],p[1])) for a,p in zip(ims,pos)]; s.save(out,quality=q,alpha_quality=88,method=5); print(out,s.size); return pos
P=pack([f[0] for f in it],3000,'e2page/occ.webp',84); s=.62
def small(im):
    a=np.asarray(im).astype('f4'); a[...,:3]*=a[...,3:]/255; return Image.fromarray(a.astype('uint8'),'RGBa').convert('RGBA').resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
PS=pack([small(f[0]) for f in it],2000,'e2page/occ_s.webp',84)
M=json.load(open('e2page/meta.json')); M.pop('top',None)
M.update(occ=[dict(r=p+[x0,y0],y=y,k=k[0]) for p,(im,x0,y0,k,y) in zip(P,it)],cells=J['cells'],smoke=J['smoke'],q=Q,img=[round(X0,2),round(Y0,2),LW,LH]); M['mini']['occ']=PS
json.dump(M,open('e2page/meta.json','w'),separators=(',',':')); print(len(it),M['img'],Q)
