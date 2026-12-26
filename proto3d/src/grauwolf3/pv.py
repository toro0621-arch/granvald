"""部位だけの点検（資料と同じ向きで並べる）"""
import sys,os;name=sys.argv[1];sys.argv=['x'];os.environ['PART']='1'
from shot import *
import shot;from PIL import Image
def go(sheet,views,box,cz,s,k0,out,H=1000):
    """views=[(向き, 図の中心x, 寸法の中心)…] box=(y0,y1,w) 元画像px k0=資料の倍率"""
    y0,y1,w=box;studio();R=Image.open('ref/'+sheet+'.jpg').convert('RGB');k=H/(y1-y0);W=int(w*k);o=Image.new('RGB',(W*2*len(views),H));x=0
    for d,cx,t in views:
        shot.VW['z']=(d,V(t)+V((0,0,(cz-(y0+y1)/2)*s*k0)),(y1-y0)*s*k0);shot.shot('/tmp/_p.png','z',H,8);a=Image.open('/tmp/_p.png').convert('RGB');c=(a.width-W)//2;o.paste(R.crop((cx-w//2,y0,cx+w//2,y1)).resize((W,H),3),(x,0));o.paste(a.crop((c,0,c+W,H)),(x+W,0));x+=2*W
    o.save('v/'+out+'.png');print(o.size)
if name=='body':
    import body as B;B.build();C_=(0,0,B.ZB);go('body',[((0,-1,0),177,C_),((0,1,0),499,C_),((-1,0,0),849-4,C_),((-.62,-1,.12),1155,C_)],(95,670,320),320,B.S,3,'body',900)
if name=='leg':
    import legs as L;L.local();C_=(0,0,0);go('leg',[((0,-1,0),186,C_),((0,1,0),500,C_),((1,0,0),831,C_),((.62,-1,.12),1160,C_)],(45,700,240),L.CY/3+40,L.S,3,'leg',1000)
if name=='gun':
    import arms as A;A.gun_local();C_=(0,0,0);go('gun',[((0,-1,0),197,C_),((0,1,0),492,C_),((-1,0,0),810,C_),((-.62,-1,.12),1130,C_)],(80,665,290),A.GY/3+70,A.SG,3,'gun',900)
