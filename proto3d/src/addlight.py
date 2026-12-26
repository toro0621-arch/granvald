"""スマホで軽くする。戦闘の絵を開いたときに全部読まず、敵を選んだときに、その組み合わせで使う分だけ先読みする。
addpc.py（マップ）と addwide.py（戦闘）のあとに実行。使い方: python3 addlight.py <マップのhtml か -> <戦闘のhtml か ->"""
import sys,re
def ed(p,L):
    s=open(p).read()
    if '/*light*/' in s: print('済み',p); return
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w').write(s); print('OK',p)
def battle(p):
    s=open(p).read()
    if '/*light*/' in s: print('済み',p); return
    # 起動時は、どの戦闘でも使うものだけ
    assert s.count("...SH.map(raw),")==1; s=s.replace("...SH.map(raw),","")
    s,n=re.subn(r"for\(const k of\['c_baseg',[^\]]*\]\)raw\(k\)\.catch\(\(\)=>\{\}\);","",s); assert n==1,n
    s,n=re.subn(r"const PRE=\{[^\n]*?\},pre=k=>","const PRE={},pre=k=>",s); assert n==1,n
    # 使う絵の名前を出す部分を prep から切り出す
    a="async function prep(m){const al="; assert s.count(a)==1; s=s.replace(a,"/*light*/const need=m=>{const al=")
    a="\n for(const u of[AL,FO])for(const k of WIDE[u.k]||[])K_.add(k);\n"; assert s.count(a)==1
    s=s.replace(a,"\n for(const u of[{mat:'truck',cla:'cannon'}[al],m.foe?.m])for(const k of WIDE[u]||[])K_.add(k);return{K_,c,e};};\nasync function prep(m){wid++;tP=Infinity;const{K_,c,e}=need(m);await Promise.all([...K_].map(k=>raw(k)));\n")
    a="const SH=["; assert s.count(a)==1
    s=s.replace(a,"""// 敵を選んだときの先読み。いちばん使いそうな武器の分から順に、2枚ずつ読む。戦闘が始まるか、別の敵を選んだら止める
// 戦闘が終わって8秒たったら、広げた絵を片づける（マップに戻ったあと重くならないように）
let tP=Infinity;setInterval(()=>{const n=performance.now();if(live)tP=n;else if(n-tP>8000){tP=Infinity;for(const k of ATL)if(IM[k]){IM[k].width=IM[k].height=0;delete IM[k];}}},1000);
let wid=0;async function want(L){const id=++wid,Q=[...new Set(L.flatMap(m=>[...need(m).K_]))];const go=async()=>{while(Q.length&&id==wid)await raw(Q.shift()).catch(()=>{});};await Promise.all([go(),go()]);}
const SH=[""")
    a="if(e.source==parent&&e.data?.t=='pre')pre(e.data.k);"; assert s.count(a)==1; s=s.replace(a,a+"if(e.source==parent&&e.data?.t=='want')want(e.data.L);")
    open(p,'w').write(s); print('OK',p)
def page(p):
    s=open(p).read()
    if '/*light*/' in s: print('済み',p); return
    def r(a,b,n=1):
        nonlocal s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    r("function war(o){tgt=o;","""/*light*/// 選んだ敵との戦闘で使う絵だけを、武器を選んでいるあいだに先読みする
function wantB(me,o,D){if(!RD.bt||bfr(o)!='bt')return;const F=WP[o.k]||[],inr=l=>l.filter(q=>D>=q.r[0]&&D<=q.r[1]),A=inr(WP[me.id]||WP[me.k]||[]),c=inr(F)[0],L=[];for(const w of A)L.push({ally:me.id,foe:{m:o.k},turns:[{k:'cal',w:w.w},...(c?[{k:'zekt',w:c.w}]:[])]});if(o.k=='graywolf'&&D==1&&A[0])L.push({ally:me.id,foe:{m:o.k},turns:[{k:'cal',w:A[0].w},{k:'zekt',w:'cross'}]});if(L.length)$('bt').contentWindow.postMessage({t:'want',L},'*');}
// 絵がそろうのを待つ。長いときは、待っていることを画面に出す
async function opened(o,ms){let ok=false;const w=$('wipe'),t=setTimeout(()=>{if(!ok)w.textContent='絵を読み込み中……';},700);await Promise.race([o,sleep(ms)]);ok=true;clearTimeout(t);w.textContent='';}
function war(o){tgt=o;""")
    r("const btReady=RD[bfr(o)];","const btReady=RD[bfr(o)];if(btReady)wantB(me,o,D);")
    r("await Promise.race([o,sleep(9000)]);","await opened(o,25000);"); r("await Promise.race([o,sleep(6000)]);","await opened(o,25000);")
    r("</style></head>","#wipe{display:grid;place-items:center;color:#3a3f4c;font-size:17px}\n</style></head>")
    open(p,'w').write(s); print('OK',p)
if __name__=='__main__':
    a,b=(sys.argv+['-','-'])[1:3]
    if a!='-': page(a)
    if b!='-': battle(b)
