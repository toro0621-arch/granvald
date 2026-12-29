"""戦闘アニメの新しいゼクト。前のゼクトの動きの指定（src/bfig.py の書き方）を新しい骨組みに合わせて解く。斧と締めは作り直し。
python3 zbattle.py 出力.json"""
import sys;OUTJ=sys.argv[1] if len(sys.argv)>1 else 'zt.json';sys.argv=['x']
from zrun import *
import pickle
K_=pickle.load(open('/home/claude/z/zm/consts.pkl','rb'));KS=1.72;U_=1/KS;BY=V((0,1,0));SHO=V((1.72,0,2.0));LEG=L1+L2
for k,v in pickle.load(open(CA,'rb'))[0].items():PIV.setdefault(k,v);J.setdefault(k,V(v[0]))      # 斧を持つ左腕も使う
Pv=lambda v,sg=1:V((-v[0]*sg,-v[1],v[2]))
def fr3(a,b,c):return M((a,b,c)).transposed()
def fr(a,b,back):zz=(a-b).normalized();y=(back-zz*back.dot(zz)).normalized();return M((y.cross(zz),y,zz)).transposed()
def ik(a,t,l1,l2,pole):
    d=t-a;L=max(abs(l1-l2)+.05,min(d.length,(l1+l2)*.9985));u=d.normalized();c=(l1*l1+L*L-l2*l2)/(2*l1*L);q=(pole-u*pole.dot(u)).normalized();return a+u*(l1*c)+q*l1*math.sqrt(max(0,1-c*c)),a+u*L
def fu(f,u):f=V(f).normalized();u=V(u);u=(u-f*u.dot(f)).normalized();return M((f.cross(u),f,u)).transposed()
AR_={}
for q in 'RL':
    k=K_[q];s=q if q=='R' else 'L2';AR_[q]=dict(Gc=V(k['Gc']),W=V(k['W']),f=V(k['f']),fo='fore_R' if q=='R' else 'fore_L2',ha='hand_R' if q=='R' else 'hand_L2');AR_[q]['ax']=(J[AR_[q]['ha']]-J[AR_[q]['fo']]).normalized()
RO,RF,RU=V(K_['R']['O']),V(K_['R']['f']),V(K_['R']['u']);R0=fu(RF,RU)          # 銃：銃床の端・銃口の向き・上
def swtw(Fo,H,ax):
    q=(Fo.inverted()@H).to_quaternion();sw=math.degrees(ax.angle(q.to_matrix()@ax));v=V((q.x,q.y,q.z)).dot(ax);tw=math.degrees(2*math.atan2(v,q.w));return sw,(tw+180)%360-180
MISS=[]
def arm(W,bd,BP,q,G,pole,Hf=None,ax=None,sr=.24):
    """q の手で G をにぎる。Hf＝手の向き、ax＝にぎる棒の向き（親指の側）。なければ前腕にまっすぐ"""
    a=AR_[q];A=BP+bd@(J['arm_'+q]-J['body']);l1=(J['arm_'+q]-J['fore_'+q]).length;l2=(J[a['fo']]-J[a['ha']]).length;g=a['Gc']-J[a['ha']];h=V(G)
    for _ in range(10):
        e,h2=ik(A,h,l1,l2,pole);Fo=fr(e,h2,pole)@fr(J[a['fo']],J[a['ha']],BY).inverted()
        if Hf is not None:H=Hf
        elif ax is not None:
            f=(h2-e).normalized();x=V(ax).normalized();f=f-x*f.dot(x);f=f.normalized() if f.length>.08 else (pole*-1-x*(-pole.dot(x))).normalized();r0=(a['f']-a['W']*a['f'].dot(a['W'])).normalized();H=fr3(x,f,x.cross(f))@fr3(a['W'],r0,a['W'].cross(r0)).inverted()
        else:H=Fo
        h=V(G)-H@g
    m=(h-h2).length;sw,tw=swtw(Fo,H,a['ax']);MISS.append((q,round(m,2),round(sw),round(tw)));Fo=Fo@M.Rotation(math.radians(tw*.6),3,a['ax'])
    W['arm_'+q]=fr(A,e,pole)@fr(J['arm_'+q],J['fore_'+q],BY).inverted();W[a['fo']]=Fo;W[a['ha']]=H;W['shoulder_'+q]=bd@M.Identity(3).to_quaternion().slerp((bd.inverted()@W['arm_'+q]).to_quaternion(),sr).to_matrix()
    if q=='L':W['elb_L2']=W['arm_L']
def pole_at(P,s,d,ed):
    """柄の s（下からの高さ）が P に来る、斧の向きと位置"""
    d=V(d).normalized();x=V(ed);x=(x-d*x.dot(d)).normalized();R=fr3(x,d.cross(x),d);return R,V(P)-d*(s-J['axe'].z)
gR,gL=3.9,2.35
def solve(p):
    W={};wp=p.get('wp','rifle');hip=R3(p['hr']);HP=V((-p['hip'][0]*U_,-p['hip'][1]*U_,J['foot_R'].z+(p['hip'][2]-.78)/5.04*LEG-(J['thigh_R'].z-J['hip'].z)));bd=hip@R3(p['tr']);W.update(hip=hip,body=bd,pack=bd,pod=bd,head=bd@R3(p['hd']));F={}
    if p.get('rest'):HP=J['hip'].copy();hip=bd=M.Identity(3);W={n:M.Identity(3) for n in PIV};W['head']=R3(p['hd'])
    else:
        for q,g in(('R',1),('L',-1)):x,y,up,yaw,pt=p['f'+q];F[q]=(-g*max(.45,abs(x)*U_*.92),-y*U_,max(0,up)*U_,pt,yaw,up<=0.02,-.08)
        legs(W,hip,HP,F)
    BP=HP+hip@(J['body']-J['hip']);at=lambda v,q='R':BP+bd@(J['arm_'+q]-J['body'])+bd@Pv(V(v)-SHO,1 if q=='R' else -1)*U_*1.1;w=lambda v,g=1:(bd@Pv(v,g)).normalized();PR=w(p['eR']);PL=w(p['eL'],-1);pk=lambda v:BP+bd@(V(v)-J['body'])
    axm=p.get('axm','back');rot=lambda R,o:(R,o)
    if axm=='rest':axe=(M.Identity(3),J['axe'].copy())
    elif axm=='back':axe=(bd@Rz(90),pk((.70,.76,4.11+.59)))
    elif axm=='left':axe=pole_at(at(p['hL'],'L'),p['gl'],w(p['aD']),w(p['aE']))
    else:axe=pole_at(at(p['hR']),p.get('gr',gR),w(p['wR']),w(p['uR']))
    dz=axe[0]@V((0,0,1));pt=lambda s:axe[1]+dz*(s-J['axe'].z)
    if wp=='rifle':
        H=fu(w(p['wR']),w(p['uR']))@R0.inverted();G=at(p['hR']);arm(W,bd,BP,'R',G,PR,Hf=H);rf=(H,G+H@(RO-AR_['R']['Gc']));rf=(rf[0],rf[1])
    else:
        rf=(bd@fu((0,0,-1),(1,0,0))@R0.inverted(),pk((.62,.80,6.15)))
        if axm=='two':arm(W,bd,BP,'R',pt(p.get('gr',gR)),PR,ax=dz)
        else:arm(W,bd,BP,'R',at(p['hR']),PR)
    if p.get('free'):arm(W,bd,BP,'L',at(p['hL'],'L'),PL)      # 左手は斧から離す
    elif axm=='two':arm(W,bd,BP,'L',pt(p.get('gl',gL)),PL,ax=dz)
    elif axm=='left' or p.get('grab'):arm(W,bd,BP,'L',pt(p['gl']),PL,ax=dz)
    elif axm=='rest':pass
    elif p.get('og') and wp=='rifle':       # 開いた左手で、弾倉の前（og＝銃床の端からの長さ）を下から支える。ogt＝手の斜め具合
        d,u=(rf[0]@RF).normalized(),(rf[0]@RU).normalized();dd=M.Rotation(math.radians(p.get('ogt',0)),3,u)@d;f_=dd.cross(u).normalized();k=AR_['L'];Wl=k['W'].normalized();fl=(k['f']-Wl*k['f'].dot(Wl)).normalized();H=fr3(dd,f_,dd.cross(f_))@fr3(Wl,fl,Wl.cross(fl)).inverted()
        arm(W,bd,BP,'L',rf[1]+d*p['og']-H@(fl*-.012+Wl.cross(fl)*-.097),PL,Hf=H)
    elif p.get('sup') and wp=='rifle':
        d,u=rf[0]@RF,rf[0]@RU;arm(W,bd,BP,'L',rf[1]+d*p['sup']-u*.20,PL,ax=d)
    else:arm(W,bd,BP,'L',at(p['hL'],'L'),PL)
    # 銃の部品の原点は、銃床の端でなく PIV
    rf=(rf[0],rf[1]+rf[0]@(J['rifle']-RO));return W,{'hip':HP},rf,axe
def T(*a):return tuple(a)
NS=dict(math=math,json=json,V=V);exec(open('/home/claude/z/zm/zposes.py').read(),NS);FIG=NS['FIG']
AXT=V((0,0,K_['TOP']-J['axe'].z))
def camera(f,X,rf,axe):
    c=f['cam'];Y=M.Rotation(math.radians(f['yaw']),3,'Z');w=lambda R,o,v=(0,0,0):Y@(o+R@V(v))*KS
    pts=dict(head=w(*X['head'],(0,-.42,.32)),chest=w(*X['body'],(0,-.45,.75)))
    if f['p'].get('wp','rifle')=='rifle' and f['p'].get('axm') not in('left',):o=RO-J['rifle'];pts['tip']=w(rf[0],rf[1],o+RF*2.64);pts['base']=w(rf[0],rf[1],o+RF*1.4)
    else:pts['tip']=w(axe[0],axe[1],AXT+V((.30,0,-.45)));pts['base']=w(axe[0],axe[1],AXT+V((.08,0,-1.6)))
    if 'muz' in c:
        a,b=pts['tip'],pts['base'];d=(a-b).normalized();r_=d.cross(V((0,0,1))).normalized();u=r_.cross(d);q=c['muz'];lo=a+d*q[0]+r_*q[1]+u*q[2];tg=a.lerp(pts['head'],c['look'][1])+r_*c['look'][0]+u*c['look'][2];vh=36/c['lens'];sh=roll=0
    elif 'eyeto' in c:lo,tg=(V(v) for v in c['eyeto']);vh=c['vh'];sh=roll=0
    else:x=c.get('x',0);lo=V((x,-c['d'],c['z']));tg=V((x,0,c.get('t',c['z'])));vh=c['h']/c['d'];sh=c.get('shift',0)/c['h'];roll=c.get('roll',0)
    R_=(tg-lo).to_track_quat('-Z','Y').to_matrix()
    if roll:R_=R_@M.Rotation(math.radians(roll),3,'Z')
    pr={}
    for k,v in pts.items():l=R_.inverted()@(v-lo);z=max(.05,-l.z);pr[k]=[round(.5+l.x/z/vh*1000/800,4),round(.5-(l.y/z/vh-sh),4)]
    q=lambda v:[round(v.x,4),round(v.z,4),round(-v.y,4)]
    return dict(eye=q(lo),up=q(R_.col[1]),to=q(lo-R_.col[2]*10),vh=round(vh,5),sh=round(sh,5)),pr
O={};h3=lambda h:[round(h.x,4),round(h.z,4),round(-h.y,4)];SK=('axe','rifle')
for n,f in FIG.items():
    MISS.clear();W,pos,rf,axe=solve(f['p']);r_=f['p'].get('axm')=='rest'
    for k in PIV:
        if k not in W and k not in SK:W[k]=W.get('arm_L',M.Identity(3))
    X=world({**W,'axe':M.Identity(3),'rifle':M.Identity(3)},pos) if 0 else None
    o={}
    def go(k):
        if k not in o:
            a=PIV[k][1]
            if a is None:o[k]=(W[k],pos['hip'])
            else:R,b=go(a);o[k]=(W[k],b+R@(J[k]-J[a]))
        return o[k]
    for k in PIV:
        if k not in SK:go(k)
    cam,pr=camera(f,o,rf,axe);O[n]=dict(oh=1 if f['p'].get('og') and not f['p'].get('free') and f['p'].get('axm') not in('two','left','rest') and not f['p'].get('grab') and f['p'].get('wp','rifle')=='rifle' else 0,hip=h3(pos['hip']),q={k:Q((W[a].inverted() if a else M.Identity(3))@W[k]) for k,(_,a) in PIV.items() if k not in SK},rf=h3(rf[1])+Q(rf[0]),ax=h3(axe[1])+Q(axe[0]),rest=1 if r_ else 0,yaw=f['yaw'],cam=cam,pt=pr)
    b=[m for m in MISS if m[1]>.1 or m[2]>75]
    if b:print(n,b)
json.dump(dict(k=KS,f=O),open(OUTJ,'w'));print(len(O))
