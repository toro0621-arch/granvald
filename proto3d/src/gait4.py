"""第2話から増えた機体の歩き・走り（gait3 の仕組みに、機体ごとの重さを足す）"""
import math,gait3
gait3.CF.update(cannon=dict(w=.88,toe=11,hz=5.50,sink=1.05,slow=.86,lift=.82,lean=6,nod=7,sway=.40,arm=.45,roll=4.5),
                graywolf=dict(w=1.42,toe=15,hz=4.80,sink=1.10,slow=.88,lift=1.0,lean=13,nod=10,sway=.72,arm=.55,roll=7))
gait3.RF.update(cannon=dict(w=.72,toe=8,hz=5.44,sink=1.05,slow=.52,lean=11,nod=8,sway=.30,arm=.6,roll=4.5),
                graywolf=dict(w=1.25,toe=13,hz=4.72,sink=1.15,slow=.50,lean=24,nod=11,sway=.50,arm=.6,roll=7))
def fix(name,I,p,T,run):
    """歩いている間の腕：キャノンは砲をささえたまま、グラウヴォルフは大鉈をかついだまま、ガトリングの腕を振る"""
    s=math.cos(math.pi*(T-.05)); b=math.cos(2*math.pi*(T-.25)); p=dict(p); p['kn']=.10 if name=='graywolf' else .06
    if name=='cannon':
        p['tr']=(p['tr'][0]*.8,p['tr'][1]*.7,p['tr'][2]*.55); p['hL']=(2.15,1.05+.45*s,.10-.10*b); p['sn']=(-.75,.80,.05); p['hd']=(p['hd'][0],0,-4+p['hd'][2]*.5)
    else:
        p['tr']=(p['tr'][0]+(8 if run else 6),p['tr'][1],p['tr'][2]*.8+2); p['hd']=(p['hd'][0]-(12 if run else 9),0,p['hd'][2]); r=1.5 if run else 1.0
        p['hR']=(3.75,.55-r*s,-.20-.12*b+(.25 if run else 0)); p['wR']=(0,.35+(.35 if run else 0)-.25*s,-1); p['uR']=I.get('uR',(0,1,0)); p['eR']=I['eR']
        for k in('hL','eL','wL','uL'): p[k]=I[k]
        p['wL']=(.34,-1.05 if run else -.85,.55); p['tr']=(*p['tr'][:2],p['tr'][2]*1.35)
        p['hL']=(I['hL'][0],I['hL'][1]+.30*s,I['hL'][2]-.10*b)
    e=.0125 if name=='graywolf' else .0065      # けり出すつま先が地面にもぐらないように
    for k in('fR','fL'): f=p[k]; p[k]=(f[0],f[1],f[2]+e*max(0,f[4]),f[3],f[4])
    return p
def make(name,I,m,run=False):
    f,dist=(gait3._run0 if run else gait3.make)(name,I,m); return (lambda T:fix(name,I,f(T),T%2,run)),dist
