def vmat(n,a,b,sc=2.5,ro=.9): return nmat(n,a,b,sc,rough=ro)[0]
VM=dict(pl=vmat('plaster',(.50,.42,.29),(.74,.66,.50),1.6),wd=vmat('wood',(.060,.034,.018),(.17,.098,.050),3.5),st=vmat('stone',(.16,.155,.15),(.42,.40,.37),2.4),dk=vmat('dark',(.008,.009,.012),(.025,.027,.034),2,.3),dr=vmat('door',(.10,.055,.026),(.21,.12,.058),4),bn=vmat('burnt',(.006,.005,.005),(.045,.036,.030),2.2),hy=vmat('hay',(.38,.26,.075),(.68,.50,.18),4),fire=mat('ember',(1,.22,.02),emit=3))
RF={'red':leafmat('roofr',(.085,.020,.013),(.24,.062,.034),(.40,.135,.075),trans=0),'gray':leafmat('roofg',(.055,.056,.062),(.155,.158,.17),(.30,.30,.31),trans=0),'burn':leafmat('roofb',(.008,.006,.005),(.035,.022,.016),(.11,.065,.04),trans=0)}
SMOKE=[]
class Pk:
    def __init__(s): s.b={}
    def box(s,m,c,sz,rot=None,col=None):
        v,f,cs=s.b.setdefault(m,([],[],[])); k=len(v); c=V(c); e=[V((a*sz[0]/2,b*sz[1]/2,d*sz[2]/2)) for d in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
        v+=[c+(rot@q if rot else q) for q in e]; f+=[tuple(k+q for q in F) for F in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]; cs+=[col if col is not None else .5]*8
    def tri(s,m,p,t,ax):       # 三角の妻壁
        v,f,cs=s.b.setdefault(m,([],[],[])); k=len(v); v+=[V(q) for q in p]+[V(q)+V(ax)*t for q in p]; f+=[(k,k+1,k+2),(k+5,k+4,k+3),(k,k+3,k+4,k+1),(k+1,k+4,k+5,k+2),(k+2,k+5,k+3,k)]; cs+=[.5]*6
    def put(s,x,y,z,ang,sc=1):
        r=M.Rotation(math.radians(ang),3,'Z'); nm=[]
        for m,(v,f,cs) in s.b.items(): o=obj('house',[tuple(r@q*sc+V((x,y,z))) for q in v],f,RF.get(m) or VM[m],cs); nm.append(o.name)
        return nm
def rx(a): return M.Rotation(a,3,'X')
def house(w,d,hw,hr,roof='red',burn=False,chim=True,seed=1,front='long'):
    p=Pk(); q=random.Random(seed); wl='bn' if burn else 'pl'; wd='bn' if burn else 'wd'
    p.box('st',(0,0,.2),(w+.12,d+.12,.4)); p.box(wl,(0,0,.4+hw/2),(w,d,hw)); T=.4+hw; b=.12
    for sx in(-1,1): p.tri(wl,[(sx*(w/2-.06),-d/2,T),(sx*(w/2-.06),d/2,T),(sx*(w/2-.06),0,T+hr)],.06,(sx,0,0))
    for sx in(-1,1):
        for sy in(-1,1): p.box(wd,(sx*w/2,sy*d/2,.4+hw/2),(b*1.3,b*1.3,hw))
    for sy in(-1,1):       # 正面と裏の木組み
        for z in(.46,T-.05,.4+hw*.55): p.box(wd,(0,sy*(d/2+.01),z),(w,b*.7,b))
        n=max(3,int(w/.8)); 
        for a in range(1,n): p.box(wd,(-w/2+w*a/n,sy*(d/2+.01),.4+hw/2),(b*.85,b*.7,hw))
        for a in(0,n-1): X=-w/2+w*(a+.5)/n; L_=math.hypot(w/n,hw*.55); p.box(wd,(X,sy*(d/2+.012),.4+hw*.275),(L_*.92,b*.6,b*.8),M.Rotation((1 if a else -1)*math.atan2(hw*.55,w/n)*-1,3,'Y'))
    for sx in(-1,1):       # 妻側
        for z in(.46,T-.05,.4+hw*.55): p.box(wd,(sx*(w/2+.01),0,z),(b*.7,d,b))
        for a in(1,2): p.box(wd,(sx*(w/2+.01),-d/2+d*a/3,.4+hw/2),(b*.7,b*.85,hw))
        p.box(wd,(sx*(w/2+.01),0,T+hr*.45),(b*.7,b*.9,hr*.9)); p.box(wd,(sx*(w/2+.01),0,T+hr*.40),(b*.7,d*.58,b*.8))
        for sy in(-1,1): L_=math.hypot(d/2,hr); p.box(wd,(sx*(w/2+.02),sy*d/4,T+hr/2),(b*.7,L_,b),rx(-sy*math.atan2(hr,d/2)))
        p.box('dk',(sx*(w/2+.03),0,.4+hw*.77),(.06,.5,.42)); p.box(wd,(sx*(w/2+.05),0,.4+hw*.77),(.05,.05,.44)); p.box(wd,(sx*(w/2+.05),0,.4+hw*.77),(.05,.52,.05))
        if front=='gable': p.box('dr',(sx*(w/2+.04),0,.4+.5),(.08,.85,1.0)); p.box(wd,(sx*(w/2+.05),0,.4+1.06),(.1,1.0,.12))
    for sy in(-1,1):
        if front=='long': p.box('dr',(0,sy*(d/2+.04),.4+.46),(.62,.08,.95)); p.box(wd,(0,sy*(d/2+.06),.4+.98),(.8,.1,.1)); p.box('st',(0,sy*(d/2+.28),.1),(.9,.5,.2))
        for X in(-w*.32,w*.32): p.box('dk',(X,sy*(d/2+.03),.4+hw*.77),(.5,.06,.42)); p.box(wd,(X,sy*(d/2+.055),.4+hw*.77),(.05,.05,.44)); p.box(wd,(X,sy*(d/2+.055),.4+hw*.77),(.52,.05,.05)); p.box(wd,(X,sy*(d/2+.07),.4+hw*.77-.25),(.62,.12,.06))
    ov=.34; an=math.atan2(hr,d/2); L_=(d/2+ov)/math.cos(an); rows=10; tl=L_/rows; nt_=int((w+2*ov)/.23); rk='burn' if burn else roof
    for sy in(-1,1):
        p.box(wd,(0,sy*(d/4+ov/2),T+hr/2-ov*math.tan(an)/2-.03),(w+2*ov-.1,L_,.05),rx(-sy*an))
        for r in range(rows):
            f=(r+.5)/rows; yy=sy*(d/2+ov)*(1-f); zz=T+hr-abs(yy)*math.tan(an)+.05
            for c in range(nt_):
                if burn and q.random()<(.62 if noise.noise((c*.25,r*.4,sy*3+seed))>.0 else .06): continue
                X=-(w/2+ov)+(c+.5+(.5 if r%2 else 0))*(w+2*ov)/nt_
                if X>w/2+ov: continue
                p.box(rk,(X,yy,zz+q.uniform(-.012,.012)),(.225,tl*1.32,.055),rx(-sy*(an-.10)),.45+q.uniform(-.28,.28)+(.10 if r%2 else 0))
    for c in range(int((w+2*ov)/.32)): p.box(rk,(-(w/2+ov)+(c+.5)*.32,0,T+hr+.09),(.30,.26,.12),None,.35+q.uniform(-.1,.2))
    for sx in(-1,1):
        for sy in(-1,1): p.box(wd,(sx*(w/2+ov),sy*(d/4+ov/2),T+hr/2-ov*math.tan(an)/2),(.08,L_,.16),rx(-sy*an))
    if chim: p.box('st',(w*.28,d*.18,T+hr*.95),(.46,.46,1.3)); p.box('st',(w*.28,d*.18,T+hr*.95+.68),(.58,.58,.14)); p.box('bn',(w*.28,d*.18,T+hr*.95+.76),(.3,.3,.03))
    if burn:
        for _ in range(9): p.box('fire',(q.uniform(-w*.4,w*.4),q.uniform(-d*.4,d*.4),T+hr*q.uniform(.05,.45)),(.22,.16,.05),rx(q.uniform(-1,1)))
        for _ in range(12): p.box('bn',(q.uniform(-w*.75,w*.75),-d/2-q.uniform(.1,.9),.06),(q.uniform(.3,.9),.09,.09),M.Rotation(q.uniform(0,3),3,'Z'))
    return p
def well():
    p=Pk(); 
    for l in range(3):
        for q in range(12): a=(q+.5*(l%2))/12*6.283; p.box('st',(math.cos(a)*.55,math.sin(a)*.55,.13+l*.24),(.30,.22,.22),M.Rotation(a+1.57,3,'Z'))
    p.box('dk',(0,0,.45),(.75,.75,.05))
    for s in(-1,1): p.box('wd',(s*.62,0,.95),(.1,.1,1.9)); 
    p.box('wd',(0,0,1.45),(1.3,.09,.09))
    for s in(-1,1):
        for r in range(3):
            for c in range(7): p.box('red',(-.78+c*.26,s*(.12+r*.17),2.12-r*.13),(.25,.25,.05),rx(-s*.62),.35+((c*7+r*3)%5)*.09)
    return p
def fence(L_):
    p=Pk(); n=int(L_/.36)
    for c in range(n+1): p.box('wd',(-L_/2+c*L_/n,0,.36),(.13,.07,.72+.1*((c*5)%3)))
    for z in(.24,.52): p.box('wd',(0,.05,z),(L_,.05,.08))
    return p
def cart():
    p=Pk(); p.box('dr',(0,0,.55),(1.5,.85,.1))
    for s in(-1,1): p.box('dr',(0,s*.42,.72),(1.5,.06,.28)); p.box('wd',(1.15,s*.3,.5),(1.0,.07,.07))
    for s in(-1,1):
        for q in range(12): a=q/12*6.283; p.box('wd',(-.1+math.cos(a)*.38,s*.5,.4+math.sin(a)*.38),(.22,.08,.08),M.Rotation(-a+1.57,3,'Y'))
        for q in range(3): p.box('wd',(-.1,s*.5,.4),(.72,.05,.05),M.Rotation(q*1.047,3,'Y'))
    for q in range(26): p.box('hy',(Z.uniform(-.55,.55),Z.uniform(-.3,.3),Z.uniform(.68,1.02)),(.5,.12,.12),M.Rotation(Z.uniform(0,3),3,'Z'))
    return p
def barrels():
    p=Pk()
    for X,Y in((0,0),(.52,.1),(.2,.5)):
        for q in range(8): a=q/8*6.283; p.box('dr',(X+math.cos(a)*.18,Y+math.sin(a)*.18,.32),(.17,.06,.62),M.Rotation(a+1.57,3,'Z'))
        p.box('wd',(X,Y,.6),(.34,.34,.05))
    p.box('dr',(-.6,.35,.27),(.54,.54,.54)); 
    return p

VM['cl']=vmat('cloth',(.36,.31,.22),(.62,.56,.42),1.2); VM['lg']=vmat('log',(.09,.052,.028),(.25,.155,.085),2.2); VM['lit']=mat('lit',(1,.58,.20),emit=5.5); VM['fl']=vmat('flag',(.13,.010,.018),(.26,.03,.04),1.5); VM['ir']=vmat('iron',(.05,.05,.055),(.16,.155,.15),2,.5); VM['sk']=vmat('sack',(.27,.20,.10),(.48,.38,.22),3); VM['or']=vmat('orange',(.35,.10,.02),(.62,.23,.05),2)
RF['stn']=leafmat('stn',(.13,.125,.12),(.30,.29,.275),(.47,.455,.43),trans=0); RF['brown']=leafmat('roofbr',(.035,.022,.014),(.115,.072,.044),(.22,.145,.09),trans=0); RF['brick']=leafmat('brick',(.12,.045,.028),(.27,.115,.07),(.40,.21,.14),trans=0)
_me={}
def inst(p,x,y,z,ang,sc=1):
    """同じ部品は形を使い回して置く"""
    if id(p) not in _me:
        L_=[]
        for m,(v,f,cs) in p.b.items(): o=obj('house',v,f,RF.get(m) or VM[m],cs); L_.append(o.data); D.objects.remove(o)
        _me[id(p)]=(p,L_)
    nm=[]
    for me in _me[id(p)][1]: o=D.objects.new('house',me); C.scene.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(ang)); o.scale=(sc,)*3; nm.append(o.name)
    return nm
def at(x,y): return wpos(x,NY-1-y)                 # (東, 南) 小数でもよい
def gh(x,y): return ch.get((round(x),round(NY-1-y)),0)
def put(p,x,y,a=0,sc=1.,z=None,k='house',dy=0):    # a=0：長い辺が東西
    X,Y=at(x,y); ins=-.6<x<NX-.4 and -.6<y<NY-.4; n=inst(p,X,Y,gh(x,y) if z is None else z,45+a,sc); ins and rec(k,Y+dy,n); return X,Y
def putbig(p,x,y,a=0,sc=1.,z=None,k='house'):
    """大きい建物：マスごとに切って、前後の重なりを正しくする"""
    X,Y=at(x,y); zz=gh(x,y) if z is None else z; r=M.Rotation(math.radians(45+a),3,'Z'); G={}
    for m,(v,f,cs) in p.b.items():
        q=[r@c*sc+V((X,Y,zz)) for c in v]; k0=0; F_=0
        # 箱（8点6面）と三角（6点5面）の並びを順に読む
        while k0<len(v):
            nv,nf=(8,6) if F_<len(f) and len(f[F_])==4 and f[F_]==(k0+3,k0+2,k0+1,k0) else (6,5)
            c=sum((q[e] for e in range(k0,k0+nv)),V((0,0,0)))/nv; a_,b_=cellof(c.x,c.y); g=G.setdefault((round(a_),round(b_)),{}).setdefault(m,([],[],[])); o_=len(g[0]); g[0].extend(q[k0:k0+nv]); g[1].extend(tuple(e-k0+o_ for e in f[F_+u]) for u in range(nf)); g[2].extend(cs[k0:k0+nv]); k0+=nv; F_+=nf
    for (i,j),ms in G.items():
        nm=[obj('house',[tuple(c) for c in v],f,RF.get(m) or VM[m],cs).name for m,(v,f,cs) in ms.items()]
        if -1<=i<=NX and -1<=j<=NY: rec(k,wpos(i,j)[1],nm)
    return X,Y
def lbox(p,m,c,sz,n=None,col=None):
    """長い箱を、マスより短く切って入れる"""
    ax=max(range(3),key=lambda e:sz[e]) if n is None else n; k=max(1,math.ceil(sz[ax]/3)); 
    for q in range(k): c2=list(c); c2[ax]+=(-.5+(q+.5)/k)*sz[ax]; s2=list(sz); s2[ax]=sz[ax]/k; p.box(m,c2,s2,None,col)
LAMPS=[]
def lamp(x,y,z=2.,e=420,u=0,v=0): X,Y=at(x+u,y+v); LAMPS.append((X,Y,gh(x,y)+z,e))
def bricks(p,x0,x1,y,z0,z1,m='stn',ax=0,ch_=.55,t=.16,q=random.Random(5),bl=1.05):
    """石積みの面。ax=0：東西に伸びる面、1：南北に伸びる面"""
    z=z0; r=0
    while z<z1-.05:
        h=min(ch_,z1-z); x=x0-(bl*.5 if r%2 else 0)
        while x<x1:
            l=bl*q.uniform(.8,1.2); a=max(x,x0); b=min(x+l,x1)
            if b-a>.08: c=((a+b)/2,y+q.uniform(-.03,.03),z+h/2); sz=(b-a-.05,t,h-.05); p.box(m,c if ax==0 else (c[1],c[0],c[2]),sz if ax==0 else (sz[1],sz[0],sz[2]),None,.42+q.uniform(-.26,.3))
            x+=l
        z+=h; r+=1
def stonewall(L=6.2,Hh=4.2,T=1.5,bat=True,seed=1,ends=False):
    p=Pk(); q=random.Random(seed); lbox(p,'dk',(0,0,Hh/2),(L,T-.2,Hh)); 
    for s_ in(-1,1): bricks(p,-L/2,L/2,s_*(T/2-.06),0,Hh,q=q)
    n=max(1,int(L/1.0)); 
    for c in range(n): p.box('stn',(-L/2+(c+.5)*L/n,0,Hh+.08),(L/n-.05,T+.18,.22),None,.55+q.uniform(-.2,.2))
    if bat:
        m_=max(1,round(L/1.55))
        for c in range(m_):
            for s_ in(-1,1): p.box('stn',(-L/2+(c+.5)*L/m_,s_*(T/2-.16),Hh+.55),(L/m_*.56,.42,.8),None,.5+q.uniform(-.2,.2))
    if ends:
        for s_ in(-1,1): bricks(p,-T/2+.05,T/2-.05,s_*L/2,0,Hh,ax=1,q=q)
    return p
def tower(r=2.0,Hh=6.5,roof=None,win=None,seed=1):
    p=Pk(); q=random.Random(seed); n=max(8,int(6.283*r/1.0))
    for k in range(6): p.box('dk',(0,0,Hh/2),(r*1.72,r*.5,Hh),M.Rotation(k*math.pi/6,3,'Z'))
    for l in range(int(Hh/.58)):
        for c in range(n): a=(c+.5*(l%2))/n*6.283; p.box('stn',(math.cos(a)*(r-.1),math.sin(a)*(r-.1),.29+l*.58),(6.283*r/n-.05,.3,.53),M.Rotation(a+1.571,3,'Z'),.42+q.uniform(-.24,.3))
    for k in range(6): p.box('stn',(0,0,Hh+.1),(r*2.25,r*.6,.3),M.Rotation(k*math.pi/6,3,'Z'),.5)
    if roof:
        R=r+.5; hr=r*1.5
        for l in range(9):
            f=l/9; rr=R*(1-f); m=max(5,int(6.283*rr/.42))
            for c in range(m): a=(c+.5*(l%2))/m*6.283; p.box(roof,(math.cos(a)*rr*.94,math.sin(a)*rr*.94,Hh+.3+hr*f),(6.283*rr/m,.62,.12),M.Rotation(a+1.571,3,'Z')@rx(-math.atan2(hr,R)*-1),.45+q.uniform(-.25,.25))
        for l in range(5):
            for k in range(3): w_=R*(1-l/5)*1.45; p.box('dk',(0,0,Hh+.15+hr*(l+.4)/5),(w_,w_*.58,hr/5+.05),M.Rotation(k*1.047,3,'Z'))
        p.box('ir',(0,0,Hh+.3+hr+.3),(.12,.12,1.0))
    else:
        m=max(6,int(6.283*r/1.5))
        for c in range(m): a=c/m*6.283; p.box('stn',(math.cos(a)*(r),math.sin(a)*(r),Hh+.65),(.85,.42,.85),M.Rotation(a+1.571,3,'Z'),.5+q.uniform(-.2,.2))
    if win:
        for a in(-90,180,-135,0,90): b=math.radians(a); p.box(win,(math.cos(b)*(r+.06),math.sin(b)*(r+.06),Hh*.68),(.42,.14,.95),M.Rotation(b+1.571,3,'Z'))
    return p
def flag(h=3.2,col='fl'):
    p=Pk(); p.box('wd',(0,0,h/2),(.12,.12,h)); 
    for k in range(6): p.box(col,(.18+k*.28,.08*math.sin(k*1.2),h-.55),(.30,.05,1.0-.07*k),M.Rotation(.3*math.cos(k*1.2),3,'Z'))
    return p
def palisade(L=6.2,Hh=3.3,seed=1):
    p=Pk(); q=random.Random(seed); n=int(L/.40)
    for c in range(n): h=Hh*q.uniform(.90,1.08); x=-L/2+(c+.5)*L/n; a=M.Rotation(q.uniform(0,1.5),3,'Z')@rx(q.uniform(-.03,.03)); p.box('lg',(x,0,h/2),(.33,.33,h),a); p.box('hy' if 0 else 'lg',(x,0,h+.10),(.20,.20,.28),a); p.box('lg',(x,0,h+.28),(.09,.09,.16),a)
    for z in(Hh*.3,Hh*.72): lbox(p,'wd',(0,.24,z),(L,.12,.22))
    return p
def watch(Hh=6.2):
    p=Pk(); 
    for sx in(-1,1):
        for sy in(-1,1): p.box('lg',(sx*1.05,sy*1.05,(Hh+1.9)/2),(.24,.24,Hh+1.9))
    for z in(Hh*.33,Hh*.66):
        for s_ in(-1,1): p.box('wd',(0,s_*1.05,z),(2.2,.14,.14)); p.box('wd',(s_*1.05,0,z),(.14,2.2,.14))
    for s_ in(-1,1): L_=math.hypot(2.1,Hh*.33); p.box('wd',(0,s_*1.1,Hh*.5),(L_,.1,.14),M.Rotation(math.atan2(Hh*.33,2.1),3,'Y')); p.box('wd',(s_*1.1,0,Hh*.5),(.1,L_,.14),rx(math.atan2(Hh*.33,2.1)))
    for c in range(7): p.box('dr',(-1.2+c*.4,0,Hh),(.37,2.7,.12))
    for s_ in(-1,1):
        for z in(.45,.85): p.box('wd',(0,s_*1.3,Hh+z),(2.7,.1,.12)); p.box('wd',(s_*1.3,0,Hh+z),(.1,2.7,.12))
    for l in range(6):
        f=l/6; w=3.3*(1-f)+.2
        for s_ in(-1,1): 
            for c in range(max(1,int(w/.4))): x=-w/2+(c+.5)*w/max(1,int(w/.4)); p.box('brown',(x,s_*w/2,Hh+1.95+f*1.3),(.38,.42,.1),rx(-s_*.6),.4+.3*((c*3+l)%3)/3); p.box('brown',(s_*w/2,x,Hh+1.95+f*1.3),(.42,.38,.1),M.Rotation(s_*.6,3,'Y'),.4+.3*((c*3+l)%3)/3)
    p.box('dk',(0,0,Hh+2.1),(2.3,2.3,.5)); return p
def tent(w=2.4,l=3.2,h=2.0,m='cl'):
    p=Pk(); p.tri(m,[(-l/2,-w/2,0),(-l/2,w/2,0),(-l/2,0,h)],l,(1,0,0)); p.tri('dk',[(-l/2-.03,-w*.16,0),(-l/2-.03,w*.16,0),(-l/2-.03,0,h*.72)],.05,(1,0,0))
    for s_ in(-1,1): p.box('wd',(s_*(l/2+.04),0,h*.55),(.09,.09,h*1.15))
    p.box('wd',(0,0,h),(l+.3,.08,.08)); return p
def crate(p,x,y,z,s,a=0,m='dr'):
    R_=M.Rotation(a,3,'Z'); p.box(m,(x,y,z+s/2),(s*.94,s*.94,s*.94),R_)
    for e in(-1,1):
        for f in(-1,1):
            for q in((0,e,f),(e,0,f),(e,f,0)): c=V(q)*s*.47; p.box('wd',V((x,y,z+s/2))+R_@c,[s if q[k]==0 else s*.12 for k in range(3)],R_)
def pile(seed=1,k=1.):
    """木箱・樽・麻袋の山（まん中は低くして、機体が乗れる）"""
    p=Pk(); q=random.Random(seed)
    for x,y,n in((-1.9,1.9,2),(0,2.1,3),(1.9,1.9,2),(2.1,.2,2),(-2.1,.1,1),(1.95,-1.7,1)):
        for z in range(n): crate(p,x+q.uniform(-.15,.15),y+q.uniform(-.15,.15),z*1.3*k,1.3*k,q.uniform(-.2,.2),q.choice(['dr','dr','hy']) if 0 else 'dr')
    for _ in range(5): p.box('sk',(q.uniform(-2.2,-.8),q.uniform(-2.2,-1.2),.24),(.95,.6,.46),M.Rotation(q.uniform(0,3),3,'Z'))
    return p
def lampost():
    p=Pk(); p.box('ir',(0,0,1.7),(.16,.16,3.4)); p.box('st',(0,0,.15),(.5,.5,.3)); p.box('lit',(0,0,3.65),(.42,.42,.55)); p.box('ir',(0,0,4.0),(.62,.62,.14)); p.box('ir',(0,0,3.36),(.52,.52,.1)); return p
def swap(p,sub):      # 材質の入れかえ
    for a,b in sub.items():
        if a in p.b:
            v,f,cs=p.b.pop(a)
            if b in p.b: V_,F_,C_=p.b[b]; k=len(V_); V_+=v; F_+=[tuple(e+k for e in x) for x in f]; C_+=cs
            else: p.b[b]=(v,f,cs)
    return p
def splitbox(p,L=3.2):
    """長い箱を短く切る（putbig の前に）"""
    for m,(v,f,cs) in list(p.b.items()):
        n=Pk(); k0=0; F_=0; nv_,nf_,nc_=[],[],[]
        while k0<len(v):
            bx=len(f[F_])==4 and f[F_]==(k0+3,k0+2,k0+1,k0); nv,nf=(8,6) if bx else (6,5)
            if bx:
                q=v[k0:k0+8]; e=[(q[1]-q[0]),(q[3]-q[0]),(q[4]-q[0])]; ln=[x.length for x in e]; a=max(range(3),key=lambda t:ln[t]); c=max(1,math.ceil(ln[a]/L))
                for u in range(c):
                    d=e[a]; lo=u/c; hi=(u+1)/c; k=len(nv_)
                    for w in range(8):
                        far=[(1,2,5,6),(2,3,6,7),(4,5,6,7)][a]; base=q[w]-d if w in far else q[w]; nv_.append(base+d*(hi if w in far else lo))
                    nf_+=[tuple(k+z for z in F) for F in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]; nc_+=cs[k0:k0+8]
            else:
                k=len(nv_); nv_+=v[k0:k0+6]; nf_+=[tuple(e-k0+k for e in f[F_+u]) for u in range(5)]; nc_+=cs[k0:k0+6]
            k0+=nv; F_+=nf
        p.b[m]=(nv_,nf_,nc_)
    return p
def depot(w,d,hw=3.0,hr=2.7,roof='brown',seed=1,lit=False,wall=None):
    """倉庫：木組みの大きな建物"""
    p=house(w,d,hw,hr,roof,chim=False,seed=seed)
    if wall: swap(p,{'pl':wall})
    for s_ in(-1,1): p.box('dr',(0,s_*(d/2+.05),.4+1.05),(2.3,.12,2.1)); p.box('wd',(0,s_*(d/2+.1),.4+2.2),(2.7,.16,.22)); p.box('wd',(0,s_*(d/2+.13),1.45),(.1,.08,2.1)); [p.box('ir',(x,s_*(d/2+.13),z),(.9,.05,.12)) for x in(-.6,.6) for z in(.9,2.0)]
    if lit: swap(p,{'dk':'lit'})
    return splitbox(p)
def bridge(n,wd=10.6,zt=.35):
    """石の橋：n マス分（南北に伸びる）。wd=幅"""
    p=Pk(); L=n*S+1.6; q=random.Random(3); m=int(L/.95)
    for c in range(m):
        y=-L/2+(c+.5)*L/m
        for e in range(8): p.box('stn',(-wd/2+(e+.5)*wd/8,y,zt-.14),(wd/8-.05,L/m-.05,.28),None,.45+q.uniform(-.22,.25))
    lbox(p,'dk',(0,0,zt-.42),(wd-.4,L,.32),1)
    for s_ in(-1,1):
        X=s_*(wd/2-.05)
        for c in range(int(L/.75)): y=-L/2+(c+.5)*L/int(L/.75); p.box('stn',(X,y,zt+.45),(.26,.30,.75),None,.5+q.uniform(-.2,.2))
        for c in range(int(L/1.3)): y=-L/2+(c+.5)*L/int(L/1.3); p.box('stn',(X,y,zt+.92),(.44,L/int(L/1.3)-.04,.24),None,.6+q.uniform(-.2,.2))
        for e in(-1,1): p.box('stn',(X,e*(L/2-.3),zt+.65),(.75,.75,1.5),None,.62); p.box('stn',(X,e*(L/2-.3),zt+1.48),(.95,.95,.2),None,.7)
        # 横から見えるアーチ
        for c in range(26):
            y=-L/2+(c+.5)*L/26; f=abs(((y/(L/ max(1,n//2+1)))+.5)%1-.5)*2; d=.35+1.1*f**2.2; p.box('stn',(X*.99,y,zt-.3-d/2),(.4,L/26-.04,d),None,.38+q.uniform(-.2,.2))
    return p
def boat():
    p=Pk()
    for k in range(9): f=k/8*2-1; w=1.0*(1-f*f*.75); p.box('dr',(f*2.1,0,.12+.28*f*f),(.55,w,.12)); [p.box('wd',(f*2.1,s_*w/2,.36+.30*f*f),(.56,.1,.42)) for s_ in(-1,1)]
    for x in(-.7,.6): p.box('dr',(x,0,.48),(.3,.95,.08))
    return p
def stake(h=2.4,red=True):
    p=Pk(); p.box('lg',(0,0,h/2-.9),(.24,.24,h+1.0)); red and p.box('fl',(0,0,h-.7),(.30,.30,.34)); return p
def grave(): pass
def light():
    L_=[o for o in C.scene.objects if o.type=='LIGHT']; w=C.scene.world.node_tree.nodes['Background'].inputs
    if TIME=='night':
        for o in L_:
            if o.data.use_shadow: o.data.energy=1.75; o.data.color=(.50,.66,1)
            else: o.data.energy=.55; o.data.color=(.35,.5,1)
        w[0].default_value=(.20,.32,.78,1); w[1].default_value=.62
    if TIME=='evening':
        for o in L_:
            if o.data.use_shadow: o.data.energy=4.3; o.data.color=(1,.66,.36); o.rotation_euler=[math.radians(a) for a in(60,0,-52)]
            else: o.data.energy=1.5; o.data.color=(.62,.58,.95)
        w[0].default_value=(.74,.60,.66,1); w[1].default_value=.62
    for x,y,z,e in LAMPS: l=D.lights.new('p','POINT'); l.energy=e; l.color=(1,.56,.20); l.shadow_soft_size=.6; o=D.objects.new('p',l); C.scene.collection.objects.link(o); o.location=(x,y,z)
def wheat(WC,WO_=()):
    WO=[(x,y) for a,b,c,e in WO_ for x in range(a,b+1) for y in range(c,e+1) if (x,NY-1-y) in hs and ty[x,NY-1-y]=='P']; WQ=1; WHEAT_OUT=[]
    WH=nmat('wheat',(.42,.27,.07),(.78,.56,.19),1.2)[0]; vs=[];fs=[]
    for (x,y) in WC+WO:
        if WQ<1 and (x,y) in WO: continue
        z=hs[x,NY-1-y]
        for a in range(30):
            for c in range(74 if (x,y) in WC else 46):
                u=(a+.5)/30-.5; w_=(c+.5)/(74 if (x,y) in WC else 46)-.5
                if max(abs(u),abs(w_))>.46: continue
                X,Y=loc(x,NY-1-y,u+Z.uniform(-.006,.006),w_+Z.uniform(-.01,.01)); l=Z.uniform(.55,.95); dx=Z.uniform(-.05,.22); k=len(vs); vs+=[(X-.035,Y,z),(X+.035,Y,z),(X+dx+.07,Y,z+l),(X+dx-.03,Y,z+l+.08)]; fs.append((k,k+1,k+2,k+3))
    mesh('blades',vs,fs,WH)
    
def reeds():
    vs=[];fs=[]
    for (i,j),t in ty.items():
        if t not in REEDT: continue
        for a,b_,u,v in((1,0,.5,None),(0,1,None,.5),(-1,0,-.5,None),(0,-1,None,-.5)):
            if ty.get((i+a,j+b_),'W') in 'WRSQ': continue
            for q in range(46):
                f=Z.uniform(-.5,.5)
                if noise.noise((i*3+f*4,j*3,a*2+b_))<-.05: continue
                x,y=loc(i,j,(u*.95 if u else f)+Z.uniform(-.03,.03),(v*.95 if v else f)+Z.uniform(-.03,.03)); l=Z.uniform(.7,1.7); dx=Z.uniform(-.3,.3); k=len(vs); vs+=[(x-.04,y,-1),(x+.04,y,-1),(x+dx,y+Z.uniform(-.2,.2),-1+l)]; fs.append((k,k+1,k+2))
    mesh('blades',vs,fs,BL[0])
    
def quay():
    """水ぎわの石積み（運河）"""
    a_=Pk(); q=random.Random(9); bricks(a_,-S/2,S/2,0,-1.5,-.02,q=q,ch_=.5,t=.34)
    for c in range(5): a_.box('stn',(-S/2+(c+.5)*S/5,0,.05),(S/5-.05,.6,.26),None,.6+q.uniform(-.2,.2))
    for (i,j),t in ty.items():
        if t not in QUAYT: continue
        y=NY-1-j
        for di,dj,u,v,a in((1,0,.5,0,90),(-1,0,-.5,0,90),(0,1,0,.5,0),(0,-1,0,-.5,0)):
            n=ty.get((i+di,j+dj))
            if n is None or n in 'WRQS': continue
            X,Y=loc(i,j,u*1.0,v*1.0); nm=inst(a_,X,Y,0,45+a); inside((i,j)) and rec('house',Y,nm)

def stonehall(w,d,hw,hr,roof='gray',seed=3,door=3.4):
    """石積みの館：背の高い窓を2段に並べる"""
    p=house(w,d,hw,hr,roof,seed=seed); q=random.Random(seed)
    for k in('wd','dk','dr'): p.b.pop(k,None)
    swap(p,{'pl':'st'}); splitbox(p); T=.4+hw
    for s_ in(-1,1):
        bricks(p,-w/2,w/2,s_*(d/2+.02),.4,T,q=q); bricks(p,-d/2,d/2,s_*(w/2+.02),.4,T,ax=1,q=q)
        lbox(p,'stn',(0,s_*(d/2+.10),T-.12),(w+.3,.34,.32),0,.65); lbox(p,'stn',(0,s_*(d/2+.10),.4+hw*.52),(w+.2,.22,.2),0,.6)
        n=int(w/2.5)
        for c in range(n+1):
            x=-w/2+c*w/n; p.box('stn',(x,s_*(d/2+.14),.4+hw*.26),(.6,.5,hw*.52),None,.55); p.box('stn',(x,s_*(d/2+.14),.4+hw*.76),(.5,.4,hw*.48),None,.6)
            if c==n: break
            x+=w/n/2
            for z,h in((.4+hw*.28,hw*.27),(.4+hw*.75,hw*.30)):
                if z<hw*.5 and abs(x)<door/2+.6 and s_<0: continue
                p.box('stn',(x,s_*(d/2+.12),z),(1.25,.2,h+.35),None,.68); p.box('lit',(x,s_*(d/2+.2),z),(.86,.12,h)); p.box('ir',(x,s_*(d/2+.27),z),(.08,.05,h)); p.box('ir',(x,s_*(d/2+.27),z),(.86,.05,.08))
        for y in(-d*.26,d*.26):
            for z,h in((.4+hw*.28,hw*.27),(.4+hw*.75,hw*.30)): p.box('stn',(s_*(w/2+.12),y,z),(.2,1.25,h+.35),None,.68); p.box('lit',(s_*(w/2+.2),y,z),(.12,.86,h)); p.box('ir',(s_*(w/2+.27),y,z),(.05,.08,h))
        p.box('lit',(s_*(w/2+.1),0,T+hr*.32),(.12,.9,1.1))
    return p
