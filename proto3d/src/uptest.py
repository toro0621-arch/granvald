import sys; sys.path.insert(0,'/home/claude/proto')
from anim import *
import hd; hd.on(); import cal_up,body
smp=int(sys.argv[1]); old='old' in sys.argv; reset(); MATS.clear(); cam=scene((640,800),20,0,smp); m=body.make('cal') if old else cal_up.make(); hd.lights(); C.scene.cycles.max_bounces=5; cam.data.type='PERSP'
src=open('frontnew.py').read(); I=dict(IDLE_C,kn=.25); w=lambda a,b,c,p:dict(wind=(a,b,c),ph=p); ZK=HO=False
i=src.index('g0=K('); j=src.index('if ZK:\n    IZ'); exec(src[i:j]); i=src.index('def view'); exec(src[i:src.index('\n',i)])
if 'full' in sys.argv[2]:
    p=K(STAND_C,wR=(1,.40,-.60)); cam.data.lens=44; cam.location=V((-1.5,-21.5,3.2)); cam.rotation_euler=(V((-.55,0,5.15))-cam.location).to_track_quat('-Z','Y').to_euler(); yb=205 if 'back' in sys.argv else -16; m.pose(p,yaw=yb); plume(m,M.Rotation(math.radians(yb),3,'Z')@V(p['wind']),p['ph']); C.scene.render.filepath=f'/home/claude/proto/up_{"back" if yb>0 else "full"}{"_o" if old else ""}.png'; bpy.ops.render.render(write_still=True)
for k in [q for q in sys.argv[2].split(',') if q!='full']:
    fr,yaw,v=S[k]; p=fr[-1]; view(*v,x=(-.35 if k!='kn' else -.2)); m.pose(p,yaw=yaw); plume(m,M.Rotation(math.radians(yaw),3,'Z')@V(p['wind']),p['ph']); C.scene.render.filepath=f'/home/claude/proto/up_{k}{"_o" if old else ""}.png'; bpy.ops.render.render(write_still=True)
