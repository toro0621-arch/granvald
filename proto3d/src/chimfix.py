"""煙突のてっぺんの正確な位置を、家の形・向き・大きさから計算して、ids の chim に入れる（mappack.py の前に）。python3 chimfix.py 1 3 5 7 8"""
import json,math,sys
S=6.2;K=S*.5**.5;NY=28; wpos=lambda i,j:(((i-j)+1)*K,(i+j-16)*K)
A=dict(w=3.5,d=2.4,hw=1.6,hr=1.6);B=dict(w=3.3,d=2.4,hw=1.8,hr=1.7);C=dict(w=3.6,d=2.5,hw=1.9,hr=1.7)
def top(cx,cy,z,ang,sc,k): a=math.radians(ang); lx,ly=k['w']*.28*sc,k['d']*.18*sc; return [round(cx+lx*math.cos(a)-ly*math.sin(a),2),round(cy+lx*math.sin(a)+ly*math.cos(a),2),round(z+(.4+k['hw']+k['hr']*.95+.78)*sc,2)]
H={}
H[1]=[((6,9),45,(3.5,2.4,1.6,1.6)),((9,10),45,(3.4,2.3,1.55,1.5)),((4,11),-45,(3.1,2.4,1.8,1.7)),((15,11),45,(3.5,2.4,1.6,1.5)),((6,13),45,(3.4,2.5,1.9,1.7)),((9,14),45,(3.6,2.5,2.0,1.8)),((5,16),45,(3.4,2.3,1.6,1.5)),((12,15),-45,(3.4,2.4,1.6,1.6))]
k3=[(3.5,2.4,1.6,1.6),(3.3,2.4,1.8,1.7),(3.6,2.5,1.9,1.7),(3.4,2.3,1.6,1.5),(3.4,2.4,1.6,1.6),(3.5,2.4,1.7,1.6),(3.3,2.4,1.6,1.5)]
H[3]=[(p,45+(0 if k%3 else -90),k3[k]) for k,p in enumerate([(9,17),(12,17),(14,18),(10,19),(13,20),(9,21),(12,22)])]
tr=[(3.5,2.4,1.6,1.6),(3.3,2.4,1.8,1.7),(3.6,2.5,1.9,1.7)]
H[5]=[(p,45+(0 if k%3 else -90),tr[k%3]) for k,p in enumerate([(7,7),(9,8),(8,10),(14,7),(17,7),(16,9),(18,10),(7,15),(9,14)])]
H[7]=[(p,45+(0 if k%2 else -90),tr[k%3]) for k,p in enumerate([(-2.2,18.3),(-5,21),(24,20),(26,22),(28,20.5),(25,-3),(-6,3)])]
k8=[(3.5,2.4,2.2,1.6),(3.3,2.4,2.6,1.7),(3.6,2.5,2.4,1.7),(3.0,2.3,3.0,1.8),(4.2,2.6,2.0,1.6)]
H[8]=[(p,45+(0 if k%2 else -90),k8[k%5]) for k,p in enumerate([(5,5),(8,5),(5,8),(8,8),(15,5),(18,5),(16,8),(19,8)])]
for n in map(int,sys.argv[1:]):
    f=('m9' if n==1 else f'n{n}')+'_ids.json'; J=json.load(open(f)); hm=J['hm']; old=J.get('chim0',J.get('chim',[])); J['chim0']=old; out=[]
    for q,(p,ang,k) in enumerate(H[n]):
        if q%3==1: continue
        x,y=wpos(p[0],NY-1-p[1]); i,j=p[0],NY-1-p[1]; z=None
        if n==1: x,y=x-.06*K*1.0*(S*.5**.5/K),y+.06*S*.5**.5
        if 0<=i<24 and 0<=j<28: z=hm['v'][round((j+.5)*4)*hm['w']+round((i+.5)*4)]
        else:
            m=[c for c in old if abs(c[0]-.9-wpos(i,j)[0])<.1 and abs(c[1]-.5-wpos(i,j)[1])<.1]; z=m[0][2]-4.9 if m else 0
        out.append(top(x,y,z-.02,ang,1.34 if n==8 else 1.26,dict(zip(('w','d','hw','hr'),k))))
    J['chim']=out; json.dump(J,open(f,'w')); print(n,out[:3])
