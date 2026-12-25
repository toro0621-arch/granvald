"""会話パート（talk/）を横長の画面につなぐ。addl.py のあとに実行。"""
p='/home/claude/proto/e2page_tpl.html'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)>=1,a[:80]; s=s.replace(a,b,n)
r("</style></head>","""
#tk{position:absolute;inset:0;width:100%;height:100%;border:0;z-index:8;background:#07080c;display:none}body.tk #tk{display:block}
#tkb{position:absolute;left:8px;bottom:8px;min-height:44px;padding:0 14px;font-size:15px;background:#5a1a22e8}body.ls #tkb{display:none}
</style></head>""")
r('<button id="lsb">','<button id="tkb">会話を見る</button><button id="lsb">')
r('<div id="dim" class="lsx"></div>','<div id="dim" class="lsx"></div><iframe id="tk" title="会話パート" allow="autoplay" tabindex="-1"></iframe>')
r('<button id="lsm">メニュー</button>','<button id="lst">会話</button><button id="lsm">メニュー</button>')
r("\n}</script></body></html>","""
// ---- 会話パート ----
let tkWas=false;
async function talk(on,n){if(on){if(inB||mbusy||Object.values(U).some(u=>u.busy))return;tkWas=LS;document.body.classList.remove('mn');const f=$('tk');document.body.classList.add('tk');hold=true;if(!f.src)f.src='talk/index.html?ep='+cur;else f.contentWindow.postMessage({t:'open',ep:cur},'*');land(true);}
 else{document.body.classList.remove('tk');hold=false;if(n){if(n!=cur)await setMap(n);}else if(!tkWas)land(false);}}
$('lst').onclick=$('tkb').onclick=()=>talk(true);
addEventListener('message',e=>{if(e.source!=$('tk').contentWindow)return;if(e.data?.t=='talkClose')talk(false);if(e.data?.t=='talkEnd')talk(false,e.data.ep);});
window.__talk=talk;
}</script></body></html>""")
open(p,'w').write(s)
