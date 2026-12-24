import json,math,subprocess as sp,random,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
FT=sp.run("fc-list :lang=ja file | grep -i bold | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip()
W,H,FPS=800,1000,30; PX=1000/15.5; FP=PX*26; HY=758; rng=np.random.default_rng(3); random.seed(5)
def rd(p,tint=None):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)[...,[2,1,0,3]].copy()
    if tint: c=a[...,:3]; red=(c[...,2]>c[...,1]*1.7)&(c[...,2]>90); t=np.clip(c*np.float32([.47,.66,.98])*.98,0,255); a[...,:3]=np.where(red[...,None],c,t)
    a[...,3]/=255; return a
LY={n:rd(f'mz/L_{n}.png') for n in 'dcba'}; LY['ground']=rd('mz/L_ground.png'); DZ=dict(d=130,c=85,b=56,a=37)
for k,q in LY.items(): q[...,:3]*=q[...,3:]
# 遠いものほど空気でかすませる
for k,m in (('d',.42),('c',.24),('b',.08)): LY[k][...,:3]=LY[k][...,:3]*(1-m)+np.float32([215,190,165])*m*LY[k][...,3:]
sk=cv2.imread('/home/claude/granvald/assets/bg/battle_plain.jpg'); sk=sk[:int(sk.shape[0]*.52)]; SKY=cv2.resize(sk,(1500,820),interpolation=cv2.INTER_CUBIC).astype(np.float32); SKY=cv2.GaussianBlur(SKY,(0,0),1.2)
import glob,os
FG={os.path.basename(p)[:-4]:rd(p,os.path.basename(p)[0]=='z') for p in glob.glob('mz4/*.png')}; JC=json.load(open('mz4/cal.json')); JZ=json.load(open('mz4/zekt.json')); STG={int(k):v for k,v in json.load(open('mz4/stag.json')).items()}; MT={**{'c_'+k:v for k,v in JC.items()},**{'z_'+k:v for k,v in JZ.items()}}
def warp(a,M_,b=cv2.BORDER_REFLECT): return cv2.warpAffine(a,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=b)
yy=np.arange(H,dtype=np.float32)[:,None]; xx=np.arange(W,dtype=np.float32)[None]
def bg(cx,v=0,z=1.):
    """cx=カメラの横位置（機体の大きさの単位）、v=速さ（1コマあたり）。速いと横に流れてぼける"""
    o=np.zeros((H,W,3),np.float32); s=cv2.warpAffine(SKY,np.float32([[1,0,-350-(cx*1.6)%300],[0,1,-20]]),(W,H),borderMode=cv2.BORDER_REFLECT); o[:]=s
    def put(q,bl):
        nonlocal o
        if bl>2: q=cv2.blur(q,(int(min(bl,260))|1,1))
        o=o*(1-q[...,3:])+q[...,:3]
    for k in 'dcb': sh=cx*FP/DZ[k]; put(warp(LY[k],np.float32([[1,0,-1600-sh],[0,1,0]])),abs(v)*FP/DZ[k])
    mx=np.repeat(xx,H,0)+1600+cx*np.maximum(0,(yy-HY))/2.6+cx*4; my=np.repeat(yy,W,1); g=cv2.remap(LY['ground'],mx.astype(np.float32),my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if abs(v)>.02:
        for y0,y1 in((HY-20,810),(810,880),(880,940),(940,1000)): b=int(min(300,abs(v)*((y0+y1)/2-HY)/2.6)); g[y0:y1]=cv2.blur(g[y0:y1],(b|1,1)) if b>2 else g[y0:y1]
    put(g,0); sh=cx*FP/DZ['a']; put(warp(LY['a'],np.float32([[1,0,-1600-sh],[0,1,0]])),abs(v)*FP/DZ['a']); return o
def fig(o,n,dx=0,dy=0,s=1.,a=1.,bl=0):
    q=FG[n]; M_=np.float32([[s,0,W/2*(1-s)+dx],[0,s,926*(1-s)+dy]]); q=cv2.warpAffine(q,M_,(W,H),flags=cv2.INTER_LINEAR); al=q[...,3:]*a
    if bl: q=cv2.blur(np.dstack([q[...,:3]*al,al]),(bl|1,1)); return o*(1-q[...,3:])+q[...,:3]
    return o*(1-al)+q[...,:3]*al
def tip(n,w='tip',dx=0,s=1.): x,y=MT[n][w]; return x*W*s+W/2*(1-s)+dx,y*H*s+926*(1-s)
_r=np.hypot(*np.mgrid[-128:128,-128:128]/128.); GL=np.clip(1-_r,0,1)**2.4; CORE=np.clip(1-_r,0,1)**.8
def spr(o,p,col,x,y,rx,ry,a,add=1):
    rx,ry=max(2,int(rx)),max(2,int(ry)); x0,y0=int(x-rx),int(y-ry); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+2*rx),min(H,y0+2*ry)
    if X1<=X0 or Y1<=Y0: return
    q=cv2.resize(p.astype(np.float32),(2*rx,2*ry))[Y0-y0:Y1-y0,X0-x0:X1-x0]; r=o[Y0:Y1,X0:X1]
    if q.ndim==2: q=q[...,None]*a; r[:]=r+q*np.float32(col) if add else r*(1-q)+np.float32(col)*q
    else: al=q[...,3:]*a; r[:]=r+q[...,:3]*al if add else r*(1-al)+q[...,:3]*al
glow=lambda o,x,y,r,col,a=1,ry=None: spr(o,GL,col,x,y,r,ry or r,a)
def noise(sd,n=256):
    r=np.random.default_rng(sd); o=np.zeros((n,n),np.float32)
    for k,a in((4,1),(8,.55),(16,.32),(32,.18),(64,.1)): o+=a*cv2.resize(r.random((k+3,k+3),dtype=np.float32),(n,n),interpolation=cv2.INTER_CUBIC)
    return (o-o.min())/(o.max()-o.min())
NS=[noise(i) for i in range(8)]
def cloud(sd,age):
    """炎→黒煙に変わるかたまり"""
    a,b=NS[sd%8],NS[(sd+3)%8]; n=a*.6+np.roll(b,int(age*70),0)*.4; d=np.clip((1-_r*1.08)*1.5+(n-.5)*1.5,0,1); hot=np.clip(d*1.25+(n-.45)*1.5-age*1.75+.35,0,1)
    col=np.dstack([np.interp(hot,[0,.25,.5,.75,1],c) for c in([34,14,22,90,225],[32,40,110,205,250],[36,150,245,255,255])]); lit=.65+.7*np.clip(np.roll(n,-9,0)-n+.35,0,1); col=col*np.where(hot<.3,lit,1)[...,None]
    return np.dstack([col,np.clip(d*1.7,0,1)*np.clip((1-age)*2.2,0,1)*np.clip((1-_r)*5,0,1)]).astype(np.float32),hot
class P: pass
class FX:
    def __init__(s): s.p=[]
    def add(s,k,x,y,d,vx=0,vy=0,**q): s.p.append(dict(k=k,x=x,y=y,d=d,vx=vx,vy=vy,t=0,**q))
    def step(s,o,dt,sx=0):
        for p in s.p:
            p['t']+=dt; 
            if p['t']<0: continue
            p['x']+=p['vx']*dt+sx*p.get('par',1); p['y']+=p['vy']*dt; p['vy']+=p.get('g',0)*dt; dr=math.exp(-p.get('dr',0)*dt); p['vx']*=dr; p['vy']*=dr
            if p.get('fl') and p['y']>p['fl']: p['y']=p['fl']; p['vy']*=-.35; p['vx']*=.6
            e=p['t']/p['d']
            if e>=1: continue
            k=p['k']; x,y=p['x'],p['y']
            if k=='boom':
                q,hot=cloud(p['sd'],e); r=p['r']*(.45+.75*(1-(1-min(1,e*1.6))**3)); spr(o,q,0,x,y,r,r,1,0); h=max(0,1-e*3); h and glow(o,x,y,r*1.5,(40,110,235),h*.8)
            elif k=='smoke': r=p['r']*(.5+1.1*math.sqrt(e)); q=np.clip((1-_r)*1.6+(NS[p['sd']%8]-.5)*1.4,0,1)*np.clip((1-_r)*3,0,1); spr(o,q,p.get('c',(150,160,165)),x,y,r,r*p.get('sq',1),p.get('a',.6)*(1-e)**1.2,0)
            elif k=='spark':
                L=p.get('L',.045); x1,y1=x-p['vx']*L,y-p['vy']*L; lay=np.zeros((H,W),np.uint8) if 0 else None; f=(1-e); c=p.get('c',(120,205,255)); cv2.line(o,(int(x1),int(y1)),(int(x),int(y)),[float(min(255,v*f+60*f)) for v in c],max(1,int(p.get('w',2)*f+.5)),cv2.LINE_AA)
            elif k=='ring': r=p['r']*(1-(1-e)**2.6); m=np.exp(-((_r*128-108)/7)**2); spr(o,m,p.get('c',(200,235,255)),x,y,r*1.18,r*1.18*p.get('sq',1),(1-e)**1.6*p.get('a',.9))
            elif k=='glow': glow(o,x,y,p['r']*(1+.6*e),p.get('c',(120,200,255)),(1-e)**1.5*p.get('a',1),p['r']*p.get('sq',1)*(1+.6*e))
            elif k=='deb':
                a=p['a0']+p['t']*p['w0']; r=p['r']; pts=np.int32([[x+math.cos(a+b)*r*m_,y+math.sin(a+b)*r*m_] for b,m_ in((0,1),(1.7,.7),(3.1,1.1),(4.6,.6))]); cv2.fillPoly(o,[pts],p.get('c',(40,55,80)),cv2.LINE_AA); cv2.polylines(o,[pts],True,(10,12,18),2,cv2.LINE_AA)
        s.p=[p for p in s.p if p['t']<p['d']]
def star(o,x,y,r,a,ang=0,col=(170,230,255)):
    for q,l,w in((0,1.9,.07),(90,.75,.06),(38,.95,.045),(-38,.95,.045),(16,.6,.04),(-16,.6,.04)):
        t=math.radians(q+ang); L=int(r*l); n=np.zeros((2*L+1,2*L+1),np.float32) if L<900 else None; Y,X=np.mgrid[-L:L+1,-L:L+1].astype(np.float32); u=X*math.cos(t)+Y*math.sin(t); v=-X*math.sin(t)+Y*math.cos(t); m=np.clip(1-np.abs(u)/L,0,1)**1.4*np.exp(-(v/(w*r*np.clip(1-np.abs(u)/L,.05,1)))**2); spr(o,m,col,x,y,L,L,a)
    glow(o,x,y,r*1.25,(70,150,255),a); glow(o,x,y,r*.55,(255,255,255),a*1.3)
def arc(o,cx,cy,R,a0,a1,wd,a,col=(255,225,170)):
    """斬撃の三日月"""
    n=70; po=[];pi=[]
    for i in range(n+1): u=i/n; t=math.radians(a0+(a1-a0)*u); w=wd*math.sin(math.pi*u**.62)**1.1; po.append((cx+math.cos(t)*R,cy+math.sin(t)*R*.82)); pi.append((cx+math.cos(t)*(R-w),cy+math.sin(t)*(R-w)*.82))
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(po+pi[::-1])],255,cv2.LINE_AA); m=m.astype(np.float32)/255; g=cv2.GaussianBlur(m,(0,0),22); o+=g[...,None]*np.float32(col)*1.3*a; o[:]=o*(1-(m*a)[...,None])+255*(m*a)[...,None]
def speed(o,a,sd,horiz=True):
    r=random.Random(sd)
    for _ in range(int(46*a)): y=r.uniform(0,H); x=r.uniform(-300,W); L=r.uniform(200,700); c=r.uniform(.25,.8)*a; w=r.choice([1,1,2,2,4]); q=o[max(0,int(y)-w//2):int(y)+w//2+1,max(0,int(x)):int(x+L)]; q+= (255-q)*c
def text(o,s,x,y,sz,c=(255,255,255),anchor='mm',st=0,sc=(20,14,10)):
    im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)[...,::-1]); ImageDraw.Draw(im).text((x,y),s,font=ImageFont.truetype(FT,int(sz)),fill=c,anchor=anchor,stroke_width=st,stroke_fill=sc); o[:]=np.asarray(im)[...,::-1]
FACE={'cal':(lambda q:(lambda c:c.crop(c.getbbox()))(q.crop((q.width//2,0,q.width,q.height))))(Image.open('e2page/battle/chr_cal.webp').convert('RGBA'))}
def talk(o,who,name,line,e):
    s=min(1,e*5); s=1-(1-s)**3; g=np.clip((np.arange(H)-770)/90,0,1)[:,None,None]*.80*s; o[:]=o*(1-g)+np.float32([52,30,18])*g
    f=FACE[who]; hh=330; w=int(f.width*hh/f.height); im=np.asarray(f.resize((w,hh),1)).astype(np.float32); x=int(-10-(1-s)*260); y=H-hh; x0=max(0,x); q=im[:,x0-x:]; al=q[...,3:]/255; r=o[y:H,x0:x0+q.shape[1]]; r[:]=r*(1-al)+q[...,[2,1,0]]*al
    n=int(max(0,e-.18)*26); s>.9 and (text(o,name,w-5,868,27,(233,184,72),'lm'),text(o,line[:n],w-5,914,31,(255,255,255),'lm'))
def hud(o,who,v,mx):
    x=W-300 if who=='c' else 20; cv2.rectangle(o,(x,18),(x+280,72),(58,32,18),-1); cv2.rectangle(o,(x,18),(x+280,72),(205,150,110),1); text(o,'カラドリウス' if who=='c' else '盗賊のゼクト',x+12,36,21,(255,255,255),'lm'); text(o,str(int(v)),x+268,36,21,(255,255,255),'rm'); cv2.rectangle(o,(x+12,54),(x+268,62),(20,14,10),-1); cv2.rectangle(o,(x+12,54),(x+12+int(256*max(0,v)/mx),62),(70,195,245),-1)
ff=sp.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 19 -pix_fmt yuv420p -movflags +faststart'.split()+['戦闘アニメ 見本6.mp4'],stdin=sp.PIPE)
fx=FX(); dt=1/FPS; cnt=0; keep=[]
def out(o,sh=0,z=1.,cx=W/2,cy=H/2,white=0,hp=None):
    global cnt
    if sh or z!=1: a=random.uniform(-1,1)*sh; b=random.uniform(-1,1)*sh; z=max(z,1+sh/360); o=cv2.warpAffine(o.astype(np.float32),np.float32([[z,0,cx*(1-z)+a],[0,z,cy*(1-z)+b]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    if white: o=o*(1-white)+255*white
    if hp is not None: o=np.array(o,np.float32); hud(o,'z',hp,2200)
    u=np.clip(o,0,255).astype(np.uint8); ff.stdin.write(u.tobytes()); keep.append(cv2.resize(u,(320,400),interpolation=cv2.INTER_AREA)); cnt+=1
Fr=lambda s:int(s*FPS)
def explode(x,y,R=1.):
    for i in range(9): a=random.uniform(0,6.28); r=random.uniform(0,105)*R; fx.add('boom',x+math.cos(a)*r,y+math.sin(a)*r*.8,random.uniform(.7,1.25),math.cos(a)*90,math.sin(a)*60-60,r=random.uniform(85,170)*R,sd=random.randrange(99),dr=2); fx.p[-1]['t']=-random.uniform(0,.22)*(i>2)
    for i in range(int(60*R)): a=random.uniform(0,6.28); v=random.uniform(250,1250); fx.add('spark',x,y,random.uniform(.25,.75),math.cos(a)*v,math.sin(a)*v-160,g=900,dr=1.2,w=random.choice([2,3,4]),c=random.choice([(110,200,255),(70,150,255),(210,240,255)]))
    for i in range(int(14*R)): a=random.uniform(-2.9,-.2); v=random.uniform(260,760); fx.add('deb',x,y,random.uniform(.9,1.6),math.cos(a)*v,math.sin(a)*v,g=1300,r=random.uniform(6,17),a0=random.uniform(0,6),w0=random.uniform(-14,14),fl=random.uniform(900,960))
    fx.add('ring',x,y,.45,r=430*R); fx.add('ring',x,y,.6,r=300*R,sq=.35,c=(110,190,255)); fx.add('glow',x,y,.4,r=420*R,c=(90,170,255),a=1.1)
def slow(t): return 1-(1-t)**2

def big(o,z,dy=0,x=W/2): return cv2.warpAffine(o,np.float32([[z,0,x*(1-z)],[0,z,HY*(1-z)+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def hor(d,z,h,t):   # 機体を描いたカメラの、地平線の高さ（画面の y）
    return 500+1000*d/h*math.tan(math.atan2(t-z,d))
def ground(o,cam,zoom): return big(o,zoom,hor(*cam)-HY)
CGUN=(15,3.6,15.4,6.0); CDASH=(11.5,3.2,15,5.4); CCUT=(10.5,2.0,14.5,5.2)
def shade(o,L,a=.62):   # 足の下の影
    for x,y,rx,ry in L: q=np.clip((1-_r)*1.7,0,1); spr(o,q,(22,30,20),x,y,rx,ry,a,0); spr(o,q,(14,20,14),x,y,rx*.62,ry*.55,a,0)
FGUN=[(640,985,190,44),(530,893,150,30)]
def trail(o,J,t,ln,dx=0,a=1.,col=(255,190,110),inner=.35):
    """刃が実際に通った所だけを光らせる"""
    n=22; q=[]
    def at(u):
        u=max(0,min(5.999,u))*8; i=int(u); f=u-i; A,B=J[i],J[min(48,i+1)]; g=lambda k:np.array([A[k][0]+(B[k][0]-A[k][0])*f,A[k][1]+(B[k][1]-A[k][1])*f])*(W,H)+(dx,0); return g('base'),g('tip')
    m=np.zeros((H,W),np.float32)
    P_=[at(t-ln*(1-i/n)) for i in range(n+1)]
    for i in range(n):
        (b0,t0),(b1,t1)=P_[i],P_[i+1]; k=((i+1)/n)**1.5; 
        for w0,v in((inner,.45),(.70,.8),(.90,1.)): cv2.fillConvexPoly(m,np.int32([b0+(t0-b0)*w0,t0,t1,b1+(t1-b1)*w0]),float(v*k),cv2.LINE_AA)
    g=cv2.GaussianBlur(m,(0,0),20); o+=g[...,None]*np.float32(col)*1.1*a; m=np.clip(m*a,0,1)[...,None]; o[:]=o*(1-m)+np.float32([255,250,238])*m
def burst(o,i,a,cx=400,cy=420,dark=.0):
    r=random.Random(i//2); 
    for _ in range(int(70*a)): t=r.uniform(0,6.28); r0=r.uniform(330,620); w=r.uniform(.004,.016); p=[(cx+math.cos(t)*r0,cy+math.sin(t)*r0),(cx+math.cos(t-w)*1300,cy+math.sin(t-w)*1300),(cx+math.cos(t+w)*1300,cy+math.sin(t+w)*1300)]; cv2.fillPoly(o,[np.int32(p)],(255,235,205),cv2.LINE_AA)
yS=.79*PX
def stagger(o,e,dx,trk=.7):
    """よろけ：足は地面に着いたまま。カメラは7割だけ追いかける"""
    i=min(19,int(max(0,e)*15)); q=max(0,e)*15-i; R0=STG[i]; return fig(o,f'z_y{i:02d}',dx=dx+R0*yS*(1-trk)),i
def stcam(e,trk=.7): i=min(19,int(max(0,e)*15)); return STG[i]*.79*trk
# ===== 銃 =====
for i in range(Fr(1.6)):
    e=i/FPS; o=bg(9-e*1.1,-.03); o=fig(o,'c_talkg',dx=30); talk(o,'cal','エルンスト','見定めさせてもらう。',e); out(o,z=1.0+.03*e,cy=560)
AX_=tip('c_aim')
for i in range(Fr(.6)):
    e=i/FPS; o=ground(bg(-1.0-e*.8,-.03),CGUN,1.5); shade(o,[(x+e*8,y,p,q) for x,y,p,q in FGUN]); o=fig(o,'c_aim',dx=e*8); x,y=tip('c_aim',dx=e*8); q=min(1,e/.8); r=random.Random(i)
    out(o,z=1.0+.06*slow(q),cx=420,cy=380)
def tilt(o,a,z,cx=400,cy=600): return cv2.warpAffine(o,cv2.getRotationMatrix2D((cx,cy),a,z),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
for i in range(Fr(1.15)):      # 銃口のすぐ前から
    e=i/FPS; o=tilt(big(bg(-2-e*.6,-.03),1.5,150),-5,1.12)*np.float32([.80,.72,.66]); z=1.34-.12*slow(min(1,e/.35))+.06*e; o=fig(o,'c_front'); x,y=tip('c_front'); q=max(0,min(1,(e-.25)/.7)); r=random.Random(i+50)
    if .30<e<.58: f=1-abs(e-.44)/.14; hx,hy=JC['front']['head'][0]*W,JC['front']['head'][1]*H; star(o,hx,hy+14,70*f+15,f*.8,col=(90,200,255))
    for _ in range(int(16*(q>0))): a=r.uniform(0,6.28); d=(1-((e*2.4+r.random())%1))*230; glow(o,x+math.cos(a)*d,y+math.sin(a)*d,10,(150,220,255),q)
    if q: glow(o,x,y,60+150*q,(90,180,255),q*1.1); spr(o,CORE,(225,245,255),x,y,20+62*q,18+56*q,q*1.2)
    w=0
    if e>1.05: f=(e-1.05)/.10; star(o,x,y,300+420*f,1.3,ang=i*9); w=.6*f
    out(o,z=z,cx=330,cy=330,sh=3*q,white=min(1,w))
for i in range(Fr(.45)):
    e=i/FPS; o=ground(bg(-1.6),CGUN,1.5); shade(o,FGUN); x,y=tip('c_aim')
    if i==0:
        for k in range(12): a=random.uniform(-.9,.9); v=random.uniform(120,620); fx.add('smoke',x,y,random.uniform(.6,1.1),-math.cos(a)*v,math.sin(a)*v*.8,r=random.uniform(45,105),sd=k,dr=3.5,a=.75,c=(175,190,200))
        for k in range(40): a=random.gauss(0,.4); v=random.uniform(500,1700); fx.add('spark',x,y,random.uniform(.12,.4),-math.cos(a)*v,math.sin(a)*v,w=random.choice([2,3,5]))
        for k in range(18): fx.add('smoke',470+random.uniform(-230,230),915,random.uniform(.6,1.0),random.uniform(-420,420),-random.uniform(10,120),r=random.uniform(50,110),sd=k,dr=3,sq=.5,a=.6,c=(120,160,185))
        fx.add('ring',x-30,y,.35,r=250,sq=1.25); fx.add('deb',x+190,y+10,.9,300,-560,g=1500,r=11,a0=0,w0=18,c=(60,170,225))
    o=fig(o,'c_rec' if i>0 else 'c_aim',dx=20*math.exp(-e*7)); fx.step(o,dt); f=max(0,1-e/.20)
    if f: star(o,x-20,y,270*(.6+.6*f),f,ang=i*7); glow(o,x-120*f,y,260,(90,170,255),f,ry=80)
    out(o,sh=22*math.exp(-e*8),white=(.55 if i==0 else 0))
fx.p.clear()
for i in range(Fr(.65)):
    e=i/FPS; o=bg(-10-e*150,-5.0); o*=.86; speed(o,1,i); y=470+math.sin(e*30)*3; x=280-30*e
    for k in range(3): q=((e*3.2+k/3)%1); R=60+q*150; m=np.exp(-((_r*128-108)/6)**2); spr(o,m,(235,235,215),x+30+q*330,y,R*.32,R,(1-q)*.8)
    spr(o,GL,(60,140,255),x+330,y,420,44,1.0); spr(o,GL,(170,225,255),x+190,y,260,16,1.2); glow(o,x,y,95,(110,190,255),1.1); spr(o,CORE,(255,255,255),x,y,40,13,1.4); out(o,sh=5)
for i in range(Fr(.30)):
    e=i/FPS; o=bg(24,0); o=fig(o,'z_idle',dx=-30); q=e/.26; x=1050-q*670; spr(o,GL,(60,140,255),x+300,470,340,38,1); spr(o,GL,(180,230,255),x+120,470,200,13,1.2); spr(o,CORE,(255,255,255),x,470,36,12,1.4); glow(o,x,470,80,(110,190,255),1); out(o,hp=2200)
HX=390
for i in range(Fr(1.95)):
    e=i/FPS; t=0.06 if i<3 else e-.04; cc=stcam(t); pc=stcam(t-dt); o=bg(24+cc,cc-pc); o,k=stagger(o,t,-30)
    if i==0: explode(HX,460,1.1); sp0=0
    for tt in(.38,.66):
        if abs(t-tt)<dt/2:
            for q in range(9): fx.add('smoke',HX-70+random.uniform(-70,70),940,.6,random.uniform(-260,260),-random.uniform(20,90),r=random.uniform(40,80),sd=q,dr=3,sq=.55,a=.65,c=(120,160,185))
    if .15<t<1.2 and i%2==0: j,_=tip(f'z_y{k:02d}','chest'),0; fx.add('smoke',j[0]-30+STG[k]*yS*.3,j[1],.8,random.uniform(20,90),-random.uniform(60,160),r=random.uniform(28,55),sd=i,a=.55,c=(50,52,58))
    fx.step(o,dt*(.25 if i<3 else 1),sx=-(cc-pc)*PX*.8); i<2 and star(o,HX,460,300,1-i*.3)
    if e>.18: q=min(1,(e-.18)/.16); text(o,'1624',430,215-30*slow(q),92*(1.5-.5*slow(q)),(255,240,190),st=6,sc=(120,20,10))
    out(o,sh=26*math.exp(-e*5)+9*math.exp(-abs(t-.40)*22)+12*math.exp(-abs(t-.68)*20),white=(.75 if i==0 else .3 if i==1 else 0),z=1+.08*math.exp(-e*3),cx=HX,cy=460,hp=2200-1624*min(1,e/.5))
fx.p.clear()
# ===== 剣 =====
for i in range(Fr(1.0)):      # 突撃：手前へ迫ってくる
    e=i/FPS; k=min(1,e/.18); o=ground(bg(95-e*62*k,-2.1*k),CDASH,1.5); speed(o,.75*k,i); b=math.sin(e*36)*5; s_=.90+.22*(e/1.0)**1.6
    for _ in range(3): fx.add('smoke',430+random.uniform(-60,60),935,.55,random.uniform(700,1200),-random.uniform(30,140),r=random.uniform(50,100),sd=random.randrange(8),sq=.6,a=.6,c=(120,160,185))
    for g in(0,1): X,Y=430+20*g,560+20*g+b; l=1+.25*random.random(); spr(o,GL,(50,130,255),X+170*l,Y,290*l*k,46,1.1); spr(o,GL,(170,220,255),X+70,Y,150*k,22,1.3)
    for n in(2,1): o=fig(o,'c_dash',dx=30*n,dy=b,a=.18,bl=60,s=s_)
    o=fig(o,'c_dash',dy=b,s=s_); fx.step(o,dt); e<.88 and talk(o,'cal','エルンスト','確実に、一機ずつだ。',e+.05); out(o,sh=5*k)
fx.p.clear()
WQ=[0,1,2,3]+[4]*15
for i,k in enumerate(WQ):     # タメのアップ：剣を担いで、肩越しににらむ
    e=i/FPS; u=min(1,i/5); h=max(0,(i-4)/14); o=tilt(big(bg(36-e*30,-1.0),1.55,260),-10,1.25)*np.float32([.62,.48,.42]); speed(o,.55,i)
    glow(o,470,420,560,(150,75,25),.55)
    if k and i<6: q=FG[f'c_w{k-1}']; al=q[...,3:]*.30; o=o*(1-al)+q[...,:3]*al
    o=fig(o,f'c_w{k}')
    b,t_=[np.array(JC[f'w{k}'][q])*(W,H) for q in('base','tip')]
    if h>0:      # 刃を根もとから先へ光が走る
        p=b+(t_-b)*min(1.1,h*1.25); d=(t_-b)/np.linalg.norm(t_-b); star(o,p[0],p[1],70+60*h,.9,ang=math.degrees(math.atan2(d[1],d[0]))); 
        r=random.Random(i)
        for _ in range(10): f=r.random()*min(1,h*1.25); a=b+(t_-b)*f; glow(o,a[0]+r.uniform(-26,26),a[1]+r.uniform(-60,6),r.uniform(5,12),(255,220,90),.9)
    if 7<=i<=13: hx,hy=JC['w4']['head'][0]*W,JC['w4']['head'][1]*H; f=1-abs(i-10)/3.5; star(o,hx+20,hy+8,95*f+15,f*.9,col=(90,200,255),ang=-10)
    out(o,sh=1.5+2.5*h,z=1.0+.02*u+.09*h*h,cx=430,cy=340,white=(.35 if i==len(WQ)-1 else 0))
rs=np.random.default_rng(8); NV,NU=30,60; TXV=np.clip(rs.random(NV)*1.25-.15,0,1); TXV[-3:]=1; TXU=cv2.resize(rs.random((NV,9),dtype=np.float32),(NU,NV),interpolation=cv2.INTER_CUBIC)
ANG=lambda t:float(np.interp(t,[0,1.5,2.7,3.3,3.9,4.6,6],[-28,-92,-150,-182,-215,-272,-352]))
def ringarc(o,ta,tb,a=1.,part='all',grow=0.,wd=1.):
    """ロボを囲む大きな光の輪。奥（上半分）は機体の後ろ、手前（下半分）は機体の前に描く。細い筋を重ねる"""
    A0,A1=ANG(ta),ANG(tb)
    if A0-A1<4 or a<=0: return
    n=int(max(10,(A0-A1)/4)); L=np.zeros((H,W,3),np.float32); M_=np.zeros((H,W),np.float32)
    def pt(d,w):
        u=(d+28)/-324.; t=math.radians(d); R=1.0+.30*(1-w)*-1+grow; x=math.cos(t)*495*R; y=math.sin(t)*175*R+(-150+330*u); c,s_=math.cos(math.radians(-7)),math.sin(math.radians(-7)); return (430+x*c-y*s_,455+x*s_+y*c)
    for i in range(n):
        d0=A0+(A1-A0)*i/n; d1=A0+(A1-A0)*(i+1)/n; fr=math.sin(math.radians((d0+d1)/2))>-.05
        if part!='all' and fr!=(part=='front'): continue
        h=((i+1)/n)**.9; near=.55+.75*max(0,math.sin(math.radians(d0))); wid=(.25+.95*h)*near*wd; ui=min(NU-1,int(((-28-d0)/324)*NU))
        for j in range(NV):
            e0=j/NV; e1=(j+1)/NV; w0=1-(1-e0)*wid*1.6; w1=1-(1-e1)*wid*1.6; k=np.clip((TXV[j]*.95+.55*TXU[j,ui]-.18)*h*(.35+.65*e0),0,1)
            if e0>.78: k=max(k,h*min(1,(e0-.78)*7))
            if k<.04: continue
            wh=np.clip((e0-.62)*2.2,0,1)*h+(.35 if TXV[j]>.8 else 0)*h; c=np.float32([255,205,30])*(1-min(1,wh))+np.float32([255,255,245])*min(1,wh); q=np.int32([pt(d0,w0),pt(d1,w0),pt(d1,w1),pt(d0,w1)]); cv2.fillConvexPoly(L,q,[float(z) for z in c],cv2.LINE_AA); cv2.fillConvexPoly(M_,q,float(k),cv2.LINE_AA)
    M_=cv2.GaussianBlur(M_,(0,0),1.1)*a; L=cv2.GaussianBlur(L,(0,0),.8); s_=cv2.resize(L*M_[...,None],(W//4,H//4),interpolation=cv2.INTER_AREA); g=cv2.resize(cv2.GaussianBlur(s_,(0,0),10),(W,H))+cv2.resize(cv2.GaussianBlur(s_,(0,0),3),(W,H))*.5; m=np.clip(M_,0,1)[...,None]; o[:]=o*(1-m*.92)+L*m*.95+g*1.15
TT=[1.5,1.9,2.3,2.7,3.1,3.5,3.9,4.6,5.3,6]; SQ=[1,2,3,4,5,6,7,7,7,7,8,8]+[9]*25; RO=9
def enemy(o,k,dx,s=.86):
    q=FG[f'z_y{k:02d}']; M_=np.vstack([np.float32([[s,0,W/2*(1-s)+dx],[0,s,926*(1-s)-66]]),[0,0,1]]); R_=np.vstack([cv2.getRotationMatrix2D((400,600),RO,1),[0,0,1]]); q=cv2.warpAffine(q,(R_@M_)[:2].astype(np.float32),(W,H),flags=cv2.INTER_LINEAR); al=q[...,3:]; return o*(1-al)+q[...,:3]*al
hit=6; te=0
for i,k in enumerate(SQ):     # 斬る：腰から体ごと回す
    stop=hit<=i<hit+3; e=i/FPS; te+=0 if(i<hit or stop) else dt; cc=stcam(te,.35)
    o=tilt(big(bg(27+cc*1.0-1.5,0),1.34,(hor(*CCUT)-600)/1.16+600-HY),RO,1.16); dk=1*(1 if i<hit+4 else max(.45,1-(i-hit-4)*.05)); o=o*(1-dk*np.float32([.42,.55,.62])); ek=0 if i<hit else 1 if stop else min(19,1+int(te*15)); o=enemy(o,ek,-265+(STG[ek]*yS*.45 if i>=hit else 0))
    if i==hit:
        X0,Y0=185,430
        for q in range(110): a=random.gauss(3.0,.75); v_=random.uniform(300,1900)*random.choice([1,1,-1]); fx.add('spark',X0,Y0,random.uniform(.25,.8),math.cos(a)*v_,-math.sin(a)*v_,g=700,dr=1.5,w=random.choice([2,3,4,6]),c=random.choice([(190,235,255),(110,200,255),(255,250,240)]))
        fx.add('ring',X0,Y0,.45,r=420); fx.add('glow',X0,Y0,.4,r=460,c=(230,205,150))
    if i==hit+4: explode(170,440,1.25); fx.p=[p for p in fx.p if p['k']!='ring' or p['t']>0]
    fx.step(o,dt*(.12 if stop else 1))
    if i<12 and k>=2: 
        q=FG[f'c_f{k-1}']; al=q[...,3:]*(.28 if i<9 else 0); o=o*(1-al)+q[...,:3]*al
    shade(o,[(290,915,170,34),(765,862,120,28)]); t=TT[k]; age=max(0,i-12)/20
    back=np.array(o); 
    if k>=2 and age<1: ringarc(o,min(5.5,age*4.2),t,a=(1-age)**1.1,part='back',grow=.06*age)
    o=fig(o,f'c_f{k}')
    if k>=4 and age<1: ringarc(o,min(5.5,age*4.2),t,a=(1-age)**1.1,part='front',grow=.06*age)
    if i==hit: star(o,185,430,330,1.1,ang=25)
    if stop: x,y=JC[f'f{k}']['tip']; star(o,min(760,max(40,x*W)),min(960,max(40,y*H)),200,.8,ang=30)
    out(o,sh=(4 if i<hit else 24 if stop else 18*math.exp(-(i-hit-3)*.16)),z=1.0+(.03 if i<hit else .07*math.exp(-(i-hit)*.12)),cx=330,cy=520,white=(.75 if i==hit else 0))
fx.p.clear()
for i in range(Fr(1.45)):     # 斬られた敵がよろける
    e=i/FPS; t=.10+e; cc=stcam(t); pc=stcam(t-dt); o=bg(22+cc,cc-pc); o,k=stagger(o,t,20)
    if i==0:
        for q in range(5): fx.add('boom',430+random.uniform(-80,80),470+random.uniform(-90,110),random.uniform(.6,1.),-40,-80,r=random.uniform(70,125),sd=q*3,dr=2); fx.p[-1]['t']=.12
    ex=20+STG[k]*yS*.3
    if e<.7: f=1-e/.7; m=np.zeros((H,W),np.float32); c=np.array([ex+400.,500]); d=np.array([.86,.51]); n_=np.array([-.51,.86]); cv2.fillPoly(m,[np.int32([c-d*200,c+n_*10*f,c+d*200,c-n_*10*f])],1.,cv2.LINE_AA); o+=cv2.GaussianBlur(m,(0,0),16)[...,None]*np.float32([60,150,255])*2.2*f; o=o*(1-m[...,None]*f)+np.float32([235,250,255])*m[...,None]*f
    for tt in(.38,.66):
        if abs(t-tt)<dt/2:
            for q in range(9): fx.add('smoke',ex+400+random.uniform(-70,70),940,.6,random.uniform(-260,260),-random.uniform(20,90),r=random.uniform(40,80),sd=q,dr=3,sq=.55,a=.65,c=(120,160,185))
    fx.step(o,dt,sx=-(cc-pc)*PX*.8)
    q=min(1,e/.16); text(o,'1400',430,215-30*slow(q),92*(1.5-.5*slow(q)),(255,240,190),st=6,sc=(120,20,10)); out(o,sh=10*math.exp(-e*5)+10*math.exp(-abs(t-.68)*20),hp=2200-1400*min(1,e/.45))
fx.p.clear()
SL=[k for k in range(cnt)][-(Fr(1.45)+len(SQ)+len(WQ)):]; cv2.imwrite('z2.png',np.vstack([np.hstack([keep[k] for k in SL[r*11:11+r*11]]) for r in range(3)])); ff.stdin.close(); ff.wait(); print(cnt/FPS,'秒'); idx=np.linspace(int(.9*FPS),cnt-4,40).astype(int); cv2.imwrite('z1.png',np.vstack([np.hstack([cv2.resize(keep[k],(256,320),interpolation=cv2.INTER_AREA) for k in idx[r*10:r*10+10]]) for r in range(4)]))
