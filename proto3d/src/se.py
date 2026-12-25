"""戦闘の効果音を作る：何層も重ねて、ひずみ・響き・押しつぶしをかける → e2page/battle2/se.mp3 ＋ se.json（頭の位置と長さ）"""
import numpy as np,json,subprocess
from scipy import signal as sg
from scipy.io import wavfile
SR=44100; R=np.random.default_rng(11); TAU=2*np.pi
n_=lambda d:int(d*SR); T=lambda d:np.arange(n_(d))/SR
def env(d,a,tau,hold=0): t=T(d); e=np.exp(-np.maximum(0,t-a-hold)/tau); return e*np.clip(t/max(a,1e-4),0,1)
def bp(x,lo,hi,o=2): return sg.sosfilt(sg.butter(o,[lo/(SR/2),min(.98,hi/(SR/2))],'band',output='sos'),x)
def lp(x,f,o=2): return sg.sosfilt(sg.butter(o,min(.98,f/(SR/2)),output='sos'),x)
def hp(x,f,o=2): return sg.sosfilt(sg.butter(o,f/(SR/2),'high',output='sos'),x)
def nz(d): return R.standard_normal(n_(d))
def sweep(x,f0,f1,q=.9,tau=None):      # 時間とともに動くフィルター（細切れの重ね合わせ）
    N=2048; H=N//4; w=np.hanning(N); x=np.pad(x,(N,N)); o=np.zeros_like(x); L=len(x); fr=np.fft.rfftfreq(N,1/SR)+1
    for i in range(0,L-N,H): u=min(1,max(0,(i-N)/(L-2*N))); f=f0*(f1/f0)**(u if tau is None else 1-np.exp(-u/tau)); o[i:i+N]+=np.fft.irfft(np.fft.rfft(x[i:i+N]*w)*np.exp(-.5*(np.log(fr/f)/q)**2),N)*w/1.5
    return o[N:-N]
def drop(d,f0,f1,tau,a=.002,dec=.2,ph=0): t=T(d); f=f1+(f0-f1)*np.exp(-t/tau); return np.sin(TAU*np.cumsum(f)/SR+ph)*env(d,a,dec)
def metal(d,f,n,dec,bright=1.,sp=.0):     # 金属の鳴り：整数倍でない倍音を、高いほど速く消す
    t=T(d); o=np.zeros_like(t)
    for k in range(n):
        r=(1+k*.62+.11*k**1.5)*(1+R.uniform(-.05,.05)); fr=f*r
        if fr>15000: break
        o+=np.sin(TAU*fr*t*(1+sp*np.exp(-t*30))+R.uniform(0,6))*np.exp(-t/(dec/(1+.35*k)))*R.uniform(.5,1)*bright**k
    return o/np.sqrt(n)
def crackle(d,rate,dec,lo=900,hi=7000):      # 破片・火花のぱらぱら
    o=np.zeros(n_(d)); 
    for _ in range(int(rate*d)):
        t=R.exponential(dec); i=n_(t); 
        if i>=len(o)-800: continue
        L=R.integers(150,800); o[i:i+L]+=R.standard_normal(L)*np.exp(-np.arange(L)/(L/5))*R.uniform(.2,1)*np.exp(-t/dec*.5)
    return bp(o,lo,hi)
def sat(x,g): return np.tanh(x*g)/np.tanh(g)
def fit(*a): L=max(len(x) for _,x in a); o=np.zeros(L); 
def mix(*a):      # (音量, ずらす秒, 音)
    L=max(n_(s)+len(x) for _,s,x in a); o=np.zeros(L)
    for v,s,x in a: x=x/max(1e-6,np.abs(x).max()); i=n_(s); o[i:i+len(x)]+=v*x
    return o
def room(x,d=.9,wet=.2,lo=150,hi=4200,pre=.012,sl=0):      # 屋外の返り：早い反射いくつか＋暗い尾
    t=T(d); ir=R.standard_normal(len(t))*np.exp(-t/(d/5)); ir=bp(ir,lo,hi,1)
    for k in range(5): ir[n_(R.uniform(.01,.12))]+=R.uniform(2,6)*(-1)**k
    y=sg.fftconvolve(np.pad(x,(0,len(t))),ir)[:len(x)+len(t)]; y=y/np.abs(y).max()*np.abs(x).max(); o=np.pad(x,(0,len(t)+n_(pre))); o[n_(pre):n_(pre)+len(y)]+=wet*y; return o
def body(x,g=2.2):      # 低い音の倍音を足す：小さいスピーカーでも重く聞こえる
    l=lp(x,170,3); l=l/max(1e-6,np.abs(l).max()); h=bp(np.tanh(l*4)+.6*np.abs(l),110,620); return x+h/max(1e-6,np.abs(h).max())*np.abs(x).max()*.42*g/2.2
def fin(x,pk=.95,drive=1.6,thr=.32,tail=.004):      # 押しつぶし→ひずみ→頭そろえ
    x=hp(x,34); l=lp(x,88,2); m_=bp(x,130,700,1); x=x-.42*l+.55*m_; x=x/np.abs(x).max(); e=sg.lfilter([1-np.exp(-1/(SR*.012))],[1,-np.exp(-1/(SR*.012))],np.abs(x)); g=np.where(e>thr,(np.maximum(e,1e-6)/thr)**-.45,1); x=sat(x*g/np.abs(x*g).max(),drive); m=np.where(np.abs(x)>tail)[0][-1]; x=x[:m+1]; f=min(len(x)//4,n_(.05)); x[-f:]*=np.linspace(1,0,f)**1.5; return x/np.abs(x).max()*pk
# ---- 音 ----
def step(k):       # 機体の足音：地面のドスッ＋装甲のガシャ
    d=.55; return fin(body(room(mix((1,0,drop(d,150+8*k,48,.030,dec=.11)),(.75,0,lp(nz(d),520)*env(d,.002,.055)),(.40,.004,bp(nz(d),900,3200)*env(d,.001,.022)),(.34,.018,metal(d,205+17*k,9,.13,.86)),(.22,.055,bp(nz(.4),1800,5200)*env(.4,.002,.03)),(.20,.06,crackle(.45,60,.10,400,2600))),.5,.18)),.92,1.9)
def stomp(k):      # 重い機体の足音：地響き
    d=1.1; return fin(body(room(mix((1,0,drop(d,118+6*k,34,.055,dec=.24)),(.9,0,lp(nz(d),380,3)*env(d,.003,.13)),(.5,0,bp(nz(d),500,1900)*env(d,.001,.035)),(.42,.02,metal(d,112+9*k,12,.30,.88)),(.30,.10,metal(.6,310+30*k,8,.10,.85)),(.34,.07,crackle(1.0,110,.22,250,2200)),(.35,.05,lp(nz(1.0),240)*env(1.0,.08,.25))),.9,.24),2.8),.95,2.4)
def slam(k):       # 大鉄槌・大砲：地面が割れる
    d=2.2; return fin(body(room(mix((1,0,drop(d,140,26,.085,dec=.50)),(.95,0,sweep(nz(d),1500,90,1.1,.16)*env(d,.001,.42)),(.75,0,bp(nz(.4),700,5200)*env(.4,.0008,.040)),(.55,.012,metal(1.6,84,16,.62,.90)),(.45,.045,drop(1.4,90,30,.12,dec=.35)),(.55,.09,crackle(2.0,230,.42,220,3200)),(.45,.12,lp(nz(2.0),300)*env(2.0,.10,.55))),1.6,.32),3.0),.97,2.8)
def boom(k,big=0):      # 爆発
    d=2.4 if big else 1.6; s=1.5 if big else 1.; return fin(body(room(mix((.9,0,drop(d,125-8*k,28,.075*s,dec=.34*s)),(1,0,sweep(nz(d),2600,75,1.15,.13*s)*env(d,.002,.34*s)),(.6,0,bp(nz(.3),900,7000)*env(.3,.0006,.030)),(.65,.05,sweep(nz(d),420,60,.9,.3)*env(d,.05,.42*s)*(1+.6*lp(nz(d),14,1)/.03).clip(.2,2)),(.45,.11,crackle(d,190,.36*s,300,4200)),(.30,.03,metal(1.2,140+21*k,12,.32,.86))),1.5*s**.5,.34),2.8),.97,2.6)
def gun(k):        # ライフル：キレのある破裂＋胴鳴り＋遠くの返り
    d=1.0; return fin(body(room(mix((1,0,hp(nz(d),700)*env(d,.0004,.012)),(.95,0,sweep(nz(d),3800,240,1.2,.07)*env(d,.0006,.075)),(1,.001,drop(d,240,46,.022,dec=.12)),(.45,.002,bp(nz(d),320,900)*env(d,.001,.10)),(.24,.045,metal(.5,620+50*k,7,.09,.84)),(.16,.10,metal(.4,980,6,.05,.8))),1.5,.38,180,3400,.03),2.6),.96,3.0)
def mg(k):         # マシンガンの1発
    d=.30; return fin(body(room(mix((1,0,hp(nz(d),900)*env(d,.0004,.007)),(.95,0,sweep(nz(d),3000,320,1.1,.10)*env(d,.0005,.032)),(1,.0005,drop(d,230+16*k,64,.014,dec=.050)),(.30,.022,metal(d,860+70*k,6,.035,.82))),.35,.20),2.4),.92,2.8,tail=.01)
def tat(k):        # 弾が装甲に当たる
    d=.7; return fin(body(room(mix((1,0,drop(d,210,52,.020,dec=.085)),(.9,0,bp(nz(d),700,5200)*env(d,.0005,.022)),(.75,.001,metal(d,330+70*k,11,.17,.90,.02)),(.5,.004,sweep(nz(d),1800,160,1.,.12)*env(d,.002,.09)),(.4,.03,crackle(.6,150,.11,1500,8000))),.6,.22),2.2),.94,2.4)
def hit(k):        # 刃が装甲に食いこむ：ガキィン＋ズドン
    d=1.5; return fin(body(room(mix((1,0,drop(d,185,38,.036,dec=.20)),(.85,0,bp(nz(d),600,7000)*env(d,.0005,.028)),(.95,.002,metal(d,246+24*k,15,.40,.92,.015)),(.55,.004,metal(d,711+60*k,12,.50,.88)),(.6,.02,sweep(nz(d),2400,110,1.1,.14)*env(d,.003,.22)),(.45,.05,crackle(1.2,210,.24,1200,8500)),(.35,.055,metal(.8,150,9,.20,.86))),1.2,.28),2.6),.96,2.5)
def swing(k):      # 大きな刃が空気を切る：低いうなり
    d=.62; t=T(d); e=np.exp(-((t-.20)/.085)**2); return fin(mix((1,0,sweep(nz(d),240,1500,.75)*e),(.75,0,sweep(nz(d),110,420,.6)*np.exp(-((t-.22)/.11)**2)),(.35,0,sweep(nz(d),900,4200,.6)*np.exp(-((t-.19)/.055)**2)),(.35,0,np.sin(TAU*np.cumsum(70+70*e)/SR)*e)),.85,1.8)
def hop(k): d=.7; t=T(d); return fin(room(mix((1,0,sweep(nz(d),260,1100,.8)*env(d,.03,.16)),(.8,0,drop(d,120,55,.05,dec=.12)),(.4,.0,sweep(nz(d),1500,3600,.7)*env(d,.05,.12)),(.3,.02,metal(.4,240,8,.09,.85))),.5,.18),.85,2.)
def boost(k):      # 噴射：ゴォォッ
    d=1.25; t=T(d); e=np.clip(t/.07,0,1)*np.clip((d-t)/.35,0,1); fl=1+.35*lp(nz(d),28,1)/np.abs(lp(nz(d),28,1)).max(); return fin(body(mix((1,0,sweep(nz(d),170,520,1.0)*e*fl),(.55,0,bp(nz(d),700,3400)*e*fl),(.6,0,sat(np.sin(TAU*np.cumsum(62+38*t/d)/SR)+.5*np.sin(TAU*np.cumsum(93+58*t/d)/SR),3)*e),(.8,0,drop(d,150,45,.05,dec=.16)),(.4,0,bp(nz(.3),500,4000)*env(.3,.001,.05))),2.4),.9,2.2)
def servo(k):      # 関節の動く音：ウィーン・ガコン
    d=.62; t=T(d); f=(118+14*k)*(1+.55*np.sin(np.pi*np.clip(t/.34,0,1))); w=sat(np.sin(TAU*np.cumsum(f)/SR)+.6*np.sin(TAU*np.cumsum(f*2.98)/SR)+.35*np.sin(TAU*np.cumsum(f*7.1)/SR),2)*np.clip(t/.03,0,1)*np.clip((.36-t)/.05,0,1); return fin(room(mix((.55,0,lp(w,2600)),(.35,0,bp(nz(d),900,3000)*np.clip(t/.03,0,1)*np.clip((.36-t)/.05,0,1)),(1,.34,drop(.26,170,75,.018,dec=.045)),(.8,.34,metal(.26,285+30*k,9,.07,.86)),(.6,.34,bp(nz(.26),900,4000)*env(.26,.0008,.012))),.3,.14),.72,1.8)
def load(k):       # 装填：ガチャッ・ジャキン
    c=lambda f,v:mix((1,0,drop(.25,230,95,.012,dec=.030)),(1,0,bp(nz(.25),1100,5600)*env(.25,.0005,.010)),(.95,.001,metal(.25,f,9,.06,.86))); return fin(room(mix((.75,0,c(420,1)),(.35,.045,bp(nz(.09),1600,4200)*env(.09,.02,.03)),(1,.13,c(330,1))),.3,.16),.82,2.0)
def charge(k): d=1.0; t=T(d); u=t/d; f=70*(5.2**u); w=sat(np.sin(TAU*np.cumsum(f)/SR)+.5*np.sin(TAU*np.cumsum(f*2.01)/SR)+.3*np.sin(TAU*np.cumsum(f*3.03)/SR),1.5+3); return fin(mix((1,0,w*u**1.6*np.clip((d-t)/.03,0,1)),(.5,0,sweep(nz(d),300,4200,.6)*u**2.4*np.clip((d-t)/.03,0,1))),.75,1.6)
def shing(k): d=1.1; t=T(d); return fin(room(mix((1,0,metal(d,905,14,.60,.93)),(.45,0,metal(d,402,9,.35,.88)),(.55,0,sweep(nz(d),1500,6200,.6,.3)*env(d,.05,.10)),(.4,0,drop(.4,240,110,.03,dec=.07))),.9,.24,300,7000),.62,1.6)
def eye(k): d=.7; t=T(d); return fin(room(mix((1,0,np.sin(TAU*np.cumsum(620+900*(1-np.exp(-t*9)))/SR)*env(d,.01,.13)),(.5,0,np.sin(TAU*np.cumsum(930+1350*(1-np.exp(-t*9)))/SR)*env(d,.01,.10)),(.6,0,drop(d,180,80,.05,dec=.12)),(.3,.0,bp(nz(d),2500,7000)*env(d,.01,.05))),.7,.3,300,6000),.55,1.5)
def ping(k): d=.5; return fin(room(mix((1,0,metal(d,760+240*k,10,.13,.9,.03)),(.7,0,bp(nz(d),1600,7000)*env(d,.0004,.012)),(.7,0,drop(d,260,110,.012,dec=.035))),.4,.2),.62,1.8)
def fly(k): d=.85; t=T(d); e=np.exp(-((t-.30)/.17)**2); return fin(mix((1,0,sweep(nz(d),1500,260,.6)*e),(.8,0,sat(np.sin(TAU*np.cumsum(190-110*t/d)/SR),2)*e),(.4,0,sweep(nz(d),4200,1200,.6)*e)),.8,1.9)
def drill(k):      # ドリル：1秒の回転音（ゲーム側で高さを変える）
    d=1.3; t=T(d); f=96+6*np.sin(TAU*7*t); p=np.cumsum(f)/SR; w=sat(sg.sawtooth(TAU*p)+.8*sg.sawtooth(TAU*p*1.503)+.5*sg.square(TAU*p*3.01),1.6); am=.65+.35*sg.sawtooth(TAU*p/2); return fin(body(mix((1,0,lp(w,3200)*np.clip(t/.03,0,1)),(.6,0,bp(nz(d),700,4200)*am),(.35,0,metal(d,430,9,1.5,.9))),2.4),.85,2.2)
def grind(k): d=.32; t=T(d); return fin(mix((1,0,bp(nz(d),900,6500)*(.4+.6*(sg.square(TAU*(58+9*k)*t)>0))*env(d,.004,.12)),(.9,0,lp(sat(sg.sawtooth(TAU*(105+13*k)*t),2),1800)*env(d,.003,.12)),(.6,0,metal(d,520+90*k,9,.12,.9)),(.5,0,crackle(d,300,.10,2500,9000))),.85,2.3)
# ---- 銃：音程のある音を使わず、破裂（圧力の波）＋太い雑音＋屋外の返りで作る ----
def pop(d,T0,b=1.6): t=T(d); return (1-t/T0)*np.exp(-b*t/T0)
def shot(k,d,ta,crk,tl,bod,mech,drv):
    L=d; low=sat(bp(nz(L),85,430,3)*env(L,.0006,ta*1.15)*3.2,2.2); bl=sweep(nz(L),2400-150*k,170,1.25,.16)*env(L,.0004,ta)
    x=mix((1,0,lp(pop(L,.0021+.0002*k),5200)),(crk,0,bp(nz(L),1100,6800)*env(L,.0003,.0055)),(1,.0004,bl),(bod,.0006,low),(.55,.001,bp(nz(L),240,900)*env(L,.0006,ta*.6)),(.95 if L>.3 else .85,.0008,sat(lp(nz(L),125,3)*env(L,.001,ta*1.3)*9,1.8)),(mech,.030,bp(nz(.2),700,3200)*env(.2,.0008,.009)),(mech*.7,.046,metal(.2,390+45*k,8,.030,.84)))
    if tl:       # まわりの地形からの返り：ドォーン……と低く広がる
        q=lp(bl,900); n=len(x)+n_(1.5); y=np.zeros(n); y[:len(x)]=x; tt=np.arange(n)/SR; y+=tl*.42*bp(R.standard_normal(n),75,760)/.35*np.exp(-np.maximum(0,tt-.05)/.30)*np.clip((tt-.012)/.05,0,1)
        for w,v in((.105,.34),(.185,.24),(.33,.15)): i=n_(w); y[i:i+len(q)]+=tl*v*q/np.abs(q).max()
        x=y
    return fin(x,.96,drv)
def rifle(k): return shot(k,.55,.085,.62,1.0,1.15,.20,3.2)
def mg2(k): return shot(k,.26,.036,.42,0,1.25,.34,3.0)
def mgend(k): return shot(k,.40,.050,.45,.85,1.2,.30,3.0)
# ---- 構える：装甲がガシャッと動いて、ガコンと止まる（モーター音なし）----
def ready(k):
    c=lambda f,w,b:mix((1,0,lp(nz(.3),420,3)*env(.3,.001,.030)),(.85,0,bp(nz(.3),500,2600)*env(.3,.0008,.012)),(b,.002,metal(.3,f,11,w,.84)),(.4,.004,bp(nz(.3),180,520)*env(.3,.001,.045)))
    return fin(room(mix((.55,0,c(310+22*k,.045,.45)),(.30,.05,crackle(.25,130,.07,600,3000)),(.42,.115,c(255+15*k,.040,.40)),(1,.235,c(168+12*k,.075,.60))),.35,.15,150,2600),.82,2.4)
def cock(k):      # 銃の装填：ジャッ・ガチン
    sl=bp(nz(.11),700,3400)*np.clip(T(.11)/.02,0,1)*np.clip((.11-T(.11))/.02,0,1); c=lambda f:mix((1,0,bp(nz(.2),260,2400)*env(.2,.0006,.011)),(.7,.001,metal(.2,f,10,.028,.82)),(.6,0,lp(nz(.2),380)*env(.2,.001,.022)))
    return fin(room(mix((.6,0,c(520)),(.40,.02,sl),(1,.150,c(365))),.25,.12,200,3000),.82,2.6)
def zipp(k): d=.7; t=T(d); e=np.exp(-((t-.24)/.13)**2); return fin(mix((1,0,sweep(nz(d),1700,300,.8)*e),(.6,0,sweep(nz(d),420,130,.7)*e)),.75,1.8)
Q=dict(step=(step,3),stomp=(stomp,3),slam=(slam,1),boom=(boom,3),boomL=(lambda k:boom(k,1),2),gun=(gun,2),tat=(tat,3),hit=(hit,3),swing=(swing,2),hop=(hop,1),boost=(boost,1),load=(load,1),charge=(charge,1),ping=(ping,3),fly=(fly,1),drill=(drill,1),grind=(grind,3),rifle=(rifle,3),mg2=(mg2,5),mgend=(mgend,2),ready=(ready,3),cock=(cock,2),zipp=(zipp,1))
J={}; A=[np.zeros(n_(.1))]; pos=n_(.1)
for n,(f,c) in Q.items():
    J[n]=[]
    for k in range(c):
        x=f(k); assert np.isfinite(x).all(),n; J[n].append([round(pos/SR,4),round(len(x)/SR,4)]); wavfile.write(f'se/{n}{k}.wav',SR,(x*32000).astype('int16')); A+=[x,np.zeros(n_(.08))]; pos+=len(x)+n_(.08)
a=np.concatenate(A); wavfile.write('se/all.wav',SR,(a*32000).astype('int16')); subprocess.run('ffmpeg -y -loglevel error -i se/all.wav -ac 1 -b:a 112k e2page/battle2/se.mp3',shell=True,check=True); json.dump(J,open('e2page/battle2/se.json','w'),separators=(',',':')); print(round(len(a)/SR,1),'秒')
