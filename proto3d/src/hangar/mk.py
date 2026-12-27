"""格納庫のページを作る。使い方: python3 mk.py <proto3d/pages> <軽くした素材のフォルダ> <出力(hangar)>
素材のフォルダは <機体>/{m.glb,color.webp,color_s.webp,orm.webp,orm_s.webp,ref*.webp}（pack.mjs と README の手順で作る）"""
import sys,re,os,shutil,json
P,A,O=sys.argv[1:4]
M=[('caladrius','カラドリウス','エルンスト機','cal'),('zekt','ゼクト','量産機',''),('zektc','ゼクト・キャノン','クラーラ機',''),('zektlance','ゼクト・ランス','レオ機・第3話から',''),('zektehre','ゼクト・エーレ','第4話のボス・ヨハン機',''),('truck','整備車両','支援',''),('hound','ハウンド','盗賊の機体',''),('golm','ゴルム改','第1話のボス',''),('grauwolf','グラウヴォルフ','第2話のボス',''),('acker','アッカー','農民兵の機体','')]
CSS='''
#hb{position:fixed;right:10px;top:10px;display:flex;gap:6px;z-index:5}#load{z-index:4}
#ref{top:64px;width:min(46vw,560px,calc((100vh - 134px)*1.7))}
@media(max-height:480px){#ref{top:58px;left:auto;right:12px}.row+.row{order:-1}#ui{left:0;right:0;display:flex;justify-content:safe center;gap:14px;overflow-x:auto;scrollbar-width:none;padding:6px 10px 8px}.row{flex:none;max-width:none;overflow:visible}}
@media(max-width:700px) and (min-height:481px){#ref{left:12px;width:auto;top:64px}}
'''
for d,n,_,_2 in M:
    s=open(f'{P}/{d}/index.html').read()
    def r(a,b,c=1):
        global s
        assert s.count(a)==c,(d,s.count(a),a[:60]); s=s.replace(a,b)
    o=f'{O}/{d}'; os.makedirs(o,exist_ok=True)
    fs=['m.glb','color.webp','color_s.webp','orm.webp','orm_s.webp']+[f for f in os.listdir(f'{A}/{d}') if re.match(r'ref.*\.webp$',f)]
    for f in fs: shutil.copy(f'{A}/{d}/{f}',o)
    sz=lambda f:os.path.getsize(f'{o}/{f}')
    ex=0
    if os.path.exists(f'{P}/{d}/run.json'): shutil.copy(f'{P}/{d}/run.json',o); ex=sz('run.json')
    s=re.sub(r'<meta name="claude:search"[^>]*>\n?','',s)
    s,k=re.subn(r'const TOTAL=\d+;',f"const BIG=matchMedia('(pointer:fine)').matches&&Math.min(screen.width,screen.height)>=700,Q=BIG?'':'_s',TOTAL=BIG?{sz('m.glb')+sz('color.webp')+sz('orm.webp')+ex}:{sz('m.glb')+sz('color_s.webp')+sz('orm_s.webp')+ex};",s); assert k==1
    s,k=re.subn(r"get\('\w+\.glb'\)","get('m.glb')",s); assert k==1
    r("tex('color.jpg'","tex('color'+Q+'.webp'"); r("tex('orm.jpg'","tex('orm'+Q+'.webp'")
    r("new GLTFLoader()","new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)")
    r("import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';","import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';\nimport {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';")
    s=re.sub(r'(ref\w*)\.jpg',r'\1.webp',s); s=re.sub(r"\.jpg(?=['\"`])",'.webp',s)
    s=re.sub(r'(<div id="ref"[^>]*>\s*<img )',r'\1loading="lazy" ',s)
    r('</style>',CSS+'</style>')
    r('<div id="ui">','<div id="hb"><button id="hl">一覧</button><button id="hx">とじる</button></div>\n<div id="ui">')
    r('</body>',"<script>for(const[i,t]of[['hl','list'],['hx','hgClose']])document.getElementById(i).onclick=()=>parent.postMessage({t},'*');addEventListener('keydown',e=>{if(e.key==='Escape')parent.postMessage({t:'list'},'*')})</script></body>")
    # 横長で背の低い画面では、設定画を右に置いて機体を左へずらす
    s,k=re.subn(r'innerWidth<=700\?','innerWidth<=700&&innerHeight>480?',s); assert k>=1,d
    s,k=re.subn(r'cam\.setViewOffset\(w,h,0,',"cam.setViewOffset(w,h,(q=>!q.hidden&&(w>700||h<=480)?(q.offsetWidth+12)/2:0)($('#ref')),",s); assert k==1,d
    assert '.jpg' not in s,(d,re.findall(r'.{30}\.jpg.{5}',s))
    open(f'{o}/index.html','w').write(s)
cards=''.join(f'<button class="c" data-k="{d}"><img src="t_{d}.webp" width="300" height="360" alt=""><b>{n}</b><small>{j}</small></button>' for d,n,j,_ in M)
open(f'{O}/index.html','w').write('''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>格納庫</title>
<style>:root{color-scheme:light;--ink:#1d2433;--navy:#34475a;--gold:#c98a1e;--bg:#c9d0d6}*{box-sizing:border-box}html,body{height:100%;margin:0}
body{background:var(--bg);color:var(--ink);font:16px/1.4 "Zen Kaku Gothic New","Hiragino Sans","Noto Sans JP",sans-serif;overflow:auto}
header{position:sticky;top:0;z-index:1;display:flex;align-items:center;gap:12px;padding:10px 10px 10px 16px;background:var(--bg)}h1{margin:0;font-size:22px;line-height:1.2;flex:1}
button{font:inherit;color:inherit;border:0;border-radius:6px;background:#f4f6f7;cursor:pointer}header button{min-height:44px;padding:0 14px;font-size:15px}button:focus-visible{outline:3px solid var(--gold);outline-offset:-3px}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(132px,1fr));gap:10px;padding:2px 12px 20px;max-width:1100px;margin:auto}
.c{padding:0 0 10px;display:grid;justify-items:center;overflow:hidden}.c img{width:100%;height:auto;aspect-ratio:5/6;object-fit:cover;display:block;background:var(--bg);margin-bottom:8px}.c b{font-size:15px}.c small{font-size:13px;opacity:.75}
iframe{position:fixed;inset:0;width:100%;height:100%;border:0;z-index:3;background:var(--bg)}</style></head><body>
<header><h1>格納庫</h1><button id="x">とじる</button></header><main>'''+cards+'''</main>
<script>let f=null;const up=t=>parent.postMessage({t},'*');
function shut(){if(f){f.remove();f=null}}
function open1(k){shut();f=document.createElement('iframe');f.title=k;f.src=k+'/index.html';document.body.append(f)}
document.querySelector('main').onclick=e=>{const b=e.target.closest('.c');if(b)open1(b.dataset.k)};
document.getElementById('x').onclick=()=>up('hgClose');addEventListener('keydown',e=>{if(e.key==='Escape')up('hgClose')});
addEventListener('message',e=>{if(!f||e.source!==f.contentWindow)return;if(e.data?.t==='list')shut();if(e.data?.t==='hgClose'){shut();up('hgClose')}});</script></body></html>''')
