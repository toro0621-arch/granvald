"""部位だけの点検：pv.py 名前 … 資料と同じ向きで並べる"""
import sys;name=sys.argv[1];sys.argv=['x']
from shot import *
import shot;from PIL import Image
P={}
if name=='leg':
    import legs
    n=legs.thigh();
    for p in PARTS[n:]:p.data.transform(M.Translation(V((0,(834-847)*legs.S,(362-180)*legs.S))))
    legs.shin();n=legs.foot()
    for p in PARTS[n:]:p.data.transform(M.Translation(V((0,(878-847)*legs.S,(362-607)*legs.S))))
    s,sh=legs.S,'leg';cz,X0=362,847;views=[((0,-1,0),227),((0,1,0),531),((1,0,0),819),((-.62,-1,.05),1145)];box=(150,130,700,250)
if name=='head':
    import head;head.build_local();s,sh=head.S,'head_body';cz,X0=290,535;views=[((0,-1,0),227),((1,0,0),532),((0,1,0),834),((.62,-1,.08),1139)];box=(110,110,340,205)
if name=='torso':
    import torso;torso.build_local();s,sh=torso.S,'head_body';cz,X0=593,549;views=[((0,-1,0),228),((1,0,0),546),((0,1,0),832),((-.62,-1,.12),1139)];box=(110,425,712,235)
if name=='arm':
    import arms;arms.build_local();s,sh=arms.S,'arm';cz,X0=427,837;views=[((0,-1,0),232),((0,1,0),520),((-1,0,0),833),((-.75,-1,.15),1140)];box=(110,125,680,215)
_,y0,y1,w=box;studio();R=Image.open('/home/claude/z/ref/'+sh+'.jpg').convert('RGB');k=1000/(y1-y0) if name!='leg' else 1300/(y1-y0);H=int((y1-y0)*k);W=int(w*k)
o=Image.new('RGB',(W*8,H));x=0
for d,cx in views:
    t=V((0,0,(cz-(y0+y1)/2)*s))
    if abs(d[0])==1:t.y=(cx-X0)*s if d[0]>0 else -(cx-X0)*s*-1
    shot.VW['z']=(d,t,(y1-y0)*s);shot.shot('/tmp/_p.png','z',H,8);a=Image.open('/tmp/_p.png').convert('RGB');c=(a.width-W)//2
    if d==(-1,0,0):a=a.transpose(0)
    o.paste(R.crop((cx-w//2,y0,cx+w//2,y1)).resize((W,H),3),(x,0));o.paste(a.crop((c,0,c+W,H)),(x+W,0));x+=2*W
o.save(f'pv_{name}.png');print(o.size)
