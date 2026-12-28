import json
s=open('../ln/page.html').read()
def r(a,b,n=None):
    global s
    c=s.count(a);assert c and (n is None or c==n),(c,a[:70]);s=s.replace(a,b)
r('ゼクト・ランス 立体モデル','ゼクト・シュッツェ 立体モデル');r('<h1>ゼクト・ランス<','<h1>ゼクト・シュッツェ<')
i=s.index('<meta name="claude:search"');j=s.index('\n',i)
s=s[:i]+'<meta name="claude:search" content="機甲戦線グランヴァルドのロボット「ゼクト・シュッツェ」（狙撃手の機体）の3Dモデルを、指やマウスで回して見るページ。灰色がかった紺の装甲に、迷彩のマントと赤い前垂れをまとい、長い狙撃銃を背負う。布を外すボタン、銃を外すボタン、目の光、元の設定画との見くらべができる。">'+s[j:]
r('<button data-part="sword" aria-pressed="true">槍</button><button data-part="shield" aria-pressed="true">盾</button>','<button id="cloth" aria-pressed="true">布</button><button data-part="gun" aria-pressed="true">銃</button>')
i=s.index('const VIEWS=');j=s.index('\n',i)
s=s[:i]+"""const VIEWS={'斜め':[[.55,.10,1],[.05,3.3,0],17.4,'ref'],'正面':[[0,.02,1],[.1,3.3,0],17.4,'ref'],'横':[[-1,.02,0],[0,3.3,0],17.4,'ref'],'背面':[[0,.02,-1],[.1,3.3,0],17.4,'ref'],'顔':[[-.36,.03,1],[0,5.75,.35],3.7,'ref'],'上半身':[[-.42,.10,1],[0,4.8,.1],8.4,'ref_body'],'背中':[[.45,.2,-1],[.1,4.5,-.4],9.0,'ref_body'],'肩':[[-1,.15,.55],[-1.15,4.9,.1],4.6,'ref_arm'],'胸':[[.25,.12,1],[.1,4.85,.7],5.0,'ref_body'],'銃':[[-.25,.08,-1],[-.35,4.9,-1.0],10.6,'ref_gun'],'腰':[[-.55,.08,1],[-.35,3.45,.5],5.0,'ref_body'],'手':[[-.9,.03,.75],[-1.32,2.72,.15],2.7,'ref_hand'],'腕':[[-1,.05,.3],[-1.25,4.0,0],6.2,'ref_arm'],'足もと':[[-.6,.22,1],[0,1.2,0],8.4,'ref_leg']};"""+s[j:]
ex,ey,ez=.140,5.859,.505
r("new T.PlaneGeometry(.26,.23)","new T.PlaneGeometry(.31,.28)");r("e.position.set(k*.107,5.384,.475)",f"e.position.set(k*{ex},{ey},{ez+.03:.3f})");r("l.position.set(k*.107,5.355,.535)",f"l.position.set(k*{ex},{ey-.03:.3f},{ez+.09:.3f})")
# 布：外すと、下にかくれている肩ひもの留め金を出す
r(" for(const b of document.querySelectorAll('[data-part]'))"," {const L=['scarf','flap','cape','ban_F','ban_B'].map(n=>m.getObjectByName(n)),bk=m.getObjectByName('buckle');let on=true;const put=()=>{for(const o of L)o.visible=on;bk.visible=!on;for(const n of ['斜め','正面','横','背面'])VIEWS[n][3]=on?'ref_cloth':'ref';if(named&&VIEWS[named])view(named,1)};$('#cloth').onclick=e=>{on=!on;e.currentTarget.setAttribute('aria-pressed',on);put()};put()}\n for(const b of document.querySelectorAll('[data-part]'))")
open('page.html','w').write(s)
