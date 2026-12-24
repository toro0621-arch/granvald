import sys,os,time; sys.path.insert(0,'/home/claude/proto')
from anim import *
import hd; hd.on(); import cal_hd,zekt_hd,body,gait3
hd.GAIN=1.55; cal_hd.TW=1.7
from bpy_extras.object_utils import world_to_camera_view as w2c
name=sys.argv[1]; res=int(sys.argv[2]); smp=int(sys.argv[3]); out=sys.argv[4]; N=int(sys.argv[5]); DS=[int(x) for x in sys.argv[6].split(',')]; side='side' in sys.argv
os.makedirs(out,exist_ok=True); reset(); MATS.clear(); cam=scene((res,res),17.5,4 if side else 22,smp,(0,0,4.6)); catcher()
C.scene.cycles.max_bounces=2; C.scene.cycles.diffuse_bounces=1; C.scene.cycles.glossy_bounces=1; m=__import__('cal_up').make() if name=='cal' else body.make(name)
for o_ in D.objects:
    for q_ in o_.modifiers:
        if q_.type=='SOLIDIFY': q_.thickness*=1.35
pose,dist=(gait3.run if 'run' in sys.argv else gait3.make)(name,dict(cal=STAND_C,zekt=STAND_Z,hound=IDLE_H)[name],m)
for d in DS:
    for i in range(N):
        p=pose(2*i/N); m.pose(p,yaw=90 if side else 45*d)
        if name=='cal': plume(m,M.Rotation(math.radians(45*d),3,'Z')@V(p['wind']),p['ph'])
        C.scene.render.filepath=f'{out}/{name}_{"r" if "run" in sys.argv else "w"}{d}_{i:02d}.png'; bpy.ops.render.render(write_still=True)
C.view_layer.update(); q=w2c(C.scene,cam,V((0,0,0))); json.dump({'org':[q.x*17.5,(1-q.y)*17.5],'dist':[dist(2*i/N)/2 for i in range(N)]},open(f'{out}/{name}_{"r" if "run" in sys.argv else "w"}.json','w')); print('done')
