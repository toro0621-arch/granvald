
import sys
from anim import *
import hd; hd.on(); import cal_hd,zekt_hd,slim,body as BD
kind=sys.argv[1]
if kind[0]=='s': hd.GAIN=1.55; cal_hd.TW=1.7
reset(); MATS.clear(); cam=scene((640,800) if kind[0] in 'hf' else (640,640),17.5,22,14,(0,0,4.6)); m=BD.make(kind[1:]) if kind[1:] in('zekt','cal','hound') else cal_hd.build()
def body(t):
    if t=='A': m.kl,m.ka,m.kt,m.kh,m.kw=1.2,1.1,1.03,.85,.97; m.sc=9.72/11.03
    if t=='C': slim.slim(m); m.shw=1.62; m.shs=float(sys.argv[3]) if len(sys.argv)>3 else 1.3; m.kl,m.ka,m.kt,m.kh,m.kw=1.36,1.2,1.,.78,1.
def fit():
    m.sc=1.; m.pose(IDLE_C,yaw=0); C.view_layer.update(); m.sc=9.72/(m.out['head']@V((0,.08,1.38))).z
ZZ=kind[1:]=='zekt'
if ZZ: IDLE_C=IDLE_Z
HH=kind[1:]=='hound'
if HH: ZZ=True; IDLE_C=IDLE_H
if kind[1:] not in('zekt','cal','hound'): body(kind[1]); fit()
if kind[0] in 'hf':
    hd.lights(); C.scene.cycles.max_bounces=5; cam.data.type='PERSP'; cam.data.lens=30; cam.location=V((-1.2,-15.5,1.5)); cam.rotation_euler=(V((-.1,0,5.6))-cam.location).to_track_quat('-Z','Y').to_euler()
    p=dict(IDLE_C,hip=(.1,.1,5.0),hr=(0,-3,-8),tr=(2,3,-12),hd=(6,0,10),fR=(2.0,.9,0,28,0),fL=(-1.8,-.7,0,30,0),hR=(2.55,.5,-.6),wR=(.75,.5,-.4),hL=(2.35,.1,-.2),sn=(-.85,.6,.05),wind=(.5,.6,.1),ph=2.); y=18
    if HH: p=IDLE_H; y=float(sys.argv[2]) if len(sys.argv)>2 else 20; cam.data.lens=38; cam.location=V((-1.,-15.5,3.4)); cam.rotation_euler=(V((0,0,4.7))-cam.location).to_track_quat('-Z','Y').to_euler()
    elif kind[0]=='f': p=dict(p,hL=(2.1,.55,.1),sn=(-.45,1,0),fR=(1.5,.4,0,24,0),fL=(-1.45,-.4,0,24,0)); y=8; cam.data.lens=41; cam.location=V((-1.,-15.5,2.6)); cam.rotation_euler=(V((.25,0,4.95))-cam.location).to_track_quat('-Z','Y').to_euler()
else:
    catcher(); y=45 if ZZ else 225; p=IDLE_H if HH else AN['zekt' if ZZ else 'cal']['idle'][0]
    for o_ in D.objects:
        for q_ in o_.modifiers:
            if q_.type=='SOLIDIFY': q_.thickness*=1.35
if len(sys.argv)>2 and sys.argv[2]!='-' and not HH:   # 手と足のアップ
    hd.lights(); C.scene.cycles.max_bounces=5; cam.data.type='PERSP'; C.scene.render.resolution_y=640; cam.data.lens=62; C.scene.view_settings.exposure=.75
    T=dict(idle=IDLE_C,aim=AN['zekt' if ZZ else 'cal']['shot'][AN['zekt' if ZZ else 'cal']['shotMark']['aim']],wind=AN['zekt' if ZZ else 'cal']['melee'][AN['zekt' if ZZ else 'cal']['meleeMark']['wind']],hold=AN['zekt' if ZZ else 'cal']['melee'][AN['zekt' if ZZ else 'cal']['meleeMark']['hold']])
    for o_ in D.objects:
        if o_.is_shadow_catcher: o_.hide_render=True
    for i,(n,b,yw,dr) in enumerate((('idle','gpR',10,(-.55,-1,.25)),('idle','gpL',-50,(.7,-1,.1)),('aim','gpR',20,(-.9,-1,.2)),('wind','gpR',0,(-.6,-1,.3)),('idle','ftR',10,(-.7,-1,.45)),('idle','ftL',10,(1,-.35,.35)),('idle','ftL',10,(.5,1,.5)),('hold','gpR',0,(-.6,-1,.3)))):
        q=T[n]; m.pose(q,yaw=yw);ZZ or plume(m,V((0,.3,0)),0); C.view_layer.update(); c_=m.out[b].translation+V((0,-.3 if b[0]=='f' else 0,-.1)); cam.location=c_+V(dr).normalized()*6.; cam.rotation_euler=(c_-cam.location).to_track_quat('-Z','Y').to_euler()
        C.scene.render.filepath=f'/home/claude/proto/cl_{i}.png'; bpy.ops.render.render(write_still=True)
    sys.exit()
m.pose(p,yaw=y);ZZ or plume(m,M.Rotation(math.radians(y),3,'Z')@V(p['wind']),p['ph']); C.scene.render.filepath=f'/home/claude/proto/he_{kind}{sys.argv[4] if len(sys.argv)>4 else ""}.png'; bpy.ops.render.render(write_still=True)
