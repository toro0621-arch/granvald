"""横長の画面（「横画面」ボタン）。addc.py のあとに実行。
タップで全画面＋横向き固定を試し、だめなら中身を90度回して横長に見せる。"""
p='/home/claude/proto/e2page_tpl.html'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)>=1,a[:80]; s=s.replace(a,b,n)
r("W=400,H=500,PX=","PX="); r("<script>{\n","<script>{\nlet W=400,H=500,LS=false,ROT=false,warP=false;\n")
# 指の位置：画面を回しているときは、縦横を入れかえて読む
r("const pt=e=>{const r=cv.getBoundingClientRect();return[(e.clientX-r.left)/r.width*W,(e.clientY-r.top)/r.height*H];};","const at01=(e,el)=>{const r=el.getBoundingClientRect();return ROT?[(e.clientY-r.top)/r.height,(r.right-e.clientX)/r.width]:[(e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height];};const pt=e=>{const q=at01(e,cv);return[q[0]*W,q[1]*H];};")
r("const f=e=>{const r=mc.getBoundingClientRect(),[x0,y0,w,h]=M.img;goal=[x0+(e.clientX-r.left)/r.width*w,y0+(e.clientY-r.top)/r.height*h];};","const f=e=>{const[a,b]=at01(e,mc),[x0,y0,w,h]=M.img;goal=[x0+a*w,y0+b*h];};")
r("</style></head>","""
#lsb{position:absolute;right:8px;bottom:8px;min-height:44px;padding:0 14px;font-size:15px;background:#101a33e0}
.lsx{display:none}
body.ls{overflow:hidden;position:fixed;inset:0;background:#000}
body.ls main{position:fixed;left:0;top:0;max-width:none;margin:0;width:var(--fw);height:var(--fh);transform-origin:0 0;overflow:hidden}
body.ls.rot main{transform:translateX(var(--fh)) rotate(90deg)}
body.ls #top{position:absolute;inset:0}body.ls #stage{position:absolute;inset:0;aspect-ratio:auto}
body.ls #lsb{display:none}
body.ls #mm{left:10px;right:auto;top:10px;width:min(23%,190px)}
body.ls #msg{position:absolute;left:10px;bottom:10px;width:min(47%,430px);min-height:0;grid-template-columns:46px 1fr;gap:10px;padding:6px 10px 6px 6px;border:1px solid var(--ln);background:#16223fe6}
body.ls #msg img{width:46px;height:46px}body.ls #msg p{font-size:13px;line-height:1.35}body.ls #msg b{font-size:13px}
body.ls .lsx{display:grid}
#hud{position:absolute;right:10px;top:10px;bottom:10px;width:104px;gap:8px;align-content:end;pointer-events:none}#hud button{pointer-events:auto;font-size:14px;min-height:46px;background:#1b2b56e6}#hud small{display:block;font-weight:400;font-size:11.5px}
#info{position:absolute;left:calc(20px + min(23%,190px));top:10px;padding:5px 10px;background:#16223fe6;border:1px solid var(--ln);font-size:13px;line-height:1.45;font-variant-numeric:tabular-nums}body.ls #info{display:block}
#info i{display:block;width:120px;height:5px;background:#0a0e14}#info i b{display:block;height:100%;background:#5fd0ff}
body.ls #ctl{position:absolute;right:0;top:0;bottom:0;width:min(62%,440px);padding:10px 14px 20px;overflow-y:auto;overscroll-behavior:contain;background:#10182cf5;border-left:2px solid var(--ln);visibility:hidden;align-content:start}
body.ls.mn #ctl{visibility:visible}
#dim{position:absolute;inset:0;background:#0008}body.ls:not(.mn) #dim{display:none}
body.ls #lsc{position:sticky;top:-10px;z-index:2;background:#24386c}
body.ls #war{position:absolute;right:124px;bottom:10px;width:min(38%,290px);background:#38191df2}body.ls #war[hidden]{display:none}body.ls #war{gap:6px;padding:6px 8px 8px}body.ls #war h2{margin:0;font-size:13px}body.ls #war .r{gap:6px}body.ls #war button{min-height:44px;padding:3px 2px;font-size:14px}body.ls #war button small{font-size:11.5px}body.ls #lsc{place-content:center}
body.ls #msg.nar{width:min(36%,330px)}
body.ls #bt,body.ls #bh{inset:auto;left:50%;top:0;width:400px;height:592px;transform-origin:0 0;transform:scale(var(--bs)) translateX(-50%);box-shadow:0 0 0 3000px #0b0e17;z-index:5}body.ls #wipe{z-index:6}
</style></head>""")
r('</div><div id="load">','</div><button id="lsb">横画面にする</button><div id="load">')
r('<div id="wipe"></div></div>\n<div id="ctl">','''<div id="wipe"></div></div>
<div id="info" class="lsx"></div>
<div id="hud" class="lsx"><button id="lsu">機体を選ぶ<small id="lsn"></small></button><button id="lsz">カメラ<small id="lzn"></small></button><button id="lsm">メニュー</button><button id="lsp">縦に戻す</button></div>
<div id="dim" class="lsx"></div>
<div id="ctl"><button id="lsc" class="lsx">メニューを閉じる</button>''')
# 絵の細かさ：横長では描く面積が広いので、上限を決める
r("const screenSet=()=>{","const screenSet=()=>{if(LS&&MODE=='smooth')SC=Math.min(SC,1.6);")
r("\n}</script></body></html>","""
// ---- 横長の画面 ----
const HUDOUT=['#info','#hud','#dim'];
function frame(){if(!LS)return;const vw=innerWidth,vh=innerHeight;ROT=vh>vw;const fw=Math.max(vw,vh),fh=Math.min(vw,vh),b=document.body;b.classList.toggle('rot',ROT);b.style.setProperty('--fw',fw+'px');b.style.setProperty('--fh',fh+'px');b.style.setProperty('--bs',fh/592);H=430;W=Math.round(H*fw/fh);SC=MODE=='dot'?1:MODE=='full'?2:FINE;screenSet();clamp();}
async function land(on){if(on==LS)return;const b=document.body;LS=on;b.classList.toggle('ls',on);b.classList.remove('mn');
 if(on){$('top').append($('war'));frame();try{await document.documentElement.requestFullscreen({navigationUI:'hide'});await screen.orientation.lock('landscape');}catch{}frame();setTimeout(frame,350);}
 else{ROT=false;b.classList.remove('rot');$('maps').after($('war'));W=400;H=500;SC=MODE=='dot'?1:MODE=='full'?2:FINE;screenSet();clamp();try{screen.orientation.unlock();}catch{}if(document.fullscreenElement)document.exitFullscreen().catch(()=>{});scrollTo(0,0);}
 const u=U[sel];if(u&&!goal){const[x,y]=scr(u.x,u.y,u.h);goal=[x,y-42];}hud();}
const ZN={'.95':'大きく','.6':'近め','.42':'ふつう','.3':'引き'};let hudS='',warO=false;
function hud(){if(!LS)return;const u=U[sel];if(!u)return;const t=TERN[TY.get(key(u.i,u.j))],z=document.querySelector('[data-z][aria-pressed=true]').dataset.z,s=[u.id,u.hp,u.max,t?.[0],z].join();const wo=!$('war').hidden;$('msg').classList.toggle('nar',wo);if(wo&&(!warO||warP)&&tgt){const[a,b]=scr(u.x,u.y,u.h),[c,d]=scr(tgt.x,tgt.y,tgt.h);goal=[(a+c)/2+W*.20/cam.z,(b+d)/2+35];}else if(!wo&&warO&&!inB)goal=(([x,y])=>[x,y-42])(scr(u.x,u.y,u.h));warO=wo;warP=false;if(s==hudS)return;hudS=s;$('info').innerHTML='';const a=document.createElement('div');a.textContent=`HP ${u.hp}／${u.max}`;const i=document.createElement('i'),q=document.createElement('b');q.style.width=u.hp/u.max*100+'%';i.append(q);const c=document.createElement('div');c.textContent='地形：'+(t?.[0]||'―');$('info').append(a,i,c);$('lsn').textContent=UN[u.id]||'';$('lzn').textContent=ZN[z]||'';}
setInterval(hud,150);
$('lsb').onclick=()=>land(true);$('lsp').onclick=()=>land(false);
$('lsm').onclick=()=>{if(!inB)document.body.classList.add('mn');};$('lsc').onclick=$('dim').onclick=()=>document.body.classList.remove('mn');
$('lsu').onclick=()=>{const k=Object.keys(UN).filter(k=>U[k]);if(k.length)pick(k[(k.indexOf(sel)+1)%k.length]);};
$('lsz').onclick=()=>{const b=[...document.querySelectorAll('[data-z]')];b[(b.findIndex(x=>x.getAttribute('aria-pressed')=='true')+1)%b.length].click();};
// 結果がマップに出る操作を選んだら、メニューを閉じる
$('ctl').addEventListener('click',e=>{if(e.target.closest('[data-m],#va button,#vb button,#nr,#nr2,#rs,[data-f],[data-d],[data-u],[data-z]'))document.body.classList.remove('mn');});
addEventListener('resize',frame);addEventListener('keydown',e=>{if(e.key=='Escape')document.body.classList.remove('mn');});window.__ls={land,get rot(){return ROT;},get WH(){return[W,H,SC];}};
}</script></body></html>""")
r('function war(o){tgt=o;','function war(o){tgt=o;warP=!!o;')
open(p,'w').write(s); print('land ok')
