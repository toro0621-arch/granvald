import sys; sys.path.insert(0,'/home/claude/proto')
from mech import *
for n,bd,I in (('hound',build_hound,IDLE_H),('golm',build_golm,IDLE_G)):
    if len(sys.argv)>1 and sys.argv[1]!=n: continue
    reset(); MATS.clear(); cam=scene((1300,560),29,12,20,(0,0,5.0)); catcher(); m=bd(); IM=[]
    for i,(y,x) in enumerate(((-26,0),(32,0),(150,0))):
        m.pose(I,yaw=y); cam.location=V((0,0,5.0))+V((0,-math.cos(math.radians(12)),math.sin(math.radians(12))))*160; C.scene.render.resolution_x=520; cam.data.ortho_scale=14.5; C.scene.render.filepath=f'/home/claude/proto/m_{n}_{i}.png'; bpy.ops.render.render(write_still=True)
    q=m.out['tor' if n=='hound' else 'head']
    for i,y in enumerate((0,38,88)):
        m.pose(dict(I,tr=(0,0,0),hr=(0,0,0),hd=(0,0,0)),yaw=-y); t=m.out['tor'].translation+V((0,0,(2.2 if n=='hound' else 3.1)*m.sc)); cam.location=t+V((0,-math.cos(math.radians(5)),math.sin(math.radians(5))))*160; cam.rotation_euler=(math.pi/2-math.radians(5),0,0); cam.data.ortho_scale=5.6 if n=='hound' else 4.4
        for o in m.parts: o.hide_render=o.parent.name.split('_',1)[1][:2] in('sp','ua','fa','hn','dr')
        C.scene.render.filepath=f'/home/claude/proto/mh_{n}_{i}.png'; bpy.ops.render.render(write_still=True)
