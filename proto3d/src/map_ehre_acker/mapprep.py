"""グラウヴォルフのマップ用スクリプトから、ゼクト・エーレとアッカー用を作る"""
import re
V='/home/claude/z/vm/'
def make(D,W,KEY,JP,GLB,KS,run,RUNCF,edits,shot,page,SK):
    s=open(V+'rigv.py').read();s=s.replace('/z/wz','/z/'+W).replace('/z/vm/rig','/z/%s/rig'%D).replace('グラウヴォルフ',JP).replace("""s.index("PIV={'body'")""","""s.index("%s")"""%run).replace("s=s[:s.index('import json;ax')]+s[s.index('\\n',s.index('import json;ax')):] if 0 else s;","s='\\n'.join(l for l in s.split('\\n') if 'json.dump' not in l);")
    open(f'{D}/rigv.py','w').write(s)
    s=open(V+'vrun.py').read()
    i=s.index("CF['graywolf']=");j=s.index("c=(CF if WALK",i);s=s[:i]+RUNCF+s[j:];s=s.replace("RF)['graywolf']","RF)['%s']"%KEY).replace('KS=1.42','KS=%s'%KS)
    for a,b in edits:
        assert a in s,(D,a[:70]);s=s.replace(a,b)
    open(f'{D}/vrun.py','w').write(s)
    s=open(V+'vhit.py').read();i=s.index('SK=[');j=s.index('\n',i);s=s[:i]+'SK='+SK+s[j:];s=re.sub(r"for n in\('shin_R'[^)]*\)","for n in PIV",s);open(f'{D}/vhit.py','w').write(s)
    s=open(V+'vshot.py').read().replace('/z/vm/sp','/z/%s/sp'%D).replace('/graywolf_','/%s_'%KEY)
    for a,b in shot:
        assert a in s,a[:70];s=s.replace(a,b)
    open(f'{D}/vshot.py','w').write(s)
    s=open(V+'page.html').read().replace('grauwolf.glb',GLB)
    for a,b in page:
        assert a in s,a[:70];s=s.replace(a,b)
    open(f'{D}/page.html','w').write(s)
def cut(s,a,b):i=s.index(a);j=s.index(b,i);return s[i:j]
R=open(V+'vrun.py').read();SF=cut(R,"        W['sf_'+q]=","    a=max(lift");LG=cut(R,"    a=max(lift","OA=13");ARM=cut(R,"def arms(","def pose(")
KN="W['thigh_'+q]=fl(A,k,lat)@fl(J['thigh_'+q],J['shin_'+q],Rz(0)@XA)"
PH="W['pack']=bd";ST_=cut(R,"    W={};hip=R3((1.5,0,-8))","def rest()");AC=cut(R,"a=.8 if WALK else 1;arms(","return W,{'hip':HP}")
# ---- ゼクト・エーレ：右手に剣、左腕に盾、背中にライフル
make('em','ez','ehre','ゼクト・エーレ','zektehre.glb','1.70',"mx=lambda","CF['ehre']=dict(w=1.42,toe=13,hz=4.80,sink=1.0,slow=.88,lift=1.0,lean=11,nod=9,sway=.70,arm=.55,roll=6);RF['ehre']=dict(w=1.25,toe=12,hz=4.72,sink=1.05,slow=.50,lean=20,nod=10,sway=.46,arm=.6,roll=6);",[
 ("U=.66","U=.60"),("TOE=17","TOE=16"),(KN,KN.replace("Rz(0)","Rz(-g*8)")),
 (SF,"        W['sk_'+q]=hip@Rx(-max(0,min(78,(lift[q]-10)*1.05)));W['ss_'+q]=hip@Ry(-g*(-(3+.10*max(0,lift[q]))))@Rx(-.25*max(-20,min(40,lift[q])))\n"),
 (LG,"    a=max(lift.values());b=max(-v for v in lift.values());W['sk_F']=hip@Rx(-max(0,.62*(a-16)));W['sk_B']=hip@Rx(2+.45*max(0,b))\n    for q,g in(('R',1),('L',-1)):bb=max(0,-lift[q]);W['cl_'+q]=hip@Rx(4+(.55 if WALK else .72)*bb+(0 if WALK else 6))\n    return lift\n"),
 (ARM,'''def arms(W,bd,xR,xL,d,bR=24,bL=14):
    """右＝剣をさげたまま振る（ひじを曲げて、剣先を地面から上げる）。左＝盾をかまえて、少しだけ振る。x は −1（後ろ）〜1（前）"""
    ur=-2-15*xR+3*d;W['arm_R']=bd@Ry(9)@Rx(ur);W['fore_R']=W['hand_R']=W['sword']=bd@Ry(12)@Rx(ur-bR-5*xR+4*d)
    ul=-2-9*xL+2*d;W['arm_L']=bd@Ry(-9)@Rx(ul);W['fore_L']=W['hand_L']=W['shield']=bd@Ry(-12)@Rx(ul-bL-3*xL+3*d)
'''),
 (PH,"W['pack']=W['rifle']=bd"),("pack=bd,","pack=bd,rifle=bd,"),("*(.945 if WALK else .94)","*(.972 if WALK else .965)"),("-g*(.90 if WALK else .84)","-g*(.70 if WALK else .66)"),
 ("*((20,0) if WALK else (34,-4))","*((22,12) if WALK else (36,20))"),("'R':(-1.50,.42","'R':(-1.08,.38"),("'L':(1.50,-.20","'L':(1.08,-.18"),(",.35*k,12,0)",",.35*k,10,8)")],
 [("((xx-208.7)/105)**2+((yy-464.5)/33)**2","((xx-208.7)/100)**2+((yy-464.5)/32)**2")],
 [("color:'#ff5038'","color:'#ff9a86'"),("color:'#ff6a3a'","color:'#4a0d0a'"),("new T.Color(.86,.90,.96)","new T.Color(.84,.80,.86)")],
 "[{'body','head'},{'body','hip'},{'body','pack'},{'arm_L','body'},{'arm_R','body'},{'arm_L','fore_L'},{'arm_R','fore_R'},{'fore_L','hand_L'},{'fore_R','hand_R'},{'fore_L','shield'},{'hand_L','shield'},{'hand_R','sword'},{'pack','rifle'},{'foot_L','shin_L'},{'foot_R','shin_R'},{'shin_L','thigh_L'},{'shin_R','thigh_R'},{'hip','sk_F'},{'hip','sk_B'},{'hip','sk_L'},{'hip','sk_R'},{'hip','ss_L'},{'hip','ss_R'},{'hip','cl_L'},{'hip','cl_R'},{'hip','thigh_L'},{'hip','thigh_R'}]")
# ---- アッカー：人と荷物をのせているので、上半身はまっすぐ。右手に銃、左手にクロー
P_="W['pack']=W['cano']=W['crate']=W['pilot']=bd;[W.__setitem__(n,bd) for n in PIV if n[:2]=='p_']"
P_=P_.replace("W['pack']=","")
make('am','ak','acker','アッカー','acker.glb','1.60',"AP=AR.PV","CF['acker']=dict(w=1.42,toe=12,hz=4.80,sink=.95,slow=.88,lift=.9,lean=6,nod=6,sway=.70,arm=.5,roll=6);RF['acker']=dict(w=1.25,toe=11,hz=4.72,sink=1.0,slow=.50,lean=10,nod=7,sway=.50,arm=.5,roll=6);",[
 ("U=.66","U=.60"),("TOE=17","TOE=13"),(KN,KN.replace("Rz(0)","Rz(-g*7)")),("Rz(-g*12)@XA","Rz(-g*10)@XA"),
 (SF,"        pass\n"),(LG,"    a=max(lift.values());W['cl_F']=hip@Rx(-(2+.46*max(0,a-14)));return lift\n"),
 (ARM,'''def arms(W,bd,xR,xL,d,bR=20,bL=16):
    """右＝銃をさげたまま小さく振る。左＝クローを振る。x は −1（後ろ）〜1（前）"""
    ur=-2-12*xR+3*d;W['arm_R']=bd@Ry(4)@Rx(ur);W['fore_R']=W['hand_R']=W['gun']=bd@Ry(6)@Rx(ur-bR-4*xR+4*d)
    ul=-2-17*xL+3*d;W['arm_L']=bd@Ry(-8)@Rx(ul);f=bd@Ry(-12)@Rx(ul-bL-6*xL+5*d);W['fore_L']=W['hand_L']=f
    k=5+5*d;W['cw_A_L']=W['cw_B_L']=f@Ry(-k);W['cw_T_L']=f@Ry(k*.3)
'''),
 (PH,P_),("pack=bd,","cano=bd,crate=bd,pilot=bd,**{n:bd for n in PIV if n[:2]=='p_'},"),("ln=3 if WALK else 6","ln=1 if WALK else 2.5"),(",head=bd@R3((-3-.6*k,0,10))",""),
 ("*(.945 if WALK else .94)","*(.965 if WALK else .955)"),("-g*(.90 if WALK else .84)","-g*(.78 if WALK else .74)"),("*((20,0) if WALK else (34,-4))","*((14,12) if WALK else (22,24))"),("'R':(-1.50,.42","'R':(-1.10,.34"),("'L':(1.50,-.20","'L':(1.10,-.16"),(",.35*k,12,0)",",.35*k,8,8)")],
 [("    J=[j for j in J if j[0][0]!=os","    WHO=int(os.environ.get('WHO','0'));g.evaluate('i=>__who(i)',WHO)\n    J=[j for j in J if j[0][0]!=os"),("((xx-208.7)/105)**2+((yy-464.5)/33)**2","((xx-208.7)/105)**2+((yy-464.5)/34)**2")],
 [("new T.Color(.86,.90,.96)","new T.Color(1.10,1.12,1.14)"),("window.__sp={init(px,k){","window.__sp={init(px,k){")],
 "[{'body','hip'},{'arm_L','body'},{'arm_R','body'},{'arm_L','fore_L'},{'arm_R','fore_R'},{'fore_L','hand_L'},{'fore_R','hand_R'},{'fore_R','gun'},{'hand_R','gun'},{'foot_L','shin_L'},{'foot_R','shin_R'},{'shin_L','thigh_L'},{'shin_R','thigh_R'},{'hip','cl_F'},{'body','cano'},{'body','crate'},{'body','pilot'},{'hip','thigh_L'},{'hip','thigh_R'},{'hand_L','cw_A_L'},{'hand_L','cw_B_L'},{'hand_L','cw_T_L'}]+[{a,b} for a in PIV for b in PIV if a!=b and (a=='pilot' or a[:2]=='p_') and (b=='pilot' or b=='body' or b[:2]=='p_')]")
# 操縦士の色：撮影ページでも、見るページと同じ色を使う
s=open('am/page.html').read();m=open('/home/claude/z/ak/page.html').read();w=cut(m," {const lin=a=>a","  __who(0);")
i=s.index("window.__arm=armor;");w=w.replace("armor.clone()","armor.clone()").replace("$('#who').textContent='操縦士 '+(w+1)+'/'+W.length","");w+="__who(0)}"
k=s.index("for(const b of document.querySelectorAll('[data-part]'))");w2=w.replace("o.traverse(x=>{if(x.isMesh)x.material=q})","o.traverse(x=>{if(x.isMesh&&x.name!=='ink'){WH.push([x,q])}})").replace("const P={}","const P={},WH=window.__wh=[]")
s=s[:k]+w2+'\n '+s[k:];open('am/page.html','w').write(s)

s=open('am/page.html').read();a="for(const[o,h]of lines)o.material=looks[anime?'a':'r'][h?1:0];";assert a in s
s=s.replace(a,a+"for(const[x,q]of window.__wh||[])x.material=q;");open('am/page.html','w').write(s)
s=open('am/vshot.py').read();a="    J=[j for j in J if j[0][0]!=os";assert a in s
