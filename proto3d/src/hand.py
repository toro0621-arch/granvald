"""手：指3節を軸の関節でつなぎ、外側に装甲をかぶせたこぶし。+Z=握った棒の先、-Y=こぶしの正面、g*X=手の甲"""
from mech import *
from shell import *
def grip2(s,sd,A2,B,J,G,g,Y=None):
    k='gp'+sd; X=lambda p:(p[0]*g,p[1],p[2])
    def cy(m,x,y,z,r,h,n=16,ln=.010,bv=.008): s.cyl(k,m,r,h,'z',n,loc=(x*g,y,z),line=ln,bevel=bv)
    def seg(m,a,b,zc,hw,o0,o1,i0,i1,ln=.014,z1=None,dome=.72):
        """a→b の節。o=外側の厚み、i=内側の厚み（端0,1）。外側はかまぼこ形"""
        a=V((a[0],a[1])); b=V((b[0],b[1])); d=(b-a); L=d.length; d.normalize(); n=V((d.y,-d.x)); 
        if n.dot((a+b)/2)<0: n=-n
        z1=zc if z1 is None else z1; VS=[];st=[(0,.80),(.10,1.),(.9,.98),(1,.78)]
        for t,q in st:
            o=o0+(o1-o0)*t; i=i0+(i1-i0)*t; z_=zc+(z1-zc)*t; c=a+d*L*t
            for z,h in((-1,-i*.6),(-1,o*dome*q),(-.80,o*.93*q),(-.45,o*q),(.45,o*q),(.80,o*.93*q),(1,o*dome*q),(1,-i*.6),(.7,-i),(-.7,-i)):
                p=c+n*h; VS.append((p.x*g,p.y,z_+z*hw*(.90+.10*q)))
        r=10; F=[tuple(range(r)),tuple(range(len(VS)-r,len(VS)))]+[(j*r+i,j*r+(i+1)%r,(j+1)*r+(i+1)%r,(j+1)*r+i) for j in range(len(st)-1) for i in range(r)]
        return smooth(s.add(k,VS,F,m,bevel=.012,line=ln),38)
    # 手首：玉の関節と、輪
    s.lathe(k,J,[(-.17,.12),(-.09,.20),(.0,.235),(.09,.20),(.17,.12)],20,loc=(0,.50,0),rot=(90,0,0),line=.016,bevel=0,smooth=True)
    s.lathe(k,B,[(-.05,.25),(.05,.27)],20,loc=(.04*g,.37,0),rot=(90,0,0),line=.014,bevel=.015)
    # 手のひらの骨組み（暗い）
    P=[(x*g,y,z) for x,y,z in((.26,.34,-.24),(.26,.34,.24),(.27,-.06,-.36),(.27,-.06,.36),(.12,.36,-.20),(.12,.36,.20),(.13,-.05,-.34),(.13,-.05,.34),(-.05,.33,-.22),(-.05,.33,.22),(-.02,.17,-.32),(-.02,.17,.32))]
    from cal_hd import hull; hull(s,k,J,P,line=.016,bevel=.02)
    # 手の甲：丸みのある装甲2枚重ね
    S=grid_s([[(.24*g,.36,-.27),(.33*g,.36,-.14),(.345*g,.36,.0),(.33*g,.36,.14),(.24*g,.36,.27)],[(.25*g,.16,-.36),(.38*g,.16,-.19),(.40*g,.16,.0),(.38*g,.16,.19),(.25*g,.16,.36)],[(.26*g,-.07,-.40),(.375*g,-.07,-.21),(.395*g,-.07,.0),(.375*g,-.07,.21),(.26*g,-.07,.40)]],(0,.1,0))
    S.plate(s,k,A2,10,6,t=.07,line=.018,bevel=.014,lines=[[(.0,.60),(.22,.60),(.30,.86),(.70,.86),(.78,.60),(1,.60)]],rv=((.14,.80),(.86,.80)))
    T=grid_s([[(.36*g,.33,-.12),(.395*g,.33,0),(.36*g,.33,.12)],[(.405*g,.10,-.17),(.44*g,.10,0),(.405*g,.10,.17)]],(0,.1,0),True,True); T.plate(s,k,B,2,1,t=.05,line=.012,bevel=.012,rv=((.5,.22),))
    # 指4本（人さし指が +Z 側）。つけ根→第2関節→第3関節→先
    for i in range(4):
        z=.262-i*.174; q=(.98,1.10,1.02,.86)[i]; sl=(.012,.004,-.004,-.012)[i]; hw=(.080,.082,.080,.074)[i]
        dx=(.0,.012,.004,-.018)[i]; K=(.262,-.10); p1=(.205+dx,-.335*q); p2=(-.095+dx,-.325*q); p3=(-.240,-.130*q); p4=(-.200,.085)
        cy(J,*K,z,.080,.120); cy(J,*p1,z,.066,.118); cy(J,*p2,z,.062,.112); cy(J,*p3,z,.056,.105)
        def cut(a,b,u,v): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u),(a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v)
        seg(J,*cut(K,p1,.05,.95),z,hw*.78,.052,.048,.055,.050,ln=.008); seg(J,*cut(p1,p2,.05,.95),z,hw*.78,.048,.044,.050,.050,ln=.008); seg(J,*cut(p2,p3,.05,.95),z,hw*.76,.044,.040,.05,.045,ln=.008)
        seg(A2,*cut(K,p1,.10,.90),z,hw,.104,.092,.02,.02); seg(A2,*cut(p1,p2,.13,.90),z,hw*.98,.092,.082,.02,.02); seg(A2,*cut(p2,p3,.16,.88),z,hw*.94,.082,.072,.02,.02); seg(B,*cut(p3,p4,.10,1.),z,hw*.92,.066,.050,.055,.045)
        # こぶしの山：つけ根をおおう小さな装甲
        N=grid_s([[(.29*g,.03,z-hw),(.375*g,.03,z-hw*.55),(.395*g,.03,z),(.375*g,.03,z+hw*.55),(.29*g,.03,z+hw)],[(.31*g,-.10,z-hw),(.395*g,-.115,z-hw*.5),(.425*g,-.12,z),(.395*g,-.115,z+hw*.5),(.31*g,-.10,z+hw)],[(.29*g,-.205,z-hw*.8),(.345*g,-.235,z-hw*.4),(.36*g,-.245,z),(.345*g,-.235,z+hw*.4),(.29*g,-.205,z+hw*.8)]],(.2*g,-.05,z))
        N.plate(s,k,A2,6,5,t=.05,line=.012,bevel=.010)
        for q_ in(-1,1):
            if i in(0,3) and q_==(1 if i==0 else -1): s.cyl(k,G,.032,.02,'z',10,loc=(p1[0]*g,p1[1],z+q_*.068),line=.006,bevel=0); s.cyl(k,G,.028,.02,'z',10,loc=(p2[0]*g,p2[1],z+q_*.064),line=.006,bevel=0)
    # 親指：つけ根のふくらみ → 第1節 → 先。人さし指の先に重ねて押さえる
    def ph(m,a,b,r0,r1,ln=.014,sq=.85,rings=((0,.72),(.12,1.),(.86,1.),(1,.70))):
        a=V(a); b=V(b); d=b-a; e=d.to_track_quat('Z','Y').to_euler(); L=d.length
        return smooth(s.lathe(k,m,[(L*t,(r0+(r1-r0)*t)*q) for t,q in rings],8,loc=tuple(a),rot=[math.degrees(x) for x in e],line=ln,bevel=.012,sy=sq),30)
    t0,t1,t2,t3=[X(p) for p in((.10,.25,.24),(-.13,.17,.375),(-.285,-.04,.375),(-.215,-.25,.330))]
    ph(A2,t0,t1,.135,.115); s.lathe(k,J,[(-.09,.04),(-.05,.085),(0,.10),(.05,.085),(.09,.04)],12,loc=t1,line=.008,bevel=0,smooth=True)
    ph(J,t1,t2,.066,.060,ln=.008); s.lathe(k,J,[(-.08,.04),(-.045,.075),(0,.088),(.045,.075),(.08,.04)],12,loc=t2,line=.008,bevel=0,smooth=True)
    a,b=V(t1),V(t2); ph(A2,a.lerp(b,.20),a.lerp(b,.84),.096,.088); a,b=V(t2),V(t3); ph(B,a.lerp(b,.12),b,.084,.066,rings=((0,.8),(.15,1.),(.75,.95),(.93,.72),(1,.40)))
if __name__=='__main__':
    import sys,hd; hd.on(); import cal_hd
    reset(); MATS.clear(); cam=scene((640,640),1.9,8,int(sys.argv[1]),(0,0,0)); hd.lights()
    [setattr(l,'energy',l.energy*.45) for l in D.lights if l.type=='AREA' and abs(l.energy-3000)<1]
    s=Mech('cal'); A=mat('c_black',(.046,.051,.066)); A2=mat('c_blk2',(.066,.073,.094)); B=mat('c_deep',(.022,.024,.032)); J=mat('joint',(.028,.03,.036)); G=mat('steel',(.42,.45,.5)); Y=mat('gold',(.66,.345,.06))
    (cal_hd.grip if 'old' in sys.argv else grip2)(s,'R',A2,B,J,G,-1); s.cyl('gpR',J,.105,1.5,'z',12,loc=(0,0,0))
    e=s.b['gpR']
    for i,(x,y,z) in enumerate(((10,0,-35),(5,0,40),(10,0,110),(0,0,205))):
        e.matrix_world=M.Rotation(math.radians(x),4,'X')@M.Rotation(math.radians(z),4,'Z'); C.scene.render.filepath=f'/home/claude/proto/hn_{"o" if "old" in sys.argv else ""}{i}.png'; bpy.ops.render.render(write_still=True)
