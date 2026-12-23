import sys; sys.path.insert(0,'/home/claude/proto')
from mech import *
def K(base,**k): return dict(base,**k)
def mix(a,b,t):
    o={}
    for k in b:
        x,y=a[k],b[k]
        o[k]= (y if t>=.5 else x) if isinstance(y,str) else (tuple(p+(q-p)*t for p,q in zip(x,y)) if isinstance(y,tuple) else x+(y-x)*t)
    return o
def ez(t,m): return {'io':t*t*(3-2*t),'in':t*t,'out':1-(1-t)**2,'l':t}[m]
def seq(start,steps):
    fr=[];cur=start
    for nxt,n,m in steps:
        for i in range(1,n+1): fr.append(mix(cur,nxt,ez(i/n,m)))
        cur=nxt
    return fr
def make(I,melee,mech):
    A={}
    A['idle']=[K(I,hip=(0,0,I['hip'][2]+.05*math.sin(q)),tr=(I['tr'][0]+.8*math.sin(q),0,I['tr'][2]),ph=q,wind=(0,.35+.12*math.sin(q),0)) for q in [math.pi*i/2 for i in range(4)]]
    dash=K(I,hip=(0,.6,4.75),hr=(24,0,-8),tr=(8,0,-26),hd=(-26,0,26),fR=(1.05,1.1,0,8,-8),fL=(-1.1,-1.7,.35,15,35),hR=(2.1,-1.0,1.2),eR=(1,-.5,.7),wR=(.45,-1,.05),uR=(0,.1,1),hL=(1.2,1.6,1.3),sn=(-.25,1,.2),wp=melee,wind=(0,1.6,.2),ph=2.)
    wind_=K(dash,hip=(0,.4,5.3),hr=(2,0,-14),tr=(-8,0,-34),hd=(-4,0,38),hR=(1.35,-.35,4.2),eR=(1,.1,.4),wR=(.35,-.9,.55),uR=(0,.5,1),fL=(-1.1,-1.3,.1,20,18),fR=(1.1,.7,.15,8,0),wind=(0,.9,.2),ph=3.)
    if mech=='cal':
        mid=K(wind_,hip=(0,1.2,4.75),hr=(12,0,6),tr=(10,0,8),hd=(-14,0,-8),hR=(.9,2.6,2.9),wR=(.35,1,.35),uR=(-1,0,-.6),fR=(1.0,2.0,0,4,0),fL=(-1.15,-1.7,.1,25,22),wind=(0,1.2,.5),ph=4.)
        end=K(mid,hip=(0,1.45,4.35),hr=(17,0,16),tr=(16,0,34),hd=(-18,0,-34),hR=(-.8,1.9,.3),eR=(.6,-.3,.6),wR=(-.75,.6,-.35),hL=(2.3,-.3,1.0),eL=(1,-.6,0),sn=(-1,.1,.25),wind=(-.6,.7,.7),ph=5.)
        mids=[(mid,2,'in'),(end,3,'out')]
    else:
        top=K(wind_,hip=(0,.8,5.25),hr=(6,0,-4),tr=(0,0,-10),hd=(-10,0,10),hR=(.8,1.2,4.6),wR=(.05,.35,1),uR=(0,1,-.35),fR=(1.0,1.6,.1,4,0))
        mid=K(top,hip=(0,1.3,4.7),hr=(16,0,2),tr=(14,0,4),hd=(-20,0,-4),hR=(.5,3.0,2.4),wR=(0,1,.15),uR=(0,.15,-1),fR=(1.0,2.0,0,4,0),fL=(-1.15,-1.7,.1,25,22))
        end=K(mid,hip=(0,1.45,4.3),hr=(22,0,4),tr=(24,0,12),hd=(-30,0,-12),hR=(.2,2.5,.5),wR=(-.1,.85,-.6),uR=(0,-.6,-.85),hL=(2.3,-.2,1.0),eL=(1,-.6,0),sn=(-1,.2,.2))
        mids=[(top,2,'in'),(mid,2,'l'),(end,2,'out')]
    hold=K(end,hip=(0,1.5,4.25),ph=6.,wind=(0,.4,0))
    hop=K(I,hip=(0,-.3,4.85),hr=(8,0,-5),tr=(8,0,-15),hd=(-12,0,18),fR=(1.15,-.9,.2,20,10),fL=(-1.15,.9,.2,15,-8),wind=(0,-.8,.5),ph=7.,wp=melee)
    pre=[]
    if mech=='zekt':
        gr=K(I,hR=(-.75,1.0,-.1),eR=(.8,.3,.6),wR=(0,.6,-.8),tr=(6,0,10),hd=(0,0,-8)); pre=[(gr,3,'io'),(K(gr,wp=melee,wR=(.2,.3,1),uR=(0,1,0)),1,'l')]; post=[(K(gr,wp=melee),3,'io'),(K(gr,wp='rifle'),1,'l'),(I,3,'io')]
    else: post=[(I,4,'io')]
    A['melee']=seq(I,pre+[(dash,4,'out'),(wind_,4,'io')]+mids+[(hold,2,'l'),(hop,3,'io')]+post)
    A['meleeMark']=dict(dash=sum(n for _,n,_ in pre)+3,wind=sum(n for _,n,_ in pre)+7,hit=sum(n for _,n,_ in pre)+(9 if mech=='cal' else 11),hold=sum(n for _,n,_ in pre)+8+sum(n for _,n,_ in mids)+1)
    aim=K(I,hip=(0,-.1,5.15),hr=(2,0,-28),tr=(4,0,-14),hd=(0,0,40),fR=(1.35,-1.0,0,35,0),fL=(-1.0,1.0,0,5,0),hR=(.75,1.75,1.95),eR=(1,-.2,.1),wR=(-.68,.73,0),uR=(0,0,1),hL=(.05,2.55,1.75),eL=(.4,.2,-1),sn=(-1,-.1,.1),wp='rifle',ph=1.)
    if mech=='cal': aim['hL']=(1.5,1.7,1.1); aim['eL']=(.8,-.5,-.3); aim['sn']=(-.95,.55,0)
    rec=K(aim,hip=(0,-.35,5.1),hr=(-3,0,-31),tr=(-3,0,-18),hR=(.95,1.4,2.15),wR=(-.68,.73,.12),wind=(0,-.5,.2),ph=2.)
    if mech=='cal':
        st=K(I,hR=(1.25,-1.0,3.3),eR=(1,.2,.6),wR=(.1,-.3,-1),uR=(0,-1,.3),tr=(2,0,-22),hd=(0,0,20)); st2=K(st,wp='rifle',wR=(-.1,.1,1),uR=(0,-1,0))
        A['shot']=seq(I,[(st,3,'io'),(st2,1,'l'),(aim,4,'io'),(rec,2,'out'),(aim,3,'io'),(st2,3,'io'),(st,1,'l'),(I,3,'io')]); A['shotMark']=dict(aim=7,fire=8,end=12)
    else: A['shot']=seq(I,[(aim,4,'io'),(rec,2,'out'),(aim,2,'io'),(I,3,'io')]); A['shotMark']=dict(aim=3,fire=4,end=7)
    A['hit']=seq(I,[(K(I,hip=(0,-.8,5.0),hr=(-13,0,10),tr=(-16,0,16),hd=(-14,0,10),hR=(2.5,.2,1.5),eR=(.6,-1,.2),wR=(.6,.6,.3),hL=(2.5,.1,1.2),fR=(1.25,-1.9,0,25,0),fL=(-1.1,.3,.15,10,-14),wind=(0,-1.2,.6),ph=2.),3,'out')])
    A['guard']=seq(I,[(K(I,hip=(0,-.4,4.9),hr=(8,0,-10),tr=(10,0,-4),hd=(-8,0,10),hL=(.1,1.9,1.9),eL=(1,.2,-.4),sn=(.05,1,.1),hR=(2.0,-.5,.2),fR=(1.3,-1.5,0,25,0),fL=(-1.1,1.0,0,8,0),wind=(0,.9,.1),ph=1.),3,'out')])
    A['down']=seq(A['hit'][-1],[(K(I,hip=(0,-.4,3.5),hr=(14,0,6),tr=(26,8,8),hd=(24,0,6),hR=(2.0,.9,-.9),wR=(.3,.8,-.5),hL=(2.1,1.0,-.8),sn=(-.9,.5,.3),fR=(1.15,-2.5,.15,12,48),fL=(-1.1,1.2,0,8,0),wind=(0,.1,-.2),ph=3.),5,'in')])
    return A
AN={'cal':make(IDLE_C,'sword','cal'),'zekt':make(IDLE_Z,'axe','zekt')}
YAW={'cal':225,'zekt':45}
