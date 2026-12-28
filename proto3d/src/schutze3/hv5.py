import sys,os;OUT=sys.argv[1];w=sys.argv[2];sys.argv=['x','none','/dev/null'];os.chdir(w);sys.path.insert(0,w)
exec(open('/tmp/pve.py').read().split("if name=='head'")[0])
from model import *
if w.endswith('sz'):build(True)
else:build()
studio()
for p in PARTS:
    if p['bone'] in('gun','cape','buckle') and w.endswith('sz'):p.hide_render=True
c=(0,.35,3.4) if w.endswith('sz') else (0,.5,3.5);f=(0,-.6,3.4)
L=[((1,.1,.05),(0,0,3.2),2.8),((.7,1,.5),c,2.4),((-.5,1,.1),c,2.8),((0,1,.05),c,2.8),((-.6,-1,.5),f,2.4),((.5,-1,.1),f,2.8),((0,-1,.05),f,2.8),((-1,.6,-.2),c,2.6)]
W=H=560;o=Image.new('RGB',(W*4,H*2))
for i,(d,t,s) in enumerate(L):o.paste(cam(d,t,s,W,H),(i%4*W,i//4*H))
o.save(OUT)
