import sys
import model
from model import *
if len(sys.argv)>3:exec(open(sys.argv[3]).read())
n0=len(PARTS);model.head()
for o in PARTS[n0:]:
    hr=o.data.materials[0].name=='white'
    for v in o.data.vertices:
        v.co.x*=.93
        if hr and v.co.z>5.78:v.co.z=5.78+(v.co.z-5.78)*.68
import shot
shot.studio()
VW=shot.VW;VW.update(a=((0,-1,.02),(0,-.2,5.38),1.05),b=((.62,-1,.05),(0,-.2,5.38),1.05),c=((-1,-.35,.05),(0,-.2,5.38),1.05),d=((-.75,-1,-.12),(0,-.2,5.38),1.05),e=((.5,-1,.65),(0,-.2,5.38),1.05))
from PIL import Image
I=[]
for v in sys.argv[2].split(','):shot.shot('/tmp/_h.png',v,520,16);I.append(Image.open('/tmp/_h.png').convert('RGB'))
S=Image.new('RGB',(520*len(I),520));[S.paste(q,(520*i,0)) for i,q in enumerate(I)];S.save(sys.argv[1])
