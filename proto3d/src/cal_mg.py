"""マシンガン装備のカラドリウス（docs/ref/caladrius-guns.jpg の右）：両手持ち、盾は背中"""
import cal_up,mech
from cal_up import *
from mech import *
def mgun(s,A2,B,J,GD,G):
    """+Z=銃口、-Y=上、原点＝にぎり。-X＝機体の左側（弾帯が見える側）"""
    k='rifle'; L=lambda m,r,y,x=0,**q: s.loft(k,m,[(z,w,h,x,y+(e[0] if e else 0)) for z,w,h,*e in r],**{'line':.024,'ch':.16,**q})
    Y=mat('brass',(.56,.31,.055)); BK=mat('bore',(.004,.004,.005),.9,0,edge=0,grime=0)
    hull(s,k,J,[(x*(.85 if y>.3 else 1),y,z+y*-.24) for x in(-.12,.12) for y,z in((-.46,-.17),(-.46,.18),(.58,-.18),(.58,.14))],line=.018,bevel=.02)
    for a,b in(((0,-.42,.62),(0,-.06,.60)),((0,-.06,.60),(0,-.04,.30))): tube(s,k,J,[a,b],.032,.012)
    L(GD,[(-.95,.50,.62),(1.70,.50,.62)],-.74); L(A2,[(-.90,.58,.30),(1.62,.58,.30)],-.92,bevel=.03); L(B,[(-.55,.56,.22),(.35,.56,.22)],-.56)       # 機関部
    L(A2,[(-.55,.42,.10),(-.40,.50,.26),(1.05,.50,.26),(1.25,.42,.10)],-1.18); L(J,[(-.35,.20,.10),(-.15,.20,.22),(.05,.20,.10)],-1.36,line=.016)     # 上ぶたと後ろの照準
    # 弾倉の箱と弾帯
    s.loft(k,B,[(-.62,.62,1.06),(.62,.66,1.10)],loc=(-.04,.22,1.05),rot=(-90,0,0),line=.028,ch=.10); s.loft(k,A2,[(-.40,.70,.80),(.40,.70,.84)],loc=(-.04,.26,1.05),rot=(-90,0,0),line=.018,ch=.10)
    s.loft(k,J,[(-.05,.68,1.14),(.05,.68,1.14)],loc=(-.04,-.36,1.05),rot=(-90,0,0),line=.014)
    for i in range(7):
        y=-1.02+i*.125; x=-.33-.09*math.sin(i/6*math.pi); s.cyl(k,Y,.056,.62,'z',12,loc=(x,y,1.02),line=.010,bevel=.006); s.cyl(k,G,.036,.16,'z',10,loc=(x,y,1.41),line=.008,bevel=0); s.cyl(k,J,.062,.07,'z',10,loc=(x,y,.86),line=.006,bevel=0)
    # 穴のあいた先のおおい
    L(GD,[(1.66,.58,.66),(1.86,.54,.60)],-.78,ch=.22); L(A2,[(1.86,.50,.52),(3.15,.46,.48)],-.80,ch=.26); L(B,[(3.10,.52,.54),(3.26,.52,.54)],-.80,ch=.26)
    for z in(2.02,2.28,2.54,2.80):
        for x in(-1,1): s.loft(k,BK,[(-.08,.02,.11),(.08,.02,.11)],loc=(x*.243,-.80,z),line=.010,bevel=0)
        s.loft(k,BK,[(-.08,.12,.02),(.08,.12,.02)],loc=(0,-1.045,z),line=.010,bevel=0)
    s.cyl(k,GD,.135,1.05,'z',18,loc=(0,-.80,3.72),line=.022); s.cyl(k,Y,.175,.07,'z',18,loc=(0,-.80,3.42),line=.012); s.cyl(k,J,.20,.42,'z',18,loc=(0,-.80,4.32),line=.022)
    for z in(4.20,4.34,4.48): s.cyl(k,B,.215,.05,'z',18,loc=(0,-.80,z),line=.010)
    s.cyl(k,G,.19,.10,'z',20,loc=(0,-.80,4.53),line=.012); s.cyl(k,BK,.140,.05,'z',16,loc=(0,-.80,4.575),line=0,bevel=0)
    L(J,[(3.52,.12,.42),(3.66,.10,.42)],-1.06,line=.018); s.lathe(k,J,[(-.05,.13),(.05,.13)],14,loc=(0,-1.32,3.59),line=.014)                         # 照星
    for x in(-.17,.17): tube(s,k,J,[(x,-.52,3.18),(x*1.1,-.46,1.98)],.052,.014); s.loft(k,B,[(-.09,.12,.16),(.09,.12,.16)],loc=(x*1.1,-.46,1.95),line=.012)   # たたんだ二脚
    L(J,[(-1.22,.42,.46),(-.95,.48,.54)],-.76); L(GD,[(-1.95,.30,.70,.18),(-1.22,.34,.42,.02)],-.80); L(B,[(-2.05,.36,.86,.20),(-1.94,.36,.84,.20)],-.80)
def make():
    o,f=cal_up.rifle2,cal_up.shieldfit; cal_up._ns['rifle2']=mgun
    cal_up.shieldfit=lambda m:m
    try: m=cal_up.make()
    finally: cal_up._ns['rifle2']=o; cal_up.shieldfit=f
    m.tip['rifle']=(0,-.80,4.6); m.base['rifle']=(0,-.80,2.6); old=m.pose; G_=(0,-.40,2.25)
    J=MATS['joint']
    def pose(p,**k):
        p=dict(p); o=old(p,**k); C.view_layer.update()
        for _ in range(3):      # 左手を、銃の先のおおいの下に合わせる
            R_=m.b['rifle'].matrix_world; t=o['tor']; a=t@P(-m.shw,-m.shy,m.shz); g=t.inverted()@(R_@V(p.get('lh',G_))); a_=V(P(-m.shw,-m.shy,m.shz)); h=a_+(g-a_)/m.ka; e=P(1,1,1); d=t.to_3x3().inverted()@(R_.to_3x3()@V((0,0,1))); u=t.to_3x3().inverted()@(R_.to_3x3()@V((0,-1,0)))
            p['hL']=(-h.x/e[0],h.y/e[1],h.z/e[2]); p['wL']=(-d.x/e[0],d.y/e[1],d.z/e[2]); p['uL']=(-u.x/e[0],u.y/e[1],u.z/e[2]); o=old(p,**k); C.view_layer.update()
        if __import__('os').environ.get('DBG'): print('REACH',round((m.b['rifle'].matrix_world@V(p.get('lh',G_))-o['gpL'].translation).length,2),flush=True)
        t=o['tor']; m.b['shield'].matrix_world=t@M.Translation((.30,2.05,1.05))@M.Rotation(math.radians(180),4,'Z')@M.Rotation(math.radians(8),4,'Y')@M.Rotation(math.radians(5),4,'X')@M.Diagonal((m.shs,m.shs,m.shs,1))
        for ob in m.parts:
            if ob.parent.name.split('_',1)[1]=='stowG': ob.hide_render=False
        C.view_layer.update(); return o
    m.pose=pose; return m
