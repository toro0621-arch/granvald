
import sys
from anim import *
import hd; hd.on(); import cal_hd,slim
kind=sys.argv[1]
if kind[0]=='s': hd.GAIN=1.55; cal_hd.TW=1.7
reset(); MATS.clear(); cam=scene((640,800) if kind[0]=='h' else (640,640),17.5,22,14,(0,0,4.6)); m=cal_hd.build()
def body(t):
    if t=='A': m.kl,m.ka,m.kt,m.kh,m.kw=1.2,1.1,1.03,.85,.97; m.sc=9.72/11.03
    if t=='C': slim.slim(m); m.shw=1.62; m.kl,m.ka,m.kt,m.kh,m.kw=1.36,1.2,1.,.78,1.
def fit():
    m.sc=1.; m.pose(IDLE_C,yaw=0); C.view_layer.update(); m.sc=9.72/(m.out['head']@V((0,.08,1.38))).z
body(kind[1]); fit()
if kind[0]=='h':
    hd.lights(); C.scene.cycles.max_bounces=5; cam.data.type='PERSP'; cam.data.lens=30; cam.location=V((-1.2,-15.5,1.5)); cam.rotation_euler=(V((-.1,0,5.6))-cam.location).to_track_quat('-Z','Y').to_euler()
    p=dict(IDLE_C,hip=(.1,.1,5.0),hr=(0,-3,-8),tr=(2,3,-12),hd=(6,0,10),fR=(2.0,.9,0,28,0),fL=(-1.8,-.7,0,30,0),hR=(2.55,.5,-.6),wR=(.75,.5,-.4),hL=(2.35,.1,-.2),sn=(-.85,.6,.05),wind=(.5,.6,.1),ph=2.); y=18
else:
    catcher(); y=225; p=AN['cal']['idle'][0]
    for o_ in D.objects:
        for q_ in o_.modifiers:
            if q_.type=='SOLIDIFY': q_.thickness*=1.35
m.pose(p,yaw=y); plume(m,M.Rotation(math.radians(y),3,'Z')@V(p['wind']),p['ph']); C.scene.render.filepath=f'/home/claude/proto/he_{kind}.png'; bpy.ops.render.render(write_still=True)
