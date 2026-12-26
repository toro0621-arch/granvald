"""走りのコマを並べて見る: sheet.py 出力 向き コマ数 大きさ"""
import sys;a=sys.argv[:];sys.argv=['x']
from run import *;import shot;from PIL import Image
shot.studio();C.scene.render.use_persistent_data=True
E={};
for o in PARTS:o.data.transform(M.Translation(-J[o['bone']]))
LST=[(q,vn) for q in a[3].split(',') for vn in a[2].split(',')] if not a[3].isdigit() else [(i,a[2]) for i in range(int(a[3]))]
n=len(LST);w=int(a[4]);ims=[]
for i,vn in LST:
    v,t,sc=shot.VW[vn];W,pos=stance(POSE[i]) if isinstance(i,str) else pose(2*i/n);shot.VW['zz']=(v,world(W,pos)[a[6] if len(a)>6 and a[6]!='z' else 'hand_R'][1]-V((0,0,.2)),1.5) if len(a)>6 else (v,(0,0,2.9),7.2);X=world(W,pos);sh={'rifle':'hgun','mg':'hgun','sword':'hsword'}[i if isinstance(i,str) else 'rifle']
    for o in PARTS:
        if o['bone'] in('hopen','hgun','hsword'):o.hide_render=o['bone']!=sh
        if o['bone']=='smount':o.hide_render=not isinstance(i,str)
    for o in PARTS:R,p=X[o['bone']];o.matrix_world=M.Translation(p)@R.to_4x4()
    shot.shot('/tmp/_r.png','zz',w,6);ims.append(Image.open('/tmp/_r.png').convert('RGB'))
c=int(a[5]) if len(a)>5 else n;im=Image.new('RGB',(w*c,w*((n+c-1)//c)))
for i,q in enumerate(ims):im.paste(q,(i%c*w,i//c*w))
im.save(a[1])
