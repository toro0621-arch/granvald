import sys,json; sys.path.insert(0,'/home/claude/proto')
from anim import *
import hd; hd.on(); import cal_up,body
smp=int(sys.argv[1]); S=json.load(open('mz/shots.json')); F=json.load(open('mz/figs.json')); ONLY=sys.argv[2].split(',') if len(sys.argv)>2 else None
for who in('cal','zekt'):
    L=[f for f in F if f['m']==who and (not ONLY or f['shot'] in ONLY)]
    if not L: continue
    reset(); MATS.clear(); cam=scene((800,1000),20,0,smp); m=cal_up.make() if who=='cal' else body.make('zekt'); hd.lights(); C.scene.cycles.max_bounces=5; catcher(); cam.data.type='PERSP'
    for f in L:
        q=S[f['shot']]; at=V(f['at']); p=AN[who][f['a']][f['i']] if 'a' in f else (STAND_C if who=='cal' else STAND_Z); p=dict(p,**{k:(tuple(v) if isinstance(v,list) else v) for k,v in f.get('p',{}).items()})
        cam.location=V(q['cam'])-at; cam.data.lens=q['lens']; cam.rotation_euler=(V(q['look'])-V(q['cam'])).to_track_quat('-Z','Y').to_euler(); cam.data.shift_y=(4.0/15.5 if f['shot']=='side' else 0); o=m.pose(p,yaw=f['yaw'])
        if who=='cal': plume(m,M.Rotation(math.radians(f['yaw']),3,'Z')@V(p['wind']),p['ph'])
        C.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as w2c
        w=p['wp']; g=w2c(C.scene,cam,o['hnR']@V(m.tip[w])); b=w2c(C.scene,cam,o['hnR']@V(m.base[w])); c=w2c(C.scene,cam,o['tor']@V((0,-.9,1.5))); json.dump(dict(tip=[g.x,1-g.y],base=[b.x,1-b.y],chest=[c.x,1-c.y]),open(f"mz/{f.get('n',f['shot']+'_'+who)}.json",'w'))
        C.scene.render.filepath=f"/home/claude/proto/mz/{f.get('n',f['shot']+'_'+who)}.png"; bpy.ops.render.render(write_still=True)
