import sys,random;sys.argv=['x','eisen','/tmp/pl.json'];src=open('/home/claude/z/ub/ub.py').read();exec(src[:src.index('O_={};h3=')])
p0=NS['FIG']['r08']['p'];T0=V((-3.7,.9));random.seed(1)
def ev(p):
    MISS.clear();W,pos,X=solve(p);o=world(W,pos);R_,P=o['hand_R'];q=X['pos']['sword'];S=P+R_@V((q[0],-q[2],q[1]));H=o['sword'][0];t=S+H@V((0,0,BBOT));d=H@V((0,0,1));e=H@SED
    return (V((t.x/U_,t.y/U_))-T0).length*20+max(0,X['wr']-26)*.35+max(0,abs(X['tw'])-50)*.05+max(v[1] for v in MISS)*60+math.degrees(d.angle(V((-.02,.02,1))))*.8+max(0,X.get('ebR',40)-80)*.1,(t,d,e,X['wr'],X['tw'],X['ebR'],[v for v in MISS if v[1]>.01])
b=(1e9,p0)
for i in range(6000):
    q=dict(b[1]);k=1 if i<2500 else .2
    for n,s in dict(hR=.4,eR=.3,wR=.1).items():q[n]=tuple(v+random.gauss(0,s*k) for v in q[n])
    c=ev(q)[0]
    if c<b[0]:b=(c,q)
c,x=ev(b[1]);t,d,e=x[:3];print('点',round(c,2),{k:tuple(round(v,3) for v in b[1][k]) for k in('hR','eR','wR')},x[3:]);print('PLN=T(%.3f,%.3f,0,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f)'%(-t.x/U_,-t.y/U_,d.x,d.y,d.z,e.x,e.y,e.z),t.z)
