"""第3〜8話の味方に、レオのゼクト・ランスを足す：addlance.py e1mapフォルダ"""
import sys,json;P=sys.argv[1]+'/';s=open(P+'index.html').read()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
if "lan:['lance'" not in s:
    r("leo:['zekt','ゼクト（レオ）','leo.png',0,0,5,8]}","leo:['zekt','ゼクト（レオ）','leo.png',0,0,5,8],lan:['lance','ゼクト・ランス（レオ）','leo.png',0,0,5,8]}")
    r("cla:'クラーラ',leo:'レオ'},WA=","cla:'クラーラ',leo:'レオ',lan:'レオ'},WA=")
    r("ehre:4500},XH","ehre:4500,lance:2600},XH")
    r("'graywolf','ehre','acker'],GP","'graywolf','ehre','acker','lance'],GP")
    r("/cannon|graywolf|ehre|acker/.test(k)","/cannon|graywolf|ehre|acker|lance/.test(k)",s.count("/cannon|graywolf|ehre|acker/.test(k)"))
    r("...(m.ro?.cla?['cannon']:[])]","...(m.ro?.cla?['cannon']:[]),...(m.ro?.lan?['lance']:[])]")
    open(P+'index.html','w').write(s)
AT={3:[14,26],4:[15,5],5:[9,26],6:[15,21],7:[14,24],8:[13,10]}
for n,at in AT.items():
    p=f'{P}maps/{n}/map.json';m=json.loads(open(p).read());C={(c[0],c[1]):c[3] for c in m['cells']};R=m['ro'];used=[tuple(v) for k,v in R.items() if isinstance(v,list) and k not in('foe','lan')]+[tuple(f[1:]) for f in R['foe']]
    ok=lambda a:C.get((a[0],27-a[1])) in('P','C','S','G','V','Q','F','E','B') and tuple(a) not in used
    print(n,at,C.get((at[0],27-at[1])),ok(at),[(k,v) for k,v in R.items() if k not in('foe','d')]);assert ok(at)
    R['lan']=at;open(p,'w').write(json.dumps(m,separators=(',',':'),ensure_ascii=False))
