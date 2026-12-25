# 第6話「鉄の護送」：細長い峠道。東は高い崖、西は谷へ落ちる崖
SRC=["MMFPPPPFMM","MFPPPPPPFM","MMFPPPPFMM","MFFPPPPFFM","MMPPPPPPMM","MFPPPPPPFM","MMFPPPPFMM","MFPPPPPPFM","MMFPPPPFMM","PFPPPPPPFP","MPPPPPPPPM","PFPPPPPPFP"]
MG=up(SRC,23)
RP=[(11.5,-30),(10.6,-6),(11,1),(11,5),(13.2,7),(13.2,11),(10.8,14),(10.8,18),(13,20.5),(13,23),(11.2,25.5),(11,30),(12.5,50)]
ROADS=[(.24,0,RP)]
GRAV=1
def mid(y): return min((abs(y-(a[1]+(b[1]-a[1])*k/8)),a[0]+(b[0]-a[0])*k/8) for a,b in zip(RP,RP[1:]) for k in range(9))[1]*.35+11.5*.65
def side(x,y): return x-mid(y)
def outer(x,y):
    d=side(x,y); w=7.5+1.6*nz_(x,y,.2,5)
    if wpos(x,NY-1-y)[1]>232+10*nz_(x,y,.1,3): return 'M'
    if abs(d)<w-2: return 'P' if nz_(x,y,.3,9)<.2 or rdist(x,y,RP)<1.3 else 'F'
    if abs(d)<w-.6: return 'F'
    n=nz_(x,y,.15,33)+.35*nz_(x,y,.4,12)
    if d>0: return 'M' if (d-w<3.5 and n>-.3) or n>.08 else 'F' if nz_(x,y,.32,4)>-.25 else 'P'
    if d>-13.5+1.5*nz_(x,y,.3,2): return 'M'
    return 'F' if nz_(x,y,.25,8)>-.30 else 'P'
def ground(x,y):
    d=side(x,y)
    if d>0: return max(0,min(17,(d-8.0+1.0*nz_(x,y,.3,2))*1.15))
    e=-d; return max(0,min(.9,(e-8)*.5)) if e<12.6 else max(-15,-3.0-(e-12.6)*1.5-1.5*nz_(x,y,.3,6))
def cragk(x,y):
    d=side(x,y); ins=0<=x<NX and 0<=y<NY; n=max(0,nz_(x,y,.15,33)-.05)
    if d>0: return .8+(3.0*n if not ins else min(.7,max(0,d-6)*.09))
    return .40 if d>-12 else .55
def CLEAR(x,y): return False
def build():
    # 峠の石積みの欄干（西がわの崖のふち）・道標・落石・古い見張り塔
    put(tower(1.9,5.2,seed=5),18.0,2.0) if MG[2][18]=='M' else None
    ps=Pk(); ps.box('lg',(0,0,1.3),(.22,.22,2.6)); ps.box('dr',(.5,-.12,2.2),(1.5,.1,.42),M.Rotation(.12,3,'Y')); ps.box('dr',(-.4,-.12,1.65),(1.3,.1,.4),M.Rotation(-.15,3,'Y'))
    for x,y in((9.4,6.3),(14.7,21.6)): put(ps,x,y,0,1.3)
    for x,y in((15.3,8.6),(8.6,12.4),(15.6,16.4),(8.3,20.3),(15.8,24.6),(8.9,2.6),(8.2,7.6),(16.2,3.4),(15.9,12.6),(8.4,16.9),(16.1,20.2),(8.6,24.9),(14.9,1.2),(9.6,9.7),(12.4,17.2),(14.8,14.4)):
        for k in range(6):
            a,b=x+Z.uniform(-.9,.9),y+Z.uniform(-.9,.9); X,Y=at(a,b); n=rock(X,Y,gh(a,b),Z.uniform(.4,1.2)*(1.3 if k==0 else .7)); rec('rock',Y,n)
    br=Pk(); [br.box('wd',(Z.uniform(-1,1),Z.uniform(-.6,.6),.1+.1*k),(1.8,.14,.12),M.Rotation(Z.uniform(0,3),3,'Z')) for k in range(6)]; put(br,9.3,15.6,0,1.2); put(cart(),9.2,16.1,-20,1.2,z=.1)
    reeds()
