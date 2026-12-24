WQ=1
# 木組みの家・井戸・柵・荷車（ロボの高さ10に対して、家は4前後）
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
    if chim: p.box('st',(w*.28,d*.18,T+hr*.95),(.46,.46,1.3)); p.box('st',(w*.28,d*.18,T+hr*.95+.68),(.58,.58,.14)); p.box('dk',(w*.28,d*.18,T+hr*.95+.76),(.3,.3,.03))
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
def add(p,i,j,u,v,ang,sc=1,k='house'):
    x,y=loc(i,j,u,v); z=hs[i,j]; rec(k,y,p.put(x,y,z,ang,sc)); return x,y,z
# (東, 南) → 家。45=南向き、-45=西向き。家のマスは通れない
HOUSES=[((6,9),45,dict(w=3.5,d=2.4,hw=1.6,hr=1.6,seed=1)),((13,9),-45,dict(w=3.4,d=2.4,hw=1.6,hr=1.6,seed=2,burn=True)),((9,10),45,dict(w=3.4,d=2.3,hw=1.55,hr=1.5,roof='gray',seed=3)),
 ((4,11),-45,dict(w=3.1,d=2.4,hw=1.8,hr=1.7,seed=4,front='gable')),((15,11),45,dict(w=3.5,d=2.4,hw=1.6,hr=1.5,seed=5,roof='gray')),((6,13),45,dict(w=3.4,d=2.5,hw=1.9,hr=1.7,seed=6)),
 ((9,14),45,dict(w=3.6,d=2.5,hw=2.0,hr=1.8,seed=7,front='gable')),((14,13),-45,dict(w=3.3,d=2.3,hw=1.6,hr=1.6,seed=8,burn=True)),((5,16),45,dict(w=3.4,d=2.3,hw=1.6,hr=1.5,seed=9)),((12,15),-45,dict(w=3.4,d=2.4,hw=1.6,hr=1.6,roof='gray',seed=10))]
assert {h[0] for h in HOUSES}=={(x,y) for y in range(NY) for x in range(NX) if MAP[y][x]=='H'}
for (x,y),an_,kw in HOUSES:
    X,Y,ZZ=add(house(**kw),x,NY-1-y,0,.06,an_,1.26)
    if kw.get('burn'): SMOKE.append([round(X,2),round(Y,2),round(ZZ+3.8,2)])
def put(p,x,y,u,v,a,sc=1.1): add(p,x,NY-1-y,u,v,a,sc)
put(well(),11,12,.40,.40,45,1.15); put(cart(),13,12,.36,.38,20); put(barrels(),6,10,-.40,.38,30); put(barrels(),10,10,.40,.40,-30); put(cart(),5,14,-.38,.36,70); put(barrels(),13,15,.40,.36,10); put(cart(),16,20,-.40,.40,40); put(barrels(),4,12,-.38,.40,0)
for (x,y,u,v,a,l) in((6,9,-.47,0,-45,4.8),(6,9,0,.47,45,5.4),(9,10,0,.47,45,5.4),(4,11,-.47,0,-45,5.0),(15,11,.47,0,-45,5.0),(15,11,0,.47,45,5.0),(6,13,0,-.47,45,4.6),(14,13,.47,0,-45,5.0),(5,16,-.47,0,-45,5.0),(5,16,0,-.47,45,4.8),(12,15,.47,0,-45,5.0),(12,15,0,-.47,45,4.8)): put(fence(l),x,y,u,v,a,1.0)
# 麦畑（歩ける）
WH=nmat('wheat',(.42,.27,.07),(.78,.56,.19),1.2)[0]; vs=[];fs=[]
WC=[(x,y) for a,b,c,e in((14,17,20,22),(18,20,9,10),(6,7,18,19)) for x in range(a,b+1) for y in range(c,e+1)]; WO=[(x,y) for a,b,c,e in WHEAT_OUT for x in range(a,b+1) for y in range(c,e+1) if (x,NY-1-y) in hs and ty[x,NY-1-y]=='P']
for (x,y) in WC+WO:
    if WQ<1 and (x,y) in WO: continue
    z=hs[x,NY-1-y]
    for a in range(30):
        for c in range(74 if (x,y) in WC else 46):
            u=(a+.5)/30-.5; w_=(c+.5)/(74 if (x,y) in WC else 46)-.5
            if max(abs(u),abs(w_))>.46: continue
            X,Y=loc(x,NY-1-y,u+Z.uniform(-.006,.006),w_+Z.uniform(-.01,.01)); l=Z.uniform(.55,.95); dx=Z.uniform(-.05,.22); k=len(vs); vs+=[(X-.035,Y,z),(X+.035,Y,z),(X+dx+.07,Y,z+l),(X+dx-.03,Y,z+l+.08)]; fs.append((k,k+1,k+2,k+3))
mesh('blades',vs,fs,WH)
# 湖のほとりの葦と、南北の道しるべ
vs=[];fs=[]
for (i,j),t in ty.items():
    if t!='W': continue
    for a,b_,u,v in((1,0,.5,None),(0,1,None,.5),(-1,0,-.5,None),(0,-1,None,-.5)):
        if ty.get((i+a,j+b_),'W')=='W': continue
        for q in range(46):
            f=Z.uniform(-.5,.5)
            if noise.noise((i*3+f*4,j*3,a*2+b_))<-.05: continue
            x,y=loc(i,j,(u*.95 if u else f)+Z.uniform(-.03,.03),(v*.95 if v else f)+Z.uniform(-.03,.03)); l=Z.uniform(.7,1.7); dx=Z.uniform(-.3,.3); k=len(vs); vs+=[(x-.04,y,-1),(x+.04,y,-1),(x+dx,y+Z.uniform(-.2,.2),-1+l)]; fs.append((k,k+1,k+2))
mesh('blades',vs,fs,BL[0])
