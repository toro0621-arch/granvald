import sys
from anim import *
import hd; hd.on(); import body
reset(); MATS.clear(); cam=scene((640,800),15.4,7,int(sys.argv[2]) if len(sys.argv)>2 else 10,(0,0,5.35)); ZK=sys.argv[1][0]=='Z'; m=body.make('zekt' if ZK else 'cal'); plume=(lambda *a:0) if ZK else plume; hd.lights(); [setattr(l,'energy',l.energy*.45) for l in D.lights if l.type=='AREA' and abs(l.energy-3000)<1]; C.scene.cycles.max_bounces=5; cam.data.ortho_scale=17.4
S=K(IDLE_C,kn=.02,hip=(0,0,5.72),hr=(0,0,0),tr=(-2,0,-5),hd=(1,0,4),fR=(.74,-.05,0,9,0),fL=(-.74,.05,0,9,0),sn=(-.75,1,0),hL=(2.25,.30,-.55))
P={'N':K(IDLE_C,sn=(-.6,1,.0)),
 'A':K(S,hR=(2.35,.35,-.75),eR=(.7,-1,0),wR=(.38,.45,-1),uR=(.2,1,.4)),
 'B':K(S,tr=(-3,0,0),hd=(2,0,2),hR=(1.75,1.35,.55),eR=(1,-.7,-.4),wR=(.10,.12,1),uR=(-1,0,0),hL=(2.35,.15,-.6)),
 'C':K(S,hip=(.16,0,5.70),hr=(0,-3,-6),tr=(-3,4,-8),hd=(2,-1,14),fR=(.78,-.10,0,8,0),fL=(-1.12,.42,0,24,0),hR=(2.55,.25,-.60),eR=(.8,-1,0),wR=(.72,.30,-1),uR=(.6,.6,.6),hL=(2.40,.2,-.45))}
P['D']=K(S,hip=(.06,.0,5.53),hr=(1,0,-8),tr=(0,2,-6),hd=(4,0,-6),fR=(1.55,-.80,0,64,0),fL=(-1.72,1.10,0,10,0),kn=.06,
 hR=(3.05,.95,-.35),eR=(.6,-1,-.2),wR=(1,.10,-.58),uR=(.5,.2,.9),hL=(2.45,1.10,.05),eL=(1,-.6,-.2),sn=(-.72,1,.05))
P['Z']=K(IDLE_Z,kn=.10,hip=(.05,0,5.42),hr=(1,0,-6),tr=(1,1,-4),hd=(3,0,-4),fR=(1.62,-.55,0,42,0),fL=(-1.72,.85,0,12,0),
 hR=(2.75,.55,-.45),eR=(.7,-1,-.1),wR=(.42,.25,-.88),uR=(.85,.3,.45),hL=(2.55,.55,-.40),eL=(1,-.8,0),sn=(-1,.35,.05))
if __name__=='__main__':
    if len(sys.argv)>3:   # 参考写真のような、低いカメラ
        cam.data.type='PERSP'; cam.data.lens=44; cam.location=V((-1.5,-19,3.2)); cam.rotation_euler=(V((-1.0,0,5.0))-cam.location).to_track_quat('-Z','Y').to_euler()
    if len(sys.argv)>3 and sys.argv[3]=='bt':   # 戦闘画面と同じ見下ろし
        for o in list(D.objects):
            if o.type=='LIGHT': D.objects.remove(o)
        cam=scene((640,640),17.5,22,14,(0,0,4.6)); catcher(); m.pose(P[sys.argv[1]],yaw=45 if ZK else 225); plume(m,M.Rotation(math.radians(225),3,'Z')@V((0,.4,0)),0); C.scene.render.filepath='/home/claude/proto/bt_'+sys.argv[1]+'.png'; bpy.ops.render.render(write_still=True); sys.exit()
    for k in (sys.argv[1].split(',') if len(sys.argv)>1 else P):
        for i,y in enumerate((-16,200) if k in 'DZ' and len(sys.argv)>3 else (18,200)):
            m.pose(P[k],yaw=y); plume(m,M.Rotation(math.radians(y),3,'Z')@V(P[k]['wind']),P[k]['ph']); C.scene.render.filepath=f'/home/claude/proto/{"lo" if len(sys.argv)>3 else "st"}_{k}{i}.png'; bpy.ops.render.render(write_still=True)
