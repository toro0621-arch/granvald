"""第2話以降の機体の立ち姿（機体ごとのポーズ・関節のある手・体に合わせた武器の大きさ）。
make(名前) → (モデル, ポーズ)。 下描き： python stands.py 名前,.. 画素 サンプル 出力 [8]"""
import sys,os
sys.path.insert(0,'/home/claude/proto')
import hd; hd.on()      # 質感の設定は、ほかの部品を読む前に
from variants import *
import variants,zekt_up,zekt_hd,hand,cal_up
from cal_up import tube_s
def K(b,**k): return dict(b,**k)
def bwd(v): return v
def rescale(m,k,f):
    """武器の形を、骨の座標で直す（握りの太さはそのまま、長さや幅だけ変えられる）"""
    seen=set()
    for o in m.parts:
        if o.parent!=m.b.get(k) or o.data.name in seen: continue
        seen.add(o.data.name); b=o.matrix_basis.copy(); i=b.inverted()
        for v in o.data.vertices: v.co=i@V(f(*(b@v.co)))
        o.data.update()
    for d in (getattr(m,'tip',{}),getattr(m,'base',{})):
        if k in d: d[k]=tuple(f(*d[k]))
def big(s,g0=.55,xy=None):
    """握り（|z|<g0）はそのまま、そこから先を s 倍に"""
    xy=xy or s
    def f(x,y,z):
        a=max(0,min(1,(abs(z)-g0)/.35)); q=1+(xy-1)*a; return (x*q,y*q,(g0+(abs(z)-g0)*s)*(1 if z>0 else -1) if abs(z)>g0 else z)
    return f
def gunbig(s): return lambda x,y,z:(x*(1+(s-1)*.7),(y if y>-.12 else -.12+(y+.12)*s),(z*s if abs(z)>.3 else z*1.0+0*(s-1)) if abs(z)<=.3 else (.3+(abs(z)-.3)*s)*(1 if z>0 else -1))
from shieldgrip import shieldfit
def hold(m,sd,k,pt,ax,up,n=5):
    """sd の手を、部品 k の点 pt（向き ax）に届かせる"""
    old=m.pose; g=1 if sd=='L' else -1
    def pose(p,**kw):
        p=dict(p); o=old(p,**kw)
        for _ in range(n):
            C.view_layer.update(); H_=m.b[k].matrix_world; t=o['tor']; ti=t.inverted(); a_=V((g*m.shw,m.shy,m.shz)); q=ti@(H_@V(pt)); h=a_+(q-a_)/m.ka; r=ti.to_3x3(); d=(r@(H_.to_3x3()@V(ax))).normalized(); u=(r@(H_.to_3x3()@V(up))).normalized()
            p['h'+sd]=(g*h.x,-h.y,h.z); p['w'+sd]=(g*d.x,-d.y,d.z); p['u'+sd]=(g*u.x,-u.y,u.z); o=old(p,**kw)
        C.view_layer.update(); return o
    m.pose=pose; return m
def put(m,k,on,mat_):
    """しまってある武器：部品 k を on の上の決まった場所に置いて、いつも見せる"""
    old=m.pose
    def pose(p,**kw):
        o=old(p,**kw); C.view_layer.update(); m.b[k].matrix_world=o[on]@mat_
        for q in m.parts:
            if q.parent==m.b[k]: q.hide_render=False
        C.view_layer.update(); return o
    m.pose=pose; return m
def plant(m,k,zb):
    """長物の石突き（骨の座標 z=zb）を地面につける。手は柄の上をすべる"""
    old=m.pose
    def pose(p,**kw):
        o=old(p,**kw); C.view_layer.update(); W=m.b[k].matrix_world.copy(); b=W@V((0,0,zb)); d=W.to_3x3().col[2]; W.translation-=d*(b.z/d.z); m.b[k].matrix_world=W; C.view_layer.update(); return o
    m.pose=pose; return m
RX=lambda x,y,z,a=0,b=0,c=0:M.Translation((x,y,z))@M.Rotation(math.radians(c),4,'Z')@M.Rotation(math.radians(b),4,'Y')@M.Rotation(math.radians(a),4,'X')
Z0=__import__('anim').STAND_Z
def cannon2():
    m,_=variants.cannon(); J=MATS['joint']; B=MATS['z_dark']
    # 砲身の下の取っ手：右手でささえる
    a=RX(-1.78,.10,3.62,80); m.b_h=a
    for z in(2.05,2.95): o=m.loft('tor',B,[(-.10,.20,.20),(.62,.17,.17)],loc=tuple(a@V((0,-.22,z))),rot=(80+90,0,0),line=.016)
    m.cyl('tor',J,.10,1.15,'z',14,loc=tuple(a@V((0,-.80,2.5))),rot=(80,0,0),line=.016)
    shieldfit(m,add=.20); hp=a@V((0,-.80,2.5)); hd_=a.to_3x3()@V((0,0,1)); hu=a.to_3x3()@V((0,1,0)); hold(m,'R','tor',hp,hd_,hu)
    rescale(m,'rifle',gunbig(1.12)); put(m,'rifle','hip',RX(-1.72,.55,-.35,-168,0,6)); m.shs=1.02
    I=K(Z0,kn=.18,hip=(.05,-.1,4.95),hr=(5,0,-3),tr=(3,-3,3),hd=(-3,0,-4),fR=(1.95,-.75,0,40,0),fL=(-1.95,1.05,0,20,0),eR=(1,-.3,-.5),hL=(2.45,1.0,-.25),eL=(1,-.7,-.1),sn=(-.80,.75,.05)); m.view=(14.6,5.4); return m,I
def lance2():
    m,_=variants.lance(); shieldfit(m,-.06,.9,.8,.30); rescale(m,'sword',lambda x,y,z:(x*(1 if abs(z)<.55 else 1.25),y*(1 if abs(z)<.55 else 1.25),z if z<.55 else .55+(z-.55)*1.28)); m.shs=1.12
    I=K(Z0,wp='sword',kn=.12,hip=(0,.55,4.72),hr=(9,0,-14),tr=(9,0,-12),hd=(-15,0,24),fR=(1.35,-1.95,0,50,0),fL=(-1.25,2.0,0,4,0),hR=(2.65,-.05,-.45),eR=(.55,-1,.25),wR=(.46,1,.62),uR=(0,-.5,1),hL=(1.55,1.75,.35),eL=(1,-.35,-.5),sn=(-.45,1,.08)); m.view=(15.0,4.9); return m,I
def schutze2():
    m,_=variants.schutze()
    for o in m.parts:       # 外套を少しふくらませて、腰の装甲が突き出ないように
        if o.data.materials[0].name.startswith('camo') and len(o.data.vertices)>1000:
            for v in o.data.vertices: q=1+.10*max(0,min(1,(2.0-v.co.z)/1.5)); v.co.x*=q; v.co.y=.12+(v.co.y-.12)*q
    rescale(m,'rifle',lambda x,y,z:(x*1.12,(y if y>-.12 else -.12+(y+.12)*1.18),z*1.22 if abs(z)>.3 else z)); hold(m,'L','rifle',(0,-.34,2.35),(0,0,1),(0,-1,0))
    I=K(Z0,kn=.10,hip=(.10,0,5.45),hr=(0,2,-22),tr=(1,-2,-16),hd=(4,0,34),fR=(1.35,-.70,0,62,0),fL=(-1.45,.75,0,-8,0),hR=(1.55,.95,-.55),eR=(1,-.7,-.2),wR=(-.62,.32,.72),uR=(.25,1,-.2),hL=(1.0,1.8,1.2),eL=(1,-.4,-.6),sn=(-1,.1,0)); m.view=(14.4,5.5); return m,I
def ehre2():
    m,_=variants.ehre(); shieldfit(m,add=.20); rescale(m,'sword',big(1.22,.6,1.12)); m.shs=1.05
    I=K(Z0,wp='sword',kn=.05,hip=(0,0,5.62),hr=(-1,0,-4),tr=(-4,0,-2),hd=(2,0,2),fR=(.98,-.15,0,26,0),fL=(-.98,.20,0,20,0),hR=(.62,1.65,.55),eR=(1,-.35,-.45),wR=(.03,.10,1),uR=(1,0,0),hL=(2.45,.35,-.45),eL=(1,-.8,0),sn=(-.85,.62,.05)); m.view=(17.0,6.4); return m,I
def eisen2():
    m,_=variants.eisenwacht(); shieldfit(m,-.02,.9,.7,.30); rescale(m,'axe',lambda x,y,z:(x*(1.3 if z>2.8 else 1),y*(1.28 if z>2.8 else 1),z*1.26)); plant(m,'axe',-3.75*1.26); m.shs=1.12
    I=K(Z0,wp='axe',kn=.12,hip=(0,0,5.30),hr=(0,0,0),tr=(0,0,2),hd=(3,0,-4),fR=(1.75,-.10,0,30,0),fL=(-1.75,.10,0,30,0),hR=(2.95,1.15,.55),eR=(.8,-.9,-.3),wR=(.02,0,1),uR=(1,.45,0),hL=(1.75,1.35,-.15),eL=(1,-.6,-.2),sn=(-.40,1,.05)); m.view=(16.4,6.2); return m,I
def acker2():
    m,_=variants.acker(); rescale(m,'rifle',lambda x,y,z:(x*1.15,y*1.10 if y<-.1 else y,z*1.12))
    I=K(Z0,kn=-.10,hip=(0,-.45,4.75),hr=(10,0,6),tr=(13,0,8),hd=(0,0,0),fR=(1.15,-.55,0,-4,0),fL=(-1.25,.75,0,-10,0),hR=(1.75,1.05,-.10),eR=(1,-.75,.1),wR=(-.30,1,-.18),uR=(0,.15,1),hL=(1.95,1.55,.35),eL=(1,-.7,-.1),wL=(.1,1,.35),uL=(0,-.35,1)); m.view=(13.6,5.0); return m,I
def gray2():
    m,_=variants.graywolf(); I=_
    I=K(I,kn=.30,hip=(0,.05,4.35),hr=(8,0,-6),tr=(13,0,2),hd=(-17,0,6),fR=(2.05,-.75,0,32,0),fL=(-2.0,.85,0,26,0),hR=(3.75,1.0,-.35),eR=(1,-.6,.1),wR=(0,.3,-1),hL=(3.35,1.75,1.55),eL=(1,.1,-.9),wL=(.38,-.62,.78),uL=(1,.3,-.25)); m.view=(17.5,5.6); return m,I
def esta2():
    m,_=variants.esta(); shieldfit(m,-.02,1.0,1.4,.42); m.shs=1.16; rescale(m,'rifle',gunbig(1.12))
    I=K(Z0,kn=.12,hip=(.1,-.05,4.80),hr=(7,0,-8),tr=(8,0,-12),hd=(-10,0,16),fR=(1.50,-1.45,0,48,0),fL=(-1.35,.75,0,6,0),hR=(1.95,1.25,.55),eR=(1,-.7,.2),wR=(-.12,1,.0),uR=(0,0,1),hL=(1.15,1.65,.0),eL=(1,-.4,-.4),sn=(-.32,1,.06),sz=.05); m.view=(14.8,5.6); return m,I
def mortar2():
    m,_=variants.esta_mortar(); rescale(m,'rifle',gunbig(1.10)); hold(m,'L','rifle',(0,-.40,1.75),(0,0,1),(0,-1,0))
    I=K(Z0,kn=.10,hip=(0,-.25,3.42),hr=(3,0,-10),tr=(5,0,-8),hd=(-4,0,16),fR=(1.15,-2.45,.72,16,56),fL=(-1.25,1.45,0,10,0),hR=(1.55,.85,-.10),eR=(1,-.8,.1),wR=(-.55,1,.18),uR=(0,-.1,1),hL=(.45,1.95,.25),eL=(1,-.3,-.6)); m.view=(13.6,4.9); return m,I
def cap2():
    m,_=variants.esta_cap(); shieldfit(m,-.02,.7,.5,.34); J,Y,SV,B=MATS['joint'],MATS['gold'],mat('silver',(.62,.68,.78)),MATS['z_dark']
    for o in list(m.parts):       # 腰の鞘から柄を抜く
        if o.parent==m.b['hip'] and o.data.materials[0]==B and o.data.name.startswith('hip') and (o.matrix_basis@V(o.data.vertices[0].co)).z>.30 and abs((o.matrix_basis@V(o.data.vertices[0].co)).x-1.4)<.2: m.parts.remove(o); D.objects.remove(o)
    k='sword'; m.cyl(k,J,.11,1.35,'z',14,loc=(0,0,-.10),line=.02); [m.lathe(k,Y,[(z-.03,.128),(z+.03,.128)],14,line=0,bevel=0) for z in(-.5,-.25,.0,.25)]; m.lathe(k,Y,[(-.92,.10),(-.82,.18),(-.72,.12)],14,line=.016); m.lathe(k,Y,[(.52,.14),(.58,.34),(.66,.34),(.70,.16)],20,sy=1.25,line=.02)
    tube(m,k,Y,[(0,-.36,.62),(0,-.52,.30),(0,-.50,-.30),(0,-.20,-.80)],.045,.014)
    n=14; L_=5.6; c=lambda t:.55*t*t; P0=[]; e=[(c(t)-.21*(1-.25*t),.68+L_*t) for t in [i/n for i in range(n)]]; b_=[(c(t)+.17*(1-.25*t),.68+L_*t) for t in [i/n for i in range(n)]]; o=e+[(c(1.02)+.05,.68+L_*1.03)]+b_[::-1]; vv,ff=blade(o,.065); N_=len(o); vv=[(x*(.12 if (i%N_)<n+1 else 1),y,z) for i,(x,y,z) in enumerate(vv)]; m.add(k,vv,ff,SV,line=.03,bevel=0); m.tip['sword']=(0,.6,6.3); m.base['sword']=(0,0,1.)
    m.shs=1.12
    I=K(Z0,wp='sword',kn=.10,hip=(0,.15,5.35),hr=(1,0,-10),tr=(0,-3,-10),hd=(0,0,16),fR=(1.35,-.95,0,48,0),fL=(-1.35,.95,0,6,0),hR=(2.35,1.35,3.55),eR=(1,-.2,-.2),wR=(.05,.62,.80),uR=(0,.80,-.62),hL=(2.25,.85,-.15),eL=(1,-.7,0),sn=(-.65,1,.05)); m.view=(17.8,6.9); return m,I
def cal2():
    m=cal_up.make(); m.hasp=1; m.view=(17,5.4); return m,K(__import__('anim').STAND_C,wR=(1,.40,-.60))
def zekt2(): m=zekt_up.make(); m.view=(15,5.4); return m,K(Z0)
def golm2(): import golm_up; m=golm_up.make(); m.view=(17,6); return m,K(IDLE_G,cn=-8)
S2=dict(cal=cal2,zekt=zekt2,golmkai=golm2,cannon=cannon2,lance=lance2,schutze=schutze2,ehre=ehre2,eisenwacht=eisen2,acker=acker2,graywolf=gray2,esta=esta2,esta_mortar=mortar2,esta_cap=cap2)
def make(n):
    o=(zekt_hd.build,variants.grip); src_g=zekt_hd.grip
    zekt_hd.build=zekt_up.build; variants.grip=hand.grip2
    try:
        m,I=S2[n]()
        for a in('tip','base'):
            if not hasattr(m,a): setattr(m,a,{})
        return m,I
    finally: zekt_hd.build,variants.grip=o
if __name__=='__main__':
    names,px,smp,out=sys.argv[1].split(','),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; os.makedirs(out,exist_ok=True); Y8=len(sys.argv)>5
    if names==['all']: names=list(S2)
    for n in names:
        reset(); MATS.clear(); hd.WORN.clear() if 0 else None; cam=scene((px,px*5//4),13.6,7,smp,(0,0,5.35)); m,I=make(n); hd.lights(); [setattr(l,'energy',l.energy*.45) for l in D.lights if l.type=='AREA' and abs(l.energy-3000)<1]; C.scene.cycles.max_bounces=5 if smp>6 else 2
        # 8方向どれでもはみ出さない大きさに合わせる
        m.pose(I,yaw=0); C.view_layer.update(); P_=[o.matrix_world@v.co for o in m.parts if not o.hide_render for v in o.data.vertices]; zs=[p.z for p in P_]; e=math.radians(7)
        R_=[(p.x*math.cos(a)-p.y*math.sin(a),p.x*math.sin(a)+p.y*math.cos(a),p.z) for a in [math.radians(20+45*q) for q in range(8)] for p in P_]
        wd=max(abs(x) for x,y,z in R_); U=[z*math.cos(e)+y*math.sin(e) for x,y,z in R_]; lo,hi=min(U),max(U); cam.data.ortho_scale=max((hi-lo)*1.10,wd*2*1.05/.8); cam.location.z+=((hi+lo)/2)/math.cos(e)-5.35
        low={k:round(min((o.matrix_world@v.co).z for o in m.parts if o.parent==m.b[k] and not o.hide_render for v in o.data.vertices),2) for k in('ftR','ftL','shR','shL')}; print('LOW',n,low,round(cam.data.ortho_scale,1))
        for i,y in enumerate([20+45*q for q in range(8)] if Y8 else (20,-30,200)):
            f=f'{out}/{n}_{i}.png'
            if Y8 and os.path.exists(f): continue
            m.pose(I,yaw=y)
            if hasattr(m,'hasp'): plume(m,M.Rotation(math.radians(y),3,'Z')@V(I['wind']),I['ph'])
            C.scene.render.filepath=f; bpy.ops.render.render(write_still=True)
        print('OKDONE',n,flush=True)
