"""整備車両の戦闘のコマ。角度は、向き＝度（−90 が真左）、車体のゆれ＝ラジアン（pitch の正が前のめり）"""
import math
A=math.pi/4;S=math.sin;D2=math.pi/180
def cam(x,z,d,h,t=None,g=.926,roll=0,to=None):
    """x,z,d＝カメラの位置、h＝距離 d での画面の高さ。車の足もと（奥行き0）が画面の g の高さに来るように向きを決める"""
    vh=h/d
    if to:return dict(eye=[x,z,d],to=to,vh=vh,sh=0,roll=roll)
    a=math.atan2(z,d)-math.atan((g-.5)*vh);return dict(eye=[x,z,d],to=[x,z+math.tan(-a)*10,d-10],vh=vh,sh=0,roll=roll)
B=dict(eye=[0,2.6,26],to=[0,2.6,16],vh=15.5/26,sh=.25806)
F={};V={}
def f(n,w=(0,),**k):F[n]=k;V[n]=list(w)
bl=lambda a,r=.13:[a+q*r for q in(-1,-.5,0,.5,1)]
Y=-58;TY=-24
f('talkg',cam=B,yaw=Y,ty=TY)
# 走りこみ
C1=cam(-.2,1.5,14,12.4)
for i in range(8):
    t=2*math.pi*i/8;f(f'r{i}',bl(A*i,.32),cam=C1,yaw=-66,ty=0,up=.035*S(t)+.02*S(2*t+1),pitch=.010*S(t+1.1)-.012,roll=.012*S(t+2.2))
# ブレーキ：前が沈み、止まってもどる
for i,(u,p) in enumerate(((-.03,.016),(-.05,.040),(-.055,.050),(-.045,.034),(.0,-.016),(.015,-.022),(.0,.006),(0,0))):f(f'b{i}',cam=C1,yaw=-66,ty=[0,0,0,-2,-6,-11,-16,-20][i],up=u,pitch=p)
# 銃塔がこちらへ回る
C2=cam(.9,3.5,9.6,0,to=[-.75,5.25,0]);C2['vh']=.62;C2['roll']=.07
for i,(ty,gp) in enumerate(((-62,14),(-60,14),(-50,12),(-34,9),(-17,6),(-5,3),(1.5,1),(0,0))):f(f'tu{i}',cam=C2,yaw=-16,ty=ty+20,gp=gp-3)
f('front',cam=C2,yaw=-16,ty=20,gp=-3);f('frontr',cam=C2,yaw=-16,ty=20,gp=-2.4,rc=.13,pitch=-.006,up=.008)
# 横からの連射
C3=cam(-.6,1.7,14,10.6)
f('aim',cam=C3,yaw=-52,ty=-30,gp=1.5);f('rec',cam=C3,yaw=-52,ty=-30,gp=2.2,rc=.13,pitch=-.010,roll=-.012,up=.006);f('rec2',cam=C3,yaw=-52,ty=-30,gp=1.2,rc=.06,pitch=.004,roll=.005)
# 避ける：ハンドルを切って下がる → 前へもどる
f('ev',bl(-.4,.3),cam=B,yaw=Y+5,ty=TY-5,st=-.42,pitch=.040,roll=.035,up=-.03)
for i in range(4):
    f(f'rv{i}',bl(-A*i*1.5,.3),cam=B,yaw=Y+[1,3,5,4][i],ty=TY-[1,3,5,4][i],st=[-.2,-.4,-.4,-.25][i],pitch=[.035,.045,.03,.02][i],roll=[.015,.035,.03,.01][i],up=-.02)
    f(f'fw{i}',bl(A*i*1.5,.2),cam=B,yaw=Y+[3,2,1,0][i],ty=TY-[3,2,1,0][i],st=[.2,.15,.05,0][i],pitch=[-.02,-.024,-.012,-.004][i],up=[0,.01,0,.01][i])
f('ev2',cam=B,yaw=Y+3,ty=TY-3,st=-.1,pitch=-.03,up=0)
# よろけ：前が持ち上がり、ばねでゆれて止まる
YT=[0,.07,.17,.27,.38,.48,.58,.68,.80,.95,1.12,1.3]
for i,t in enumerate(YT):
    e=math.exp(-2.6*t);k=0 if i==0 else 1;f(f'y{i:02d}',(-.55*min(1,t/.6),),cam=B,yaw=Y+2.5*e*k,ty=TY+14*e*k*math.cos(5*t),gp=12*e*k*abs(math.cos(6*t)),ap=[0,-.055,-.075,-.045,0,0,0,0,0,0,0,0][i],pitch=[-.02,-.05,-.06,-.02,.055,.045,.0,-.03,-.012,.014,.0,0][i],roll=[.02,.075,.06,.0,-.045,-.03,.02,.025,.0,-.012,0,0][i],up=[0,.02,.03,0,-.06,-.03,.01,.01,0,0,0,0][i])
# 締め：銃口を上げて、前へもどす
C4=cam(.3,1.25,13,9.9)
for i,(ty,gp) in enumerate(((-34,2),(-33,6),(-30,13),(-24,20),(-19,24),(-17,25),(-17,24))):f(f'win{i}' if i else 'win',cam=C4,yaw=-40,ty=ty,gp=gp)
