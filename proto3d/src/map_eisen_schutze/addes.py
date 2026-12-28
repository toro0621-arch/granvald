"""マップのページに、アイゼンヴァハト（第3話・第5話の敵）とゼクト・シュッツェ（ニーナ、第4〜8話の味方）を足す：addes.py e1mapフォルダ（addlance.py のあと。二重にはかからない）"""
import sys,json,shutil,os;P=sys.argv[1]+'/';s=open(P+'index.html').read();FA=os.path.dirname(os.path.abspath(__file__))+'/../../../assets/faces/'
for n in('nina','dietrich'):shutil.copy(FA+n+'.png',P+n+'.png')
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
if "nin:['schutze'" not in s:
    r("lan:['lance','ゼクト・ランス（レオ）','leo.png',0,0,5,8]}","lan:['lance','ゼクト・ランス（レオ）','leo.png',0,0,5,8],nin:['schutze','ゼクト・シュッツェ（ニーナ）','nina.png',0,0,5,7]}")
    r("leo:'レオ',lan:'レオ'},WA=","leo:'レオ',lan:'レオ',nin:'ニーナ'},WA=")
    r("lance:2600},XH","lance:2600,eisen:7000,schutze:2600},XH")
    r("'acker','lance'],GP","'acker','lance','eisen','schutze'],GP")
    a="/cannon|graywolf|ehre|acker|lance/.test(k)";r(a,a.replace("lance/","lance|eisen|schutze/"),s.count(a))
    r("...(m.ro?.lan?['lance']:[])]","...(m.ro?.lan?['lance']:[]),...(m.ro?.nin?['schutze']:[])]")
    r("ehre:'ゼクト・エーレ（ヨハン）'},FC=","ehre:'ゼクト・エーレ（ヨハン）',eisen:'アイゼンヴァハト（ディートリヒ）'},FC=")
    r("ehre:'johann.png'}","ehre:'johann.png',eisen:'dietrich.png'}")
    r('data-k="ehre">ゼクト・エーレ</button>','data-k="ehre">ゼクト・エーレ</button><button data-f="fx" data-k="eisen">アイゼンヴァハト</button>')
    r("/graywolf|ehre/.test(u.k)?1.2:1","/graywolf|ehre|eisen/.test(u.k)?1.2:1")
    open(P+'index.html','w').write(s)
NI={4:[12,7],5:[11,24],6:[14,25],7:[9,26],8:[12,12]};EI={3:[11,3],5:[8,5]}
for n in sorted({*NI,*EI}):
    p=f'{P}maps/{n}/map.json';m=json.loads(open(p).read());C={(c[0],c[1]):c[3] for c in m['cells']};R=m['ro'];R['foe']=[f for f in R['foe'] if f[0]!='eisen'];R.pop('nin',None)
    used=[tuple(v) for k,v in R.items() if isinstance(v,list) and k!='foe']+[tuple(f[1:]) for f in R['foe']]
    for a in[x[n] for x in(NI,EI) if n in x]:assert C.get((a[0],27-a[1])) in('P','C','S','G','V','Q','E') and tuple(a) not in used,(n,a)
    if n in NI:R['nin']=NI[n]
    if n in EI:R['foe'].append(['eisen',*EI[n]])
    print(n,R);open(p,'w').write(json.dumps(m,separators=(',',':'),ensure_ascii=False))
