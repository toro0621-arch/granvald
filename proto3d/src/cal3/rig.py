"""関節の位置（立ち姿での座標）と親。武器のしまい場所と、手に持つ位置"""
import math
_t=math.radians(27);SN=(math.cos(_t),-math.sin(_t),0);SW=(math.sin(_t),math.cos(_t),0);SC=(1.44,-.44,3.30)      # 盾の向き（表・横）と中心
_p=lambda u,v,k:tuple(SC[i]+SW[i]*u+(v if i==2 else 0)+SN[i]*k for i in range(3))
_a=math.radians(9)
# (銃床の端／柄の端, 前の向き, 上の向き)
STOW={'rifle':((-.775,.585,5.80),(0,0,-1),(1,0,0)),'mg':((-1.34,.75,3.74),(math.cos(_a),0,-math.sin(_a)),(math.sin(_a),0,math.cos(_a))),'sword':(_p(0,2.06,.080),(0,0,-1),SN)}
PIV={'body':((0,-.05,3.95),'hip'),'hip':((0,-.08,3.3),None),'head':((0,-.10,4.95),'body'),'sword':(STOW['sword'][0],'shield'),'mg':(STOW['mg'][0],'hip'),'rifle':(STOW['rifle'][0],'body')}
for q,g in(('R',1),('L',-1)):
    for b,p,a in(('shoulder',(-.62,0,4.74),'body'),('arm',(-.80,.0,4.74),'body'),('fore',(-.945,.015,4.0),'arm_'),('hand',(-1.165,-.10,3.10),'fore_'),('thigh',(-.40,-.08,3.40),'hip'),('shin',(-.62,0,2.175),'thigh_'),('foot',(-.94,.05,.50),'shin_')):PIV[f'{b}_{q}']=((p[0]*g,p[1],p[2]),a+(q if a.endswith('_') else ''))
PIV['cskirt']=((0,-.525,3.72),'hip')
for q,g in(('R',1),('L',-1)):PIV['rskirt_'+q]=((-.28*g,.20,3.58),'hip');PIV['fskirt_'+q]=((-.33*g,-.5275,3.655),'hip');PIV['sskirt_'+q]=((-.468*g,-.16,3.735),'hip')
PIV['shield']=((1.075,-.12,2.86),'hand_L');PIV['smount']=((1.13,-.06,3.62),'fore_L')

for k in('hopen','hgun','hsword'):PIV[k]=(PIV['hand_R'][0],'hand_R')
