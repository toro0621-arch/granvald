"""マップのページに「格納庫」をつなぐ。使い方: python3 addhangar.py <マップのhtml> …（addflag.py のあと）"""
import sys,re
for p in sys.argv[1:]:
    s=open(p).read()
    if '/*hangar*/' in s: print('済み',p); continue
    def r(a,b):
        global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
    r('#tkb{position:absolute;','/*hangar*/#hg{position:absolute;inset:0;width:100%;height:100%;border:0;z-index:9;background:#c9d0d6}body.hg #hud,body.hg #tkb,body.hg #lsb{visibility:hidden}#hgb{position:absolute;left:124px;bottom:8px;min-height:44px;padding:0 14px;font-size:15px}body.ls #hgb{display:none}@media(max-height:350px),(max-width:350px){body.ls #hud{gap:4px}body.ls #hud button{min-height:44px;padding-top:2px;padding-bottom:2px;line-height:1.15}}\n#tkb{position:absolute;')
    r('<button id="tkb">会話を見る</button>','<button id="tkb">会話を見る</button><button id="hgb">格納庫</button>')
    r('<button id="lst">会話</button>','<button id="lst">会話</button><button id="lsh">格納庫</button>')
    r('window.__talk=talk;','''window.__talk=talk;
// ---- 格納庫：開いているあいだはマップを止め、閉じたらまるごと片づける ----
let hgWas=false;
function hangar(on){if(on){if($('hg')||inB||mbusy||hold||Object.values(U).some(u=>u.busy))return;hgWas=LS;document.body.classList.remove('mn');const f=document.createElement('iframe');f.id='hg';f.title='格納庫';f.src='hangar/index.html';$('tk').after(f);document.body.classList.add('hg');hold=true;land(true);}
 else if($('hg')){$('hg').remove();document.body.classList.remove('hg');hold=false;if(!hgWas)land(false);}}
$('lsh').onclick=$('hgb').onclick=()=>hangar(true);
addEventListener('message',e=>{if(e.data?.t=='hgClose'&&$('hg')&&e.source==$('hg').contentWindow)hangar(false);});window.__hangar=hangar;''')
    open(p,'w').write(s); print('ok',p)
