"""マップのページに「格納庫」をつなぐ。使い方: python3 addhangar.py <マップのhtml> …（addflag.py のあと）
格納庫は別のページ（アーティファクト「グランヴァルド 格納庫」。もとは pages/hangar）。マップの中に映し、映せないときはリンクを出す。
マップのページは contract 0.2.113 以上で更新すること（0.0.0 だと映らずリンクだけになる）。前の版（iframe で hangar/ を読む形）からの書きかえもする"""
import sys,re
URL='https://claude.ai/artifact/NefLcK9BxUHd3Hohz2746Z'
CSS='''/*hangar*/#hg{position:fixed;inset:0;z-index:95;display:flex;flex-direction:column;background:#c9d0d6;color:#1d2433}#hg>button{flex:none;align-self:flex-start;min-height:44px;margin:6px 10px;padding:0 14px;font-size:15px}#hge{flex:1;min-height:0;width:100%;overflow:hidden}#hge p{margin:0;padding:24px 20px 8px}#hge a{display:inline-block;margin:0 20px;padding:12px 18px;border-radius:6px;background:#34475a;color:#fff}body.hg{overflow:hidden}body.hg #hud,'''
JS='''// ---- 格納庫（別のページ）：開いているあいだはマップを止め、閉じたらまるごと片づける ----
const HGURL='%s';let hgE=null;
async function hangar(on){if(on){if($('hg')||inB||mbusy||hold||Object.values(U).some(u=>u.busy))return;document.body.classList.remove('mn');const f=document.createElement('div');f.id='hg';
  f.innerHTML='<button>← マップに戻る</button><div id="hge" title="格納庫"><p>ここに映らないときは、下のボタンから格納庫のページを開けます。</p><a href="'+HGURL+'" target="_blank" rel="noopener">格納庫を開く</a></div>';
  f.firstChild.onclick=()=>hangar(false);document.body.append(f);document.body.classList.add('hg');hold=true;
  try{const m=await self.claude?.use?.('embed');if(m?.render&&f.isConnected){const h=await m.render($('hge'),{server:'Artifacts',tool:'render_artifact',input:{slug:HGURL},theme:'light'});if(f.isConnected)hgE=h;else h?.remove?.();}}catch(e){console.warn('hangar',e);}}
 else if($('hg')){try{hgE?.remove?.();}catch(e){}hgE=null;$('hg').remove();document.body.classList.remove('hg');hold=false;}}
$('lsh').onclick=$('hgb').onclick=()=>hangar(true);window.__hangar=hangar;'''%URL
for p in sys.argv[1:]:
    s=open(p).read()
    if URL in s: print('済み',p); continue
    def r(a,b):
        global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
    if '/*hangar*/' not in s:
        r('#tkb{position:absolute;',CSS+'body.hg #tkb,body.hg #lsb{visibility:hidden}#hgb{position:absolute;left:124px;bottom:8px;min-height:44px;padding:0 14px;font-size:15px}body.ls #hgb{display:none}@media(max-height:350px),(max-width:350px){body.ls #hud{gap:4px}body.ls #hud button{min-height:44px;padding-top:2px;padding-bottom:2px;line-height:1.15}}\n#tkb{position:absolute;')
        r('<button id="tkb">会話を見る</button>','<button id="tkb">会話を見る</button><button id="hgb">格納庫</button>')
        r('<button id="lst">会話</button>','<button id="lst">会話</button><button id="lsh">格納庫</button>')
        r('window.__talk=talk;','window.__talk=talk;\n'+JS)
    else:
        i=s.index('/*hangar*/#hg{');j=s.index('body.hg #hud,',i)+len('body.hg #hud,');s=s[:i]+CSS+s[j:]
        i=s.index('// ---- 格納庫：');e='window.__hangar=hangar;';j=s.index(e,i)+len(e);s=s[:i]+JS+s[j:]
    open(p,'w').write(s); print('ok',p)
