"""前の戦闘画面（battle/）とそのボタンを、マップのページから外す：rmoldbattle.py e1mapフォルダ"""
import sys;P=sys.argv[1].rstrip('/')+'/'
s=open(P+'index.html').read()
if 'id="bh"' not in s:print('済み');sys.exit()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r('#bt,#bh{position:absolute','#bt{position:absolute');r('#bt.on,#bh.on{','#bt.on{')
i=s.index('body.ls #bh{inset:auto');s=s[:i]+s[s.index('}',i)+1:]
r('<iframe id="bh" title="戦闘アニメ（前の画面）" allow="autoplay" tabindex="-1"></iframe>','')
r('<button id="ob" aria-pressed="false">前の戦闘画面で見る</button>','')
r("// 戦闘画面は2つ：bt＝新しい横からの画面、bh＝前の画面（見比べ用）。bh は使うときに初めて読む\nconst RD={bt:false,bh:false},BSRC={bt:'battle2/index.html',bh:'battle/index.html'};let oldB=false;","const RD={bt:false},BSRC={bt:'battle2/index.html'};")
i=s.index("const bfr=o=>{");s=s[:i]+"const bfr=()=>{if(!$('bt').getAttribute('src'))$('bt').src=BSRC.bt;return'bt';};"+s[s.index('\n',i):]
r("const k=['bt','bh'].find(k=>e.source==$(k).contentWindow);if(!k)return;","const k='bt';if(e.source!=$(k).contentWindow)return;")
r("if(k=='bt')setTimeout(preAll,2500);if(tgt)aim(tgt);if(k=='bh')return;}","setTimeout(preAll,2500);if(tgt)aim(tgt);}")
r("turns:bt.id=='bh'?turns.map(q=>q.w=='mg'?{...q,w:'shot'}:q.w=='cross'?{...q,w:'melee'}:q):turns,","turns,")
r("&&!$('bh').classList.contains('on')","")
r("$('ob').onclick=e=>{if(inB)return;oldB=!oldB;e.target.setAttribute('aria-pressed',oldB);if(tgt)aim(tgt);};","")
assert "'bh'" not in s and 'oldB' not in s and '#bh' not in s
open(P+'index.html','w').write(s)
b=open(P+'battle2/index.html').read()
for f in('front.json','plate.jpg'):assert b.count('../battle/'+f)==1;b=b.replace('../battle/'+f,f)
assert '../battle/' not in b;open(P+'battle2/index.html','w').write(b);print('OK')
