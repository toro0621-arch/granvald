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
FG={n:rd(f'mz/{n}.png',n[0]=='z') for n in('c_talk','c_aim','c_rec','c_dash','c_wind','c_mid','c_cut','c_end','z_idle','z_hit','z_hit2')}; MT={n:json.load(open(f'mz/{n}.json')) for n in FG}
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
ff=sp.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 19 -pix_fmt yuv420p -movflags +faststart'.split()+['戦闘アニメ 見本.mp4'],stdin=sp.PIPE)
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
# ===== 銃 =====
for i in range(Fr(1.9)):
    e=i/FPS; o=bg(-9+e*1.1,.03); o=fig(o,'c_talk',dx=40); talk(o,'cal','エルンスト','見定めさせてもらう。',e); out(o,z=1.0+.03*e,cy=560)
for i in range(Fr(.85)):
    e=i/FPS; o=bg(4+e*.8,.03); o=fig(o,'c_aim',dx=-95-e*10); x,y=tip('c_aim',dx=-95-e*10); q=min(1,e/.8); r=random.Random(i)
    for _ in range(9): a=r.uniform(0,6.28); d=(1-((e*2.2+r.random())%1))*120; glow(o,x+math.cos(a)*d,y+math.sin(a)*d,7,(150,220,255),q)
    glow(o,x,y,20+45*q,(110,190,255),q*.9); out(o,z=1.04+.10*slow(q),cx=560,cy=360)
for i in range(Fr(.42)):
    e=i/FPS; o=bg(4.7+e*.2); o=fig(o,'c_rec',dx=-105-26*math.exp(-e*9)); x,y=tip('c_rec',dx=-105)
    if i==0:
        for k in range(12): a=random.uniform(-.9,.9); v=random.uniform(120,620); fx.add('smoke',x,y,random.uniform(.6,1.1),math.cos(a)*v,math.sin(a)*v*.8,r=random.uniform(40,95),sd=k,dr=3.5,a=.75,c=(175,190,200))
        for k in range(40): a=random.gauss(0,.33); v=random.uniform(500,1700); fx.add('spark',x,y,random.uniform(.12,.4),math.cos(a)*v,math.sin(a)*v,w=random.choice([2,3,5]))
        for k in range(16): fx.add('smoke',300+random.uniform(-150,190),935,random.uniform(.6,1.0),random.uniform(-420,420),-random.uniform(10,90),r=random.uniform(40,90),sd=k,dr=3,sq=.5,a=.6,c=(120,160,185))
        fx.add('ring',x+30,y,.35,r=230,sq=1.25); fx.add('deb',x-250,y+10,.9,-240,-560,g=1500,r=9,a0=0,w0=18,c=(60,170,225),fl=940)
    fx.step(o,dt); f=max(0,1-e/.20); f and (star(o,x+25,y,230*(.6+.6*f),f,ang=i*7),glow(o,x+140*f,y,240,(90,170,255),f,ry=70)); out(o,sh=20*math.exp(-e*8),white=(.55 if i==0 else 0))
fx.p.clear()
for i in range(Fr(.75)):       # 弾を追いかける：弾は止めて、背景を一気に流す
    e=i/FPS; o=bg(10+e*150,5.0); o*=.86; speed(o,1,i); y=470+math.sin(e*30)*3; x=520+30*e
    for k in range(3): R=60+((e*3.2+k/3)%1)*150; q=((e*3.2+k/3)%1); m=np.exp(-((_r*128-108)/6)**2); spr(o,m,(235,235,215),x-30-q*330,y,R*.32,R,(1-q)*.8)
    spr(o,GL,(60,140,255),x-330,y,420,44,1.0); spr(o,GL,(170,225,255),x-190,y,260,16,1.2); glow(o,x,y,95,(110,190,255),1.1); spr(o,CORE,(255,255,255),x,y,40,13,1.4); out(o,sh=5)
for i in range(Fr(.30)):
    e=i/FPS; o=bg(26,0); o=fig(o,'z_idle',dx=70); q=e/.26; x=-250+q*720; spr(o,GL,(60,140,255),x-300,470,340,38,1); spr(o,GL,(180,230,255),x-120,470,200,13,1.2); spr(o,CORE,(255,255,255),x,470,36,12,1.4); glow(o,x,470,80,(110,190,255),1); out(o,hp=2200)
for i in range(Fr(1.75)):
    e=i/FPS; sl=0 if i<3 else (1-math.exp(-(e-.1)*4)); o=bg(26-9*sl,-.9*math.exp(-max(0,e-.1)*4)*(i>=3)); o=fig(o,'z_hit' if e<.14 else 'z_hit2',dx=70+34*sl)
    if i==0: explode(455,455,1.15)
    fx.step(o,dt*(.25 if i<3 else 1)); i<2 and star(o,455,455,300,1-i*.3)
    if e>.18: q=min(1,(e-.18)/.16); text(o,'1624',470,300-60*slow(q),92*(1.5-.5*slow(q)),(255,240,190),st=6,sc=(120,20,10))
    out(o,sh=26*math.exp(-e*5),white=(.75 if i==0 else .3 if i==1 else 0),z=1+.10*math.exp(-e*3),cx=455,cy=455,hp=2200-1624*min(1,e/.5))
fx.p.clear()
# ===== 剣 =====
for i in range(Fr(1.05)):
    e=i/FPS; k=min(1,e/.18); o=bg(-30+e*62*k,2.1*k); speed(o,.75*k,i); b=math.sin(e*38)*3
    for _ in range(3): fx.add('smoke',300+random.uniform(-40,60),930,.55,-random.uniform(700,1200),-random.uniform(30,140),r=random.uniform(45,90),sd=random.randrange(8),sq=.6,a=.6,c=(120,160,185))
    for g in(0,1):
        X,Y=405-14*g,520+18*g+b; l=1+.25*random.random(); spr(o,GL,(50,130,255),X-150*l,Y,250*l*k,40,1.1); spr(o,GL,(170,220,255),X-60,Y,130*k,20,1.3)
    for n in(2,1): o=fig(o,'c_dash',dx=-10-46*n,dy=b,a=.20,bl=60)
    o=fig(o,'c_dash',dx=-10+22*k,dy=b); fx.step(o,dt); e<.9 and talk(o,'cal','エルンスト','確実に、一機ずつだ。',e+.05); out(o,sh=4*k,z=1.03)
fx.p.clear()
for i in range(Fr(.20)):
    e=i/FPS; o=bg(36+e*16,.7*(1-e*4)); o=fig(o,'z_idle',dx=255,s=.96); o=fig(o,'c_wind' if i<4 else 'c_mid',dx=-250+e*330); out(o,z=1.04,hp=2200)
for i in range(Fr(1.7)):
    e=i/FPS; hs=i<4; sl=0 if hs else 1-math.exp(-(e-.13)*4.5); o=bg(39.2+5*sl,.9*math.exp(-max(0,e-.13)*4.5)*(not hs))
    o=fig(o,'z_hit' if e<.2 else 'z_hit2',dx=255+60*sl,s=.96); o=fig(o,'c_cut' if e<.16 else 'c_end',dx=-165+20*sl)
    if i==0:
        for k in range(75): a=random.gauss(.55,.45); v=random.uniform(300,1700)*random.choice([1,1,-1]); fx.add('spark',560,520,random.uniform(.2,.65),math.cos(a)*v,math.sin(a)*v,g=700,dr=1.5,w=random.choice([2,3,4,5]),c=random.choice([(190,235,255),(110,200,255),(255,250,240)]))
        for k in range(12): a=random.uniform(-2.8,-.1); v=random.uniform(260,700); fx.add('deb',570,500,1.4,math.cos(a)*v,math.sin(a)*v,g=1300,r=random.uniform(6,15),a0=k,w0=random.uniform(-14,14),fl=random.uniform(900,960))
        fx.add('ring',560,520,.4,r=380); fx.add('glow',560,520,.35,r=420,c=(230,205,150))
    a=1 if hs else max(0,1-(e-.13)/.22); 
    if a>0: arc(o,360,500,430,-112+(0 if hs else 10),(-112+178*min(1,(i+1.4)/3.2)),120*(.5+.5*a),a)
    if i==5: 
        for k in range(4): fx.add('boom',570+random.uniform(-70,80),480+random.uniform(-90,110),random.uniform(.7,1.),60,-70,r=random.uniform(70,125),sd=k*3,dr=2)
    fx.step(o,dt*(.15 if hs else 1)); 0
    if e>.2: q=min(1,(e-.2)/.16); text(o,'1400',575,300-60*slow(q),92*(1.5-.5*slow(q)),(255,240,190),st=6,sc=(120,20,10))
    out(o,sh=22*math.exp(-e*5),white=(.7 if i==0 else 0),z=1.02+.10*math.exp(-e*3),cx=540,cy=500,hp=2200-1400*min(1,e/.5))
ff.stdin.close(); ff.wait(); print(cnt/FPS,'秒'); idx=[int(t*FPS) for t in(.9,2.5,2.77,2.87,3.4,4.05,4.25,4.4,4.7,5.3,6.3,6.8,7.12,7.2,7.35,7.8)]; cv2.imwrite('z1.png',np.vstack([np.hstack([keep[min(k,cnt-1)] for k in idx[r*8:r*8+8]]) for r in(0,1)]))
