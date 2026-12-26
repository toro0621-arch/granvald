"""話ごとのマップをページ用にまとめる： python3 mappack.py 2 3 …  → e2page/maps/<話>/"""
import json,math,os,sys,numpy as np
from PIL import Image,ImageFilter
Image.MAX_IMAGE_PIXELS=None
LW,LH,CX,CY=4800,2650,-4.4,75.4; PX=640/17.5/2; SN=math.sin(math.radians(22)); CS=math.cos(math.radians(22)); W,H=5760,3180; Q=W/LW
HAZE={'day':(176,197,216),'evening':(214,170,140),'night':(38,52,96)}
FL_=lambda n:f'f6/{1 if n==9 else n}'
PX_=lambda n:'m9' if n==9 else f'n{n}'      # なだらか版の絵（fmap5.py・e4.py）
A=lambda k,n,x,y,d,mv:[k,n,x,y,d,mv]
INFO={
2:dict(t='day',ro=dict(cal=(11,23),bru=(9,24),otto=(13,24),mat=(11,26),cla=(13,26),leo=(11,14),d=5,foe=[('graywolf',11,3),('zekt',13,8),('zekt',9,8),('hound',9,11),('hound',12,12),('hound',13,17),('golm',4,20)]),n=dict(P='谷',E='盗賊の砦',K='坑道',X='丸太の柵',G='砦の門')),
3:dict(t='day',ro=dict(cal=(11,24),bru=(8,24),otto=(14,24),mat=(11,26),d=5,foe=[]),n={}),
4:dict(t='day',ro=dict(cal=(11,5),bru=(9,5),otto=(13,5),mat=(11,2),d=1,foe=[]),n=dict(B='補給基地',D='倉庫',X='丸太の柵')),
5:dict(t='night',ro=dict(cal=(6,24),bru=(4,24),otto=(9,24),mat=(6,26),d=5,foe=[]),n=dict(E='城館の庭',Y='城壁の上',C='城下',D='城館')),
6:dict(t='day',ro=dict(cal=(12,21),bru=(9,23),otto=(14,23),mat=(11,25),d=5,foe=[]),n=dict(P='峠道',M='崖')),
7:dict(t='evening',ro=dict(cal=(11,24),bru=(6,24),otto=(17,24),mat=(13,26),d=5,foe=[]),n=dict(B='兵站倉庫',D='倉庫',G='正門',N='資材の山')),
8:dict(t='night',ro=dict(cal=(10,10),bru=(8,12),otto=(15,12),mat=(12,9),d=1,foe=[]),n=dict(B='穀物倉庫',D='穀物倉庫',C='倉庫街',W='運河',R='運河',X='城壁',G='城門'))}
INFO[9]=dict(t='day',ro=None,n={})      # 第1話のなだらか版（e4.py）
# 天幕・見張り台などが立っているマスは通れない（絵を描き直さずに、ここで決める）
OVR={2:{'D':[(9,1),(9,2),(9,3),(14,1),(15,1),(15,3),(11,1),(13,1),(15,5),(10,4)]},4:{'D':[(9,23),(9,24),(13,23),(14,24),(14,21)]}}
INFO[2]['n']['D']='天幕'; INFO[4]['n']['D']='倉庫・天幕'
def pack(ims,MW,out,q):
    x=y=h=0; pos=[]
    for im in ims:
        if x+im.width>MW: x=0;y+=h+2;h=0
        pos.append([x,y,im.width,im.height]); x+=im.width+2; h=max(h,im.height)
    s=Image.new('RGBA',(MW,y+h)); [s.paste(a,(p[0],p[1])) for a,p in zip(ims,pos)]; assert max(s.size)<16384,s.size; s.save(out,quality=q,alpha_quality=88,method=5); print(out,s.size,os.path.getsize(out)//1024,'KB'); return pos
def small(im,s=.62):
    a=np.asarray(im).astype('f4'); a[...,:3]*=a[...,3:]/255; return Image.fromarray(a.astype('uint8'),'RGBa').convert('RGBA').resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
for n in map(int,sys.argv[1:]):
    I=INFO[n]; o=f'e2page/maps/{n}'; os.makedirs(o,exist_ok=True); G=np.zeros((H,W,4),'uint8')
    for ty in range(2):
        for tx in range(3):
            a=np.asarray(Image.open(f'{FL_(n)}_full_{tx}{ty}.png').convert('RGBA')); X,Y=tx*W//3,ty*H//2; w,h=W//3,H//2; ox=a.shape[1]-w if tx==2 else X-max(0,X-24); oy=a.shape[0]-h if ty else 0; G[Y:Y+h,X:X+w]=a[oy:oy+h,ox:ox+w]
    fp=f'f6/fl{1 if n==9 else n}.png'
    if os.path.exists(fp):      # 花の所だけ、すぐ横の草の模様で埋める
        import cv2
        m=np.asarray(Image.open(fp).convert('RGB'))[...,0]; m=cv2.dilate((m>6).astype('u1'),np.ones((5,5),'u1')); left=m.astype(bool); hard=left.copy(); src=G[...,:3].copy(); fill=src.copy()
        for dx,dy in((9,3),(-9,-3),(14,-5),(-14,5),(20,8),(-20,-8),(30,-6),(-30,6),(44,10),(-44,-10),(64,4),(-64,-4)):
            sh=np.roll(src,(dy,dx),(0,1)); ok=left&~np.roll(hard,(dy,dx),(0,1)); d=np.abs(sh[ok].astype('i2')-0); g_=(sh[...,1].astype('i2')-sh[...,2])>25; ok&=g_; fill[ok]=sh[ok]; left&=~ok
        w=cv2.GaussianBlur(m.astype('f4'),(0,0),.8)[...,None]; ys=np.where(m.any(1))[0]; y0_,y1_=ys[0],ys[-1]+1
        for a0 in range(max(0,y0_-4),min(H,y1_+4),200): b0=min(a0+200,H); G[a0:b0,:,:3]=np.rint(src[a0:b0]*(1-w[a0:b0])+fill[a0:b0]*w[a0:b0]).astype('uint8')
        print('花を消した',int(hard.sum()),'残り',int(left.sum())); del src,fill,m,w,left,hard
    BT=json.load(open(f'bt{n}.json')) if os.path.exists(f'bt{n}.json') else []; SP=[]      # 舟：下の水を描いたもので置きかえ、舟は別の絵にする
    for k,b in enumerate(BT):
        c=np.asarray(Image.open(f'bt{n}_{k}_c.png').convert('RGB')).astype('f4'); s=np.asarray(Image.open(f'bt{n}_{k}_s.png').convert('RGBA')); x0,y0=b['r'][:2]; h,w=c.shape[:2]; m=Image.new('L',(w,h),0); m.paste(255,(10,10,w-10,h-10)); m=np.asarray(m.filter(ImageFilter.GaussianBlur(4))).astype('f4')[...,None]/255; g_=G[y0:y0+h,x0:x0+w,:3]; G[y0:y0+h,x0:x0+w,:3]=np.rint(g_*(1-m)+c*m).astype('uint8'); SP.append(s.copy())
    FT=json.load(open(f'fl_{n}.json')) if os.path.exists(f'fl_{n}.json') else []      # 旗：布なしの背景に差しかえ、布はページで動かす
    for k,b in enumerate(FT):
        c=np.asarray(Image.open(f'fl_{n}_{k}_c.png').convert('RGB')).astype('f4'); h,w=c.shape[:2]; x0,y0=b['r'][:2]; g_=G[y0:y0+h,x0:x0+w,:3].astype('f4'); e=[(np.abs(np.roll(c,(dy,dx),(0,1))[4:-4,4:-4]-g_[4:-4,4:-4]).mean(2).clip(0,40).mean(),dx,dy) for dx in(-1,0,1) for dy in(-1,0,1)]; c=np.roll(c,(min(e)[2],min(e)[1]),(0,1)) if min(e)[0]<e[4][0]-1 else c; m=Image.new('L',(w,h),0); m.paste(255,(8,8,w-8,h-8)); m=np.asarray(m.filter(ImageFilter.GaussianBlur(3))).astype('f4')[...,None]/255; G[y0:y0+h,x0:x0+w,:3]=np.rint(g_*(1-m)+c*m).astype('uint8')
    gm=.90 if I['t']!='night' else .84; G[...,:3]=np.clip(255*np.power(np.arange(256)/255,gm),0,255).astype('uint8')[G[...,:3]]
    if I['t']=='night':       # 夜：緑をおさえて青へ（明かりの橙は残す）
        f=G[...,:3].astype('f4'); warm=np.clip((f[...,0]-f[...,2]*1.05)/60,0,1)[...,None]; g=f.mean(2,keepdims=True); c=(f*.80+g*.20)*np.array([.80,.97,1.26],'f4'); G[...,:3]=np.clip(c*(1-warm)+f*warm,0,255).astype('uint8'); del f,c,g,warm
    for s in SP:        # 舟の絵にも同じ色の調整
        s[...,:3]=np.clip(255*np.power(np.arange(256)/255,gm),0,255).astype('uint8')[s[...,:3]]
        if I['t']=='night': f=s[...,:3].astype('f4'); warm=np.clip((f[...,0]-f[...,2]*1.05)/60,0,1)[...,None]; g=f.mean(2,keepdims=True); c=(f*.80+g*.20)*np.array([.80,.97,1.26],'f4'); s[...,:3]=np.clip(c*(1-warm)+f*warm,0,255).astype('uint8')
    X0=300+CX*PX-LW/2; Y0=403-CY*SN*PX-2.654*CS*PX-LH/2; top=1.1 if n in(2,6) else 1.
    f=(np.clip((-560*top-(Y0+np.arange(H)/Q))/900,0,1)**1.1*.58).astype('f4')
    for y in np.nonzero(f)[0]: G[y,:,:3]=(G[y,:,:3]*(1-f[y])+np.array(HAZE[I['t']],'f4')*f[y]).astype('uint8')
    g=Image.fromarray(G[...,:3]); g.save(o+'/ground.webp',quality=80,method=5); g.resize((round(W*.72),round(H*.72)),Image.LANCZOS).save(o+'/ground_s.webp',quality=78,method=5); g.resize((560,round(560*LH/LW)),Image.LANCZOS).save(o+'/mini.jpg',quality=82)
    old=np.asarray(Image.open(f'pub/maps/{n}/ground.webp').convert('RGB')) if FT else None; FG=[]
    for b in FT:      # 布の色は、焼き込んであった旗の色から
        x0,y0,x1,y1=b['r']; o_=old[y0:y1,x0:x1].astype('f4'); d_=np.abs(o_-G[y0:y1,x0:x1,:3]).max(2); red=(d_>26)&(o_[...,0]>o_[...,1]*1.25); assert red.sum()>80,(n,b,red.sum()); cl=np.median(o_[red],0); u=lambda v:[round(t/Q,3) for t in v]; FG.append(dict(a=[round(b['a'][0]/Q+300+CX*PX-LW/2,2),round(b['a'][1]/Q+403-CY*SN*PX-2.654*CS*PX-LH/2,2)],x=u(b['x']),v=u(b['yv']),z=u(b['z']),l=b['l'],h=b['h'],k=b['k'],y=round(b['y'],2),c=[round(float(t)) for t in cl]))
    ids=np.load(f'{PX_(n)}_ids.npy');
    for k,b in enumerate(FT): i_=np.load(f'fl_{n}_{k}_i.npy'); ids[b['r'][1]:b['r'][1]+i_.shape[0],b['r'][0]:b['r'][0]+i_.shape[1]]=i_
    ids=ids; J=json.load(open(f'{PX_(n)}_ids.json')); it=[]; assert ids.shape==(H,W); order=np.argsort(ids,axis=None,kind='stable'); fl=ids.ravel()[order]
    for i,(k,y) in enumerate(J['ids'],1):
        a,b=np.searchsorted(fl,[i,i+1])
        if b-a<30 or any(i==q['id'] for q in BT): continue
        p=order[a:b]; ys,xs=p//W,p%W; x0,x1,y0,y1=max(0,xs.min()-2),xs.max()+3,max(0,ys.min()-2),ys.max()+3
        m=Image.fromarray(((ids[y0:y1,x0:x1]==i)*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.6)); im=Image.fromarray(G[y0:y1,x0:x1].copy()); im.putalpha(m); it.append((im,int(x0),int(y0),k,y))
    it.sort(key=lambda f:-f[0].height); P=pack([f[0] for f in it],3600,o+'/occ.webp',82); PS=pack([small(f[0]) for f in it],2400,o+'/occ_s.webp',82)
    for t_,L_ in OVR.get(n,{}).items():
        for c in J['cells']:
            if (c[0],27-c[1]) in L_: c[3]=t_
    bt=[]
    if BT:
        cr=[]
        for b,s in zip(BT,SP):
            f_=np.array(HAZE[I['t']],'f4'); hz=f[b['r'][1]:b['r'][1]+s.shape[0],None,None]; s[...,:3]=(s[...,:3]*(1-hz)+f_*hz).astype('uint8'); im=Image.fromarray(s); q=im.getbbox(); assert q; q=(max(0,q[0]-2),max(0,q[1]-2),min(im.width,q[2]+2),min(im.height,q[3]+2)); cr.append((im.crop(q),b['r'][0]+q[0],b['r'][1]+q[1],b))
        ps=pack([c[0] for c in cr],1200,o+'/boats.webp',90); bt=[dict(r=p+[x,y],y=b['y'],c=[round(v,1) for v in b['c']],s=round(1.3+k*2.17,2)) for k,(p,(im,x,y,b)) in enumerate(zip(ps,cr))]
    ty={(c[0],27-c[1]):c[3] for c in J['cells']}; R=I['ro']; bad=[] if not R else [(k,R[k],ty[R[k]]) for k in('cal','bru','otto','mat') if ty[R[k]] in 'XDHR']+[(f,ty[f[1:]]) for f in R['foe'] if ty[f[1:]] in 'XDHR']; print('置けない',bad)
    json.dump(dict(occ=[dict(r=p+[x0,y0],y=y,k=k[0]) for p,(im,x0,y0,k,y) in zip(P,it)],occs=PS,cells=J['cells'],smoke=J['smoke'],chim=J.get('chim',[]),q=Q,img=[round(X0,2),round(Y0,2),LW,LH],ro=R,n=I['n'],t=I['t'],hm=J.get('hm'),fl=J.get('fl',''),**({'bt':bt} if bt else {}),**({'fg':FG} if FG else {})),open(o+'/map.json','w'),separators=(',',':'),ensure_ascii=False); print(n,'部品',len(it))
