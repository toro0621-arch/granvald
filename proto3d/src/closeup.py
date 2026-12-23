import sys; sys.path.insert(0,'/home/claude/proto')
from anim import *
for n,b,yaw,loc,aim in (('cal',build_cal,-24,(0,-12,8.9),(0.25,0,9.15)),('zekt',build_zekt,38,(0,-14,7.9),(-.3,0,8.35))):
    reset(); MATS.clear(); cam=scene((800,360),25,20,24); cam.data.type='PERSP'; cam.data.lens=62; cam.location=loc; d=V(aim)-V(loc); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    m=b(); p=AN[n]['idle'][0]; p=dict(p,hd=(4,0,8 if n=='cal' else -8)); m.pose(p,yaw=yaw)
    if n=='cal': plume(m,V((.9,.5,0)),1)
    C.scene.render.filepath=f'/home/claude/proto/cut_{n}.png'; bpy.ops.render.render(write_still=True)
