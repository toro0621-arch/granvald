"""全身の設定画と、同じ縮尺で並べる・重ねる：prop.py 出力"""
import sys;a=sys.argv[:];sys.argv=['x']
import shot;from model import *;from PIL import Image,ImageDraw
import numpy as np
build()
for o in PARTS:
    if o['bone'] in('hgun','hsword'):o.hide_render=True
shot.studio();R=Image.open('/mnt/user-data/uploads/0967a049-image.jpg').convert('RGB');k=2;H=660
def cam(c,d):shot.VW['zz']=(d,c,H/100);shot.shot('/tmp/_l.png','zz',H*k,8);return Image.open('/tmp/_l.png').convert('RGB')
z=(692-(50+H/2))/100;rows=[]
for x0,x1,cx,d,sg in((100,430,271.3,(0,-1,0),1),(440,660,535,(-1,0,0),1),(640,960,796,(0,1,0),1)):
    xc=(x0+x1)/2;off=(xc-cx)/100;c=(off,0,z) if d[1]==-1 else((0,-off,z) if d[0] else(-off,0,z))
    w=(x1-x0)*k;m=cam(c,d).crop((H*k//2-w//2,0,H*k//2+w//2,H*k));r=R.crop((x0,50,x1,50+H)).resize((w,H*k),3);rows+=[r,m,Image.blend(r,m,.5)]
W=sum(i.width for i in rows);o=Image.new('RGB',(W,H*k));x=0
for i in rows:o.paste(i,(x,0));x+=i.width
dr=ImageDraw.Draw(o)
for y in range(50,50+H,50):dr.line([(0,(y-50)*k),(W,(y-50)*k)],fill=(255,0,90) if y%100==0 else (90,150,230));dr.text((2,(y-50)*k),str(y),fill=(255,0,0))
o.save(a[1])
