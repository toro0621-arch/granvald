"""銃身が画面で水平になる向きを探して sfix.json に書く（撃つカメラで）"""
import sys;sys.argv=['x','schutze','/tmp/sl.json'];src=open('/home/claude/z/ub/ub.py').read();exec(src[:src.index('O_={};h3=')])
F_='/home/claude/z/ub/sfix.json';out=json.load(open(F_))
def ang(n,p):
    MISS.clear();f=dict(NS['FIG'][n],p=p);W,pos,X=solve(p);_,pr=camera(f,world(W,pos),pos,X);a,b=pr['tip'],pr['base'];return math.degrees(math.atan2(-(a[1]-b[1]),abs(a[0]-b[0])*.8))
for n,key,k,tg in(('aim','aim','gd',0),('rec','rec_','gd',6),('sa','sa_','gd',0),('sr','sr_','gd',7),('pa','pist','wR',0),('pr','pr_','wR',16)):
    p=dict(NS['FIG'][n]['p']);lo,hi=-.5,.6
    for _ in range(30):
        m=(lo+hi)/2;p[k]=T(p[k][0],1,m)
        if ang(n,p)>tg:hi=m
        else:lo=m
    out.setdefault(key,{})[k]=list(p[k]);print(n,round(m,3))
json.dump(out,open(F_,'w'))
