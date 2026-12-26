import sys;a=sys.argv[:];sys.argv=['x']
import shot;from model import *;import armp as L;from PIL import Image
L.arm(True);shot.studio();R=Image.open('/home/claude/ref/arm.jpg').convert('RGB');k=1.9;H=600;W=int(H*k)
def cam(c,d,s=H*L.S,w=None):shot.VW['zz']=(d,c,s);shot.shot('/tmp/_l.png','zz',w or W,12);return Image.open('/tmp/_l.png').convert('RGB')
z=(392-396)*L.S
ims=[(R.crop((145,96,335,696)),cam((0,0,z),(0,-1,0)),190,240-255),(R.crop((460,96,650,696)),cam((0,0,z),(0,1,0)),190,555-539),(R.crop((725,96,930,696)),cam((0,(827-825)*L.S,z),(1,0,0)),205,0),(R.crop((1000,96,1230,696)),cam((0,0,z),(.75,-1,0)),230,0)]
o=Image.new('RGB',(int(sum(i[2]*2 for i in ims)*k)+8,W));x=0
for r,m,w,off in ims:
    w=int(w*k);o.paste(r.resize((w,W),3),(x,0));c=W//2+int(off*k);o.paste(m.crop((c-w//2,0,c-w//2+w,W)),(x+w,0));x+=2*w
o.save(a[1])
Y=lambda y:(0,0,(392-y)*L.S)
D=[cam(Y(320),(-.6,-1,.15),.85,700),cam(Y(500),(-.8,-1,.1),.85,700),cam(Y(500),(-.7,1,.2),.95,700),cam(Y(620),(-.8,-1,-.4),.7,700)]
o=Image.new('RGB',(2800,700));[o.paste(q,(i*700,0)) for i,q in enumerate(D)];o.save(a[1].replace('.png','d.png'))
