from lib import *
import math,sys
O='/home/claude/granvald/proto3d/pages/e1map/battle2/'
with Shop() as s:
    # 回る弾頭 12コマ（6本の溝なので60度で1周）900×220 ／ 空薬莢 16コマ 280×280
    A=Image.new('RGBA',(1800,6*220+4*0+560),(0,0,0,0))
    for i in range(12):
        im=s.shot(w=900,h=220,on=['bullet'],p={'bullet':{'rot':[math.radians(60*i/12),0,0]}},eye=[-3.6,0,46],at=[-3.6,0,0],fov=2*math.degrees(math.atan(6.6*220/900/2/46)));A.paste(im,(i%2*900,i//2*220))
    for i in range(16):
        a=2*math.pi*i/16;im=s.shot(w=225,h=280,on=['shell'],p={'shell':{'rot':[a*2,.55+.25*math.sin(a),a],'ord':'ZYX'}},eye=[0,0,60],at=[0,0,0],fov=13.5,ink=2.6);A.paste(im,(i%8*225,1320+i//8*280))
    A.save(O+'c_ammo.webp','WEBP',quality=88,method=5,alpha_quality=90)
    L=[];ease=lambda q:q*q
    for f in range(14):
        up=min(1,f/3);up=1-(1-up)**2;q=0 if f<4 else min(1,(f-3)/6);q=q**1.7;x=5.2-.6*up-12.95*q;y=-1.25*(1-up)*1-.25*(1-q);z=.13*(1-up)+.03*(1-q)
        b=max(x+6.62,15.5-1.1*f) if f<4 else x+6.62;tw=0 if f<10 else min(1,(f-9)/3)*.39;c=1.2-2.4*q
        L.append(s.shot(w=1300,h=580,on=['breech','round'],p={'round':{'pos':[x,y,0],'rot':[0,0,-z]},'bolt':{'pos':[b,0,0],'rot':[tw,0,0]}},eye=[16+c,8.2,21.5],at=[c,-.2,0],fov=21,ss=2,ink=2.4).convert('RGB'))
    B=Image.new('RGB',(3900,2900))
    for i,m in enumerate(L):B.paste(m,(i%3*1300,i//3*580))
    B.save(O+'c_load.webp','WEBP',quality=80,method=5)
with Shop() as s:      # マシンガンの空薬莢 24コマ（別スレの形 case.glb を、同じ塗りで撮る）
    G=Image.new('RGBA',(1200,450),(0,0,0,0))
    for i in range(24):
        a=2*math.pi*i/24;im=s.shot(w=150,h=150,on=['mg'],p={'mg':{'rot':[a,.55*math.sin(a),a]}},eye=[0,0,60],at=[0,0,0],fov=2*math.degrees(math.atan(7.47*300/254/2/60)),ink=3.4,crease=.6);G.paste(im,(i%8*150,i//8*150))
    G.save(O+'case.webp','WEBP',quality=88,method=5,alpha_quality=90)
p=Image.new('RGB',(2600,2000),'#8fa0b0');p.paste(B.resize((1300,967)),(0,0));p.paste(A.crop((0,0,1800,880)).resize((1300,636)),(1300,0),A.crop((0,0,1800,880)).resize((1300,636)));q=A.crop((0,1320,1800,1880));p.paste(q,(0,1000),q);p.paste(G,(1330,700),G);p.save('/tmp/mk.jpg',quality=90)
