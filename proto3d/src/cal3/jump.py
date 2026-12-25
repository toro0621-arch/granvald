import sys;sys.argv=['x']
from run import *
def scan(N=192):
    pv=None;out=[]
    for i in range(N+1):
        T=2*i/N;W,p=pose(T);X=world(W,p);c={n:(X[n][1].copy(),W[n].to_quaternion()) for n in PIV}
        if pv:
            for n in('thigh_R','shin_R','foot_R'):
                d=(c[n][0]-pv[n][0]).length*N/48;a=math.degrees(c[n][1].rotation_difference(pv[n][1]).angle);a=min(a,360-a)*N/48
                if d>.42 or a>26:out.append((round(T,3),n,round(d,2),round(a)))
        pv=c
    return out
for o in scan():print(o)
