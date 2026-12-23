import sys; sys.path.insert(0,'/home/claude/proto')
from mech import *
reset(); MATS.clear(); cam=scene((620,560),14.5,14,20,(0,0,3.0)); catcher(); m=build_truck()
for i,y in enumerate((-52,38,140)): pose_truck(m,y); C.scene.render.filepath=f'/home/claude/proto/m_truck_{i}.png'; bpy.ops.render.render(write_still=True)
