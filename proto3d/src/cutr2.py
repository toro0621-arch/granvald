"""第2話の3人：顔グラ資料から、カットインと会話用に切り抜く"""
import cv2,numpy as np
from PIL import Image
out=[]
def go(n,src,box,bgp,fgp=[],bgx=[]):
    A=cv2.imread('/home/claude/granvald/docs/ref/'+src); x0,y0,x1,y1=box; a=A[y0:y1,x0:x1]; h,w=a.shape[:2]
    c=np.median(a[bgp[1]:bgp[3],bgp[0]:bgp[2]].reshape(-1,3),0); d=np.abs(a.astype(int)-c).max(2)
    m=np.where(d>24,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype('uint8'); m[d<7]=cv2.GC_BGD
    for q in fgp: cv2.fillPoly(m,[np.int32([(x*w,y*h) for x,y in q])],cv2.GC_FGD)
    for q in bgx: cv2.fillPoly(m,[np.int32([(x*w,y*h) for x,y in q])],cv2.GC_BGD)
    b=np.zeros((1,65));f=np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,6,cv2.GC_INIT_WITH_MASK); fg=((m==1)|(m==3)).astype('uint8')
    _,l,st,_=cv2.connectedComponentsWithStats(fg,connectivity=8); fg=(l==1+np.argmax(st[1:,4])).astype('uint8')
    K=2; a=cv2.resize(a,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4); a=np.clip(a.astype(float)*1.5-cv2.GaussianBlur(a,(0,0),2.2).astype(float)*.5,0,255).astype('uint8')
    al=cv2.resize(fg.astype('float32'),None,fx=K,fy=K,interpolation=cv2.INTER_LINEAR); al=cv2.GaussianBlur(al,(0,0),1.2); al=np.clip((al-.45)/.45,0,1)
    o=Image.fromarray(np.dstack([a[...,::-1],(al*255).astype('uint8')])); o=o.crop(o.getbbox()); out.append(o); return o
R=json=None
import sys
F='empire-02-faces.png'
leo=go('leo',F,(25,128,508,640),(5,30,45,200),[[(.3,.2),(.65,.2),(.6,.5),(.4,.5)],[(.1,.95),(.2,.6),(.8,.5),(.97,.95)]])
ger=go('gert',F,(532,128,1015,640),(5,30,60,200),[[(.3,.2),(.65,.2),(.6,.5),(.4,.5)],[(.1,.95),(.2,.6),(.8,.5),(.97,.95)]])
s=Image.new('RGB',(2000,1050)); [s.paste(c,(x,0,x+500,1050)) for x,c in((0,(140,30,20)),(500,(255,200,120)),(1000,(20,40,110)),(1500,(150,190,240)))]
s.paste(ger,(0,20),ger); s.paste(leo,(1000,20),leo); s.save('z1.png'); ger.save('chr_gert.png'); leo.save('chr_leo.png')
# 名札にかかった頭のてっぺんは、丸い輪郭に整える
from PIL import ImageDraw
def crown(o,arc,right):
    """arc：頭のてっぺんの輪郭（左→右）。この線より上を消し、線を引く"""
    a=np.array(o).astype(float); h,w=a.shape[:2]; xs=np.arange(w); P=np.array(arc,float); t=np.linspace(0,len(P)-1,400)
    from numpy import interp; k=np.arange(len(P)); X=interp(t,k,P[:,0]); Y=interp(t,k,P[:,1]); G=np.exp(-.5*(np.arange(-30,31)/13.)**2); G/=G.sum(); pad=lambda v:np.convolve(np.pad(v,30,mode='reflect',reflect_type='odd'),G,'valid'); X,Y=pad(X),pad(Y)
    y=np.interp(xs,X,Y,left=Y[0],right=-99); yy=np.arange(h)[:,None]; mk=np.clip((yy-y[None]),0,1); near=(xs>=X[0])&(xs<=X[-1]); ln=np.clip(1-np.abs(yy-y[None]-3)/3.2,0,1)*near[None]*(a[...,3]>120)
    a[...,3]*=mk; a[...,:3]=a[...,:3]*(1-ln[...,None])+np.array([26,20,22])*ln[...,None]; q=Image.fromarray(a.astype('uint8')).crop((0,0,right,h)); return q.crop(q.getbbox())
def fill(o,arc,xe,right):
    # 名札の下のふちで髪を折り返して、欠けた所をうめる。xe＝名札の右の斜めの線（下端のx）
    a=np.array(o).astype(float); h,w=a.shape[:2]; P=np.array(arc,float); xs=np.arange(w); from scipy.interpolate import PchipInterpolator as PI
    top=np.where((xs>=P[0,0])&(xs<=P[-1,0]),PI(P[:,0],P[:,1],extrapolate=True)(xs),999); src=a.copy(); yc=82
    ed=lambda y:xe+(yc-y)*.62                 # 斜めの線の位置
    M0=np.zeros((h,w),bool)
    for y in range(0,yc): M0[y,:int(min(w,ed(y)+7))]=1
    a[M0,3]=0
    for y in range(0,yc):
        for x in range(int(P[0,0]),int(min(P[-1,0],ed(y)+7))):
            if y>=top[x]:
                ys=yc+(yc-y)*1+1; q=src[int(ys),min(w-1,int(x+(yc-y)*.10))]
                if q[3]>60: a[y,x]=q; a[y,x,3]=255*min(1,y-top[x]+.0)
                else: a[y,x]=[*src[yc+6,x][:3],255*min(1,y-top[x])]
    yy=np.arange(h)[:,None]; on=(xs>=P[0,0])&(xs<=ed(0)-0); ln=np.clip(1-np.abs(yy-top[None]-2.2)/2.6,0,1)*(xs<=ed(top.clip(0,yc))+5)[None]*(a[...,3]>60); a[...,:3]=a[...,:3]*(1-ln[...,None])+np.array([26,20,22])*ln[...,None]
    # 継ぎ目をなじませる
    b=cv2.GaussianBlur(a[...,:3].astype('float32'),(0,0),2.2); k=np.exp(-((yy-yc)/3.)**2)*(xs<xe+6)[None]; a[...,:3]=a[...,:3]*(1-k[...,None]*.7)+b*k[...,None]*.7
    q=Image.fromarray(np.clip(a,0,255).astype('uint8')).crop((0,0,right,h)); return q
ger=fill(ger,[(188,104),(205,82),(250,52),(330,28),(430,16),(520,16),(590,30),(640,58)],566,926); leo=fill(leo,[(203,100),(225,78),(280,48),(360,22),(450,7),(530,3),(600,14),(660,40)],492,936)
def deblue(o):
    a=np.array(o).astype(int); B=((a[...,2]-a[...,0]>22)&(np.arange(a.shape[0])[:,None]<115)).astype('uint8'); a[...,3][cv2.dilate(B,np.ones((5,5)))>0]=0
    f=(a[...,3]>0).astype('uint8'); _,l,st,_=cv2.connectedComponentsWithStats(f); a[...,3][l!=1+np.argmax(st[1:,4])]=0; q=Image.fromarray(a.astype('uint8')); return q.crop(q.getbbox())
ger,leo=deblue(ger),deblue(leo)
# 襟のわきに残った背景の白を消す
a=np.array(leo).astype(int); mx,mn=a[...,:3].max(2),a[...,:3].min(2); W=((mn>205)&(mx-mn<26)&(a[...,3]>0)).astype('uint8'); n,l,st,_=cv2.connectedComponentsWithStats(W); 
for i in range(1,n):
    x,y,w_,h_,A_=st[i]
    if A_>150 and 470<y<680 and (x<300 or x>700): a[...,3][cv2.dilate((l==i).astype('uint8'),np.ones((5,5)))>0]=0
leo=Image.fromarray(a.astype('uint8'))
S0=cv2.imread('/home/claude/granvald/docs/ref/empire-01-sheet.png')[628:768,1354:1482]; cv2.imwrite('clsrc.png',cv2.resize(S0,None,fx=5,fy=5,interpolation=cv2.INTER_LANCZOS4))
O='e2page/battle2/'
for n,o in(('gert',ger),('leo',leo)): o.save(f'chr_{n}.png'); f=o.copy(); f.thumbnail((620,520)); f.save(O+f'face_{n}.webp',quality=86)
c=ger.copy(); c.thumbnail((760,900)); c.save(O+'cut_gert.webp',quality=88); print(c.size)

A=cv2.imread('/home/claude/granvald/docs/ref/empire-01-sheet.png')[632:768,1356:1482]; a=cv2.resize(A,None,fx=5,fy=5,interpolation=cv2.INTER_LANCZOS4)
for _ in range(2): a=cv2.bilateralFilter(a,7,22,5)
a=np.clip(a.astype(float)*1.9-cv2.GaussianBlur(a,(0,0),3.2).astype(float)*.9,0,255).astype('uint8'); h,w=a.shape[:2]; c=np.median(a[150:400,8:60].reshape(-1,3),0); d=np.abs(a.astype(int)-c).max(2); m=np.where(d>40,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype('uint8')
P=lambda q,v:cv2.fillPoly(m,[np.int32([(x*w,y*h) for x,y in q])],v)
P([(.3,.2),(.5,.12),(.75,.14),(.82,.4),(.72,.7),(.55,.78),(.42,.72),(.30,.5)],cv2.GC_FGD); P([(.35,.99),(.5,.9),(.62,.82),(.9,.9),(.98,.99)],cv2.GC_FGD); P([(0,0),(.36,0),(.2,.2),(.1,.5),(.2,.9),(0,.95)],cv2.GC_BGD); P([(0,0),(1,0),(1,.03),(0,.03)],cv2.GC_BGD)
b=np.zeros((1,65));f=np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,8,cv2.GC_INIT_WITH_MASK); fg=((m==1)|(m==3)).astype('uint8'); _,l,st,_=cv2.connectedComponentsWithStats(fg,connectivity=4); fg=(l==1+np.argmax(st[1:,4])).astype('uint8'); al=cv2.GaussianBlur(cv2.erode(fg,np.ones((3,3),'uint8')).astype('float32'),(0,0),1.3); al=np.clip((al-.25)/.6,0,1)
cla=Image.fromarray(np.dstack([a[...,::-1],(al*255).astype('uint8')])); cla=cla.crop(cla.getbbox()); q=cla.copy(); q.thumbnail((620,520)); q.save(O+'face_clara.webp',quality=88)
s=Image.new('RGB',(1500,540),(22,35,63)); x=0
for n in('gert','leo','clara'): q=Image.open(O+f'face_{n}.webp'); s.paste(q,(x,540-q.height),q); x+=500
s.save('z1.png')
s=Image.new('RGB',(1900,520),(120,140,170)); s.paste(ger.crop((0,0,926,520)),(0,0),ger.crop((0,0,926,520))); s.paste(leo.crop((0,0,926,520)),(950,0),leo.crop((0,0,926,520))); s.save('z1.png')
