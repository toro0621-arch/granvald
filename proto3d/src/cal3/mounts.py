"""武器をしまう金具（武装懸架・マウント機構のとおり）。ライフル＝背中の右、マシンガン＝腰の後ろ"""
from lib import *
from rig import STOW
def bolt(p,n,r=.026,m='gun'):
    p,n=V(p),V(n).normalized();lathe(p-n*.01,p+n*.012,[(0,r),(.75,r),(1,r*.8)],m,n=14,bev=0);lathe(p+n*.0122,p+n*.0126,[(0,r*.5),(1,r*.5)],'dark',n=8,bev=0)
def B(c,sz,m='gun',b=.007,**k):return box(c,sz,m,bev=b,**k)
def rifle():
    o,f,u=[V(q) for q in STOW['rifle']];gx,gy=o.x,o.y;Z=lambda t:o.z-t          # 銃は真下を向く。上面は体の中心側
    BONE[0]='body';X0=-.495
    # 背中の右の面から出る台と、四すみをボルトで留めた板
    hull([(-.40,.10,4.92),(-.40,.40,4.88),(-.40,.10,4.46),(-.40,.38,4.44),(X0,gy-.17,4.90),(X0,gy+.12,4.90),(X0,gy-.17,4.48),(X0,gy+.12,4.48)],'navy2',bev=.010)
    ch=.035;pl=[(y,z) for y,z in((-.19,.25+ch-.035),(-.155,.25),(.155,.25),(.19,.215),(.19,-.215),(.155,-.25),(-.155,-.25),(-.19,-.215))]
    hull([(x,gy+y,4.69+z) for x in(X0+.005,X0-.035) for y,z in pl],'mount',bev=.007)
    for y in(-.15,.15):
        for z in(-.205,.205):bolt((X0-.035,gy+y,4.69+z),(-1,0,0))
    B((X0-.05,gy,4.69),(.04,.16,.30),'gun');B((X0-.072,gy,4.69),(.02,.07,.17),'gold',.004)                        # まん中のロック金具
    # 4本の爪：根もとは灰色、先は金。銃の本体を左右から挟む
    for g in(-1,1):
        for z in(4.815,4.565):
            y=gy+g*.100
            B((-.605,y,z),(.17,.050,.092),'mount');hull([(x,gy+g*a,z+h) for h in(-.050,.050) for x,a in((-.665,.072),(-.665,.130),(-.835,.074),(-.835,.128))],'gold',bev=.007)
            hull([(x,gy+g*a,z+h) for h in(-.050,.050) for x,a in((-.845,.128),(-.812,.128),(-.845,.050),(-.812,.058))],'gold',bev=.006)
            bolt((-.60,gy+g*.126,z),(0,g,0),.020);bolt((-.75,gy+g*.128,z),(0,g,0),.024,'mount')
        lathe((-.575,gy+g*.100,4.60),(-.575,gy+g*.100,4.78),[(0,.016),(1,.016)],'mount',n=12)               # ちょうつがいの軸
    # 上のロックレバー
    L=[V((-.54,gy+.02,4.93)),V((-.60,gy+.035,4.985)),V((-.64,gy+.035,5.05)),V((-.635,gy+.03,5.115))]
    for a,b in zip(L,L[1:]):hull([p+V((x,y,0)) for p in(a,b) for x in(-.016,.016) for y in(-.028,.028)],'gold',bev=.006)
    cyl((-.54,gy-.035,4.925),(-.54,gy+.06,4.925),.026,'mount',n=14)
    # 銃の側：爪がはまる金の座と、先台の防振ダンパー
    BONE[0]='rifle';s=f.cross(u);P=lambda x,y,z:o+s*x+f*y+u*z
    for g in(-1,1):
        for z in(4.815,4.565):t=o.z-z;hull([P(g*a,t+q,h) for a,qq in((.050,.034),(.068,.026)) for q in(-qq,qq) for h in(-.02,.06)],'gold',bev=.004)
    lathe(P(-.115,1.56,.055),P(.115,1.56,.055),[(0,.024),(.12,.030),(.88,.030),(1,.024)],'gun',n=16);hull([P(x,1.56+q,h) for x in(-.092,.092) for q in(-.030,.030) for h in(.02,.088)],'gold',bev=.006)
def mg():
    o,q,u=[V(k) for k in STOW['mg']];n=V((0,1,0));BONE[0]='hip';P=lambda t,y,h:o+q*t+u*h+n*y     # t＝銃身にそって y＝後ろ h＝上
    zc=3.60;yb=.335
    # 腰の台座：厚い板と、耳が4つ出た板
    hull([(x,y,z) for x in(-.12,.12) for y,z in((.22,3.78),(.30,3.76),(.33,3.44),(.22,3.40))],'navy2',bev=.012)
    for g in(-1,1):hull([(g*x,y,zc+z) for y in(yb-.02,yb+.022) for x,z in((.02,.055),(.02,-.055),(.13,.16),(.13,-.16),(.165,.125),(.165,-.125),(.095,.165),(.095,-.165),(.10,.03),(.10,-.03))],'mount',bev=.008);[bolt((g*.125,yb+.022,zc+z),(0,1,0),.022) for z in(-.125,.125)]
    piv=lambda c,r,h,m='mount':lathe(c-V((0,0,h)),c+V((0,0,h)),[(0,r*.9),(.08,r),(.92,r),(1,r*.9)],m,n=24)
    A=V((0,yb+.075,zc));Bp=V((.145,.475,zc-.01));Cc=P(1.00,-.175,.0)
    for z in(.058,-.058):hull([A+V((x,y,z+h)) for x in(-.05,.05) for y in(-.07,.0) for h in(-.020,.020)],'mount',bev=.006);piv(A+V((0,0,z)),.058,.022)
    piv(A,.030,.092,'gun');k=(Bp-A).normalized();w=V((-k.y,k.x,0));hull([p+w*a+V((0,0,h)) for p in(A,Bp) for a in(-.036,.036) for h in(-.034,.034)],'mount',bev=.008);piv(A,.050,.034);piv(Bp,.066,.046);piv(Bp,.030,.054,'gun')
    # 伸びる腕：太い筒から細い筒が出る
    k=(Cc-Bp).normalized();w=V((-k.y,k.x,0)).normalized();v=k.cross(w);L=(Cc-Bp).length
    def bar(a,b,r,h,m,bv=.006):return hull([Bp+k*L*t+w*x*r+v*y*h for t in(a,b) for x in(-1,1) for y in(-1,1)],m,bev=bv)
    bar(.05,.58,.038,.040,'mount');bar(.10,.56,.041,.012,'dark',0);bar(.50,.66,.050,.052,'gun');bar(.60,.97,.027,.030,'mount');bolt(Bp+k*L*.58+v*.05*(1 if v.z>0 else -1),v if v.z>0 else -v,.018,'mount')
    # 先の受け金具：銃の本体を上下から挟む
    piv(Cc,.055,.050);D=lambda t,y,h:P(1.00+t,y,h)
    hull([D(t,y,h) for t in(-.15,.15) for y in(-.135,-.085) for h in(-.105,.105)],'mount',bev=.010)
    for t in(-.105,.105):
        hull([D(t+a,y,h) for a in(-.034,.034) for y,h in((-.135,.10),(-.085,.10),(-.135,.185),(-.085,.185),(-.10,.19))],'mount',bev=.007);hull([D(t+a,y,h) for a in(-.034,.034) for y,h in((-.12,.160),(-.12,.190),(.055,.160),(.055,.190))],'mount',bev=.007);hull([D(t+a,y,h) for a in(-.034,.034) for y,h in((.030,.125),(.055,.125),(.030,.188),(.055,.188))],'gold',bev=.005)
    for t in(-.10,.02):hull([D(t+a,y,h) for a in(-.030,.030) for y,h in((-.13,-.09),(-.09,-.09),(-.12,-.165),(-.12,-.140),(.050,-.165),(.050,-.140))],'mount',bev=.007)
    # 締めるレバー
    a=D(-.17,-.10,.0);lathe(a-u*.055,a+u*.055,[(0,.030),(.1,.036),(.9,.036),(1,.030)],'gun',n=18);hull([a+u*h+V((x,y,0)) for h,yy,xx in((.03,.030,.026),(-.05,.034,.028),(-.21,.022,.020)) for x in(-xx-(.05 if h<-.1 else 0),xx-(.05 if h<-.1 else 0)) for y in(-yy,yy)],'gold',bev=.007)
