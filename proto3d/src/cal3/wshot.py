import sys;a=sys.argv[:];sys.argv=['x']
import shot;from model import *;import arms;from PIL import Image
sword();shield();shot.studio()
def cam(v,w=760):shot.shot('/tmp/_l.png',v,w,12);return Image.open('/tmp/_l.png').convert('RGB')
I=[cam('sf'),cam('sbk')]
for q in PARTS:
    if q['bone']!='sword':q.hide_render=True
I.append(cam('sbk'));I.append(cam('sw'))
o=Image.new('RGB',(760*4,760));[o.paste(q,(i*760,0)) for i,q in enumerate(I)];o.save(a[1])
