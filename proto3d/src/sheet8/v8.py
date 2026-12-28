import numpy as np,cv2,ctypes,sys,math,json
L=ctypes.CDLL('/home/claude/z/v8/ras.so');fp=np.ctypeslib.ndpointer('f4',flags='C');ip=np.ctypeslib.ndpointer('i4',flags='C');L.ras.argtypes=[fp,ctypes.c_int,ctypes.c_int,ctypes.c_int,fp,ip]
NM=['正面','斜め前右','右','斜め後ろ右','背面','斜め後ろ左','左','斜め前左'];AZ=[0,-30,-90,-150,180,150,90,30]  # カメラの向き（度。−=ロボの右手がわ）
K=4
class Model:
    def __init__(s,f):
        z=np.load(f);s.T=z['T'];s.B=z['B'];s.K=z['K'];s.names=list(z['names']);e1=s.T[:,1]-s.T[:,0];e2=s.T[:,2]-s.T[:,0];n=np.cross(e1,e2);s.N=n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
    def proj(s,az,el=0,dist=60.,cz=3.2,sel=None):
        a,e=math.radians(az),math.radians(el);T=s.T if sel is None else s.T[sel];f=np.array([math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)]);r=np.array([math.cos(a),math.sin(a),0]);u=np.cross(f,r);P=T-np.array([0,0,cz]);X,Y,D=P@r,P@u,P@f;k=dist/(dist-D);return np.stack([X*k,-(Y*k),D],-1).astype('f4')
def ras(P,sc,ox,oy,W,H):
    Q=P.copy();Q[...,0]=Q[...,0]*sc+ox;Q[...,1]=Q[...,1]*sc+oy;z=np.full((H,W),-1e9,'f4');i=np.full((H,W),-1,'i4');Q=np.ascontiguousarray(Q);L.ras(Q.reshape(-1),len(Q),W,H,z.reshape(-1).copy() if 0 else z,i);return z,i
def cells(path,boxes):
    im=cv2.imread(path);o=[]
    for x0,y0,x1,y1 in boxes:
        c=im[y0:y1,x0:x1];g=c.astype('f4');h,w=c.shape[:2]
        # 背景：左右のはしをつないだ明るさ
        l=np.median(g[:,:8],1);r=np.median(g[:,-8:],1);t=np.linspace(0,1,w)[None,:,None];b=l[:,None]*(1-t)+r[:,None]*t;b=cv2.GaussianBlur(b,(1,31),0)
        d=np.abs(g-b).max(2);sat=g.max(2)-g.min(2);lum=g.mean(2);bl=b.mean(2)
        m=((d>62)|((sat>38)&(d>30))).astype('u1');C=cv2.resize(c,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC);M=cv2.resize(m*255,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC)>127;M=M.astype('u1')
        M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((5,5),'u1'));n,lb,st,_=cv2.connectedComponentsWithStats(M);k=1+np.argmax(st[1:,4]);R=(lb==k).astype('u1')
        for q in range(1,n):
            if st[q,4]>400 and q!=k:R|=(lb==q).astype('u1')
        o.append((C,R))
    return o
def fit(m,cell,az0,free=True,sc0=None,ell=(0,),dist=60.,rng=None,keep=None):
    C,M=cell;H,W=M.shape;q=4;Ms=cv2.resize(M,(W//q,H//q),interpolation=cv2.INTER_AREA);best=None;ys,xs=np.nonzero(M);rng=rng or (range(int(az0)-16,int(az0)+17,4) if free else (az0,))
    def ev(az,el,scs):
        nonlocal best
        P=m.proj(az,el,dist,sel=keep)
        for sc in scs:
            z,i=ras(P,sc/q,W/2/q,H/2/q,W//q,H//q);A=(i>=0).astype('f4');F=cv2.copyMakeBorder(Ms.astype('f4'),40,40,40,40,cv2.BORDER_CONSTANT);r=cv2.matchTemplate(F,A,cv2.TM_CCORR);_,v,_,p=cv2.minMaxLoc(r);io=v/(A.sum()+Ms.sum()-v)
            if best is None or io>best[0]:best=(io,az,el,sc,(p[0]-40)*q,(p[1]-40)*q)
    s0=sc0 or (ys.max()-ys.min())/7.0;S=(s0,) if sc0 else [s0*k for k in(.88,.92,.96,1,1.04,1.08)]
    for a in rng:
        for e in ell:ev(a,e,S)
    if free:
        a=best[1]
        for x in(-3,-2,-1,1,2,3):ev(a+x,best[2],(best[3],))
    return best
def fit2(m,cell,az0,sc,free,els=(0,2,4,6,8),dists=(60.,28.)):
    """縮尺を決めて、足の裏の高さを合わせ、横ずれと向きだけさがす"""
    C,M=cell;H,W=M.shape;q=4;Ms=cv2.resize(M,(W//q,H//q),interpolation=cv2.INTER_AREA).astype('f4');ys,xs=np.nonzero(M);bot=ys.max();best=None
    def ev(az,el,di):
        nonlocal best
        P=m.proj(az,el,di);yb=P[...,1].max()*sc;dy=bot-yb-H/2
        z,i=ras(P,sc/q,W/2/q,(H/2+dy)/q,W//q,H//q);A=(i>=0).astype('f4')
        for dx in range(-60,61,2):
            B=np.roll(A,dx,1);v=(B*Ms).sum();io=v/(A.sum()+Ms.sum()-v)
            if best is None or io>best[0]:best=(float(io),az,el,sc,dx*q,float(dy),di)
    if not free:
        for e in els[:2]:
            for d in dists:ev(az0,e,d)
        return best
    for a in range(int(az0)-16,int(az0)+17,4):
        for e in els[::2]:ev(a,e,60.)
    a,e=best[1:3]
    for x in(-2,0,2):
        for y in(-2,0,2):
            for d in dists:ev(a+x,max(0,e+y),d)
    return best
def draw(m,b,W,H,dist=60.):
    io,az,el,sc,dx,dy=b[:6];dist=b[6] if len(b)>6 else dist;P=m.proj(az,el,dist);z,i=ras(P,sc,W/2+dx,H/2+dy,W,H);A=i>=0;k=np.where(A,i,0);n=m.N[k];a=math.radians(az);l=np.array([math.sin(a-.6)*.75,-math.cos(a-.6)*.75,.66]);v=np.abs(n@np.array([math.sin(a),-math.cos(a),0]))
    s=np.clip(n@l,0,1)*.75+.30+.15*v;c=np.clip((m.K[k]*2.6*s[...,None]),0,1)**.4545;im=(c[...,::-1]*255);im[~A]=(228,224,222);g=np.zeros((H,W),bool);nn=n.copy();nn[~A]=0
    for ax in(0,1):
        d=np.abs(np.diff(z,axis=ax))>.05;e=(np.diff(nn,axis=ax)**2).sum(-1)>.10;e=d|e
        if ax==0:g[1:]|=e
        else:g[:,1:]|=e
    im[g&A]*=.55;return im.astype('u1'),A.astype('u1'),m.B[k],A
def overlay(C,M,A):
    o=(C*.55+255*.45).astype('u1');o[(A==1)&(M==0)]=(o[(A==1)&(M==0)]*.35+np.array((60,60,255))*.65).astype('u1');o[(A==0)&(M==1)]=(o[(A==0)&(M==1)]*.35+np.array((255,120,30))*.65).astype('u1');cs,_=cv2.findContours(A,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(o,cs,-1,(0,0,200),1);return o
