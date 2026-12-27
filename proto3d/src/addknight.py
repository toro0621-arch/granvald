"""「戦闘を自由に見る」に、第3話・第4話の敵（ゼクト・エーレとアッカー）を足す。 python3 addknight.py <マップのhtml>"""
import sys
p=sys.argv[1];s=open(p).read()
if 'data-e="ehre"' in s:print('済み',p);sys.exit()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r('<button data-e="graywolf" aria-pressed="false">グラウヴォルフ</button>','<button data-e="graywolf" aria-pressed="false">グラウヴォルフ</button><button data-e="ehre" aria-pressed="false">ゼクト・エーレ</button><button data-e="acker" aria-pressed="false">アッカー</button>')
r("graywolf:[{n:'大鉈'","ehre:[{n:'長剣',w:'melee',p:1600,r:[1,1]},{n:'ライフル',w:'shot',p:1400,r:[1,3]},{n:'名誉の突撃',w:'cross',p:2600,r:[1,1]}],acker:[{n:'くくり付けの猟銃',w:'shot',p:700,r:[1,2]}],graywolf:[{n:'大鉈'")
r("golm:'ゴルム改',graywolf:'グラウヴォルフ'},MH={","golm:'ゴルム改',graywolf:'グラウヴォルフ',ehre:'ゼクト・エーレ',acker:'アッカー'},MH={ehre:4500,acker:1400,")
r("golm:'ゴルム改',graywolf:'グラウヴォルフ'})[VW.e]","golm:'ゴルム改',graywolf:'グラウヴォルフ',ehre:'ゼクト・エーレ',acker:'アッカー'})[VW.e]")
r("graywolf:{ar:1300,","ehre:{ar:1100,mob:80,me:140,sh:125,hit:130,ev:115},acker:{ar:500,mob:55,me:80,sh:85,hit:95,ev:80},graywolf:{ar:1300,")
# マップで戦うとき：エーレも、HPが半分を切ると必殺技で反撃する。前の戦闘ページ（bh）は使わない
r("o.k!='golm'&&o.k!='graywolf'&&sel=='cal'","!/^(golm|graywolf|ehre|acker)$/.test(o.k)&&sel=='cal'")
r("if(o.k=='graywolf'&&D==1&&A[0])","if(/^(graywolf|ehre)$/.test(o.k)&&D==1&&A[0])")
r("if(d.k=='graywolf'&&D==1&&dh<d.max/2)c=WP.graywolf[2]","if(/^(graywolf|ehre)$/.test(d.k)&&D==1&&dh<d.max/2)c=WP[d.k][2]")
open(p,'w').write(s);print('OK',p)
