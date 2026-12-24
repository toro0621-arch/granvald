"""盾の持ち方（盾の厚みに合わせて、金具が表に出ない）"""
from mech import *
from cal_hd import *
from shell import *
from cal_up import tube_s
def rmshieldbox(m):
    for o in list(m.parts):
        if o.parent==m.b['shield'] and o.data.materials[0]==MATS['joint'] and len(o.data.vertices)==16 and (o.location.y>.1 or abs(o.location.y+.05)<1e-4): m.parts.remove(o); D.objects.remove(o)
def shieldfit(m,yb=-.52,w=.95,h=1.1,add=0.):
    """盾の裏に当て板・取っ手・腕の帯を付け、左手でちゃんと握る。yb=盾の裏の面の y"""
    J,G,A2,B=MATS['joint'],MATS['steel'],MATS['z_drk2'],MATS['z_dark']; rmshieldbox(m)
    m.loft('shield',B,[(-h,w,.10),(h,w*1.05,.10)],loc=(0,yb,0),line=.02); m.loft('shield',J,[(-.34,.46,.42),(.34,.46,.42)],loc=(0,yb+.22,0),line=.022,ch=.18)
    for z in(-h*.8,h*.8): [m.cyl('shield',G,.05,.05,'y',10,loc=(x,yb+.07,z),line=.008,bevel=0) for x in(-w*.38,w*.38)]
    for z in(-.50,-1.06): tube_s([(z+.075,.60,.62,.02,0),(z-.075,.60,.62,.02,0)],-179,179,3.6,1).plate(m,'faL',J,30,1,t=.05,J=J,line=.014,bevel=.01)
    m.cyl('gpL',J,.095,1.06,'z',14,loc=(0,0,0),line=.016)
    for z in(-.50,.50): m.loft('gpL',B,[(-.10,.17,.17),(1.02,.17,.20)],loc=(0,0,z),rot=(0,90,0),line=.016); m.loft('gpL',B,[(-.04,.30,.34),(.04,.30,.34)],loc=(1.02,0,z),rot=(0,90,0),line=.014)
    old=m.pose
    def pose(p,**k):
        o=old(p,**k); C.view_layer.update(); S_=m.b['shield'].matrix_world.copy(); n=-S_.to_3x3().col[1].normalized(); S_.translation-=n*(.34-(.52+yb)-add)*m.sc; S_.translation+=S_.to_3x3().col[2]*p.get('sz',0); m.b['shield'].matrix_world=S_
        F_=m.b['faL'].matrix_world; g=m.b['gpL'].matrix_world.copy(); fw=-F_.to_3x3().col[2].normalized(); x=(n-fw*n.dot(fw)).normalized(); y=-fw; z=x.cross(y)
        q=M((x*m.sc,y*m.sc,z*m.sc)).transposed().to_4x4(); q.translation=g.translation; m.b['gpL'].matrix_world=q; return o
    m.pose=pose; return m
