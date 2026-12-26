"""部位だけの点検（資料と同じ向きで並べる）。横の図は右が前"""
import sys,os;name=sys.argv[1];sys.argv=['x'];os.environ['PART']='1'
from shot import *
import shot;from PIL import Image
if name=='leg':
    import legs as L;n=L.thigh()
    for p in PARTS[n:]:p.data.transform(M.Translation(V((0,(844-828)*L.S,(387-207)*L.S))))
    L.shin();n=L.foot()
    for p in PARTS[n:]:p.data.transform(M.Translation(V((0,(844-807)*L.S,(387-622)*L.S))))
    s,sh=L.S,'leg';cz,X0=387,844;views=[((0,-1,0),228),((0,1,0),523),((-1,0,0),844),((-.75,-1,.12),1160)];box=(150,150,700,260)
if name=='body':
    import body as B;B.build_local();s,sh=B.S,'body';cz,X0=B.CY,B.CX;views=[((0,-1,0),218),((0,1,0),562),((-1,0,0),868),((-.75,-1,.12),1155)];box=(160,160,590,320)
if name in('armL','armR'):
    import arms as A;A.build_local(name[-1]);s,sh=A.S,'arm'
    if name=='armL':cz,X0=235,848;views=[((0,-1,0),232),((0,1,0),538),((1,0,0),838),((.75,-1,.12),1150)];box=(115,110,380,180)
    else:cz,X0=562,848;views=[((0,-1,0),205),((0,1,0),555),((-1,0,0),840),((-.75,-1,.12),1150)];box=(450,450,715,180)
_,y0,y1,w=box;studio();R=Image.open('/home/claude/z/hz/ref/'+sh+'.jpg').convert('RGB');k=1100/(y1-y0);H=int((y1-y0)*k);W=int(w*k);o=Image.new('RGB',(W*8,H));x=0
OFX=A.CXO[name[-1]] if name[:3]=='arm' else {}
for i,(d,cx) in enumerate(views):
    t=V((OFX.get(i,0) if OFX else 0,0,(cz-(y0+y1)/2)*s))
    if name=='leg' and i<2:t.x=(228-219)*s if i==0 else (532-523)*s
    if abs(d[0])==1 and name!='armL' and name!='armR':t.y=-(cx-X0)*s
    shot.VW['z']=(d,t,(y1-y0)*s);shot.shot('/tmp/_p.png','z',H,8);a=Image.open('/tmp/_p.png').convert('RGB');c=(a.width-W)//2;o.paste(R.crop((cx-w//2,y0,cx+w//2,y1)).resize((W,H),3),(x,0));o.paste(a.crop((c,0,c+W,H)),(x+W,0));x+=2*W
o.save(f'pv_{name}.png');print(o.size)
