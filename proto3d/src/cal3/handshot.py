"""真っすぐの脚だけを、脚部詳細設計と同じ縮尺で並べる：legshot.py 出力 [倍率]"""
import sys;a=sys.argv[:];sys.argv=['x']
import shot;from model import *;import hand as Hn;from PIL import Image
for i,(sh,x) in enumerate((('open',0),('gun',1),('sword',2))):Hn.hand((x,0,0),(-1,0,0),(0,0,1),(0,-1,0),sh);Hn.cuff((x,.02,0),(0,0,1),(0,-1,0))
shot.studio()
def cam(c,d,sc):shot.VW['zz']=(d,c,sc);shot.shot('/tmp/_l.png','zz',620,14);return Image.open('/tmp/_l.png').convert('RGB')
o=Image.new('RGB',(620*4,620*3))
for j in range(3):
    for i,d in enumerate(((0,-1,0),(0,1,0),(-1,0,0),(-.8,-1,.35))):
        for q in PARTS:q.hide_render=not(j-.5<(q.data.vertices[0].co.x)<j+.5)
        o.paste(cam((j,0,.24),d,.86),(i*620,j*620))
o.save(a[1])
