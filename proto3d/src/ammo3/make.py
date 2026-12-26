from lib import *
import math,sys
O='/home/claude/granvald/proto3d/pages/e1map/battle2/'
with Shop() as s:
    # 回る弾頭 12コマ（6本の溝なので60度で1周）900×220 ／ 空薬莢 16コマ 280×280
    A=Image.new('RGBA',(1800,6*220+4*0+560),(0,0,0,0))
    for i in range(12):
        im=s.shot(w=900,h=220,on=['bullet'],p={'bullet':{'rot':[math.radians(60*i/12),0,0]}},eye=[-3.6,0,46],at=[-3.6,0,0],fov=2*math.degrees(math.atan(6.6*220/900/2/46)));A.paste(im,(i%2*900,i//2*220))
    for i in range(16):
        a=2*math.pi*i/16;im=s.shot(w=225,h=280,on=['shell'],p={'shell':{'rot':[a*2,.55+.25*math.sin(a),a],'ord':'ZYX'}},eye=[0,0,60],at=[0,0,0],fov=13.5);A.paste(im,(i%8*225,1320+i//8*280))
    A.save(O+'c_ammo.webp','WEBP',quality=88,method=5,alpha_quality=90)
    L=[];ease=lambda q:q*q
    for f in range(14):
        up=min(1,f/3);up=1-(1-up)**2;q=0 if f<4 else min(1,(f-3)/6);q=q**1.7;x=5.2-.6*up-12.95*q;y=-1.25*(1-up)*1-.25*(1-q);z=.13*(1-up)+.03*(1-q)
        b=max(x+6.62,15.5-1.1*f) if f<4 else x+6.62;tw=0 if f<10 else min(1,(f-9)/3)*.39;c=1.2-2.4*q
        L.append(s.shot(w=1300,h=580,on=['breech','round'],p={'round':{'pos':[x,y,0],'rot':[0,0,-z]},'bolt':{'pos':[b,0,0],'rot':[tw,0,0]}},eye=[16+c,8.2,21.5],at=[c,-.2,0],fov=21,bg='#0d0f12',fog=[24,56],ex=1.1,ss=1.6).convert('RGB'))
    B=Image.new('RGB',(3900,2900))
    for i,m in enumerate(L):B.paste(m,(i%3*1300,i//3*580))
    B.save(O+'c_load.webp','WEBP',quality=80,method=5)
p=Image.new('RGB',(2600,2320),'#68708a');p.paste(B.resize((1950,1450)),(0,0));p.paste(A.resize((1530,1598)).crop((0,0,1530,850)),(0,1450),A.resize((1530,1598)).crop((0,0,1530,850)));p.paste(A.crop((0,1320,1800,1880)).resize((1060,330)),(1530,1500),A.crop((0,1320,1800,1880)).resize((1060,330)));p.save('/tmp/mk.jpg',quality=88)
