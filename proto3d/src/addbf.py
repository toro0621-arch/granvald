"""戦闘を横長で画面いっぱいに出す（縦持ちのときは90度回す）。python3 addbf.py ファイル（addpc.py のあと）"""
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("body.ls #bt,body.ls #bh{inset:auto;","body.ls #bt{z-index:5}body.bf:not(.ls){overflow:hidden}body.bf:not(.ls) #bt{position:fixed;inset:auto;left:0;top:0;width:var(--bw);height:var(--bh);transform-origin:0 0;z-index:90}body.bf.bfr:not(.ls) #bt{transform:translateX(var(--bh)) rotate(90deg)}body.bf:not(.ls) #wipe{position:fixed;z-index:91}\nbody.ls #bh{inset:auto;")
r("async function view(me,w){","""// 戦闘のあいだだけ、画面いっぱいの横長にする
let BF=false;function bfs(on){BF=on;const b=document.body,vw=innerWidth,vh=innerHeight,q=vh>vw;b.classList.toggle('bf',on);b.classList.toggle('bfr',on&&q);b.style.setProperty('--bw',(q?vh:vw)+'px');b.style.setProperty('--bh',(q?vw:vh)+'px');}
addEventListener('resize',()=>{if(BF)bfs(true);});
async function view(me,w){""")
r("const o=got('open'),f=got('done');$('wipe').classList.add('on');await sleep(230);bt.contentWindow","const o=got('open'),f=got('done');bfs(true);$('wipe').classList.add('on');await sleep(230);bt.contentWindow")
r("bt.classList.remove('on');$('wipe').classList.remove('on');inB=false;scrollTo","bt.classList.remove('on');bfs(false);$('wipe').classList.remove('on');inB=false;scrollTo")
r("const o=got('open'),f=got('done');$('wipe').classList.add('on');cam.tz","const o=got('open'),f=got('done');if(bt.id=='bt')bfs(true);$('wipe').classList.add('on');cam.tz")
r("bt.classList.remove('on');a.hp=Math.max","bt.classList.remove('on');bfs(false);a.hp=Math.max")
open(p,'w').write(s)
