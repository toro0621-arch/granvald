"""マップのページで、レオのゼクト・ランス（id は lan）が戦えるようにする。「戦闘を自由に見る」の味方にも足す。 python3 addlancebt.py <マップのhtml>"""
import sys
p=sys.argv[1];s=open(p).read()
if 'data-a="lan"' in s:print('済み',p);sys.exit()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r('<button data-a="leo" aria-pressed="false">レオ</button>','<button data-a="leo" aria-pressed="false">レオ</button><button data-a="lan" aria-pressed="false">レオ（ランス）</button>')
r("cla:1,leo:1};","cla:1,leo:1,lan:1};")
r("graywolf:{ar:1300,","lan:{ar:950,mob:85,me:160,sh:115,hit:140,ev:130},graywolf:{ar:1300,")
r("graywolf:[{n:'大鉈'","lan:[{n:'突撃槍',w:'melee',p:1500,r:[1,1]},{n:'ランスチャージ',w:'cross',p:2600,r:[1,1]}],graywolf:[{n:'大鉈'")
r("leo:'レオ（ゼクト）'},AK={","leo:'レオ（ゼクト）',lan:'レオ（ゼクト・ランス）'},AK={lan:'lance',")
r("cla:2400,leo:3000};const VW","cla:2400,leo:3000,lan:2600};const VW")
open(p,'w').write(s);print('OK',p)
