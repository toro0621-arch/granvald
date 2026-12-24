"""作り込み版のゼクト：関節のある手、設定画のライフル、盾の取っ手"""
import inspect,zekt_hd,cal_hd,hand,cal_up
from mech import *
from cal_hd import *
from zekt_hd import boot2,head_zekt,blade,gun

from shell import *
_src=inspect.getsource(zekt_hd.build)
def _cut(a,b,new):
    global _src
    i=_src.index(a); j=_src.index(b,i); _src=_src[:i]+new+_src[j:]
_cut("        grip(s,sd,B2,B,J,G,g)","    if v.get('head'","        hand.grip2(s,sd,B2,B,J,G,g)\n")
_cut("        gun(s,GD,J,G,'rifle')","    if v.get('axe'","        rifleZ(s,B2,B,J,GD,G)\n")
def rifleZ(s,A2,B,J,GD,G):
    """設定画のゼクトのライフル：箱型の本体、段のついた太い筒、上に照準器"""
    k='rifle'; L=lambda m,r,y,**q: s.loft(k,m,[(z,w,h,0,y) for z,w,h in r],**{'line':.024,'ch':.16,**q})
    hull(s,k,J,[(x*(.85 if y>.3 else 1),y,z+y*-.22) for x in(-.115,.115) for y,z in((-.44,-.16),(-.44,.17),(.58,-.17),(.58,.14))],line=.018,bevel=.02)
    for a,b in(((0,-.40,.60),(0,-.05,.58)),((0,-.05,.58),(0,-.04,.28))): tube(s,k,J,[a,b],.032,.012)
    L(GD,[(-1.10,.46,.60),(1.75,.46,.60)],-.72); L(A2,[(-1.0,.54,.36),(.40,.54,.36)],-.86); L(A2,[(.48,.54,.36),(1.60,.54,.36)],-.86); L(B,[(-.80,.51,.22),(.30,.51,.22)],-.55); L(B,[(.40,.51,.22),(1.55,.51,.22)],-.55)
    L(J,[(1.70,.50,.56),(2.05,.46,.50)],-.76); s.cyl(k,GD,.20,1.30,'z',18,loc=(0,-.78,2.60),line=.022)
    for z in(2.20,2.52,2.84,3.16): s.cyl(k,B,.245,.14,'z',18,loc=(0,-.78,z),line=.014)
    s.cyl(k,GD,.115,.75,'z',16,loc=(0,-.78,3.55),line=.018); s.cyl(k,J,.17,.42,'z',16,loc=(0,-.78,4.02),line=.02); s.cyl(k,mat('bore',(.004,.004,.005),.9,0,edge=0,grime=0),.10,.05,'z',16,loc=(0,-.78,4.225),line=0,bevel=0)
    s.loft(k,J,[(-.36,.26,.42),(.52,.24,.38)],loc=(0,-.02,.95),rot=(-90+10,0,0),line=.022,ch=.12)
    s.cyl(k,GD,.13,.95,'z',14,loc=(0,-1.24,.35),line=.018); s.cyl(k,G,.09,.04,'z',12,loc=(0,-1.24,.84),line=.006,bevel=0); [L(J,[(z-.06,.16,.14),(z+.06,.16,.14)],-1.08,line=.012) for z in(.05,.62)]
    L(J,[(-1.95,.30,.66),(-1.75,.30,.52),(-1.05,.36,.50)],-.68); L(B,[(-2.05,.34,.80),(-1.94,.34,.78)],-.62)
_ns=dict(globals()); exec(_src,_ns); build=_ns['build']
def make():
    import body; o=zekt_hd.build; zekt_hd.build=build
    try: m=body.make('zekt')
    finally: zekt_hd.build=o
    m.tip['rifle']=(0,-.78,4.3); m.base['rifle']=(0,-.78,2.3); MATS.setdefault('c_blk2',MATS['z_drk2']); MATS.setdefault('c_deep',MATS['z_dark'])
    for ob in list(m.parts):
        if ob.parent==m.b['shield'] and ob.data.materials[0]==MATS['joint'] and abs(ob.location.y-.2)<1e-4: m.parts.remove(ob); D.objects.remove(ob)
    import shieldgrip; return shieldgrip.shieldfit(m,-.04,.95,1.1,.14)
