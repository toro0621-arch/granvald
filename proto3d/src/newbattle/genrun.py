"""ゼクト・エーレとアッカーの足運び：キャノンの krun.py（足運び・足の解き方）を、骨組みに合わせて書きかえる。 → erun.py / arun.py"""
s=open('/home/claude/granvald/proto3d/src/zektc3/map/krun.py').read()
def mk(rig,out,KS,TOE,skirt,armsrc,posebits):
    t=s
    def r(a,b):
        nonlocal t
        assert a in t,(out,a[:60]);t=t.replace(a,b,1)
    r('from rigk import *',f'from {rig} import *');r('KS=1.70;',f'KS={KS};');r('TOE=19;',f'TOE={TOE};')
    i=t.index("        f=max(0,lift[q]*1.12+4)");j=t.index("OA=13\n");t=t[:i]+skirt+t[j:]
    i=t.index("OA=13\n");j=t.index("def pose(T):");t=t[:i]+armsrc+t[j:]
    r("W['pack']=W['cannon']=W['mnt']=W['hose1']=W['hose2']=bd",posebits)
    t=t[:t.index("def stance(k=0)")]+"def stance(k=0):return pose(0)\n"+t[t.index("def rest()"):]
    open(out,'w').write(t)
mk('rige','erun.py',1.68,16,"""        f=max(0,lift[q]*1.05+2);b=max(0,-lift[q]-3);W['sk_'+q]=hip@Rx(-min(95,f))@Ry(g*2);W['ss_'+q]=hip@Ry(g*(5+min(18,max(0,f-20)*.22)+max(0,out-10)*.8))@Rx(-min(14,f*.18));W['cl_'+q]=hip@Rx(min(50,5+b*.9))
    a=max(lift.values());W['sk_F']=hip@Rx(-(3+.95*max(0,a)));W['sk_B']=hip@Rx(min(34,2+.75*max(0,-min(lift.values())-6)));return lift
""","""OA=13
def arms(W,bd,xR,xL,d,bR=46,bL=44):
    for q,g,x,b in(('R',1,xR,bR),('L',-1,xL,bL)):
        ua=-2-20*x+3*d;W['arm_'+q]=bd@Ry(g*OA)@Rx(ua);fo=bd@Ry(g*OA*.9)@Rx(ua-b-7*x+5*d)
        for n in {'R':('fore_R','hand_R','sword'),'L':('fore_L','hand_L','shield')}[q]:W[n]=fo
""","W['pack']=W['rifle']=bd")
mk('rigl','lrun.py',1.70,16,"""        f=max(0,lift[q]*1.05+2);b=max(0,-lift[q]-3);W['sk_'+q]=hip@Rx(-min(95,f))@Ry(g*2);W['ss_'+q]=hip@Ry(g*(5+min(18,max(0,f-20)*.22)+max(0,out-10)*.8))@Rx(-min(14,f*.18));W['cl_'+q]=hip@Rx(min(50,5+b*.9))
    a=max(lift.values());W['sk_F']=hip@Rx(-(3+.95*max(0,a)));W['sk_B']=hip@Rx(min(34,2+.75*max(0,-min(lift.values())-6)));return lift
""","""OA=13
def arms(W,bd,xR,xL,d,bR=46,bL=44):
    for q,g,x,b in(('R',1,xR,bR),('L',-1,xL,bL)):
        ua=-2-20*x+3*d;W['arm_'+q]=bd@Ry(g*OA)@Rx(ua);fo=bd@Ry(g*OA*.9)@Rx(ua-b-7*x+5*d)
        for n in {'R':('fore_R','hand_R','sword'),'L':('fore_L','hand_L','shield')}[q]:W[n]=fo
""","W['pack']=bd")
mk('riga','arun.py',1.50,13,"""        pass
    a=max(lift.values());W['cl_F']=hip@Rx(-(2+.45*max(0,a-14)));return lift
""","""OA=10
def arms(W,bd,xR,xL,d,bR=30,bL=30):
    for q,g,x,b in(('R',1,xR,bR),('L',-1,xL,bL)):
        ua=-2-20*x+3*d;W['arm_'+q]=bd@Ry(g*OA)@Rx(ua);fo=bd@Ry(g*OA*.9)@Rx(ua-b-7*x+5*d)
        for n in {'R':('fore_R','hand_R','gun'),'L':('fore_L','hand_L','cw_A_L','cw_B_L','cw_T_L')}[q]:W[n]=fo
""","[W.__setitem__(k_,bd) for k_ in PIV if k_[:2]=='p_' or k_ in('cano','crate','pilot')]")
