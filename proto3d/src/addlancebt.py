"""マップのページで、レオのゼクト・ランス（id は lan）が戦えるようにする。「戦闘を自由に見る」の味方にも足す。 python3 addlancebt.py <マップのhtml>"""
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
if 'data-a="lan"' not in s:
    r('<button data-a="leo" aria-pressed="false">レオ</button>','<button data-a="leo" aria-pressed="false">レオ</button><button data-a="lan" aria-pressed="false">レオ（ランス）</button>')
    r("cla:1,leo:1};","cla:1,leo:1,lan:1};")
    r("graywolf:{ar:1300,","lan:{ar:950,mob:85,me:160,sh:115,hit:140,ev:130},graywolf:{ar:1300,")
    r("graywolf:[{n:'大鉈'","lan:[{n:'突撃槍',w:'melee',p:1500,r:[1,1]},{n:'ランスチャージ',w:'cross',p:2600,r:[1,1]}],graywolf:[{n:'大鉈'")
    r("leo:'レオ（ゼクト）'},AK={","leo:'レオ（ゼクト）',lan:'レオ（ゼクト・ランス）'},AK={lan:'lance',")
    r("cla:2400,leo:3000};const VW","cla:2400,leo:3000,lan:2600};const VW")
# 投擲：射程2〜3、1回の戦闘（マップ）で2発まで。残りは機体が覚え、「最初に戻す」と話の切りかえで戻る
if "n:'投擲'" not in s:
    r("{n:'突撃槍',w:'melee',p:1500,r:[1,1]},","{n:'突撃槍',w:'melee',p:1500,r:[1,1]},{n:'投擲',w:'shot',p:1700,r:[2,3],am:2},")
    r("ok=D>=w.r[0]&&D<=w.r[1],c=calcHit(me,o,w);","left=w.am?w.am-(me.used?.[w.n]||0):1,ok=D>=w.r[0]&&D<=w.r[1]&&left>0,c=calcHit(me,o,w);")
    r("'準備中……':ok?`命中${c.rate}％　威力${c.dmg}`:","'準備中……':ok?`命中${c.rate}％　威力${c.dmg}`:left<=0?'もう投げられません':")
    r("b.innerHTML=`${w.n}<small>","b.innerHTML=`${w.n}${w.am?`（残り${left}）`:''}<small>")
    r("const D=dist(a,d),turns=[roll(a,d,w)]","if(w.am)(a.used??={})[w.n]=(a.used[w.n]||0)+1;const D=dist(a,d),turns=[roll(a,d,w)]")
open(p,'w').write(s);print('OK',p)
