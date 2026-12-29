"""マップのページで、ニーナのゼクト・シュッツェ（id は nin）が戦えるようにする。「戦闘を自由に見る」に、ニーナと「味方の防御」の切りかえも足す。 python3 addninabt.py <マップのhtml>"""
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
if 'data-a="nin"' not in s:
    r('<button data-a="lan" aria-pressed="false">レオ（ランス）</button>','<button data-a="lan" aria-pressed="false">レオ（ランス）</button><button data-a="nin" aria-pressed="false">ニーナ</button>')
    r("leo:1,lan:1};","leo:1,lan:1,nin:1};")
    r("lan:{ar:950,mob:85,","nin:{ar:800,mob:85,me:165,sh:165,hit:170,ev:120},lan:{ar:950,mob:85,")
    r("lan:[{n:'突撃槍'","nin:[{n:'拳銃',w:'mg',p:900,r:[1,2]},{n:'狙撃銃',w:'shot',p:1800,r:[3,6]},{n:'一点狙撃',w:'cross',p:2700,r:[3,6]}],lan:[{n:'突撃槍'")
    r("lan:'レオ（ゼクト・ランス）'},AK={","lan:'レオ（ゼクト・ランス）',nin:'ニーナ（ゼクト・シュッツェ）'},AK={nin:'schutze',")
    r("lan:2600};const VW","lan:2600,nin:2600};const VW")
if 'data-g=' not in s:
    r('<button data-o="kill" aria-pressed="false">撃破</button></div></div>','<button data-o="kill" aria-pressed="false">撃破</button></div></div>\n<div class="vr"><span>味方の防御</span><div class="r"><button data-g="" aria-pressed="true">しない</button><button data-g="1" aria-pressed="false">する（敵の技のとき）</button></div></div>')
    r("w:w.w,hit,dmg:hit?dmg:0}],snd,solo:1","w:w.w,hit,dmg:hit?Math.round(dmg*(!me&&VW.g&&VW.o!='kill'?.5:1)):0,...(!me&&VW.g?{guard:true}:{})}],snd,solo:1")
open(p,'w').write(s);print('OK',p)
