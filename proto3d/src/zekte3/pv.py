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
    import body as B;B.build();C_=(0,0,B.ZB);cz=95+B.Y0/2.8;go('body',[((0,-1,0),20+471/2.8,C_),((0,1,0),20+1394/2.8,C_),((1,0,0),690+B.CX/2.9,C_),((.62,-1,.12),1168,C_)],(100,680,330),cz,B.S,2.8,'body',900)

if name=='bz':
    import body as B;B.build();studio()
    for n,d,t,sc in(('1',(.0,-1,0),(0,0,4.6),1.6),('2',(1,-.0,0),(0,0,4.6),1.9),('3',(.62,-1,.1),(0,0,4.6),1.9),('4',(-.5,1,.15),(0,.2,4.4),2.0),('5',(-.5,-1,-.1),(0,0,5.35),1.0),('6',(.6,1,.05),(0,0,3.2),2.2)):shot.VW['z']=(d,t,sc);shot.shot('v/bz'+n+'.png','z',760,10)
    o=Image.new('RGB',(760*3,1520))
    for i in range(6):o.paste(Image.open(f'v/bz{i+1}.png').convert('RGB'),(i%3*760,i//3*760))
    o.save('v/bz.png')
if name=='leg':
    import legs as L;L.local();C_=(0,0,0);go('leg',[((0,-1,0),90+280/3,C_),((0,1,0),90+1310/3,C_),((-1,0,0),660+L.CX/3,C_),((-.62,-1,.12),1168,C_)],(85,690,220),80+L.SOLE/3,L.S,3,'leg',1100)
