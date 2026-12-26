"""空薬莢：横の絵から測った輪郭を回して作る。1.0=胴の半径。X軸が長さ（口が−、底が＋）"""
import numpy as np,json,math,struct,io,cv2,sys
from PIL import Image
rng=np.random.default_rng(7)
# ---- 輪郭（x, r, 角の丸み）
OUT=[(.00,.775,.022),(1.20,.770,.10),(2.05,.975,.10),(7.02,1.0,.035),(7.075,.915,.012),(7.17,.905,.012),(7.185,.845,.012),(7.255,.845,.012),(7.27,1.0,.030),(7.45,1.0,.045)]
BASE=[(7.45,.795,.006),(7.438,.787,.006),(7.438,.775,.006),(7.45,.767,.006),(7.45,.445,.035),(7.405,.415,.010),(7.40,.405,.008)] # 輪のみぞ→雷管のくぼみ
PRIM=[(7.38,.402,.004),(7.432,.395,.035),(7.442,.125,.012),(7.450,.105,.008),(7.425,.080,.018),(7.415,0,0)]  # 雷管＋打った跡
INN=[(.00,.725,.018),(1.22,.715,.10),(2.05,.915,.10),(6.6,.90,.15),(6.72,0,0)]
def rnd(P,n=5):
    o=[]
    for i,(x,r,b) in enumerate(P):
        p=np.array([x,r]);
        if i in(0,len(P)-1) or b<=0:o.append(p);continue
        a=np.array(P[i-1][:2]);c=np.array(P[i+1][:2]);da=np.linalg.norm(a-p);dc=np.linalg.norm(c-p);b=min(b,da*.48,dc*.48);A=p+(a-p)/da*b;C=p+(c-p)/dc*b
        for t in np.linspace(0,1,n):o.append((1-t)**2*A+2*t*(1-t)*p+t*t*C)
    return np.array(o)
def dens(P,m=.12):
    o=[P[0]]
    for a,b in zip(P,P[1:]):
        k=max(1,int(math.ceil(np.linalg.norm(b-a)/m)))
        for i in range(1,k+1):o.append(a+(b-a)*i/k)
    return np.array(o)
# 口のふち：外と中をまるくつなぐ
lip=[(.0,.725),(-.012,.738),(-.016,.750),(-.012,.763),(.0,.775)]
o=rnd(OUT+BASE[:1]);o=np.vstack([np.array(lip[1:]),o[1:]])
inn=rnd(INN)[::-1];inn=np.vstack([inn[:-1],np.array([lip[0]])])
N=96
def lathe(P,uv):
    P=np.asarray(P);d=np.gradient(P,axis=0);
    # 角ごとの法線：隣りあう辺の長さで重みづけ
    e=np.diff(P,axis=0);L=np.linalg.norm(e,axis=1)+1e-9;en=np.stack([-e[:,1],e[:,0]],1)/L[:,None]
    nn=np.zeros_like(P);nn[:-1]+=en/L[:,None];nn[1:]+=en/L[:,None];nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-12
    th=np.linspace(0,2*np.pi,N+1);V=[];NN=[];U=[]
    s=np.r_[0,np.cumsum(L)];
    for i,(x,r) in enumerate(P):
        for j,t in enumerate(th):V.append((x-3.72,r*math.cos(t),r*math.sin(t)));NN.append((nn[i,0],nn[i,1]*math.cos(t),nn[i,1]*math.sin(t)));U.append(uv(x,r,t,s[i],j/N))
    F=[]
    for i in range(len(P)-1):
        for j in range(N):
            a=i*(N+1)+j;b=a+1;c=a+N+1;d_=c+1;
            if P[i,1]>1e-6:F.append((a,b,c))
            if P[i+1,1]>1e-6:F.append((b,d_,c))
    return np.array(V,'f4'),np.array(NN,'f4'),np.array(U,'f4'),np.array(F,'u4')
o=dens(o);inn=dens(inn);base=dens(rnd(BASE));prim=dens(rnd(PRIM))
# 展開：外側=[0,1]x[0,.70] を長さで、底は丸い絵のまま[…]
SO=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))][-1]
W,H=4096,4096;VB=.70;R0=1.0   # 上70%=外側、下30%=底（左）と中（右）
disc=lambda x,r,t,s,u:(.15+.145*r*math.cos(t),.85+.145*r*math.sin(t))
parts=[('out',lathe(o,lambda x,r,t,s,u:(u,.004+(VB-.008)*s/SO))),('base',lathe(base,disc)),('prim',lathe(prim,disc)),('in',lathe(inn,lambda x,r,t,s,u:(.32+.66*u,.72+.26*min(1,max(0,x)/6.72))))]
# ---- 絵：立体の位置でノイズをとるので、つなぎ目が出ない
def noise3(p,f,sd):
    q=p*f;i=np.floor(q).astype(np.int64);w=(q-i).astype('f4');w=w*w*(3-2*w);o_=0
    for c in range(8):
        k=[(c>>a)&1 for a in range(3)];h=((i[...,0]+k[0])*374761393+(i[...,1]+k[1])*668265263+(i[...,2]+k[2])*2147483647+sd*1274126177)&0xffffffff
        h=((h^(h>>13))*1274126177)&0xffffffff;h=((h^(h>>16))&0xffff)/65535.
        o_=o_+h.astype('f4')*np.prod([w[...,a] if k[a] else 1-w[...,a] for a in range(3)],0)
    return o_
def fbm(p,f,sd,n=4):
    a=0;t=0
    for i in range(n):a=a+noise3(p,f*2**i,sd+i)*.5**i;t+=.5**i
    return a/t
def surf(which,w,h):
    if which=='out':
        s=(np.arange(h)+.5)/h*(SO*1.0114)-SO*.0057;s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];x=np.interp(s,s0,o[:,0]);r=np.interp(s,s0,o[:,1]);t=(np.arange(w)+.5)/w*2*np.pi
        X=np.repeat(x[:,None],w,1);R=np.repeat(r[:,None],w,1);T_=np.repeat(t[None],h,0)
    return np.stack([X,R*np.cos(T_),R*np.sin(T_)],-1).astype('f4'),X.astype('f4'),R.astype('f4'),np.repeat(s[:,None],w,1).astype('f4')
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def srgb(c):return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def lines(shape,n,L,wd,seed,ang=None):
    r=np.random.default_rng(seed);im=np.zeros(shape,np.uint8)
    for _ in range(n):
        x,y=r.uniform(0,shape[1]),r.uniform(0,shape[0]);a=r.uniform(0,2*np.pi) if ang is None else r.normal(ang,.25);l=r.exponential(L);bd=r.normal(0,.12)
        P=[(x,y)]
        for k in range(5):P.append((P[-1][0]+math.cos(a)*l/5,P[-1][1]+math.sin(a)*l/5));a+=bd
        P=np.array(P)
        for dx in(-shape[1],0,shape[1]):cv2.polylines(im,[((P+[dx,0])*16).astype(np.int32)],False,int(r.uniform(60,255)),wd,cv2.LINE_AA,4)
    return im.astype('f4')/255
BR=np.array([.815,.690,.435]);BL=np.array([.95,.85,.62]);DK=np.array([.42,.335,.20]);CU=np.array([.76,.535,.42]);SOOT=np.array([.075,.068,.066]);HEAT=np.array([.44,.335,.27])
def paint(P,X,R,mask_cu=None,edge=None,scr=None,lathe_=None,seed=0,ppu=600):
    """返り値：色2種（焦げなし・焦げあり）、荒さ2種、高さ"""
    big=fbm(P,1.3,11+seed,4);mid=fbm(P,5,31+seed,4);gr=fbm(P,26,51+seed,3);fine=fbm(P,70,71+seed,2);spk=fbm(P,17,91+seed,3)
    pat=np.clip(sm(.44,.66,big)*.45+sm(.50,.72,mid)*.45+sm(.56,.74,spk)*.40,0,1)
    c0=np.where(mask_cu[...,None],CU,BR) if mask_cu is not None else np.broadcast_to(BR,P.shape)
    c=c0*(1-pat[...,None]*.52)+DK*(pat[...,None]*.52);c=c*(1+(gr-.5)[...,None]*.42+(fine-.5)[...,None]*.18)
    pit=.45*sm(.74,.84,fbm(P,34,131+seed,2));c=c*(1-pit[...,None]*.5)
    c=c*(1-scr[...,None]*.55)+BL*scr[...,None]*.55
    if edge is not None:c=c*(1-edge[...,None]*.5)+BL*edge[...,None]*.5
    ro=.27+pat*.16+(gr-.5)*.20+pit*.2-scr*.08
    ht=(gr-.5)*.0034+(fine-.5)*.0014-pit*.0016-scr*.0026+(mid-.5)*.004
    # 焦げ：口から首へ、むらを付けて肩で消える
    wob=(fbm(P,1.6,211,3)-.5)*1.5+(fbm(P,7,221,3)-.5)*.55+(fbm(P*np.array([.35,1,1],'f4'),9,231,2)-.5)*.35
    d=X+wob;so=(1-sm(.25,1.95,d))*(X<4);so=np.clip(so,0,1)*(.80+.35*(fbm(P,13,241,3)-.5)*2);so=np.clip(so,0,.96)
    ht_=np.clip((1-sm(1.0,3.6,X+wob*1.1))-so*.5,0,1)*(X<5)
    c2=c*(1-ht_[...,None]*.50)+HEAT*ht_[...,None]*.50*(0.75+.5*gr[...,None]);sc=scr*.55
    so2=so*(1-sc);c2=c2*(1-so2[...,None]*.93)+SOOT*(.7+.8*gr[...,None])*so2[...,None]*.93
    ro2=ro*(1-so2)+(.56+(gr-.5)*.25)*so2+ht_*.05
    return np.clip(c,0,1),np.clip(c2,0,1),np.clip(ro,.1,1),np.clip(ro2,.1,1),ht,so
S=int(sys.argv[1]) if len(sys.argv)>1 else 2048
C=[np.zeros((S,S,3),'f4') for _ in range(2)];O=[np.zeros((S,S,3),'f4') for _ in range(2)]
NM=np.zeros((S,S,3),"f4");NM[...]=(.5,.5,1)
for q in O:q[...]=(1,.5,1)
def nrm(ht,px,py,k=1.):  # px,py=1画素の長さ
    gx=(np.roll(ht,-1,1)-np.roll(ht,1,1))/(2*px);gy=np.gradient(ht,axis=0)/py;n=np.stack([-gx*k,-gy*k,np.ones_like(ht)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return n*.5+.5
h=int(S*VB);P,X,R,s=surf('out',S,h)
scr=np.clip(lines((h,S),260,S*.022,1,3)*.75+lines((h,S),40,S*.06,1,4)*.9+lines((h,S),70,S*.10,1,5,ang=np.pi/2)*.35,0,1)
s0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))]
e=0
for x0,w in((-.012,.03),(7.02,.020),(7.283,.018),(7.42,.022)):e=np.maximum(e,np.exp(-((X-x0)/w)**2))
e=e*(.45+.9*fbm(P,9,301,3))*np.where(X<.05,.5,1)
c,c2,ro,ro2,ht,so=paint(P,X,R,None,np.clip(e,0,1)*(R>.7),scr)
ao=1-.62*np.exp(-((X-7.22)/.045)**2)-.22*np.exp(-((X-7.12)/.06)**2)
gv=np.clip(np.exp(-((X-7.22)/.05)**2),0,1);
for cc in(c,c2):cc*=(1-.55*gv)[...,None]
# ろくろ目：底のほうと首
tl=(np.sin(X*330)+np.sin(X*211+1))*.5*sm(6.9,7.1,X);ht=ht+tl*.0010
for i,(a,b) in enumerate(((c,ro),(c2,ro2))):C[i][:h]=a;O[i][:h]=np.stack([ao,b,np.ones_like(b)],-1)
NM[:h]=nrm(ht,2*np.pi*np.maximum(R,.5)/S,SO*1.0114/h)
# 底
bw=int(S*.30);yy,xx=np.mgrid[0:bw,0:bw];u=(xx+.5)/S;v=(S*VB+yy+.5)/S;Y=(u-.15)/.145;Z=(v-.85)/.145;rr=np.hypot(Y,Z);P=np.stack([np.full_like(Y,7.45),Y,Z],-1).astype('f4')
scr=np.clip(lines((bw,bw),46,bw*.06,1,8)*.8+lines((bw,bw),10,bw*.16,1,9)*.8,0,1);mc=rr<.405
g=lambda r,w:np.exp(-((rr-r)/w)**2)
c,c2,ro,ro2,ht,_=paint(P,P[...,0],rr,mc,np.clip((g(.985,.02)*.6+g(.445,.02)*.8+g(.80,.008)*.7+g(.76,.008)*.7+g(.115,.012)*.7),0,1)*(.4+fbm(P,8,311,3)),scr,seed=400)
dk=np.clip(g(.781,.011)*.85+g(.406,.013)*1.0+g(.085,.02)*.45,0,1);ao=1-.7*dk
ver=sm(.60,.74,fbm(P,6,331,3))*mc*.35;GR=np.array([.36,.36,.20])
for cc in(c,c2):cc[:]=cc*(1-ver[...,None])+GR*ver[...,None];cc*=(1-.72*dk)[...,None]
# 雷管のまわりのすす（焦げありだけ）
k=np.clip(np.exp(-((rr-.41)/.10)**2)*(.25+.9*fbm(P,5,341,3))-.22,0,.75);c2=c2*(1-k[...,None])+SOOT*k[...,None]
for i,(a,b) in enumerate(((c,ro),(c2,ro2))):C[i][-bw:,:bw]=a[-bw:];O[i][-bw:,:bw]=np.stack([ao,b,np.ones_like(b)],-1)
NM[-bw:,:bw]=nrm(ht,1/(.145*S),1/(.145*S))
# 中：口のそばだけ少し明るく、奥は暗い。焦げありはすす
y0=int(S*.705);x0=int(S*.31);yy,xx=np.mgrid[y0:S,x0:S];xL=np.clip(((yy+.5)/S-.72)/.26,0,1)*6.72;t=((xx+.5)/S-.32)/.66*2*np.pi
P=np.stack([xL,.8*np.cos(t),.8*np.sin(t)],-1).astype('f4');gr=fbm(P,14,401,3);m=fbm(P,2.5,411,4);dkk=np.exp(-xL/1.5)
c=(BR*.55*(1-m[...,None]*.5)+DK*.2)*(.30+.70*dkk)[...,None]*(.8+.4*gr[...,None]);c2=SOOT*.38*(.6+1.0*gr[...,None])*(.45+.6*dkk)[...,None]+BR*.05*sm(.55,.7,m)[...,None]
ao=np.clip(.12+.75*np.exp(-xL/.9),0,1)
C[0][y0:,x0:]=c;C[1][y0:,x0:]=c2;O[0][y0:,x0:]=np.stack([ao,.5+.2*(gr-.5),np.full_like(ao,1)],-1);O[1][y0:,x0:]=np.stack([ao,.8+.2*(gr-.5),np.full_like(ao,.0)],-1)
sv=lambda a,f,q=90:Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f,quality=q,subsampling=0)
for i,n in enumerate(('clean','burnt')):sv(C[i],f'web/color_{n}.jpg');sv(O[i],f'web/orm_{n}.jpg')
sv(NM,'web/normal.jpg',92)
# ---- GLB（焦げありの絵を中に入れる。焦げなしは別の絵で差しかえ）
buf=b'';BV=[];AC=[];PR=[]
def add(a,tg,ty):
    global buf
    while len(buf)%4:buf+=b'\0'
    b=a.tobytes();BV.append(dict(buffer=0,byteOffset=len(buf),byteLength=len(b),target=tg));buf+=b;d=dict(bufferView=len(BV)-1,componentType=5126 if a.dtype=='f4' else 5125,count=len(a) if ty!='SCALAR' else a.size,type=ty)
    if ty=='VEC3':d.update(min=a.min(0).tolist(),max=a.max(0).tolist())
    AC.append(d);return len(AC)-1
VV=[];FF=[];off=0
for n,(V,Nn,U,F) in parts:VV.append((V,Nn,U));FF.append(F+off);off+=len(V)
V,Nn,U=[np.vstack([q[i] for q in VV]) for i in range(3)];F=np.vstack(FF)
# 面の向きを法線に合わせる
fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);sg=(fn*Nn[F].mean(1)).sum(1);print('裏向きの面',int((sg<0).sum()),'/',len(F));F[sg<0]=F[sg<0][:,::-1]
prm=dict(attributes=dict(POSITION=add(V,34962,'VEC3'),NORMAL=add(Nn,34962,'VEC3'),TEXCOORD_0=add(U,34962,'VEC2')),indices=add(F.astype('u4').ravel(),34963,'SCALAR'),material=0)
IM=[]
for f in('color_burnt','orm_burnt','normal'):
    while len(buf)%4:buf+=b'\0'
    b=open(f'web/{f}.jpg','rb').read();BV.append(dict(buffer=0,byteOffset=len(buf),byteLength=len(b)));buf+=b;IM.append(dict(bufferView=len(BV)-1,mimeType='image/jpeg',name=f))
while len(buf)%4:buf+=b'\0'
j=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(mesh=0,name='case')],meshes=[dict(name='case',primitives=[prm])],materials=[dict(name='brass',pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicRoughnessTexture=dict(index=1)),occlusionTexture=dict(index=1),normalTexture=dict(index=2))],textures=[dict(source=i,sampler=0) for i in range(3)],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=33071)],images=IM,buffers=[dict(byteLength=len(buf))],bufferViews=BV,accessors=AC)
js=json.dumps(j,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
open('web/case.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(buf))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(buf),0x004E4942)+buf)
print('頂点',len(V),'面',len(F),'glb',(28+len(js)+len(buf))//1024,'KB','長さ',V[:,0].min(),V[:,0].max())
