from model import *
import math
build('aim')
P=PO.PIV;m=PO.MT['aim'];r=lambda q:[round(x,2) for x in q]
for k in('arm_R','fore_R','hand_R','arm_L','fore_L','hand_L'):print('##',k,'rest',r(P[k][0]),'aim',r(m[k]@V(P[k][0])))
g=m['gun']
for n,p in(('grip',(937,142,2)),('butt',(1290,190,0)),('muzzle',(60,110,0)),('trig',(860,170,0)),('stock',(1100,150,0)),('recv',(750,120,0))):print('##',n,r(g@WP.GP(*p)))
print('## len',(V(P['fore_R'][0])-V(P['arm_R'][0])).length,(V(P['hand_R'][0])-V(P['fore_R'][0])).length)
for s in 'RL':
    h=g@V(P['hand_%s2'%s][0]);e=m['fore_'+s]@V(P['fore_'+s][0]);w=m['fore_'+s]@V(P['hand_'+s][0]);u=(g.to_3x3()@V(AR.PV['U_%s2'%s])).normalized()
    print('##',s,'hand',r(h),'wrist',r(w),'gap',round((h-w).length,3),'曲がり',round(math.degrees((w-e).angle(u))))
