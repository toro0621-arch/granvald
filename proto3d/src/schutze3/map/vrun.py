"""ゼクトの走り・歩き・立ち。前のゼクト（gait3.py の run／make）の足運び・沈み・ひねりを、新しい骨組みに合わせる。 zrun.py run|walk 出力.json"""
import sys,json,math
from rigv import *
src=open('/home/claude/toro0621-arch/granvald/proto3d/src/gait3.py').read();ns={'math':math};exec(src[src.index('def curve('):src.index('CF=dict')],ns);curve=ns['curve']
MODE=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in('run','walk') else 'run';WALK=MODE=='walk'
KS=1.70;CELL=6.2/KS;U=.60
exec(src[src.index('CF=dict'):src.index('def make')]+src[src.index('RF=dict'):src.index('def run(name')]);CF['schutze']=dict(w=1.42,toe=13,hz=4.80,sink=1.0,slow=.88,lift=1.0,lean=11,nod=9,sway=.70,arm=.55,roll=6);RF['schutze']=dict(w=1.25,toe=12,hz=4.72,sink=1.05,slow=.50,lean=20,nod=10,sway=.46,arm=.6,roll=6);c=(CF if WALK else RF)['schutze']
J={k:V(v[0]) for k,v in PIV.items()};FV={q:[V(v) for v in GEO['foot_'+q][0]] for q in 'RL'}
ST=CELL*(1/2 if WALK else 2/3);OFF=1.13 if WALK else .60;W1,W2=(.13,.20) if WALK else (.14,.20)
spd=lambda u:1-c['slow']*(math.exp(-((u-W2)/W1)**2)+math.exp(-((u-1-W2)/W1)**2))
acc=[0.]
for i in range(400):acc.append(acc[-1]+spd((i+.5)/400))
def dist(T):k=math.floor(T);u=(T-k)*400;i=int(u);return k+(acc[i]+(acc[min(400,i+1)]-acc[i])*(u-i))/acc[-1]
if WALK:z=curve([(0,-.22),(.17,-.86),(.30,-.62),(.60,.10),(.82,.04)]);nod=curve([(0,-.1),(.22,1.),(.42,.45),(.70,-.25)]);drop=curve([(.04,0.),(.27,1.),(.50,-.25),(.80,.0)]);side=curve([(0,-.55),(.34,1.),(.62,.75)])
else:
    z=curve([(0,-.18),(.21,-1.),(.40,-.45),(.62,.32),(.80,.80)]);nod=curve([(0,-.2),(.25,1.),(.48,.35),(.75,-.3)]);drop=curve([(.04,0.),(.30,1.),(.55,-.1),(.82,-.45)]);side=curve([(0,-.2),(.28,1.),(.65,.3)])
SD=[(.34,1.),(.62,.75)] if WALK else [(.28,1.),(.65,.3)];_sd=curve([(u/2,v) for u,v in SD]+[((1+u)/2,-v) for u,v in SD]);side2=lambda T:_sd((T%2)/2)   # 左右の揺れ（着地の瞬間に跳ばないように、2歩でひとつづき）
fz=curve([(OFF/2,0.),((OFF+.30)/2,1.05),((OFF+.65)/2,1.30),((OFF+1.00)/2,1.15),((OFF+1.22)/2,.85),(.999,.0)]) if not WALK else None
Y0=.52 if WALK else .27;Y1=Y0-dist(OFF)
fy=[(OFF,Y1),(OFF+.22,Y1-.06),(OFF+.65,.02),(OFF+1.02,.48),(OFF+1.22,.50),(2.,Y0)];fp=[(OFF,42),(OFF+.25,66),(OFF+.65,40),(OFF+1.0,2),(OFF+1.22,-8),(2.,-4)]
def lin(P,x):
    n=len(P)
    for i in range(n-1):
        if x<=P[i+1][0]:
            h=P[i+1][0]-P[i][0];t=(x-P[i][0])/h;s=lambda q:0 if q in(0,n-1) else(P[q+1][1]-P[q-1][1])/(P[q+1][0]-P[q-1][0])
            return P[i][1]*(2*t**3-3*t*t+1)+h*s(i)*(t**3-2*t*t+t)+P[i+1][1]*(3*t*t-2*t**3)+h*s(i+1)*(t**3-t*t)
    return P[-1][1]
def foot(T):   # 前後（歩幅の単位）・高さ・つま先の角度・接地
    T%=2
    if WALK:
        if T<OFF:return .52-dist(T),0,(-9*(1-T/.10) if T<.10 else 36*((T-.72)/(OFF-.72))**1.5 if T>.72 else 0),True
        w=(T-OFF)/(2-OFF);e=min(1,w/.80);e=e*e*(3-2*e);y0=.52-dist(OFF);y=(y0+dist(OFF)+(2.52-y0-dist(OFF))*e)-dist(T);k=math.sin(math.pi*.55**.95)**.9
        return y,.46*(1-w)**2*.3+c['lift']*(math.sin(math.pi*w**.95)**.9 if w<.55 else (1-((w-.55)/.45)**2.2)*k),36*(1-w)**1.6-10*w,False
    if T<OFF:return Y0-dist(T),0,(42*((T-.30)/(OFF-.30))**1.4 if T>.30 else -4*(1-T/.08) if T<.08 else 0),True
    return lin(fy,T),fz(T/2),lin(fp,T),False
r=math.radians;Rx=lambda a:M.Rotation(r(a),3,'X');Ry=lambda a:M.Rotation(r(a),3,'Y');Rz=lambda a:M.Rotation(r(a),3,'Z');R3=lambda e:Rz(e[2])@Ry(-e[1])@Rx(e[0]);XA=V((1,0,0))
def fl(a,b,lat):zz=(a-b).normalized();x=(lat-zz*lat.dot(zz)).normalized();return M((x,zz.cross(x),zz)).transposed()
def ikl(a,t,l1,l2,lat,soft):
    d=t-a;S=l1+l2;L=d.length;da=S*soft
    if L>da:L=S*.9995-(S*.9995-da)*math.exp(-(L-da)/(S*.9995-da))
    L=max(abs(l1-l2)+.05,L);u=d.normalized();k=(l1*l1+L*L-l2*l2)/(2*l1*L);q=u.cross(lat).normalized();q=q if q.y<0 or abs(q.y)<.2 and q.z>0 else -q
    return a+u*(l1*k)+q*l1*math.sqrt(max(0,1-k*k)),a+u*L
L1=(J['thigh_R']-J['shin_R']).length;L2=(J['shin_R']-J['foot_R']).length;TOE=16;GAP=[]
def legs(W,hip,HP,F):
    """F[q]=(左右,前後(前が−),高さ or None=接地,つま先の角度,開き)"""
    lift={}
    for q,g in(('R',1),('L',-1)):
        x,y,fu,p,toe,gr,lx=F[q];Fo=Rz(g*(TOE-toe))@Rx(p);A=HP+hip@(J['thigh_'+q]-J['hip']);lo=min((Fo@v).z for v in FV[q]);az=-lo if gr else max(-lo+.015,J['foot_R'].z+fu)
        t=V((x,y,az));lat=((hip@XA)*.6+(Fo@Rz(-g*TOE)@XA)*.4);lat=(lat+hip@V((0,g*lx,0))).normalized();k,t2=ikl(A,t,L1,L2,lat,.965);GAP.append((t-t2).length)
        W['thigh_'+q]=fl(A,k,lat)@fl(J['thigh_'+q],J['shin_'+q],Rz(-g*8)@XA).inverted();W['shin_'+q]=fl(k,t2,lat)@fl(J['shin_'+q],J['foot_'+q],Rz(-g*12)@XA).inverted();W['foot_'+q]=Fo
        dl=hip.inverted()@(k-A);lift[q]=math.degrees(math.atan2(-dl.y,-dl.z));out=math.degrees(math.atan2(-g*dl.x,-dl.z))
        W['sk_'+q]=hip@Rx(-max(0,min(78,(lift[q]-3)*1.08)));W['ss_'+q]=hip@Ry(-g*(-(3+.10*max(0,lift[q]))))@Rx(-.25*max(-20,min(40,lift[q])))
    a=max(lift.values());b=max(-v for v in lift.values());W['sk_F']=hip@Rx(-max(0,.62*(a-16)));W['sk_B']=hip@Rx(2+.45*max(0,b))
    W['ban_F']=hip@Rx(-max(0,.62*(a-14)));W['ban_B']=hip@Rx(3+.60*max(0,b))
    for q,g in(('R',1),('L',-1)):bb=max(0,-lift[q]);W['cl_'+q]=hip@Rx(2+.55*bb);W['hol_'+q]=hip@Ry(g*6)@Rx(-.30*max(-15,min(40,lift[q])))
    return lift
OA=13
def arms(W,bd,xR,xL,d,bR=24,bL=14):
    """両手は空いている（銃は背中）。ひじを曲げて振る。x は −1（後ろ）〜1（前）"""
    run=bR>30;k=17 if run else 13
    for q,g,x,b in(('R',1,xR,bR),('L',-1,xL,bL)):
        u=-1-k*(x if q=='R' or x>0 else x*.55)+2*d;W['arm_'+q]=bd@Ry(g*5)@Rx(u);W['fore_'+q]=W['hand_'+q]=bd@Ry(g*3)@Rx(u-b-9*max(0,x)+3*d);W['pad_'+q]=bd@Rx(.22*u)
    W['flap']=W['pad_L'];W['gun']=W['buckle']=W['scarf']=bd;W['cape']=bd@Rx(8+2*d if run else 4)
def pose(T):
    T%=2;u=T%1;sg=1 if T<1 else -1;s=math.cos(math.pi*(T-(.06 if WALK else .05)));n=nod(u);d=drop(u);sw=side2(T);W={}
    ln=3 if WALK else 6;zz=z(u);zz=zz*c['sink']*(.95 if WALK else 1 if zz<0 else .9)*U*(.72 if WALK else .80)          # 前かがみは控えめ（上から見て変にならないように）
    hip=R3((ln+(.45*c['nod']*n if WALK else 0),-c['roll']*sw*.6,(8 if WALK else 10)*s));bd=hip@R3((ln*.6+.55*c['nod']*n,c['roll']*sw,(-15 if WALK else -19)*s));W['hip']=hip;W['body']=bd;W['pack']=bd
    W['head']=bd@R3((-2-ln*.7-.25*c['nod']*n+.3*c['nod']*drop(u-.06),0,(6 if WALK else 8)*s))
    hj=J['foot_R'].z+(L1+L2)*(.972 if WALK else .965)+zz-.02;HP=V((-c['sway']*sw*U,-.02+.06*n,hj-(hip@(V((0,J['thigh_R'].y,J['thigh_R'].z))-J['hip'])).z));F={}
    for q,g,TT in(('R',1,T),('L',-1,T+1)):y,up,p,gr=foot(TT);F[q]=(-g*(.70 if WALK else .66),-y*ST,up*U*.92,p,8,gr,-.12)
    legs(W,hip,HP,F);a=.8 if WALK else 1;arms(W,bd,-s*a,s*a,d,*((20,20) if WALK else (44,44)));return W,{'hip':HP}
def stance(k=0):
    """立ち：足を開き、銃を下げて構える。k=1 は息をした分だけ下がる"""
    W={};hip=R3((1.5,0,-8));bd=hip@R3((2+1.4*k,0,-4));W.update(hip=hip,body=bd,pack=bd,head=bd@R3((-3-.6*k,0,10)));HP=V((0,.02,J['hip'].z-.05-.018*k))
    legs(W,hip,HP,{'R':(-1.08,.38,0,0,24,True,-.05),'L':(1.08,-.18,0,0,20,True,-.05)});arms(W,bd,.20,.0,.35*k,10,8);return W,{'hip':HP}
def rest():return {n:M.Identity(3) for n in PIV},{'hip':J['hip'].copy()}
def world(W,pos):
    o={}
    def go(n):
        if n not in o:
            p=PIV[n][1]
            if p is None:o[n]=(W[n],pos['hip'])
            else:a,b=go(p);o[n]=(W[n],b+a@(J[n]-J[p]))
        return o[n]
    for n in PIV:go(n)
    return o
Q=lambda m:(lambda q:[round(q.x,5),round(q.z,5),round(-q.y,5),round(q.w,5)])(m.to_quaternion());LOC=lambda W:{n:Q((W[a].inverted() if a else M.Identity(3))@W[n]) for n,(p,a) in PIV.items()}
if __name__=='__main__':
    N=48;O={'n':N,'time':.667 if not WALK else 1.0,'step':ST,'dist':[round(dist(2*i/N),4) for i in range(N+1)],'hip':[],'q':{n:[] for n in PIV},'pose':{}};h3=lambda h:[round(h.x,4),round(h.z,4),round(-h.y,4)]
    for i in range(N):
        W,p=pose(2*i/N);O['hip']+=h3(p['hip']);[O['q'][n].extend(v) for n,v in LOC(W).items()]
    print('足のとどかない量',round(max(GAP),3))
    for k in(0,1):W,p=stance(k);O['pose']['ready'+'1'*k]=dict(hip=h3(p['hip']),q=LOC(W))
    for q in O['q'].values():
        for i in range(4,len(q),4):
            if sum(q[i+k]*q[i-4+k] for k in range(4))<0:
                for k in range(4):q[i+k]=-q[i+k]
    json.dump(O,open(sys.argv[2],'w'),separators=(',',':'))
