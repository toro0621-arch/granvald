"""走り：前のモデルの run_cal（gait3.py）の足運び・沈み・傾きを、新しい骨組みに合わせる。 python run.py 出力.json"""
import sys,json,re
from model import *
from rig import PIV
src=open('/home/claude/granvald/proto3d/src/gait3.py').read();ns={'math':math}
exec(src[src.index('def curve('):src.index('CF=dict')],ns);curve=ns['curve']
build();FV={q:[v.co-V(PIV['foot_'+q][0]) for o in PARTS if o['bone']=='foot_'+q for v in o.data.vertices] for q in 'RL'}
J={k:V(v[0]) for k,v in PIV.items()};U=.60   # 前のモデルの高さの単位 → 新しい単位
ST=3.5;OFF=.46;Y0=.58
spd=lambda u:1-.30*(math.exp(-((u-.15)/.12)**2)+math.exp(-((u-1.15)/.12)**2))
acc=[0.]
for i in range(400):acc.append(acc[-1]+spd((i+.5)/400))
def dist(T):
    k=math.floor(T);u=(T-k)*400;i=int(u);return k+(acc[i]+(acc[min(400,i+1)]-acc[i])*(u-i))/acc[-1]
z=curve([(0,-.20),(.15,-.62),(.28,-.35),(.44,.25),(.70,.80)]);nod=curve([(0,-.2),(.20,1.),(.42,.2),(.72,-.4)]);drop=curve([(.04,0.),(.25,1.),(.50,-.1),(.78,-.5)]);side=curve([(0,-.2),(.22,1.),(.60,.2)])
Y1=Y0-dist(OFF)*ST
KEY=[(OFF,Y1,.40,46),(.68,Y1-.22,.92,66),(.98,-.72,1.22,62),(1.22,.25,1.18,34),(1.46,1.02,.86,2),(1.74,1.22,.36,-14),(2.,Y0,0,-9)]
def key(T,j):
    P=[(k[0],k[j]) for k in KEY];n=len(P)
    for i in range(n-1):
        if T<=P[i+1][0]:
            h=P[i+1][0]-P[i][0];t=(T-P[i][0])/h;s=lambda q:0 if q in(0,n-1) else(P[q+1][1]-P[q-1][1])/(P[q+1][0]-P[q-1][0])
            return P[i][1]*(2*t**3-3*t*t+1)+h*s(i)*(t**3-2*t*t+t)+P[i+1][1]*(3*t*t-2*t**3)+h*s(i+1)*(t**3-t*t)
    return P[-1][1]
def foot(T):   # 前後・高さ・つま先の角度
    T%=2
    if T<OFF:return Y0-dist(T)*ST,0,(46*((T-.20)/(OFF-.20))**1.4 if T>.20 else -9*(1-T/.07) if T<.07 else 0),True
    return key(T,1),max(0,key(T,2)),key(T,3),False
r=math.radians;Rx=lambda a:M.Rotation(r(a),3,'X');Ry=lambda a:M.Rotation(r(a),3,'Y');Rz=lambda a:M.Rotation(r(a),3,'Z')
R3=lambda e:Rz(e[2])@Ry(-e[1])@Rx(e[0])
def fr(a,b,back):
    zz=(a-b).normalized();y=(back-zz*back.dot(zz)).normalized();return M((y.cross(zz),y,zz)).transposed()
def ik(a,t,l1,l2,pole):
    d=t-a;L=max(abs(l1-l2)+.05,min(d.length,(l1+l2)*.9985));u=d.normalized();c=(l1*l1+L*L-l2*l2)/(2*l1*L);q=(pole-u*pole.dot(u)).normalized();return a+u*(l1*c)+q*l1*math.sqrt(max(0,1-c*c)),a+u*L
def fl(a,b,lat):
    """脚の向き。lat＝機体の左右の軸"""
    zz=(a-b).normalized();x=(lat-zz*lat.dot(zz)).normalized();return M((x,zz.cross(x),zz)).transposed()
def ikl(a,t,l1,l2,lat,soft):
    d=t-a;S=l1+l2;L=d.length;da=S*soft
    if L>da:L=S*.9995-(S*.9995-da)*math.exp(-(L-da)/(S*.9995-da))
    L=max(abs(l1-l2)+.05,L);u=d.normalized();c=(l1*l1+L*L-l2*l2)/(2*l1*L);q=u.cross(lat).normalized();q=q if q.y<0 or abs(q.y)<.2 and q.z>0 else -q
    return a+u*(l1*c)+q*l1*math.sqrt(max(0,1-c*c)),a+u*L
L1=(J['thigh_R']-J['shin_R']).length;L2=(J['shin_R']-J['foot_R']).length;BY=V((0,1,0));lg={}
def pose(T):
    T%=2;u=T%1;sg=1 if T<1 else -1;s=math.cos(math.pi*(T-.03));n=nod(u);d=drop(u);sw=side(u)*sg;W={};pos={}
    hip=R3((15,-1.5*sw,11*s));W['hip']=hip
    hj=J['foot_R'].z+(L1+L2)*.992+z(u)*U-.02                      # 股関節の高さ
    HP=V((-.10*sw*U,-.03,hj-(hip@(V((0,J['thigh_R'].y,J['thigh_R'].z))-J['hip'])).z));pos['hip']=HP
    bd=hip@R3((13+4*n,2.5*sw,-15*s+4));W['body']=bd;BP=HP+hip@(J['body']-J['hip']);W['head']=bd@R3((-25-2*n+4*drop(u-.06),0,8*s-3))
    lift={}
    for q,g in(('R',1),('L',-1)):
        ff,fu,p,gr=foot(T if g==1 else T+1);A=HP+hip@(J['thigh_'+q]-J['hip']);Fo=Rz(g*9)@Rx(p)
        lo=min((Fo@v).z for v in FV[q]);ground=-lo;az=ground if gr else max(ground+.015,J['foot_R'].z+fu)
        t=V((-g*(.36+(.02 if gr else .04)),-ff,az));fw=hip@V((-g*.22,-1,0))*.6+(Fo@V((0,-1,0)))*.4
        XA=V((1,0,0));lat=((hip@XA)*.6+(Fo@XA)*.4+V((0,0,0))).normalized();lat=(lat+(hip@V((0,g*-.12,0)))).normalized();k,t2=ikl(A,t,L1,L2,lat,.965);lg.setdefault(q,[]).append(((t-t2).length,round(az-ground,3)))
        back=-fw;W['thigh_'+q]=fl(A,k,lat)@fl(J['thigh_'+q],J['shin_'+q],XA).inverted();W['shin_'+q]=fl(k,t2,lat)@fl(J['shin_'+q],J['foot_'+q],XA).inverted();W['foot_'+q]=Fo
        dl=hip.inverted()@(k-A);lift[q]=math.degrees(math.atan2(-dl.y,-dl.z))   # ＋：前に上がる
        f=max(0,lift[q]*1.32+8);W['fskirt_'+q]=hip@Rx(-min(118,f));b=max(0,-lift[q]-4);W['rskirt_'+q]=hip@Rx(min(45,b*.9));W['sskirt_'+q]=hip@Ry(g*(8+5*max(0,-d)+min(19,f*.20)))@Rx(-min(14,f*.18))
    W['cskirt']=hip@Rx(-(4+.6*max(0,max(lift.values()))))
    # 右腕：銃を低く構えて、足と逆に振る
    x=-s;W['shoulder_R']=bd@R3((-8*x-3,-4,0));ua=bd@Ry(13)@Rx(-1-15*x+3*d);W['arm_R']=ua;W['fore_R']=bd@Ry(7)@Rz(-6)@Rx(-50-18*x+5*d);W['hand_R']=W['fore_R'];W['rifle']=W['hand_R']
    # 左腕：盾を前に。上半身の揺れは少しだけ受ける
    yb=Rz(math.degrees(bd.to_euler('XYZ').z)*.35);W['shoulder_L']=bd@R3((-22,6,0));W['arm_L']=yb@Rz(-6)@Ry(-26)@Rx(-64+4*d+2.5*s);W['fore_L']=yb@Rz(-50)@M.Rotation(r(-3-3*d),3,V((.45,.89,0)))@Rx(-3+3*d);W['hand_L']=W['fore_L'];W['shield']=W['fore_L']
    W['mg']=bd;W['sword']=hip@Ry(5)@Rx(4+3*d);return W,pos
def world(W,pos):
    """各部位の (回転, 位置)"""
    out={}
    def go(n):
        if n in out:return out[n]
        p=PIV[n][1]
        if p is None:out[n]=(W[n],pos['hip'])
        else:
            a,b=go(p);out[n]=(W[n],b+a@(J[n]-J[p]))
        return out[n]
    for n in PIV:go(n)
    return out
if __name__=='__main__':
    N=48;O={'n':N,'time':.84,'step':ST,'dist':[round(dist(2*i/N),4) for i in range(N+1)],'hip':[],'q':{n:[] for n in PIV}}
    for i in range(N):
        W,pos=pose(2*i/N);h=pos['hip'];O['hip']+=[round(h.x,4),round(h.z,4),round(-h.y,4)]
        for n,(p,a) in PIV.items():
            q=((W[a].inverted() if a else M.Identity(3))@W[n]).to_quaternion();O['q'][n]+=[round(q.x,4),round(q.z,4),round(-q.y,4),round(q.w,4)]
    for n,q in O['q'].items():   # 符号をそろえる
        for i in range(4,len(q),4):
            if sum(q[i+k]*q[i-4+k] for k in range(4))<0:
                for k in range(4):q[i+k]=-q[i+k]
    json.dump(O,open(sys.argv[1],'w'),separators=(',',':'))
    print('とどかない足',max(e[0] for q in lg.values() for e in q),'高さ',[e[1] for e in lg['R']][::3])
