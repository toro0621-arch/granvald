"""走りのコマを並べて見る: sheet.py 出力 向き コマ数 大きさ"""
import sys;a=sys.argv[:];sys.argv=['x']
from run import *;import shot;from PIL import Image
shot.studio();C.scene.render.use_persistent_data=True
E={};
for o in PARTS:o.data.transform(M.Translation(-J[o['bone']]))
n=int(a[3]);w=int(a[4]);v,t,sc=shot.VW[a[2]];shot.VW['zz']=(v,(0,0,2.9),7.2);ims=[]
for i in range(n):
    W,pos=pose(2*i/n);X=world(W,pos)
    for o in PARTS:R,p=X[o['bone']];o.matrix_world=M.Translation(p)@R.to_4x4()
    shot.shot('/tmp/_r.png','zz',w,6);ims.append(Image.open('/tmp/_r.png').convert('RGB'))
c=int(a[5]) if len(a)>5 else n;im=Image.new('RGB',(w*c,w*((n+c-1)//c)))
for i,q in enumerate(ims):im.paste(q,(i%c*w,i//c*w))
im.save(a[1])
