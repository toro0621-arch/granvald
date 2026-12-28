import sys,os;OUT=sys.argv[1];sys.argv=['x','none','/dev/null']
exec(open('/tmp/pve.py').read().split("if name=='head'")[0])
from model import *
build(os.environ.get('CL','1')=='1')
if os.environ.get('CL','1')=='1':
    for p in list(PARTS):
        if p['bone']=='buckle':p.hide_render=True
studio()
L=[((.75,1,.15),(.2,0,4.6),3.4),((.9,.3,.05),(.5,.2,4.7),3),((.3,1,.5),(.2,0,4.8),3)]
W,H=700,900;o=Image.new('RGB',(W*3,H))
for i,(d,t,s) in enumerate(L):o.paste(cam(d,t,s,W,H),(i%3*W,i//3*H))
o.save(OUT)
