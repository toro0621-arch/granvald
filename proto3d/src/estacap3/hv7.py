import sys,os;st,_o=sys.argv[1:3];sel=sys.argv[3] if len(sys.argv)>3 else 'es';sys.argv=['x','full','/dev/null'];os.environ['PART']='1'
exec(open('pv.py').read().split("if name=='leg'")[0])
from model import *
build(st);out=_o;m=PO.MT[st];e=[m['fore_'+s]@V(PO.PIV['fore_'+s][0]) for s in 'RL'];L=[]
if 'e' in sel:
    for p in PARTS:
        if p['bone']=='shield' and 'x' in sel:p.hide_render=True
    L+=[((0,-1,.1),e[0],1.2),((-.7,-.7,.1),e[0],1.2),((-1,0,.1),e[0],1.2),((-.7,.7,.1),e[0],1.2),((0,1,.1),e[0],1.2),((1,-.3,.1),e[0],1.2)]
if 's' in sel:
    for p in PARTS:
        if p['bone'] in('shield','fore_L','hand_L'):p.hide_render=True
    c=Q(50,-3,418);L+=[((1,0,.1),c,1.5),((.8,1,.2),c,1.5),((.5,-1,.3),c,1.5)]
if 'g' in sel:
    for p in PARTS:
        if p['bone'] in('shield','fore_L','hand_L'):p.hide_render=True
    c=Q(52,2,411);L+=[((1,0,.1),c,1.0),((.1,-1,.1),c,1.0),((.1,1,.1),c,1.0),((.3,-.6,1),c,1.0),((.4,.8,.7),c,1.0),((.6,-1,.2),c,1.3)]
sq(L,3,620)
