"""銃口を画面の上で水平（ねらった角度）にする wR の上下を探す → glev.json"""
import sys,os;os.environ['NOLEV']='1';exec(open('/home/claude/z/zm/zpen.py').read().split("if __name__=='__main__'")[0])
def an(f,wz):
    p=dict(f['p']);p['wR']=(p['wR'][0],p['wR'][1],wz);MISS.clear();W,pos,rf,axe=solve(p);o=skel(W,pos);c,pr=camera(dict(f,p=p),o,rf,axe);t,b=pr['tip'],pr['base'];return math.degrees(math.atan2((t[1]-b[1])*1000,abs(t[0]-b[0])*800)),[(m[0],round(m[1],2),m[2]) for m in MISS]
G={}
for n,tg in dict(aim=0,rec=-6,Bj0=-5,Bj1=-2,Bj2=-4,Bj3=-1.5,Bh0=-2,Bh1=-13,Bh2=-7,Bn0=0,Bn1=-1.5,Bc0=1,Br0=-1,Br1=0,Br2=-1,Br3=0).items():
    lo,hi=-1.2,1.0
    for _ in range(40):
        m=(lo+hi)/2
        if an(FIG[n],m)[0]>tg:lo=m
        else:hi=m
    G[n]=round((lo+hi)/2,3);print(n,G[n],an(FIG[n],G[n]))
json.dump(G,open('glev.json','w'))
