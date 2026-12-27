"""頭だけ作って、設定画と同じ縮尺で並べる：htest.py 出力 [body]"""
import sys,time;t0=time.time()
from model import *
import model,shot
from head3 import S,EY,EZ
if 'torso' in sys.argv:
    import body3;body3.torso();body3.skirt()
elif 'body' in sys.argv:build();[setattr(o,'hide_render',True) for o in PARTS if o['bone'] in('hgun','hsword','rifle','mg','shield','sword')]
else:head();neck()
shot.studio();print('parts',len(PARTS),time.time()-t0)
from PIL import Image
R=Image.open('ref/head.jpg').convert('RGB');s=C.scene;s.render.film_transparent=False;ims=[]
def cam(d,c,W,H,px,out):
    d=V(d).normalized();q=D.cameras.new('c');q.type='ORTHO';q.ortho_scale=max(W,H)*S;o=D.objects.new('c',q);s.collection.objects.link(o);o.location=c+d*20;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.camera=o;s.render.resolution_x=int(W*px);s.render.resolution_y=int(H*px);s.cycles.samples=10;s.render.filepath=out;bpy.ops.render.render(write_still=True);return Image.open(out).convert('RGB')
MODE=sys.argv[2]
from ray import S as T_,ZV
K=2.0
R1=Image.open('ref/torso.jpg').convert('RGB')
def cam2(d,c,W,H,sc,out,px=2.0):
    global S;o=S;S=sc;a=cam(d,c,W,H,px,out);S=o;return a
for d,cd,box in(((0,-1,0),None,(58,165,368,645)),((1,0,0),529,(399,165,659,645)),((0,1,0),None,(675,165,985,645)),((.55,-1,.10),529,(995,165,1305,645))):
    W=box[2]-box[0];c=V((0,-.05+((cd or 544)-544)*T_,ZV(405)));r=R1.crop(box).resize((int(W*K),int(480*K)),3);a=cam2(d,c,W,480,T_,'/tmp/h.png');ims+=[r,a]
o=Image.new('RGB',(sum(i.width for i in ims[:4]),ims[0].height*2))
for row in(0,1):
    x=0
    for i in ims[row*4:row*4+4]:o.paste(i,(x,row*ims[0].height));x+=i.width
o.save(sys.argv[1]);print(time.time()-t0)
