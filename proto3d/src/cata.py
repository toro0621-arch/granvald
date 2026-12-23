"""機体の図鑑用の絵：python cata.py 名前 出力 サンプル数 [bs]"""
import sys
from anim import *
import hd; hd.on(); import cal_hd,variants
n,out,smp=sys.argv[1],sys.argv[2],int(sys.argv[3]); os_=__import__('os'); os_.makedirs(out,exist_ok=True)
reset(); MATS.clear(); cam=scene((640,800),13.6,7,smp,(0,0,5.35)); m,I=variants.ALL[n](); hd.lights(); [setattr(l,'energy',l.energy*.45) for l in D.lights if l.type=='AREA' and abs(l.energy-3000)<1]; C.scene.cycles.max_bounces=5
sc=getattr(m,'view',(13.6,5.35)); cam.data.ortho_scale=sc[0]; cam.location.z+=sc[1]-5.35
Y8=len(sys.argv)>4
for i,y in enumerate([20+45*q for q in range(8)] if Y8 else getattr(m,'yaws',(20,205))):
    if hasattr(m,'posef'): m.posef(y)
    else:
        m.pose(I,yaw=y)
        if hasattr(m,'plume'): plume(m,M.Rotation(math.radians(y),3,'Z')@V(I['wind']),I['ph'])
    C.scene.render.filepath=f'{out}/{n}_{i}.png'; bpy.ops.render.render(write_still=True)
print('OKDONE',n)
