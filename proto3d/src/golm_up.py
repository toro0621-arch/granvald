"""戦えるゴルム改：関節のある手、肩の上へ倒れる拡散砲、両手持ちのハンマー"""
import inspect,variants,hand,mech
from variants import *
from mech import *
src=inspect.getsource(variants.build_golm_hd)
L=src.split('\n'); i=[k for k,l in enumerate(L) if l.strip().startswith('a=(1.05,2.05,2.55)')][0]; L[i]="    cannon_(s,G2,IR,J)"
src='\n'.join(L).replace("grip(s,sd,G2,G2,J,G,g)","hand.grip2(s,sd,G2,G2,J,G,g)").replace("def build_golm_hd","def build2")
def cannon_(s,G2,IR,J):
    """+Z=砲口、原点＝回転軸（左肩の後ろ）"""
    k='cann'; R=MATS['g_red']; R2=MATS['g_red2']; H=flat('m_hole',(.004,.004,.005)); Y=MATS['steel']
    s.cyl(k,J,.34,1.35,'x',22,line=.03); [s.cyl(k,Y,.20,.10,'x',18,loc=(x,0,0),line=.018) for x in(-.70,.70)]
    s.loft(k,G2,[(-1.25,1.0,.98),(-1.05,1.16,1.12),(.62,1.16,1.12),(.86,.98,.96)],ch=.16,line=.035); s.loft(k,R,[(-.80,1.26,.72),(.40,1.26,.72)],ch=.12,line=.026); s.loft(k,R2,[(-.62,.62,1.24),(.24,.62,1.24)],ch=.12,line=.024)
    s.lathe(k,IR,[(.80,.46),(1.15,.50),(1.20,.42),(2.10,.42),(2.16,.56),(2.95,.66),(3.02,.60)],28,line=.035); [s.lathe(k,IR,[(z-.06,.53),(z+.06,.53)],28,line=.016) for z in(1.45,1.80)]; s.lathe(k,R,[(2.42,.625),(2.62,.65)],28,line=.016)
    s.lathe(k,J,[(2.94,.57),(2.99,.57)],28,line=0,bevel=0)
    for t,rr in[(0,0)]+[(q*1.047+.26,1) for q in range(6)]: x,y=math.cos(t)*.36*rr,math.sin(t)*.36*rr; s.lathe(k,IR,[(2.96,.155),(3.05,.150)],16,loc=(x,y,0),line=.012,bevel=0); s.lathe(k,H,[(3.04,.115),(3.06,.115)],14,loc=(x,y,0),line=0,bevel=0)
    s.cyl(k,J,.36,.16,'z',20,loc=(0,0,-1.32),line=.024); [s.cyl(k,Y,.05,.10,'z',8,loc=(math.cos(a)*.24,math.sin(a)*.24,-1.41),line=0,bevel=0) for a in[q*1.257 for q in range(5)]]
    hose(s,k,J,[(.5,.4,-1.0),(.75,.7,-.2),(.45,.45,.7)],.06)
    for x in(-.80,.80): s.loft('tor',J,[(1.9,.20,.62,0,.05),(3.25,.18,.44,0,0)],loc=(1.10+x,1.35,0),line=.026,ch=.12)      # 砲を支える台
_ns=dict(globals()); exec(src,_ns)
def make():
    m=_ns['build2'](); C.view_layer.update(); old=m.pose; m.tip.update(hammer=(0,0,3.6)) if hasattr(m,'tip') else setattr(m,'tip',dict(hammer=(0,0,3.6))); m.base=dict(hammer=(0,0,1.7)); m.noz=[(-.75,1.72,.6),(.75,1.72,.6)]
    CT=(0,0,3.05); CB=(0,0,1.2)
    def pose(p,**k):
        p=dict(p); o=old(p,**k); C.view_layer.update()
        if p.get('two'):        # 左手もハンマーの柄を握る
            for _ in range(4):
                H_=m.b['hammer'].matrix_world; t=o['tor']; g=t.inverted()@(H_@V((0,0,p['two']))); a_=V(P(-m.shw,-m.shy,m.shz)); h=a_+(g-a_)/m.ka; d=t.to_3x3().inverted()@(H_.to_3x3()@V((0,0,1))); u=t.to_3x3().inverted()@(H_.to_3x3()@V((0,-1,0))); p['hL']=(-h.x*-1*-1,-h.y,h.z); p['hL']=(h.x,-h.y,h.z); p['wL']=(d.x,-d.y,d.z); p['uL']=(u.x,-u.y,u.z); o=old(p,**k); C.view_layer.update()
        q=p.get('cn',-8); e=max(0,min(1,(q-15)/60)); m.b['cann'].matrix_world=o['tor']@M.Translation((1.10+.30*e,1.32-1.35*e,3.12+.35*e))@M.Rotation(math.radians(q),4,'X')@M.Rotation(math.radians(p.get('cz',0)),4,'Y'); C.view_layer.update(); W_=m.b['cann'].matrix_world; m.gun=(W_@V(CT),W_@V(CB)); return o
    m.pose=pose; return m
