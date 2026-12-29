# 正面から来る弾の絵 c_nose.webp：上の段＝クラーラの砲弾（正面からの角度 0,10,22,36,52,70度）、下の段＝ニーナの弾（同じ角度。360×300）
from lib import *
import math
O='/home/claude/granvald/proto3d/pages/e1map/battle2/'
A=Image.new('RGBA',(360*6,600),(0,0,0,0))
with Shop() as s:
    for r,(k,c,sc) in enumerate((('cs',-.4,1.),('bullet',-3.6,.72))):
        for i,a in enumerate((0,10,22,36,52,70)):
            a=math.radians(a);D=13*sc;im=s.shot(w=360,h=300,on=[k],eye=[c-D*math.cos(a),D*.0,D*math.sin(a)],at=[c,0,0],fov=2*math.degrees(math.atan(2.45/13)),ink=3,crease=1);A.paste(im,(i*360,r*300))
A.save(O+'c_nose.webp','WEBP',quality=88,method=5,alpha_quality=90)
b=Image.new('RGB',A.size,'#8fa0b0');b.paste(A,(0,0),A);b.save('/tmp/nose.png')
