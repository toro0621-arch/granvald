"""マップ用の待機・歩き・走り： python walk4.py <cannon|graywolf> <出力> <サンプル> [side] [w0 r0 …の下描きは pv]"""
import sys,os,time; sys.path.insert(0,'/home/claude/proto')
import stands; from stands import *
import cal_hd,gait4; hd.GAIN=1.55; cal_hd.TW=1.7
from bpy_extras.object_utils import world_to_camera_view as w2c
name,out,smp=sys.argv[1],sys.argv[2],int(sys.argv[3]); pv='pv' in sys.argv; side='side' in sys.argv; os.makedirs(out,exist_ok=True)
SC={'graywolf':21.}.get(name,17.5); res=round(640/17.5*SC*(.5 if pv else .75)); reset(); MATS.clear(); cam=scene((res,res),SC,4 if side else 22,smp,(0,0,4.6)); catcher()
C.scene.cycles.max_bounces=2; C.scene.cycles.diffuse_bounces=1; C.scene.cycles.glossy_bounces=1; m,I=make(name)
for o_ in D.objects:
    for q_ in o_.modifiers:
        if q_.type=='SOLIDIFY': q_.thickness*=1.35
C.view_layer.update(); q=w2c(C.scene,cam,V((0,0,0))); meta={'org':[q.x*SC,(1-q.y)*SC],'scale':SC}
def low():
    C.view_layer.update(); return {k:round(min((o.matrix_world@v.co).z for o in m.parts if o.parent==m.b[k] and not o.hide_render for v in o.data.vertices),2) for k in('ftR','ftL')}
def shot(n,p,yaw): m.pose(p,yaw=yaw); C.scene.render.filepath=f'{out}/{name}_{n}.png'; bpy.ops.render.render(write_still=True)
if not pv:
    for d in range(8):
        for i in range(2 if d%2 else 1):
            f=f'{out}/{name}_i{d}_{i:02d}.png'
            if not os.path.exists(f): shot(f'i{d}_{i:02d}',dict(I,hip=(I['hip'][0],I['hip'][1],I['hip'][2]-(.09 if i else 0)),tr=(I['tr'][0]+(1.4 if i else 0),*I['tr'][1:]),spin=.5*i),45*d)
for k,N in(('w',12),('r',24)):
    pose,dist=gait4.make(name,I,m,k=='r'); meta[k]=[dist(2*i/N)/2 for i in range(N)]
    for d in ([3] if pv else [1,3,5,7]):
        for i in range(0,N,(1 if k=='w' else 2) if pv else 1):
            if not pv and os.path.exists(f'{out}/{name}_{k}{d}_{i:02d}.png'): continue
            shot(f'{k}{d}_{i:02d}',pose(2*i/N),90 if side else 45*d)
            if pv and i%3==0: print(k,i,low())
json.dump(meta,open(f'{out}/{name}.json','w')); print('ALLOK',name)
