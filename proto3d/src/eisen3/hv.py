import sys,os;out=sys.argv[1];sys.argv=['x','none','/dev/null']
OUT=out;exec(open('pv.py').read().split("if name=='head'")[0]);out=OUT
from model import *
build('rest');studio()
W,H=560,1000;o=Image.new('RGB',(W*4,H))
for i,(d,t) in enumerate((((0,-1,0),(0,0,3.75)),((.62,-1,.1),(0,0,3.75)),((-1,0,0),(0,-.3,3.75)),((0,1,0),(0,0,3.75)))):o.paste(cam(d,t,8.3*H/max(W,H),W,H),(i*W,0))
o.save(out);h=[v.co.z for p in PARTS if p['bone']=='head' and p.data.materials[0].name!='inner' for v in p.data.vertices];print('top',max(h)/FS)
