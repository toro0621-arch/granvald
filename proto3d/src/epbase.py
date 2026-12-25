# 話ごとの設定の土台
TIME='day'; ROADT=''; SIDEST='Y'; REEDT='W'; QUAYT='WR'; ROADS=[]; YARDS=[]; HILLS=[]
def up(src,seed=1,w=.42):
    """元の 10×12 の地形を 24×28 に引きのばす（境目はゆらす）。木と山と平地だけ"""
    out=[]
    for y in range(NY):
        l=[]
        for x in range(NX):
            a=(x+.5)/2.4-.5+w*nz_(x,y,.55,seed); b=(y+.5)/(28/12)-.5+w*nz_(x,y,.55,seed+7); a=max(0,min(9,round(a))); b=max(0,min(11,round(b))); t=src[b][a]; l.append(t if t in 'FM' else 'P')
        out.append(l)
    return out
def rect(t,x0,x1,y0,y1):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): MG[y][x]=t
def cells_(t,*L):
    for x,y in L: MG[y][x]=t
def seg(px,py,a,b):
    (x0,y0),(x1,y1)=a,b; dx,dy=x1-x0,y1-y0; t=max(0,min(1,((px-x0)*dx+(py-y0)*dy)/(dx*dx+dy*dy or 1))); return math.hypot(px-x0-dx*t,py-y0-dy*t)
def rdist(a,gy,pts): return min(seg(a,gy,p,q) for p,q in zip(pts,pts[1:]))
def nearroad(x,y): return any(rdist(x,y,p)<1.1 for w,v,p in ROADS) or any(a-1<=x<=b+1 and c-1<=y<=d+1 for a,b,c,d,v in YARDS)
def road(x,y):     # 道と、土・石畳の広場。ROADS=[(半幅, 石畳, 点の並び)]、YARDS=[(x0,x1,y0,y1,石畳)]
    a,b=cellof(x,y); gy=NY-1-b; m=0; v=0; wa=.22*noise.noise((x*.10,y*.10,3)); wb=.22*noise.noise((x*.10,y*.10,8))
    for w,c,p in ROADS:
        d=rdist(a+(0 if c else wa),gy+(0 if c else wb),p); q=1-max(0,min(1,(d-w)/.12)); 
        if q>m: m=q; v=c
    n=.35*noise.noise((x*.35,y*.35,5))
    for x0,x1,y0,y1,c in YARDS:
        d=min(a-x0,x1-a,gy-y0,y1-gy)+.5+(n if not c else n*.3); q=max(0,min(1,d/.25))
        if q>=m and q>0: m=q; v=max(v,c)
    return max(0,min(1,m+.55*noise.noise((x*.9,y*.9,5))*(m>0)*(m<1))),v*m
def CLEAR(x,y): return False
def cragk(x,y): return 1. if 0<=x<NX and 0<=y<NY else .65+2.0*max(0,nz_(x,y,.15,33)-.02)
def far(x,y,base=213,amp=22):       # いちばん奥の山なみと、ふもとの森
    f=wpos(x,NY-1-y)[1]-base-amp*nz_(x,y,.09,31)
    n=nz_(x,y,.15,33)+.35*nz_(x,y,.4,12)
    if f>9 and n<-.02: return 'F' if nz_(x,y,.32,4)>-.25 else 'P'
    return 'M' if f>0 else 'F' if f>-17 and nz_(x,y,.35,6)>-.42 else None
def wood(x,y,t=.13,s=21): return 'F' if nz_(x,y,.17,s)+.35*nz_(x,y,.5,8)>t else 'P'
def outer(x,y): return far(x,y) or wood(x,y)
def typ(i,j):
    x,y=i,NY-1-j
    return MG[y][x] if 0<=x<NX and 0<=y<NY else outer(x,y)
def hill(x,y): return max([0]+[p*max(0,1-math.hypot(x-a,y-b)/r)*1.5 for a,b,r,p in HILLS])
def ground(x,y): return min(1.8,hill(x,y))
def hbase(i,j):
    x,y=i,NY-1-j; r=random.Random(i*131+j*17).random(); t=typ(i,j)
    if t in 'WRSQ': return -.95
    h=round(ground(x,y)/.9)*.9
    if t=='F' and r<.18: h+=.45
    if t=='M': h+=1.6+(.5 if r<.4 else 0)
    if t=='Y': h=2.7
    return round(h,2)
