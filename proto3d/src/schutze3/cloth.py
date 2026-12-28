"""布：えり巻き・胸の垂れ・左肩の垂れ・背中のマント・赤い前垂れと後ろ垂れ。体の面に沿わせて作る（全身の資料の px）"""
from lib import *
import arms as AR,numpy as np
from scipy.ndimage import gaussian_filter,maximum_filter
def jag(n,seed,a=7,dens=.33):
    """ちぎれたすそ：不ぞろいのとがり"""
    r=np.random.RandomState(seed);k=[];x=0;up=True
    while x<n+4:k.append((x,(r.rand()**1.6)*a if up else -r.rand()*a*.35));x+=max(1.2,r.exponential(1/dens));up=not up
    X,Y=zip(*k);return np.interp(np.arange(n),X,Y)
def smo(T,x):
    T=sorted(T)
    if x<=T[0][0]:return T[0][1]
    for (a,b),(c,d) in zip(T,T[1:]):
        if x<=c:k=(x-a)/(c-a);return b+(d-b)*(k*k*(3-2*k)*.5+k*.5)
    return T[-1][1]
def grid(P,m,holes=(),out=None,sol=.014,sm=70):
    """P[i][j]=点。holes=(i,j,ri,rj) の丸い破れ"""
    n,k=len(P),len(P[0]);r=np.random.RandomState(5);fs=[]
    for i in range(n-1):
        for j in range(k-1):
            if any(((i-a)/c)**2+((j-b)/d)**2<1+.5*math.sin(3*math.atan2(j-b,i-a)+a) for a,b,c,d in holes):continue
            fs.append((i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j))
    return mesh([p for q in P for p in q],fs,m,out=out,solid=sol,bev=0,smooth=sm,even=False)
class Field:
    """正面（s=1）か背面（s=-1）から見た、体の面の出っぱり"""
    def __init__(f,s,parts,u0,u1,y0,y1,far,blur,grow):
        T=bvh(parts);U=np.arange(u0,u1+1,2);Y=np.arange(y0,y1+1,2);Z=np.full((len(U),len(Y)),float(far))
        for i,u in enumerate(U):
            for j,y in enumerate(Y):
                h=T.ray_cast(Q(u,520+s*900,y),V((0,s,0)))[0]
                if h is not None:Z[i,j]=max(far,s*(520-h.y/FS-520))
        f.Z=gaussian_filter(maximum_filter(Z,grow),blur);f.b=(u0,y0);f.s=s
    def __call__(f,u,y):
        i=min(f.Z.shape[0]-1.001,max(0,(u-f.b[0])/2));j=min(f.Z.shape[1]-1.001,max(0,(y-f.b[1])/2));a,b=int(i),int(j);p,q=i-a,j-b;Z=f.Z
        return 520+f.s*((Z[a,b]*(1-p)+Z[a+1,b]*p)*(1-q)+(Z[a,b+1]*(1-p)+Z[a+1,b+1]*p)*q)
def cowl():
    BONE[0]='scarf';N=150;K=30;R=[]
    yt=[(0,199),(28,190),(62,170),(100,165),(180,163)];rb=[(0,226),(40,224),(90,212),(130,236),(180,250)]
    for i in range(N):
        a=TAU*i/N;d=math.degrees(a if a<=math.pi else TAU-a);s,c=math.sin(a),math.cos(a);L=s>0;y0=smo(yt,d);y1=smo(rb,d)-(8 if L else 0)*abs(s);ru=(80 if L else 75)-4;rx=71 if c>0 else 84;q=[]
        for j in range(K+1):
            v=j/K;k=smo([(0,.50),(.10,.52),(.22,.60),(.38,.76),(.62,.98),(.80,1.0),(.94,.96),(1,.86)],v);y=smo([(0,y0+17),(.10,y0+3),(.2,y0),(.38,y0+4),(.62,y0+(y1-y0)*.44),(.80,y0+(y1-y0)*.72),(.94,y1),(1,y1+1)],v)
            w=math.sin(math.pi*min(1,v*1.25))**.8 if v<.8 else math.sin(math.pi*min(1,.8*1.25-(v-.8)*2.2)) if 0 else max(0,math.sin(math.pi*min(1,max(0,v))))
            f=(3.3*math.sin(v*17+1.9*math.sin(a+.7)+2.2*c+1.1*math.sin(3*a))+1.5*math.sin(v*29-2.6*math.sin(a)+5*a/TAU*2+.6*math.sin(5*a)))*w*(1+.55*max(0,-c)**.7)
            bk=(28*max(0,-c)**1.5*max(0,min(1,(v-.32)/.3))) if c<0 else 0
            q.append(Q((ru*k+f)*s,535+(rx*k+f+bk)*c,y+.8*f*abs(c)*0+1.1*math.sin(4*a+1)*w))
        R.append(q)
    R.append(R[0]);n=len(R);vs=[p for q in R[:-1] for p in q];k=K+1;N_=n-1;c0=Q(0,535,200)
    mesh(vs,[(i*k+j,i*k+j+1,((i+1)%N_)*k+j+1,((i+1)%N_)*k+j) for i in range(N_) for j in range(K)],'camo',out=lambda p:V((p.x,p.y-c0.y,0)),solid=.020,bev=0,smooth=75,even=False)
def bib(F_):
    """胸に垂れる三角の布と、その上に重なる端"""
    BONE[0]='scarf'
    def dr(T,H,off,seed,A,n=90,m=46,holes=()):
        J=jag(n,seed,9);P=[]
        for i in range(n):
            s=i/(n-1);u0,y0=[smo([(t[0],t[c]) for t in T],s) for c in(1,2)];u1,y1=[smo([(t[0],t[c]) for t in H],s) for c in(1,2)];y1+=J[i];q=[]
            for j in range(m):
                t=j/(m-1);u=u0+(u1-u0)*t+1.4*t*math.sin(s*19+t*4);y=y0+(y1-y0)*t;f=A*(.45+.75*t)*(math.sin(s*21+t*2.2+seed)+.5*math.sin(s*37-t*3));q.append(Q(u,F_(u,y)+off+f+2.5*(1-t)**2,y))
            P.append(q)
        grid(P,'camo',holes,out=lambda p:V((0,-1,0)))
    dr([(0,-46,206),(.5,8,203),(1,70,200)],[(0,-40,214),(.12,-31,234),(.3,-12,262),(.46,8,284),(.58,22,306),(.66,31,300),(.78,45,289),(.9,62,280),(1,72,274)],4.5,3,1.5,holes=((46,40,2.2,2.0),(60,38,1.4,1.4)))
def flap():
    """左肩の垂れ：肩アーマーの形を少し大きくした面"""
    BONE[0]='flap';N=96;R=34;J=jag(N+1,11,11);P=[];c0=Q(105,516,273)
    lp=AR.lerp
    for i in range(N+1):
        a=math.pi*i/N;c,s=math.cos(a),math.sin(a);e=2/2.7;hem=smo([(0,284),(.18,282),(.36,266),(.5,261),(.64,266),(.82,280),(1,282)],i/N)+J[i];q=[]
        for j in range(R+1):
            t=(j/R);y=189.0+(hem-189)*t**1.35;yp=262-(273-y)/.466;yp=max(78.5,yp);w=lp(AR.W_,yp)*.466+5.0+2.4*t;ui=lp(AR.UI,yp)*.466;uo=lp(AR.UO,yp)*.466+5.0+2.8*t
            f=(.5+1.6*t)*(math.sin(i*.42+t*2)+.6*math.sin(i*.83-1.5*t));x=w*math.copysign(abs(c)**e,c)+f*c;u=ui+(uo-ui)*abs(s)**e+f*s-3*(1-t)*(1-s);q.append(Q(105+u,516+x,y-(1.6 if j<2 else 0)))
        P.append(q)
    o=grid(P,'camo',((14,31,1.6,1.6),(80,30,2,1.8)),out=lambda p:p-c0);n=R+1;T_=[]
    for i,q in enumerate(P):   # てっぺんから首のほうへ、布の下にもぐりこむまで
        a=q[0];x=520-a.y/FS;b=Q(52,528+(x-516)*.75,183);T_.append([a.lerp(b,t)+V((0,0,(.05*math.sin(math.pi*t)+.012*math.sin(i*.42)*math.sin(math.pi*min(1,t*1.4))))) for t in [j/12 for j in range(13)]])
    grid(T_,'camo',out=lambda p:V((0,0,1)))
    X=lambda A,B_:decal([o],[Q(900,x,y) for x,y in A],[Q(900,x,y) for x,y in B_],(-1,0,0),'white',.003,n=20,k=4);X([(520,201),(518,224),(520,246)],[(511,201),(509,224),(511,244)]);X([(541,228),(494,222)],[(541,220),(494,214)])
def cape(F_):
    BONE[0]='cape';n,m=190,84;J=jag(n,23,15,.30);P=[]
    # すそ（s＝外0→内1、高さ）。外のはしは、肩の垂れの下から出て腕の後ろへ広がる（8面図）
    H=[(0,426),(.09,440),(.16,470),(.23,512),(.29,472),(.41,434),(.52,418),(.64,398),(.76,386),(.86,372),(1,352)]
    UO_=[(190,84),(246,90),(286,132),(430,162),(520,166)];UI_=[(190,-31),(360,-14),(520,-10)]
    for i in range(n):
        s=i/(n-1);y1=smo(H,s);y0=smo([(0,187),(.2,185),(.42,187),(.62,200),(1,205)],s);q=[]
        for j in range(m):
            t=j/(m-1);y=y0+(y1-y0)*t+J[i]*t**5;u=smo(UO_,y);u+=(smo(UI_,y)-u)*s;near=max(0,min(1,(u-22)/34));A=(1.0+6.6*t)*(.16+.84*near);g=TAU*(5.0*s+.18*math.sin(6.5*s+.6)+.06*t);f=A*(math.sin(g)*(.74+.26*math.sin(9*s+1))+.20*math.sin(2.1*g+1.3+1.2*t)*t)
            x=F_(u,y)-3.4-(f+A*1.05)-2.6*max(0,min(1,(232-y)/20));x+=30*max(0,min(1,(204-y)/17))**1.3*max(0,min(1,(.40-s)*5));k=max(0,min(1,(y-320)/70));x+=max(0,u-108)*.62*k*k*(3-2*k);u+=.45*A*math.cos(g);q.append(Q(u,x,y))
        P.append(q)
    grid(P,'camo',((8,74,2.6,2.2),(17,70,2,3),(60,73,2.2,2.4),(120,75,1.6,2.0),(38,76,2,1.6)),out=lambda p:V((0,1,0)),sol=.016)
def banner(b,X,W,y0,hem,s,trim=1):
    BONE[0]=b;n,m=76,64;J=jag(n,31 if s>0 else 47,7,.40);P=[]
    for i in range(n):
        k=-1+2*i/(n-1);y1=smo(hem,k)+J[i];q=[]
        for j in range(m):t=j/(m-1);y=y0+(y1-y0)*t;q.append(Q(k*W*(1+.03*t),X(k,y)+s*((1.0+1.5*t)*math.sin(k*6.2+.5)*(.2+t)+.7*math.sin(k*13+t*3)*t),y))
        P.append(q)
    o=grid(P,'clothF' if s>0 else 'cloth',((9,55,1.7,1.6),(66,55,1.9,2.2)),out=lambda p:V((0,-s,0)),sol=.013)
    ray=V((0,s,0));ye=min(y for _,y in hem)-3
    for g in(-1,1):decal([o],[Q(g*(W-.5),520+s*500,y) for y in(y0+2,ye)],[Q(g*(W-3.4),520+s*500,y) for y in(y0+2,ye)],ray,'emb',.0045,n=60,k=3)
def build():
    n0=len(PARTS);body=[p for p in PARTS if p['bone'] in('body','pack')]
    cowl();bib(Field(1,body,-90,100,180,330,52,3.0,5));flap();cape(Field(-1,body,-60,200,176,540,58,4.0,7))
    fr=[p for p in PARTS[:n0] if p['bone'] in('hip','sk_F','sk_B')]
    lin=lambda T,x:float(np.interp(x,*zip(*T)))
    # 上のはしはベルトの内がわにはさみ、そこから装甲の面にそって垂らす（浮かせない）
    XF=[(352,595),(360,600),(367,603.6),(380,604.8),(520,606)];XB=[(350,488),(359,483),(366,477),(380,473.6),(396,470),(412,466.8),(428,464.4),(444,463),(520,461.5)]
    banner('ban_F',lambda k,y:lin(XF,y)-1.6*k*k*max(0,min(1,(420-y)/50)),31,352,[(-1,492),(-.6,503),(-.1,522),(.2,514),(.6,500),(1,496)],1);banner('ban_B',lambda k,y:lin(XB,y)+1.6*k*k*max(0,min(1,(430-y)/50)),35,350,[(-1,498),(-.5,508),(0,520),(.4,512),(1,497)],-1)
