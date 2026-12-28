import sys,os;OUT=sys.argv[1];sys.argv=['x','none','/dev/null']
exec(open('pv.py').read().split("if name=='head'")[0])
from model import *
st=os.environ.get('ST','rest');build(st);studio()
R_=(-1.4,0,4.4);L_=(1.35,0,4.35)
L=[((-1,-.1,.05),R_,2.2),((-.4,1,.1),R_,2.2),((-.9,.4,-.3),R_,2.2),((.6,-1,.1),R_,2.2),((-.6,-1,.05),L_,2.4),((.1,1,.1),L_,2.4),((-1,.3,.1),L_,2.4),((.8,.9,.3),L_,2.4)] if st=='rest' else [((-1,-.4,.1),(-1,0,4.9),3),((-.4,1,.1),(-1,.3,4.9),3),((-.2,-1,.2),(0,-1,4.7),3),((1,-.3,.1),(0,-1,4.6),3)]
W=H=600;o=Image.new('RGB',(W*4,H*(len(L)//4)))
for i,(d,t,s) in enumerate(L):o.paste(cam(d,t,s,W,H),(i%4*W,i//4*H))
o.save(OUT)
