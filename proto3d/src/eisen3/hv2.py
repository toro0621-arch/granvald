import sys,os;OUT=sys.argv[1];sys.argv=['x','none','/dev/null']
exec(open('pv.py').read().split("if name=='head'")[0])
from model import *
st=os.environ.get('ST','rest');build(st);studio()
L=[((-.55,-1,.1),(0,0,3.4),8),((.6,-1,.1),(0,0,3.4),8),((-.7,1,.15),(0,0,3.4),8),((.75,1,.15),(0,0,3.4),8)]+([((1,-.5,.1),(.9,0,4.6),3.4),((-1,-.35,.05),(-.8,0,4.6),3.4)] if st=='rest' else [((-.2,-1,.2),(0,-.3,4.6),4),((-1,-.6,.1),(-.6,-.3,4.6),4)])
W,H=700,900;o=Image.new('RGB',(W*3,H*2))
for i,(d,t,s) in enumerate(L):o.paste(cam(d,t,s,W,H),(i%3*W,i//3*H))
o.save(OUT)
