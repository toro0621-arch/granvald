"""ゼクト（設定資料 改訂版・8等身の四面図どおり）"""
from lib import *
F=(0,1,0);BK=(0,-1,0);RS=(1,0,0);LS=(-1,0,0)
TAU=2*math.pi
def smooth_ring(c,rx,ry,z,n=48,f=None):
    return [V((c[0]+rx*math.sin(t),c[1]-ry*math.cos(t),z+(f(t) if f else 0))) for t in [TAU*i/n for i in range(n)]]
def bolt(p,n,r=.045,m='gray2'):
    """六角の穴のある大きいボルト"""
    p=V(p);n=V(n).normalized();lathe(p-n*.02,p+n*.022,[(0,r),(.75,r),(1,r*.82)],m,n=24,bev=0);lathe(p+n*.021,p+n*.0235,[(0,r*.55),(1,r*.55)],'dark',n=6,bev=0);lathe(p+n*.0232,p+n*.026,[(0,r*.36),(1,r*.33)],'gun',n=12,bev=0)
def eagle(P,sc):
    """金の鷲。P(u,v,h) が面の上の点"""
    import mathutils.geometry as mg
    E=[[(-.028,.17),(.028,.17),(.062,.06),(.05,-.12),(0,-.20),(-.05,-.12),(-.062,.06)],[(-.035,.15),(-.030,.20),(.0,.222),(.032,.205),(.04,.15),(0,.12)],[(-.030,.205),(-.085,.165),(-.032,.165)]]
    for g in(-1,1):
        root=[(.03,.125),(.04,.09),(.05,.05),(.052,.01),(.05,-.03),(.042,-.07)];tip=[(.515,.235),(.475,.125),(.415,.030),(.345,-.05),(.265,-.115),(.185,-.165)]
        for i,((a,b),(x,y)) in enumerate(zip(root,tip)):
            hw=.050-.002*i;dx,dy=x-a,y-b;l=math.hypot(dx,dy);px,py=-dy/l,dx/l;k=lambda t,s:(a+dx*t+px*s,b+dy*t+py*s)
            E.append([(g*p[0],p[1]) for p in(k(0,.02),k(.5,hw*1.0),k(.86,hw*.95),k(1,hw*.3),k(.90,-hw*.5),k(.5,-hw*.5),k(0,-.018))])
        E.append([(g*x,y) for x,y in((.01,.15),(.12,.165),(.27,.195),(.27,.13),(.21,.01),(.13,-.08),(.01,-.12))])
        E.append([(g*x,y) for x,y in((.02,-.12),(.075,-.17),(.115,-.165),(.12,-.185),(.085,-.20),(.095,-.225),(.075,-.23),(.055,-.195),(.015,-.17))])
        E.append([(g*x,y) for x,y in((0,-.15),(.035,-.15),(.075,-.29),(.035,-.32))])
    E.append([(-.03,-.15),(.03,-.15),(.03,-.32),(0,-.36),(-.03,-.32)])
    for e,p in enumerate(E):
        n=len(p);t=mg.tessellate_polygon([[V((u,v,0)) for u,v in p]]);h=.0055+.0006*(e%7)
        vs=[P(u*sc,(v*.88-.02)*sc,h) for u,v in p]+[P(u*sc,(v*.88-.02)*sc,-.004) for u,v in p]
        mesh(vs,[tuple(q) for q in t]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],'gold',bev=0,smooth=20)
def shell(nm,extra={},rows=15,bev=.009):
    """折れ目の曲線から、上下のフチの高さが場所ごとに違う殻を作る。extra={面:[(s, 上のy, 下のy)…]} で切り欠き"""
    import legridge as lr
    L=lr.R[nm];n=len(L);C=[]
    for i,r in enumerate(L):
        C.append([V(r.at(r.top+(r.hem-r.top)*j/rows)) for j in range(rows+1)]);q=L[(i+1)%n]
        for sv,t,h in extra.get(i,[]):
            c=[]
            for j in range(rows+1):y=t+(h-t)*j/rows;c.append(V(r.at(y)).lerp(V(q.at(y)),sv))
            C.append(c)
    m=len(C);vs=[p for c in C for p in c];k=rows+1;fs=[(i*k+j,i*k+j+1,((i+1)%m)*k+j+1,((i+1)%m)*k+j) for i in range(m) for j in range(rows)]
    ce=sum(vs,V())/len(vs)
    ob=mesh(vs,fs,'navy',out=lambda p:V((p.x-ce.x,p.y-ce.y,0)),solid=.034,bev=bev,seg=2,ang=9,smooth=35);LEGP[nm]=ob
    # 中の黒い部分（フチの奥に見える）
    I=[]
    for j in(0,.5,1):
        g=[V(r.at(r.top+11+(r.hem-r.top-27)*j)) for r in L];c=sum(g,V())/n;I.append([V((c.x+(p.x-c.x)*.86,c.y+(p.y-c.y)*.86,p.z)) for p in g])
    loft(I,'inner',bev=0);return ob
def on(nm,i,v,pts):
    """設定画の点を、面 i の上の点と、面の向きにする"""
    import legridge as lr
    L=lr.R[nm];a,b=L[i],L[(i+1)%len(L)];P=[];n=V()
    for px,iy in pts:
        sv=lr.face(nm,i,v,px,iy);p,q=V(a.at(iy)),V(b.at(iy));P.append(p.lerp(q,sv));dz=(V(a.at(iy-4)).lerp(V(b.at(iy-4)),sv)-V(a.at(iy+4)).lerp(V(b.at(iy+4)),sv));k=(q-p).cross(dz);n+=k.normalized()
    n.normalize();c=V((-.75,0,n.z*0)) if nm=='sn' else V((-.55,-.1,0));m=sum(P,V())/len(P);w=V((m.x-c.x,m.y-c.y,0));return P,(-n if n.dot(w)>0 else n)
def ln(nm,i,v,pts,w=.0062,closed=False,taper=True):
    P,ray=on(nm,i,v,pts);f=(lambda t:w*(.45+.55*min(1,5*min(t,1-t)+.0))) if taper and not closed else w
    return draw(LEGP[nm],[p for p in P],ray,f,.0032,'dark',closed,step=.014,bev=0,far=.25)
def tk(nm,i,v,x,y,h=4.5,sl=0,w=.011):
    """短い印。h=長さ px、sl=かたむき px"""
    return ln(nm,i,v,[(x+sl/2,y-h/2),(x-sl/2,y+h/2)],w,taper=False)
def ov(nm,i,v,x,y,rx=1.3,ry=2,w=.0055):return ln(nm,i,v,[(x+rx*math.cos(a),y+ry*math.sin(a)) for a in [TAU*k/12 for k in range(12)]],w,True)
def cap(nm,i,v,x,y,wd=11,rows=2,seed=1):
    rn=random.Random(seed)
    for j in range(rows):
        a=x-wd/2;e=x+wd/2*(1 if j==0 else rn.uniform(.4,.9))
        while a<e:
            l=min(rn.uniform(.9,2.6),e-a)
            if l>.5:P,ray=on(nm,i,v,[(a,y+j*1.9-(a-x)*.0),(a+l,y+j*1.9)]);draw(LEGP[nm],P,ray,.0085,.002,'white',step=.012,bev=0,far=.25)
            a+=l+.6
def rifle(O,fwd,up):
    """O=銃床の端。x=横 y=銃口の向き z=上"""
    BONE[0]='rifle';f=V(fwd).normalized();u=V(up);u=(u-f*u.dot(f)).normalized();s=f.cross(u);P=lambda x,y,z:V(O)+s*x+f*y+u*z
    def H(L,w,m='rifle',b=.010,k=1):return hull([P(g*w/2*q,y,z) for g in(-1,1) for (y,z,*r) in L for q in [r[0] if r else 1]],m,bev=b)
    def oct_(y,w,h0,h1,c=.3):
        a=w/2;d=min(a,(h1-h0)/2)*2*c;return [P(x,y,z) for x,z in((-a+d,h0),(a-d,h0),(a,h0+d),(a,h1-d),(a-d,h1),(-a+d,h1),(-a,h1-d),(-a,h0+d))]
    c=lambda y0,y1,prof,m='rifle',z=0,**k:lathe(P(0,y0,z),P(0,y1,z),prof,m,**k)
    # 銃床と本体（角ばった箱を重ねた形）
    st=loft([oct_(0,.17,-.115,.115),oct_(.03,.19,-.128,.125),oct_(.46,.19,-.128,.125),oct_(.50,.17,-.118,.115)],'rifle',bev=.012);H([(-.022,.10),(-.022,-.108),(.01,.10),(.01,-.108)],.16,'rifle2')
    re=loft([oct_(.46,.165,-.12,.11),oct_(1.20,.165,-.12,.11)],'rifle',bev=.010)
    sh=loft([oct_(1.12,.18,-.125,.125),oct_(1.15,.20,-.14,.135),oct_(1.90,.20,-.135,.135),oct_(1.96,.165,-.11,.11)],'rifle',bev=.012)
    for g in(-1,1):
        n=s*-g;q=lambda y,z:P(g*3,y,z)
        line(st,[q(.07,.07),q(.40,.07),q(.40,-.085),q(.07,-.085)],n,.009,closed=True);slot(re,q(.62,.05),q(.86,.05),n,.045);line(re,[q(.56,-.03),q(1.06,-.03)],n);rivet(re,q(.54,.04),n,.016,'rifle2');rivet(re,q(1.04,.05),n,.016,'rifle2')
        for i in range(6):slot(sh,q(1.52+i*.055,-.035),q(1.545+i*.055,.045),n,.022)
        line(sh,[q(1.20,-.07),q(1.86,-.07)],n);line(sh,[q(1.42,.09),q(1.42,-.09)],n);rivet(sh,q(1.23,.04),n,.018,'rifle2');rivet(sh,q(1.84,.0),n,.018,'rifle2')
        H([(1.22,-.005),(1.36,-.005),(1.22,.06),(1.36,.06)],.225,'rifle2',.008) if g>0 else None
    # 上のレールと照準の台
    H([(.10,.12),(1.88,.12),(.12,.155),(1.86,.155)],.07,'rifle2',.006)
    for i in range(20):H([(.55+i*.029,.15),(.565+i*.029,.15),(.55+i*.029,.170),(.565+i*.029,.170)],.085,'rifle2',0)
    for y in(.98,1.36):
        H([(y,.13),(y+.15,.13),(y+.02,.215),(y+.13,.215)],.15,'rifle',.012);H([(y+.045,.21),(y+.105,.21),(y+.055,.255),(y+.095,.255)],.06,'rifle2',.006);H([(y-.01,.10),(y+.16,.10),(y-.01,.15),(y+.16,.15)],.215,'rifle2',.008)
    c(.30,1.40,[(0,.018),(1,.018)],'gun',.235) if 0 else None
    # 握り・引き金・弾倉
    H([(.80,-.10),(.97,-.10),(.72,-.40),(.86,-.44),(.70,-.37)],.10,'rifle2',.018)
    sweep([P(0,.97,-.115),P(0,1.0,-.21),P(0,1.15,-.21),P(0,1.18,-.115)],[-u]*4,.034,.016,'rifle2');H([(1.05,-.10),(1.08,-.10),(1.06,-.18),(1.07,-.18)],.022,'dark',0)
    H([(1.20,-.12),(1.60,-.12),(1.22,-.19),(1.58,-.19)],.14,'rifle2');mg=H([(1.23,-.16),(1.56,-.16),(1.20,-.42),(1.50,-.47),(1.26,-.47)],.105,'rifle')
    for g in(-1,1):
        for i in range(3):line(mg,[P(g*3,1.31+i*.08,-.21),P(g*3,1.285+i*.08,-.43)],s*-g,.013)
    H([(1.68,-.12),(1.84,-.12),(1.70,-.19),(1.82,-.19)],.10,'rifle2')
    # 銃身と消炎器
    c(1.94,2.34,[(0,.075),(.18,.075),(.20,.052),(1,.050)],'rifle2');c(2.28,2.64,[(0,.055),(.06,.074),(.20,.080),(.95,.080),(1,.072),(1,.045),(.75,.040),(.74,.004)],'rifle')
    for i in range(4):a=TAU*(i+.5)/4;n=s*math.cos(a)+u*math.sin(a);sweep([P(0,2.42,0)+n*.080,P(0,2.57,0)+n*.080],[n,n],.034,.0015,'dark',bev=0)

import head as HD,torso as TS,arms as AR,legs as LG,axe as AX
AXE_BACK=V((.70,.76,4.11));OFF=V((8,0,0));VAR=('elb_L2','fore_L2','hand_L2')
AXP=V((1.46,-1.155,3.765));EL=AR.EL
D_R=V((-.20,-.20,-.955)).normalized();LH=1.06
def ren(n,b):
    for o in PARTS[n:]:o['bone']=b
def hang(g,grip,bf,bh):
    """下ろした腕。grip=銃をにぎる"""
    E_=V((EL.x*-g,EL.y,EL.z));d=V((D_R.x*-g,D_R.y,D_R.z));out=V((g,0,0));AR.fore(E_,E_+d,out,g,bf);fr=AR.axes(E_,E_+d,out,g)[2];O=E_+d*LH-fr*.063
    up=V((.45*g,-.89,0));up=(up-d*up.dot(d)).normalized();f=(d-up*.11).normalized();W=(up*.96+f*.28).normalized();B=W.cross(f);B=B if B.x*g>0 else -B
    Gc=O+(f*85-B*57)*AR.HS;_,U=AR.hand(Gc,W,f,B,'gun' if grip else 'open' if 0 else 'grip',bh);AR.cuff(O,U,up,bh)
    if grip:u=(up-f*up.dot(f)).normalized();rifle(Gc-f*.835+u*.33,f,u)
def build():
    HD.head();TS.torso(AXE_BACK);n=len(PARTS)
    with both():AR.armour(eagle);AR.upper();LG.leg()
    AR.elbow(EL,-1,AR.SH_R,'arm_R');E_=V((-EL.x,EL.y,EL.z));yaw=M.Rotation(math.radians(26),3,'Z');AR.elbow(E_,1,AR.SH_R.inverted()@yaw,'elb_L')
    hang(-1,True,'fore_R','hand_R')
    # 左腕：斧を立てて持つ
    U=V((.44,-.90,0)).normalized();B=V((.90,.44,0)).normalized();O=AXP-(U*85-B*57)*AR.HS;d=(O-E_).normalized()
    for _ in range(4):d=(O+AR.axes(E_,E_+d,(1,.45,0),1)[2]*.063-E_).normalized()
    AR.fore(E_,E_+d,(1,.45,0),1,'fore_L');AR.hand(AXP,(0,0,1),U,B,'grip','hand_L');AR.cuff(O,U.lerp(d,.5),(0,0,1),'hand_L');AX.axe(AXP.x,AXP.y)
    # 左腕：下ろした形（斧を背中に付けたとき）
    n0=len(PARTS);AR.elbow(E_,1,AR.SH_R.inverted(),'elb_L2');hang(1,False,'fore_L2','hand_L2')
    for q in PARTS[n0:]:q.data.transform(M.Translation(OFF))
    return PARTS

def check():
    """裏返った部品（体積がマイナス）をさがす"""
    for i,o in enumerate(PARTS):
        bm=bmesh.new();bm.from_mesh(o.data);v=bm.calc_volume(signed=True);op=sum(1 for e in bm.edges if e.is_boundary);bm.free()
        if v<-1e-9:print('FLIP',i,o['bone'],o.data.materials[0].name,round(v,6),'open',op,[round(x,2) for x in (sum((w.co for w in o.data.vertices),V())/len(o.data.vertices))])

def clash(a,b):
    """部位 a と b のめり込みの数"""
    A_=[o for o in PARTS if o['bone']==a];B__=[o for o in PARTS if o['bone']==b];n=0
    for x in A_:
        t=bvh(x)
        for y in B__:
            k=t.overlap(bvh(y))
            if k:c=sum((x.data.polygons[i].center for i,_ in k),V())/len(k);print('CLASH',a,x.data.materials[0].name,b,y.data.materials[0].name,len(k),[round(q,2) for q in c]);n+=1
    print(a,b,'->',n)
