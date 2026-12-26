"""頭：頭部詳細の px から。u=中心から横、x=横の図、y=高さ"""
from lib import *
import tone
from skin import *
S=.00530;TOPZ=5.875
def Q(u,x,y):return V((u*S,(x-535)*S,(290-y)*S))
Q.inv=lambda p:((227+p.x/S,290-p.z/S),(535+p.y/S,290-p.z/S),(834-p.x/S,290-p.z/S))
SY=lambda L:[Q(g*u,x,y) for g in(-1,1) for u,x,y in L]
F=(0,1,0);BK=(0,-1,0);RS=(1,0,0);LS=(-1,0,0);TAU=2*math.pi
def lerp(T,x):
    for (a,b),(c,d) in zip(T,T[1:]):
        if x<=c:k=(x-a)/(c-a);k=k*k*(3-2*k);return b+(d-b)*k
    return T[-1][1]
def helmet():
    N=72;R=[]
    for y,f,b,w in((146.3,533,548,5),(147.2,521,559,14),(150,505,573,24),(155,489.5,584,33.5),(162,477.5,594,43),(172,469,601.5,50.5),(184,464.5,606,56.5),(198,461,608.5,60),(219,459.5,609.5,61.5)):
        R.append([Q(w*math.sin(t),(f+b)/2-(b-f)/2*math.cos(t),y) for t in [TAU*i/N for i in range(N)]])
    dome=loft(R[::-1],'navy',bev=0,smooth=60)
    yb=[(0,203.5),(95,218),(180,209.5)];ye=[(0,224),(60,230),(110,247),(180,241)]
    def ring(k,du=0,dy=0):
        L=[]
        for i in range(N):
            t=TAU*i/N;a=math.degrees(t if t<=math.pi else TAU-t);y=lerp(yb,a)+(lerp(ye,a)-lerp(yb,a))*k;e=k**1.15
            rx=62+6.5*e+du;ry=(76+(21 if a<90 else 16)*e*(abs(math.cos(t))**.4 if a>0 else 1)) +du;L.append(Q(rx*math.sin(t),534.5-ry*math.cos(t),y+dy))
        return L
    brim=loft([ring(0),ring(.12,.6),ring(.35,.6),ring(.6,.5),ring(.8,.3),ring(1),ring(1,-.2,2.4),ring(1,-5,2.2),ring(.5,-5,3),ring(0,-6,4)],'navy',cap=False,bev=0,smooth=48)
    k=ring(0,.15,-.2);sweep(k,[V((p.x,p.y,.004)) for p in k],.0085,.002,'dark',closed=True,bev=0)
    for g in(-1,1):
        r=(-g,0,0);X=lambda x,y:Q(g*300,x,y)
        line(dome,[X(546+43.5*math.cos(a),220-41*math.sin(a)) for a in [math.pi*(.045+.91*i/22) for i in range(23)]],r,.0075)
        for x,y in((503,194.5),(499,205),(588,198),(591,207.5)):rivet(dome,X(x,y),r,.011)
        # ほおの板と耳
        hull([Q(g*u,x,y) for u,L in((50,((506,226),(508,243),(523,267),(562,263),(576,250),(590,240),(585,226))),(61,((511,227),(512,242),(526,262),(560,259),(572,248),(580,240),(576,227)))) for x,y in L],'navy',bev=.008)
        lathe(Q(g*56,547,225),Q(g*83.5,547,225),[(0,24.5*S),(.30,25*S),(.62,24*S),(.72,21*S),(.74,18*S),(.92,17.6*S),(1,14.5*S)],'navy',n=56,bev=.004)
        for a in(45,135,225,315):p=Q(g*83.4,547+12.5*math.cos(math.radians(a)),225+12.5*math.sin(math.radians(a)));lathe(p-V((g*.004,0,0)),p+V((g*.003,0,0)),[(0,.0055),(1,.0055)],'dark',n=8,bev=0)
        hull([Q(g*u,x,y) for u in(64,76) for x,y in((542,190),(554,190),(541,206),(555,206))],'navy2',bev=.010)
        T=127 if g>0 else 131;lathe(Q(g*70,548,206),Q(g*70,548,T),[(0,5.2*S),(.17,5.2*S),(.20,4.0*S),(.24,3.5*S),(.80,2.9*S),(.805,3.7*S),(.87,3.7*S),(.875,2.9*S),(.88,3.6*S),(.985,3.5*S),(1,2.2*S)],'gray2',n=20,bev=0,smooth=40)
def face():
    # 中身
    hull(SY([(44,498,226),(50,520,226),(50,575,226),(44,502,262),(46,520,264),(44,575,258),(30,500,272)]),'inner',bev=.008)
    # 目の窓
    vis=[]
    for y,k in((224,1),(238,.985),(253,.95)):vis.append([Q(43*k*math.sin(a),510-43*k*math.cos(a),y) for a in [math.radians(-86+172*i/28) for i in range(29)]])
    loft(vis,'glass',cap=False,closed=False,out=lambda p:V((p.x,p.y+.12,0)),bev=0,solid=.015,smooth=60)
    for g in(-1,1):
        a=math.radians(30)*g;p=Q(43*math.sin(a),510-43*math.cos(a),232.5);n=V((math.sin(a)*.75,-math.cos(a),0)).normalized()
        lathe(p-n*.012,p+n*.008,[(0,11*S),(.6,10.6*S),(1,8*S)],'gray2',n=32,bev=0);lathe(p,p+n*.020,[(0,9*S),(.5,8.4*S),(1,4*S)],'glow',n=32,bev=0)
    # マスク
    mk=hull(SY([(41,500,240),(41,507,239),(18,467,250.5),(15,457,259),(13,448,273),(14.5,457,289.5),(14,464,291.5),(24,474,282),(34,485,278),(39,508,272),(40,508,252),(37,484,264)]),'navy',bev=.009)
    for g in(-1,1):line(mk,[Q(g*17,0,250.8),Q(g*13.5,0,264),Q(g*13,0,273),Q(g*15.5,0,289)],F,.0065)
    n=(Q(0,457,289.5)-Q(0,448,273)).normalized();nn=V((0,n.z,-n.y));nn=nn if nn.y<0 else -nn
    f=lambda u,k,h:Q(0,448,273).lerp(Q(0,457,289.5),k)+V((u*S,0,0))+nn*h
    hull([f(g*u,k,h) for g in(-1,1) for u,k in((8.5,.10),(11,.90)) for h in(-.01,.0025)],'dark',bev=.002)
    for i in range(4):k=.22+i*.18;w=8.2+2.5*k;hull([f(g*w,k+d,h) for g in(-1,1) for d in(-.045,.045) for h in(0,.0065)],'gray2',bev=.0015)
    q=[f(*p,.003) for p in((-8.8,.05),(8.8,.05),(11.8,.95),(-11.8,.95))];sweep(q,[nn]*4,.010,.006,'navy',closed=True,bev=.002)
    # ほおへつながる管
    for g in(-1,1):
        a=Q(g*20,461,268);b=Q(g*33,478,266);lathe(a,b,[(0,9.6*S),(.45,9.6*S),(.5,8.6*S),(.75,8.6*S),(.8,7.4*S),(1,7.4*S)],'navy',n=28,bev=.003)
        hose([Q(g*30,473,266.5),Q(g*41,485,263.5),Q(g*50,498,258),Q(g*55,508,247),Q(g*55.5,512,234),Q(g*54,513,220)],5.6*S,'gray',k=2,rib=.09)
        hull([Q(g*u,x,y) for u,x,y in((41,488,222),(46,492,222),(45,498,242),(41,494,242),(41,500,222),(45,503,242))],'navy2',bev=.004)
    # 後ろの下がわ：放熱の口
    vt=hull(SY([(46,560,240),(22,588,240),(46,572,240),(44,560,264),(22,590,262),(40,578,264),(22,560,268)]),'gray2',bev=.008)
    hull(SY([(16,592,240),(16,594,258),(16,570,262),(16,570,240)]),'gray2',bev=.006)
    for g in(-1,1):
        for i in range(5):slot(vt,Q(g*(24+i*4.4),0,244),Q(g*(25+i*4.2),0,255),BK,.010)
    for y in(247,253,257):line(PARTS[-1],[Q(-13,0,y),Q(13,0,y)],BK,.006) if 0 else None
def neck():
    """首と、青いえり輪（胴のほうにつく）"""
    a,b=Q(0,540,258),Q(0,546,312);lathe(a,b,[(0,34*S),(.18,34*S),(.2,37*S),(.36,37*S),(.38,34*S),(.42,38*S),(.62,38*S),(.64,35*S),(.68,39*S),(1,39*S)],'inner',n=40,bev=.003)
    for g in(-1,1):
        hose([Q(g*22,502,262),Q(g*25,501,276),Q(g*23,503,290),Q(g*19,505,304),Q(g*18,508,316)],4.6*S,'gun',k=2,rib=.10)
        hose([Q(g*22,583,262),Q(g*24,586,272),Q(g*24,586,284),Q(g*24,584,296)],4.6*S,'gun',k=2,rib=.10)
    # えり輪：後ろが高く、前が低い。前はとぎれて、細い板でつながる
    def P(t,k,y01):   # t=0 前
        c=math.cos(t);n=(abs(math.sin(t))**2.6+abs(c)**2.6)**(-1/2.6);x=541-67*c*n*k;top=292.5-16.5*(x-541)/67;return Q(60*math.sin(t)*n*k,x,top+y01*(18 if c<0 else 22)+(0))
    T=[math.radians(24+312*i/40) for i in range(41)];rg=[]
    for t in T:rg.append([P(t,.86,.10),P(t,.90,0),P(t,1.0,.85),P(t,.94,1.0),P(t,.84,.95)])
    loft([[r[j] for r in rg] for j in(0,1,2,3,4,0)],'navy',cap=False,closed=False,out=None,bev=.004,smooth=40) if 0 else mesh([p for r in rg for p in r],[(i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j) for i in range(40) for j in range(5)]+[tuple(range(5)),tuple(range(200,205))],'navy',bev=.006,ang=32,smooth=42)
    c=PARTS[-1]
    fb=hull(SY([(33,478,316),(33,473,330),(33,482,332),(33,487,318)]),'navy',bev=.006)
    for g in(-1,1):rivet(fb,Q(g*20,0,325),F,.012);slot(c,Q(g*23,0,283),Q(g*23,0,293),BK,.018)
    for g in(-1,1):
        for x,y in((488,322),(499,315)):rivet(c,Q(g*300,x,y),(-g,0,0),.012)
def build_local():
    BONE[0]='head';helmet();face();BONE[0]='body';neck();tone.paint(PARTS,'head_body',Q.inv)
def head():
    n0=len(PARTS);BONE[0]='head';helmet();face();BONE[0]='body';neck();tone.paint(PARTS[n0:],'head_body',Q.inv);T=M.Translation(V((0,-.14,TOPZ-(290-146)*S)))
    for p in PARTS[n0:]:p.data.transform(T)
