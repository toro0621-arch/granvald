"""マップのページで、アイゼンヴァハト（ディートリヒ。id は eisen）と戦えるようにする。「戦闘を自由に見る」の相手にも足す。addes.py と addlight.py のあとにかける。 python3 addeisenbt.py <マップのhtml>"""
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
if 'data-e="eisen"' in s:print('済み',p);sys.exit()
r('<button data-e="acker" aria-pressed="false">アッカー</button>','<button data-e="acker" aria-pressed="false">アッカー</button><button data-e="eisen" aria-pressed="false">アイゼンヴァハト</button>')
r("graywolf:{ar:1300,","eisen:{ar:1500,mob:80,me:165,sh:140,hit:150,ev:120},graywolf:{ar:1300,")      # 数値はゲーム本体（index.html の eisenwacht）と同じ
r("graywolf:[{n:'大鉈'","eisen:[{n:'斧槍',w:'melee',p:2000,r:[1,1]},{n:'マスケット砲',w:'shot',p:1400,r:[1,3]},{n:'鉄壁の構え',w:'cross',p:2800,r:[1,1]}],graywolf:[{n:'大鉈'")
r("/^(graywolf|ehre)$/.test(o.k)","/^(graywolf|ehre|eisen)$/.test(o.k)")
r("ehre:'ゼクト・エーレ',acker:'アッカー'})[VW.e]","ehre:'ゼクト・エーレ',acker:'アッカー',eisen:'アイゼンヴァハト'})[VW.e]")
r('MH={ehre:4500,','MH={eisen:7000,ehre:4500,')      # 「自由に見る」のHP
r("acker:'アッカー'}","acker:'アッカー',eisen:'アイゼンヴァハト'}") if s.count("acker:'アッカー'}")==1 else None
open(p,'w').write(s);print('OK',p)
