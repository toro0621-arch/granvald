"""頭だけ作って、設定画と同じ縮尺で並べる：htest.py 出力 [body]"""
import sys,time;t0=time.time()
from model import *
import model,shot
from head3 import S,EY,EZ
if 'torso' in sys.argv:
    import body3;body3.torso();body3.skirt()
elif 'body' in sys.argv:
    import body3
    with both():body3.shoulder();import armp;armp.arm();[setattr(o,'hide_render',True) for o in PARTS if o['bone'] in('hgun','hsword','rifle','mg','shield','sword')]
else:pass
shot.studio();print('parts',len(PARTS),time.time()-t0)
from PIL import Image
R=Image.open('ref/head.jpg').convert('RGB');s=C.scene;s.render.film_transparent=False;ims=[]
def cam(d,c,W,H,px,out):
    d=V(d).normalized();q=D.cameras.new('c');q.type='ORTHO';q.ortho_scale=max(W,H)*S;o=D.objects.new('c',q);s.collection.objects.link(o);o.location=c+d*20;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.camera=o;s.render.resolution_x=int(W*px);s.render.resolution_y=int(H*px);s.cycles.samples=10;s.render.filepath=out;bpy.ops.render.render(write_still=True);return Image.open(out).convert('RGB')
MODE=sys.argv[2]
from ray import S as T_,ZV
def cam3(d,c,W,H,out,px=900):
    d=V(d).normalized();q=D.cameras.new('c');q.type='ORTHO';q.ortho_scale=W;o=D.objects.new('c',q);s.collection.objects.link(o);o.location=c+d*20;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.camera=o;s.render.resolution_x=px;s.render.resolution_y=int(px*H/W);s.cycles.samples=10;s.render.filepath=out;bpy.ops.render.render(write_still=True);return Image.open(out).convert('RGB')
A=[((0,-1,0),(-.93,0,4.86),1.05),((-.80,-1,.38),(-.93,0,4.86),1.1),((-1,0,0),(-.93,0,4.86),1.05),((-.7,-1,-.5),(-.93,0,4.8),1.05),((0,1,0),(-.93,0,4.86),1.05),((1,-.2,-.1),(-.93,0,4.8),1.05),((-1,.7,.5),(-.93,0,4.86),1.1),((-.2,-1,1.2),(-.93,0,4.9),1.1)]
ims=[cam3(d,V(c),w,w,'/tmp/h.png',760) for d,c,w in A];o=Image.new('RGB',(3040,1520));[o.paste(q,(i%4*760,i//4*760)) for i,q in enumerate(ims)];o.save(sys.argv[1])
