"""頭だけ作って、設定画と同じ縮尺で並べる：htest.py 出力 [body]"""
import sys,time;t0=time.time()
from model import *
import model,shot
from head3 import S,EY,EZ
if 'body' in sys.argv:build();[setattr(o,'hide_render',True) for o in PARTS if o['bone'] in('hgun','hsword','rifle','mg','shield','sword')]
else:head();neck()
shot.studio();print('parts',len(PARTS),time.time()-t0)
D.materials['glow'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2
from PIL import Image
R=Image.open('ref/head.jpg').convert('RGB');s=C.scene;s.render.film_transparent=False;ims=[]
def cam(d,c,W,H,px,out):
    d=V(d).normalized();q=D.cameras.new('c');q.type='ORTHO';q.ortho_scale=max(W,H)*S;o=D.objects.new('c',q);s.collection.objects.link(o);o.location=c+d*20;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.camera=o;s.render.resolution_x=int(W*px);s.render.resolution_y=int(H*px);s.cycles.samples=10;s.render.filepath=out;bpy.ops.render.render(write_still=True);return Image.open(out).convert('RGB')
K=2.4;vc=395
for d,cx,cd,box in(((0,-1,0),0,0,(73,145,313,645)),((1,0,0),None,535,(355,145,715,645)),((0,1,0),0,0,(711,145,951,645)),((.47,-1,.10),None,490,(1010,145,1320,645))):
    W=box[2]-box[0];H=500;c=V((0,EY+((cd or 525)-525)*S,EZ-(vc-383)*S));r=R.crop(box).resize((int(W*K),int(H*K)),3);a=cam(d,c,W,H,K,'/tmp/h.png');ims+=[r,a]
o=Image.new('RGB',(sum(i.width for i in ims[:4]),ims[0].height*2))
for row in(0,1):
    x=0
    for i in ims[row*4:row*4+4]:o.paste(i,(x,row*ims[0].height));x+=i.width
o.save(sys.argv[1]);print(time.time()-t0)
