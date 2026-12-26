import sys
from zrun import *
import pickle;P=pickle.load(open(CA,'rb'));A=[V(v) for v in P[1]['axe'][0]];o=V((.70,.76,4.11+.59))-J['pack'];R=M.Rotation(math.pi/2,3,'Z');A=[o+R@v for v in A];lo=9;hi=0
sh=[]
for i in range(24):
    W,p=pose(2*i/24);r_,t=world(W,p)['pack'];z=[(r_@v+t).z for v in A];lo=min(lo,min(z));hi=max(hi,max(z))
print('斧の下',round(lo,2),'上',round(hi,2))
