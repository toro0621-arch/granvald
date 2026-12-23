import sys; sys.argv=['x']+sys.argv[1:]
from anim import *
import hd; hd.on(); import cal_hd,zekt_hd
reset(); MATS.clear(); cam=scene((640,800),13.2,6,12,(0,0,5.0)); m=(zekt_hd if sys.argv[1]=='zekt' else cal_hd).build(); hd.lights(); T_=len(sys.argv)>2; TGT=9.72;
if T_: m.kl,m.ka,m.kt,m.kh,m.kw,m.sc=[float(x) for x in sys.argv[2].split(',')]
I=IDLE_Z if sys.argv[1]=='zekt' else IDLE_C
from anim import AN
A_=AN['cal']; mk=A_['meleeMark']
def hd_():
    m.pose(I,yaw=0); C.view_layer.update(); h=m.out['head']; t=(h@V((0,.08,1.38))).z; c=(h@V((0,-.6,-.42))).z; return t,t-c
t,h=hd_(); 
if T_: m.sc*=TGT/t; t,h=hd_()
print('頭身',round(t/h,2),'高さ',round(t,2),flush=True)
for i,(y,p) in enumerate(((14,I),(200,I),(-30,A_['melee'][mk['wind']]))):
    m.pose(p,yaw=y)
    plume(m,M.Rotation(math.radians(y),3,'Z')@V(p['wind']),p['ph']); C.scene.render.filepath=f"/home/claude/proto/v_cal{sys.argv[3] if T_ else ''}{i}.png"; bpy.ops.render.render(write_still=True)
