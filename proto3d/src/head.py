import sys; sys.path.insert(0,'/home/claude/proto')
from anim import *
reset(); MATS.clear(); cam=scene((520,560),3.5,4,24,(0,0,0)); m=build_cal(); p=dict(AN['cal']['idle'][0],tr=(0,0,0),hd=(0,0,0),hr=(0,0,0))
m.b['shield'];[setattr(o,'hide_render',True) for o in m.parts if o.parent.name.endswith('shield')]
for i,y in enumerate((0,38,90)):
    m.pose(p,yaw=-y); plume(m,V((.5,.2,0)) if i<2 else V((.4,0,0)),1); h=m.out['head'].translation; cam.location=V((h.x+.25,h.y,h.z+.55))-V((0,math.cos(math.radians(4)),-math.sin(math.radians(4))))*160
    C.scene.render.filepath=f'/home/claude/proto/{sys.argv[1]}_{i}.png'; bpy.ops.render.render(write_still=True)
