"""真っすぐの脚だけを、脚部詳細設計と同じ縮尺で並べる：legshot.py 出力 [倍率]"""
import sys;a=sys.argv[:];sys.argv=['x']
import shot;from model import *;import leg as L;from PIL import Image
L.leg(True);shot.studio();R=Image.open('/mnt/user-data/uploads/4841730d-image.jpg').convert('RGB');k=float(a[2]) if len(a)>2 else 2.4
from mathutils import Vector
W=int(600*k);rows=[]
def cam(c,d):shot.VW['zz']=(d,c,600*L.S);shot.shot('/tmp/_l.png','zz',W,12);return Image.open('/tmp/_l.png').convert('RGB')
z=(681-401)*L.S
ims=[(R.crop((165,101,335,701)),cam((0,0,z),(0,-1,0)),170,250-245),(R.crop((435,101,595,701)),cam((0,0,z),(0,1,0)),160,515-519),(R.crop((705,101,950,701)),cam((0,-(827.5-795)*L.S,z),(-1,0,0)),245,0),(R.crop((1010,101,1220,701)),cam((0,-.12,z),(-.8,-1,0)),210,0)]
o=Image.new('RGB',(int(sum(i[2]*2 for i in ims)*k),W));x=0
for r,m,w,off in ims:
    w=int(w*k);o.paste(r.resize((w,W),3),(x,0));c=W//2+int(off*k);o.paste(m.crop((c-w//2,0,c-w//2+w,W)),(x+w,0));x+=2*w
o.save(a[1])
def det(c,d,sc):shot.VW['zz']=(d,c,sc);shot.shot('/tmp/_l.png','zz',800,14);return Image.open('/tmp/_l.png').convert('RGB')
Y=lambda x,y:(0,-(x-795)*L.S,(681-y)*L.S)
D=[det(Y(760,420),(-.5,1,.25),1.1),det(Y(830,430),(-.9,-1,.1),1.2),det(Y(800,600),(-.9,1,.2),1.3),det(Y(840,610),(-.7,-1,.3),1.5)]
o=Image.new('RGB',(1600,1600))
for i,q in enumerate(D):o.paste(q,(i%2*800,i//2*800))
o.save(a[1].replace('.png','d.png'))
