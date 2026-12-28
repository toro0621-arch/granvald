"""頭：顔はゼクト（2つ目）。ヘルメットは全身の資料の形（スコープはなし）"""
from lib import *
import tone,zhead as ZH
def lerp(T,x):
    if x<=T[0][0]:return T[0][1]
    for (a,b),(c,d) in zip(T,T[1:]):
        if x<=c:k=(x-a)/(c-a);k=k*k*(3-2*k);return b+(d-b)*k
    return T[-1][1]
inv=lambda p:((207+p.x/FS,702-p.z/FS),(520-p.y/FS,702-p.z/FS),(850-p.x/FS,702-p.z/FS))
HK=1.22
def helmet():
    N=88;R=[]
    PR=cr([(105.8,2,542,547),(106.6,11,531,558),(108.2,19,521,567),(111.5,26.5,512.5,575),(116.5,32,507,581),(123,35,503.5,584.5),(131,36.8,501.5,586.5),(143,38.2,499.5,588)])
    for i in range(27):
        y=105.8+(143-105.8)*(i/26)**1.7;w,b,f=PR(y);R.append([Q(w*math.sin(t),(b+f)/2+(f-b)/2*math.cos(t),y) for t in [TAU*j/N for j in range(N)]])
    ye=[(0,152.5),(34,151),(58,154),(80,163.5),(102,166.5),(150,164.5),(180,163.5)]
    def ring(k,du=0,dy=0):
        L=[]
        for j in range(N):
            t=TAU*j/N;a=math.degrees(t if t<=math.pi else TAU-t);y=143+(lerp(ye,a)-143)*k;e=k**1.35;c=math.cos(t);rx=44.2+(11.5*max(0,c)**.7 if c>0 else 11*max(0,-c)**.6)*e+du;ru=38.2+8.6*e+du;L.append(Q(ru*math.sin(t),543.8+rx*c,y+dy))
        return L
    o=loft(R[::-1]+[] if 0 else R+[ring(k) for k in(.14,.3,.48,.66,.82,.94,1)]+[ring(1,-.1,1.6),ring(.98,-2.6,1.7),ring(.6,-2.6,2),ring(.1,-2.6,1)],'yel',cap=False,bev=0,smooth=52)
    hull(R[0]+[p+V((0,0,-.02)) for p in R[0]],'yel',bev=0)
    e=ring(1,.15,.7);tubel(e,.0085,'yel2',n=8)
    riv(o,[Q(27,1500,137)]+[Q(-27,1500,137)],F,.013);[riv(o,[Q(g*900,x,140) for x in(519,560)],(-g,0,0),.017) for g in(-1,1)];riv(o,[Q(u,-500,138.5) for u in(0,)],BK,.015)
    # 内がわの暗い面
    loft([[Q(34*math.sin(t),543+40*math.cos(t),y) for t in [TAU*j/40 for j in range(40)]] for y in(126,150)],'dark',bev=0)
HX=6.5                                             # 8面図：頭を少し後ろへ
def build():
    n0=len(PARTS);BONE[0]='head';helmet();tone.paint(PARTS[n0:],'full',inv,.3);[p.data.transform(M.Translation(V((0,HX*FS,0)))) for p in PARTS[n0:]];n1=len(PARTS);ZH.face();n2=len(PARTS);BONE[0]='body';ZH.neck_only()
    a=ZH.Q(0,448,232.5);T=M.Translation(Q(0,588-HX,159.5))@M.Scale(HK,4)@M.Translation(-a)
    for p in PARTS[n1:]:p.data.transform(T)
    tone.paint(PARTS[n1:n2],'body',lambda p:((207,250),)*3,0)
