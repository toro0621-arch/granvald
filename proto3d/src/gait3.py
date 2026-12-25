"""体重の乗る歩き：着地→ひざと腰が沈む→体を持ち上げる→足を前へ出して踏み下ろす。1まわり＝2歩＝1マス"""
import math
from anim import *
def curve(pts):   # 1歩（0〜1）でくり返す、なめらかな曲線
    pts=sorted(pts); n=len(pts)
    def f(u):
        u%=1
        for i in range(n):
            a=pts[i]; b=pts[(i+1)%n]; x0=a[0]; x1=b[0]+(1 if i==n-1 else 0); v=u if u>=x0 else u+1
            if x0<=v<=x1:
                p=pts[i-1]; q=pts[(i+2)%n]; xp=p[0]-(1 if i==0 else 0); xq=q[0]+(1 if i>=n-2 else 0); h=x1-x0; t=(v-x0)/h
                d0=(a[1]-p[1])/(x0-xp); d1=(b[1]-a[1])/h; d2=(q[1]-b[1])/(xq-x1)
                m0=0 if d0*d1<=0 else 2*d0*d1/(d0+d1); m1=0 if d1*d2<=0 else 2*d1*d2/(d1+d2)
                return a[1]*(2*t**3-3*t*t+1)+h*m0*(t**3-2*t*t+t)+b[1]*(3*t*t-2*t**3)+h*m1*(t**3-t*t)
    return f
CF=dict(hound=dict(w=.95,toe=12,hz=5.25,sink=.92,slow=.70,lift=1.05,lean=10,nod=9,sway=.42,arm=.6,roll=6),
        zekt=dict(w=.80,toe=9,hz=5.50,sink=1.0,slow=.80,lift=.95,lean=5,nod=8,sway=.34,arm=.55,roll=4),
        cal=dict(w=.50,toe=6,hz=5.62,sink=.62,slow=.62,lift=.80,lean=4,nod=5,sway=.22,arm=.75,roll=2.5))
def make(name,I,m):
    c=CF[name]; ft=(1+(m.kl-1)*.8)*m.sc; A=3.1/ft
    spd=lambda u:1-c['slow']*(math.exp(-((u-.20)/.13)**2)+math.exp(-((u-1.20)/.13)**2))
    acc=[0.]; [acc.append(acc[-1]+spd((i+.5)/400)) for i in range(400)]
    def dist(T): k=math.floor(T); u=(T-k)*400; i=int(u); return k+(acc[i]+(acc[min(400,i+1)]-acc[i])*(u-i))/acc[-1]
    z=curve([(0,-.22),(.17,-.86),(.30,-.62),(.60,.10),(.82,.04)]); nod=curve([(0,-.1),(.22,1.),(.42,.45),(.70,-.25)]); drop=curve([(.04,0.),(.27,1.),(.50,-.25),(.80,.0)]); side=curve([(0,-.55),(.34,1.),(.62,.75)])
    OFF=1.13
    def foot(T,sd):   # T=0 で着地
        T%=2
        if T<OFF:
            y=(.52-dist(T))*A; up=0; p=0
            if T<.10: p=-9*(1-T/.10)
            if T>.72: e=((T-.72)/(OFF-.72)); p=36*e**1.5; up=p*.0128
            return (sd*c['w'],y,up,c['toe'],p)
        w=(T-OFF)/(2-OFF); e=min(1,w/.80); e=e*e*(3-2*e); y0=(.52-dist(OFF)); y1=2.52
        y=(y0+dist(OFF)+(y1-y0-dist(OFF))*e)-dist(T)
        up=.46*(1-w)**2+c['lift']*math.sin(math.pi*min(1,w)**.95)**.9 if w<.55 else .46*(1-w)**2+c['lift']*(1-((w-.55)/.45)**2.2)*math.sin(math.pi*.55**.95)**.9
        return (sd*(c['w']+.10*math.sin(math.pi*w)),y*A,up,c['toe'],36*(1-w)**1.6-10*w)
    def pose(T):      # T：0〜2。0 で右足が着地
        T%=2; u=T%1; sg=1 if T<1 else -1; q=T/2; s=math.cos(math.pi*(T-.06)); n=nod(u); d=drop(u); sw=side(u)*sg
        return dict(I,kn=.06,hip=(c['sway']*sw,.05-.10*n,c['hz']+z(u)*c['sink']*.95),hr=(c['lean']+.45*c['nod']*n,-c['roll']*sw*.6,8*s),
          tr=(c['lean']*.4+.5*(I['tr'][0] if name=='hound' else 0)+c['nod']*n,c['roll']*sw,-15*s),hd=(-c['lean']-.35*c['nod']*n+.9*c['nod']*drop(u-.06),0,8*s),
          fR=foot(T,1),fL=foot(T+1,-1),hR=(I['hR'][0]-.1,I['hR'][1]-c['arm']*s-.1,I['hR'][2]-.26*d),hL=(I['hL'][0]-.1,I['hL'][1]+c['arm']*.55*s,I['hL'][2]-.22*d),
          wR=(I['wR'][0],I['wR'][1],I['wR'][2]-.10*d),spin=math.pi*T*2/3,ph=2*math.pi*T,wind=(0,.55+.35*spd(u)-.25*d,.10+.25*d))
    return pose,dist
RF=dict(hound=dict(w=.80,toe=10,hz=5.22,sink=1.1,slow=.48,lean=20,nod=10,sway=.34,arm=.8,roll=7),
        zekt=dict(w=.62,toe=6,hz=5.45,sink=1.0,slow=.50,lean=17,nod=8,sway=.24,arm=.75,roll=4),
        cal=dict(w=.40,toe=4,hz=5.58,sink=.70,slow=.38,lean=15,nod=5,sway=.16,arm=.85,roll=3))
def run(name,I,m):
    """走り：片足で着地して沈み、蹴って一瞬浮く。1まわり＝2歩＝1と1/3マス（2マスで3歩）"""
    c=RF[name]; ft=(1+(m.kl-1)*.8)*m.sc; A=6.2*2/3/ft; OFF=.60
    spd=lambda u:1-c['slow']*(math.exp(-((u-.20)/.14)**2)+math.exp(-((u-1.20)/.14)**2))
    acc=[0.]; [acc.append(acc[-1]+spd((i+.5)/400)) for i in range(400)]
    def dist(T): k=math.floor(T); u=(T-k)*400; i=int(u); return k+(acc[i]+(acc[min(400,i+1)]-acc[i])*(u-i))/acc[-1]
    z=curve([(0,-.18),(.21,-1.),(.40,-.45),(.62,.32),(.80,.80)]); nod=curve([(0,-.2),(.25,1.),(.48,.35),(.75,-.3)]); drop=curve([(.04,0.),(.30,1.),(.55,-.1),(.82,-.45)]); side=curve([(0,-.2),(.28,1.),(.65,.3)])
    fz=curve([(OFF/2,0.),((OFF+.30)/2,1.05),((OFF+.65)/2,1.30),((OFF+1.00)/2,1.15),((OFF+1.22)/2,.85),(.999,.0)]) ; Y0=.27; Y1=Y0-dist(OFF)
    fy=[(OFF,Y1),(OFF+.22,Y1-.06),(OFF+.65,.02),(OFF+1.02,.48),(OFF+1.22,.50),(2.,Y0)]; fp=[(OFF,42),(OFF+.25,66),(OFF+.65,40),(OFF+1.0,2),(OFF+1.22,-8),(2.,-4)]
    def lin(P,x):
        for a,b in zip(P,P[1:]):
            if x<=b[0]: t=(x-a[0])/(b[0]-a[0]); t=t*t*(3-2*t); return a[1]+(b[1]-a[1])*t
        return P[-1][1]
    def foot(T,sd):
        T%=2
        if T<OFF:
            p=42*max(0,(T-.30)/(OFF-.30))**1.4 if T>.30 else -4*(1-T/.08) if T<.08 else 0
            return (sd*c['w'],(Y0-dist(T))*A,max(0,p)*.0128,c['toe'],p)
        return (sd*c['w'],lin(fy,T)*A,max(max(0,lin(fp,T))*.0128,fz(T/2)),c['toe'],lin(fp,T))
    arm=dict(hound={k:I[k] for k in('hR','wR','uR','hL','sn')},zekt=dict(hR=(2.35,.75,.10),wR=(.22,.80,-.58),uR=(0,.6,.8),hL=(2.15,.95,.15),sn=(-.85,.6,.05)),graywolf={k:I[k] for k in('hR','wR','hL')} if name=='graywolf' else {},cannon=dict(hR=(2.35,.75,.10),wR=(.22,.80,-.58),uR=(0,.6,.8),hL=(2.15,.95,.15),sn=(-.85,.6,.05)),cal=dict(hR=(2.75,.15,-.05),wR=(.70,-.35,-.50),uR=(.6,.2,.8),hL=(2.0,1.25,.35),sn=(-.62,1,.05)))[name]
    def pose(T):
        T%=2; u=T%1; sg=1 if T<1 else -1; s=math.cos(math.pi*(T-.05)); n=nod(u); d=drop(u); sw=side(u)*sg; h=arm
        return dict(I,**{**h,'kn':.05,'hip':(c['sway']*sw,.10-.10*n,c['hz']+z(u)*c['sink']*(1 if z(u)<0 else .9)),'hr':(c['lean'],-c['roll']*sw*.6,10*s),
          'tr':(c['lean']*.55+.4*(I['tr'][0] if name=='hound' else 0)+c['nod']*n,c['roll']*sw,-19*s),'hd':(-c['lean']*1.6-.3*c['nod']*n+.8*c['nod']*drop(u-.06),0,10*s),
          'fR':foot(T,1),'fL':foot(T+1,-1),'hR':(h['hR'][0],h['hR'][1]-c['arm']*s,h['hR'][2]+.18*abs(s)-.24*d),'hL':(h['hL'][0],h['hL'][1]+c['arm']*.5*s,h['hL'][2]+.1-.20*d),
          'spin':math.pi*T*2/3,'ph':2*math.pi*T,'wind':(0,1.35+.2*spd(u)-.2*d,.25+.25*d)})
    return pose,dist
_run0=run
def run(name,I,m): return run_cal(I,m) if name=='cal' else _run0(name,I,m)
def run_cal(I,m):
    """騎士の突撃：1歩で1マスの大股。後ろ脚を伸ばし切って蹴り、ひざを高く振り出し、盾を前に構える。1まわり＝2歩＝2マス"""
    ft=(1+(m.kl-1)*.8)*m.sc; ST=6.2; OFF=.42; Y0=1.05; hz=5.72
    spd=lambda u:1-.30*(math.exp(-((u-.15)/.12)**2)+math.exp(-((u-1.15)/.12)**2))
    acc=[0.]; [acc.append(acc[-1]+spd((i+.5)/400)) for i in range(400)]
    def dist(T): k=math.floor(T); u=(T-k)*400; i=int(u); return k+(acc[i]+(acc[min(400,i+1)]-acc[i])*(u-i))/acc[-1]
    z=curve([(0,-.20),(.15,-.62),(.28,-.35),(.44,.25),(.70,.80)]); nod=curve([(0,-.2),(.20,1.),(.42,.2),(.72,-.4)]); drop=curve([(.04,0.),(.25,1.),(.50,-.1),(.78,-.5)]); side=curve([(0,-.2),(.22,1.),(.60,.2)])
    Y1=Y0-dist(OFF)*ST
    KEY=[(OFF,Y1,.0,46),(.68,Y1-.75,1.15,78),(1.02,-1.15,2.35,80),(1.26,.55,2.25,42),(1.50,1.95,1.65,4),(1.76,2.25,.75,-14),(2.,Y0,0,-9)]
    def key(T,j):
        P=[(k[0],k[j]) for k in KEY]; n=len(P)
        for i in range(n-1):
            if T<=P[i+1][0]:
                h=P[i+1][0]-P[i][0]; t=(T-P[i][0])/h; s=lambda q:0 if q in(0,n-1) else (P[q+1][1]-P[q-1][1])/(P[q+1][0]-P[q-1][0])
                return P[i][1]*(2*t**3-3*t*t+1)+h*s(i)*(t**3-2*t*t+t)+P[i+1][1]*(3*t*t-2*t**3)+h*s(i+1)*(t**3-t*t)
        return P[-1][1]
    def foot(T,sd):
        T%=2
        if T<OFF:
            p=46*max(0,(T-.20)/(OFF-.20))**1.4 if T>.20 else -9*(1-T/.07) if T<.07 else 0
            return (sd*.40,(Y0-dist(T)*ST)/ft,max(0,p)*.0128,3,p)
        return (sd*.42,key(T,1)/ft,max(0,key(T,2))+max(0,46*(1-(T-OFF)/.2))*.0128,3,key(T,3))
    def pose(T):
        T%=2; u=T%1; sg=1 if T<1 else -1; s=math.cos(math.pi*(T-.03)); n=nod(u); d=drop(u); sw=side(u)*sg
        return dict(I,kn=.03,hip=(.12*sw,.05,hz+z(u)),hr=(17,-1.5*sw,11*s),tr=(14+4*n,2.5*sw,-15*s+5),hd=(-30-2*n+4*drop(u-.06),0,8*s-4),fR=foot(T,1),fL=foot(T+1,-1),
          hR=(2.35,-.45-.55*s,.25-.16*d),eR=(.5,-1,.3),wR=(.50,-.72,-.72),uR=(.5,.2,.8),hL=(.30,2.55+.12*s,1.95-.14*d),eL=(1,.1,-.6),sn=(-.05,1,.36),
          spin=0,ph=2*math.pi*T,wind=(0,1.7+.2*spd(u),.30+.25*d))
    return pose,dist
