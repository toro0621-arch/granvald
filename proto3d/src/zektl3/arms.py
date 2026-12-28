"""腕：資料の拡大（3.1倍、y は 80px から）の px。u=外へ（右腕で作って左へ写す）、x=横の図（右が前）"""
from lib import *
import tone,hand as HN
from body import bolt,pit,slab,np_plane,SH
import weapon as WP
SW_,SA,Y0=.0024,.00222,255
F=(0,1,0);BK=(0,-1,0);RS=(1,0,0);LS=(-1,0,0)
HN.HS=.0029
q=lambda u,x,y:V((-u*SW_,-(x-240)*SW_,(Y0-y)*SA))
def inv(p):y=80+(Y0-p.z/SA)/3.1;return (130+(405+p.x/SW_)/3.1,y),(450+(240-p.y/SW_)/3.1,y),(780+(42-p.x/SW_)/3.1,y)
H=lambda L,m='yel',**k:hull([q(*p) for p in L],m,**k)
def riv(o,L,ray,r=.022,m='rivet'):
    for p in L:rivet(o,q(*p),ray,r,m)
hd=lambda y:173+30*(y-30)/395                       # 肩アーマーの前後の半分の幅
def shoulder(stripe):
    # 正面の形：上が平ら→ななめ→外→下のななめ。内がわと下はあいている
    P=[(0,58),(222,30),(323,115),(363,352),(312,424),(46,404)];n=len(P);vs=[q(u,240+s*hd(y),y) for s in(1,-1) for u,y in P]
    fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+1,n+i+1,n+i) for i in range(4)];c=q(170,240,230)
    A=mesh(vs,fs,'yel',out=lambda p:p-c,solid=.062,bev=.016,seg=3,ang=20)
    for s in(1,-1):riv(A,[(218,0,72),(45,0,92),(322,0,346),(68,0,358)],F if s>0 else BK,.026)
    riv(A,[(900,x,y) for x,y in((103,142),(393,153),(77,305),(408,316))],RS,.026)
    if stripe:
        k=lambda x,y:(1,((x-985)/345*363),30+(y-262)/353*395);a,b,c_,d=[k(*p) for p in((1207,322),(1145,565),(1105,560),(1165,325))]
        decal([A],[q(a[1],0,a[2]),q(b[1],0,b[2])],[q(d[1],0,d[2]),q(c_[1],0,c_[2])],F,'redp',.0035)
        decal([A],[q(900,x,y) for x,y in((242,120),(300,280))],[q(900,x,y) for x,y in((200,120),(258,280))],RS,'redp',.0035)
    # 中：四角い関節の箱と軸
    H([(u,240+s*a,y) for s in(-1,1) for u,a,y in((22,86,168),(22,108,190),(22,102,372),(22,84,392),(285,86,168),(285,108,190),(285,102,372),(285,84,392))],'met',bev=.014,seg=3)
    a,b=q(24,240,255),q(-14,240,255);lathe(a,b,[(0,76*SA),(.3,76*SA),(.34,68*SA),(.62,66*SA),(.66,58*SA),(1,56*SA)],'met2',n=56,bev=0,smooth=32);lathe(q(0,240,255),q(-64,240,255),[(0,46*SA),(1,46*SA)],'met',n=44,bev=0)
    for s in(-1,1):H([(u,240+s*a,y) for u in(60,250) for a in(110,150) for y in(180,330)],'met2',bev=.01)
    H([(u,240+s*70,y) for s in(-1,1) for u in(60,230) for y in(88,170)],'met2',bev=.01)
EB=(158,226,622)                                      # ひじ
def upper():
    T=H([(u,x,y) for u,x,y in((58,190,330),(220,190,330),(58,300,330),(220,300,330),(56,176,415),(222,176,415),(56,315,415),(222,315,415),(66,160,430),(214,160,430),(66,332,430),(214,332,430),(76,158,520),(226,158,520),(70,320,535),(222,320,535),(84,176,556),(216,176,556),(82,300,566),(214,300,566),(52,196,420),(50,300,420),(58,196,520),(58,300,530),(230,200,515),(230,300,525))],'yel',bev=.013,seg=3)
    line(T,[q(u,0,y) for u,y in((190,548),(190,512),(100,512),(100,548))],F,.010);line(T,[q(u,0,y) for u,y in((190,540),(190,500),(100,500),(100,540))],BK,.010)
    H([(u,x,y) for u in(98,192) for x,y in((182,530),(300,530),(196,600),(280,600))],'met2',bev=.008)
    # ひじ：両わきの丸い軸と、まん中の金具
    u0,x,y=EB
    for g in(-1,1):
        o=lambda k:q(u0+g*k,x,y)
        lathe(o(40),o(108),[(0,70*SA),(.03,78*SA),(.55,80*SA),(.60,76*SA),(.88,74*SA),(1,66*SA),(1,50*SA),(.90,48*SA),(.90,36*SA),(1,34*SA),(1,.001)],'met',n=60,bev=0,smooth=32);sweep([o(108)+V((0,.03,-.03)),o(108)-V((0,.03,-.03))],[V((-g,0,0))]*2,.012,.002,'dark',bev=0)
        H([(u0+g*k,x+a,y+b) for k in(20,36) for a,b in((-60,-46),(62,-54),(80,0),(70,66),(-50,60))],'met',bev=.008)
    lathe(q(u0-44,x,y),q(u0+44,x,y),[(0,60*SA),(1,60*SA)],'met2',n=40,bev=0);H([(u0+a,x+b,y+c) for a in(-15,15) for b,c in((30,-74),(76,-70),(80,-30),(30,-30))],'met2',bev=.006);H([(u0+a,x+b,y+c) for a in(-15,15) for b,c in((30,54),(74,54),(74,84),(30,84))],'met2',bev=.006)
    # 外がわの後ろをまわる管
    hose([q(216,178,432),q(246,122,470),q(262,78,530),q(266,58,600),q(262,70,668),q(252,106,714),q(236,150,746)],15*SA,'met2',n=16,k=6,rib=.15)
def fore():
    R8=lambda y,u0,u1,x0,x1,c,d:[q(u,x,y) for u,x in((u0+c,x1),(u1-c,x1),(u1,x1-d),(u1,x0+d),(u1-c,x0),(u0+c,x0),(u0,x0+d),(u0,x1-d))]
    T=loft([R8(692,92,240,146,302,22,22),R8(722,72,276,120,334,26,28),R8(876,82,296,146,362,28,30),R8(910,96,286,166,352,28,30)],'yel',bev=.014,seg=3,ang=14)
    loft([R8(904,100,280,172,346,26,28),R8(950,104,274,182,340,26,28),R8(968,114,264,192,330,26,28)],'yel',bev=.010,seg=3,ang=16)
    L=lambda P,ray:line(T,[q(*p) for p in P],ray,.010)
    L([(100,0,834),(262,0,831)],F);L([(262,0,831),(291,0,828)],F);L([(900,158,848),(900,352,827)],RS);L([(-900,168,846),(-900,338,828)],LS);L([(218,0,700),(218,0,740),(112,0,748),(112,0,702)],F)
    riv(T,[(900,195,752),(900,272,738)],RS,.024);riv(T,[(-900,195,752),(-900,272,738)],LS,.024)
    # ひじの後ろの板
    p=H([(u,x,y) for u in(96,218) for x,y in((122,574),(140,560),(104,612),(104,664),(122,700),(150,712),(150,690))],'yel',bev=.012,seg=3);riv(p,[(u,0,592) for u in(122,194)],BK,.020);H([(u,x,y) for u in(108,206) for x,y in((130,640),(130,730),(190,700),(190,730))],'met2',bev=0)
    lathe(q(188,256,955),q(188,262,1012),[(0,50*SA),(.5,50*SA),(.52,44*SA),(1,44*SA)],'met2',n=36,bev=0,smooth=32)
WR0=(188,262,1020)
PS=q(150,240,255);SPR=M.Translation(PS)@M.Rotation(math.radians(6.5),4,'Y')@M.Translation(-PS);qr=lambda *a:SPR@q(*a)
# 8面図：上腕は少し後ろへ、前腕は少し前へ。ひじが体のまん中より後ろにくる
EL=(M.Translation(PS)@M.Rotation(math.radians(9),4,'X')@M.Translation(-PS)@SPR)@q(*EB)
TU=M.Translation(PS)@M.Rotation(math.radians(9),4,'X')@M.Translation(-PS)@SPR;TF=M.Translation(EL)@M.Rotation(math.radians(-10),4,'X')@M.Translation(-(SPR@q(*EB)))@SPR;qf=lambda *a:TF@q(*a)
WR=qf(*WR0);PADM=M.Translation(V((0,.03,.035)))
SX=.765
mir=lambda v:V((-v.x,v.y,v.z))
PV={}
def armor(side):
    n=len(PARTS);BONE[0]='arm_R';shoulder(side=='L');k=len(PARTS);upper();k2=len(PARTS);BONE[0]='fore_R';fore();tone.paint(PARTS[n:],'arm',inv)
    for p in PARTS[n:k]:p.data.transform(PADM)
    for i,p in enumerate(PARTS[k:]):p.data.transform(TU if k+i<k2 else TF)
    if side=='L':o=PARTS[n:];mirror(o);[D.objects.remove(p) for p in o];del PARTS[n:n+len(o)]
    s=V((-SX if side=='R' else SX,SH.y+.05,SH.z))
    for p in PARTS[n:]:p.data.transform(M.Translation(s))
    return s
LD=V((-.10,-.70,-.70)).normalized()                  # 槍の先の向き
def build():
    s=armor('R');w=s+WR;U=V((-.05,.02,-1)).normalized();W=LD;Bk=V((-1,.04,0))
    Uo=(U-W*U.dot(W)).normalized();Bo=(Bk-W*Bk.dot(W)-Uo*Bk.dot(Uo)).normalized();G=w+(Uo*(80+6)-Bo*62)*HN.HS;HN.hand(G,W,Uo,Bk,'lance','hand_R',axis=(80,-62))
    PV.update(arm_R=s,fore_R=s+EL,hand_R=w,sword=G);WP.lance(G,W,Bo)
    s=armor('L');w=s+mir(WR);U=V((.02,-.05,-1)).normalized();W=V((-.30,-.95,0)).normalized();Bk=V((.95,-.30,0));Uo=(U-W*U.dot(W)).normalized();Bo=(Bk-W*Bk.dot(W)-Uo*Bk.dot(Uo)).normalized();G=w+(Uo*84-Bo*60)*HN.HS;HN.hand(G,W,Uo,Bk,'curl','hand_L',axis=(80,-62))
    c=s+mir(qf(184,250,810));fd=(mir(qf(184,262,900))-mir(qf(176,232,720))).normalized();PV.update(arm_L=s,fore_L=s+mir(EL),hand_L=w,shield=c);WP.shield(c,fd)
def local():armor('R')
