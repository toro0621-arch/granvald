"""設定画と同じ範囲・同じ縮尺で脚だけ並べる: cmpleg.py 出力"""
import sys;a=sys.argv[:];sys.argv=['x']
from model import *
import shot;from PIL import Image,ImageDraw
build()
for o in PARTS:
    if o['bone'] in('rifle','mg','sword','shield','hand_R','hand_L','fore_R','fore_L','arm_R','arm_L') or (len(a)>2 and o['bone'] in a[2].split(',')):o.hide_render=True
shot.studio()
K=760
def cam(c,d,sc):shot.VW['zz']=(d,c,sc);shot.shot('/tmp/_l.png','zz',K,14);return Image.open('/tmp/_l.png').convert('RGB')
R1=Image.open('/mnt/user-data/uploads/72457c7e-image.jpg').convert('RGB');R2=Image.open('/mnt/user-data/uploads/0967a049-image.jpg').convert('RGB')
def rf(R,b):return R.crop(b).resize((K,K),3)
# 正面（右脚＝絵の左）：x150-300 y410-560 ／ 横：x490-640 y400-550
fb_=(150,410,300,560);sb_=(490,395,640,545);S=1.5
fc=((225-271.3)/100,0,(692-485)/100);sc=(0,(535-565)/100,(693-470)/100)
rows=[[rf(R1,fb_),rf(R2,fb_),cam(fc,(0,-1,0),S)],[rf(R1,sb_),rf(R2,sb_),cam(sc,(-1,0,0),S)]]
im=Image.new('RGB',(K*3,K*2))
for j,r in enumerate(rows):
    for i,q in enumerate(r):im.paste(q,(i*K,j*K))
dr=ImageDraw.Draw(im)
for k in range(0,K*3,K//5):dr.line([(k,0),(k,K*2)],fill=(255,0,120) if k%K==0 else (120,170,255))
for k in range(0,K*2,K//5):dr.line([(0,k),(K*3,k)],fill=(120,170,255))
im.save(a[1])
