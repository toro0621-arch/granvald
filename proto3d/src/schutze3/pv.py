"""部位だけの点検：資料と同じ向きで並べる"""
import sys,os;name,out=sys.argv[1:3];sys.argv=['x'];os.environ['PART']='1'
from shot import *
from PIL import Image
def cam(d,t,sc,w,h,f=None):
    f=f or f'/tmp/_p{os.getpid()}.png'
    d=V(d).normalized();q=D.cameras.new('c');q.type='ORTHO';q.ortho_scale=sc*max(w,h)/h;o=D.objects.new('c',q);C.scene.collection.objects.link(o);o.location=V(t)+d*20;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s=C.scene;s.camera=o;s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=8;s.render.filepath=f;bpy.ops.render.render(write_still=True);return Image.open(f).convert('RGB')
def go(sheet,L,y0,y1,w,cz,sc,H=950):
    studio();R=Image.open('ref/'+sheet+'.jpg').convert('RGB');k=H/(y1-y0);W=int(w*k);o=Image.new('RGB',(W*2*len(L),H))
    for i,(d,cx,t) in enumerate(L):o.paste(R.crop((cx-w//2,y0,cx-w//2+w,y1)).resize((W,H),3),(2*i*W,0));o.paste(cam(d,V(t)+V((0,0,cz)),sc,W,H),(2*i*W+W,0))
    o.save(out);print(o.size)
def sq(L,n=3,s=800,hide=None):
    studio();o=Image.new('RGB',(s*n,s*((len(L)+n-1)//n)))
    for i,(d,t,sc) in enumerate(L):o.paste(cam(d,t,sc,s,s),(i%n*s,i//n*s))
    o.save(out)
z=lambda y:(702-y)*FS
FR,RT_,BA,LT=(0,-1,0),(-1,0,0),(0,1,0),(1,0,0)

import importlib
if name in('full','fullc'):
    from model import *
    build(name=='fullc');go('cloth' if name=='fullc' else 'full',[(FR,207,(0,0,0)),(RT_,545,(0,-25*FS,0)),(BA,850,(0,0,0)),(LT,1175,(0,-20*FS,0))],45,712,340,z(378.5),667*FS,900)
elif name[0]=='@':
    L=[l for l in open('views.txt').read().split('\n') if l.startswith(name[1:]+' ')][0].split(' ',1)[1]
    from model import *
    build('c' in name);sq(eval(L))
