"""マップのページに、エスタ隊長機（第8話のボス）を足す：addestacap.py e1mapフォルダ（addes.py のあと。二重にはかからない）"""
import sys,json,shutil,os;P=sys.argv[1]+'/';s=open(P+'index.html').read();FA=os.path.dirname(os.path.abspath(__file__))+'/../../assets/faces/'
shutil.copy(FA+'mb_captain.png',P+'mb_captain.png')
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
if 'esta_cap' not in s:
    r("schutze:2600},XH","schutze:2600,esta_cap:5500},XH");r("'eisen','schutze'],GP","'eisen','schutze','esta_cap'],GP")
    a="|eisen|schutze/.test(k)";r(a,"|eisen|schutze|esta_cap/.test(k)",2)
    r("eisen:'アイゼンヴァハト（ディートリヒ）'},FC=","eisen:'アイゼンヴァハト（ディートリヒ）',esta_cap:'エスタ 隊長機（同盟の隊長）'},FC=");r("eisen:'dietrich.png'}","eisen:'dietrich.png',esta_cap:'mb_captain.png'}")
    r("/graywolf|ehre|eisen/.test(u.k)?1.2:1","/graywolf|ehre|eisen|esta_cap/.test(u.k)?1.2:1")
    open(P+'index.html','w').write(s)
p=P+'maps/8/map.json';m=json.loads(open(p).read());C={(c[0],c[1]):c[3] for c in m['cells']};R=m['ro'];R['foe']=[f for f in R['foe'] if f[0]!='esta_cap'];a=(12,19)
used=[tuple(v) for k,v in R.items() if isinstance(v,list) and k!='foe']+[tuple(f[1:]) for f in R['foe']];assert C[(a[0],27-a[1])]=='P' and a not in used
R['foe'].append(['esta_cap',*a]);print(R);open(p,'w').write(json.dumps(m,separators=(',',':'),ensure_ascii=False))
