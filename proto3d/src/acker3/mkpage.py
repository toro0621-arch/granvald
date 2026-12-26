exec(open('../zekte3/mkpage.py').read().split("open('page.html','w')")[0].replace("open('page_base.html')","open('../zekte3/page_base.html')").replace("assert ","0 and "))
s=s.replace('ゼクト・エーレ','アッカー')
i=s.index('<meta name="claude:search"');j=s.index('\n',i)
s=s[:i]+'<meta name="claude:search" content="機甲戦線グランヴァルドの作業用ロボット「アッカー」の3Dモデルを、指やマウスで回して見るページ。農夫の操縦士が乗り、ほろの屋根、木箱の荷物、右手の銃、左手のクローを持つ。クローを動かすボタン、銃や荷物やほろを外すボタン、向きのボタン、元の設定画との見くらべができる。">'+s[j:]
i=s.index('<button data-part="sword"');j=s.index('<button id="dark"')
s=s[:i]+'<button id="who">操縦士を変える</button><button id="claw" aria-pressed="false">爪を動かす</button><button data-part="gun" aria-pressed="true">銃</button><button data-part="crate" aria-pressed="true">荷物</button><button data-part="cano" aria-pressed="true">ほろ</button><button data-part="cl_F" aria-pressed="true">布</button>'+s[j:]
i=s.index('const VIEWS=');j=s.index('\n',i)
s=s[:i]+"""const VIEWS={'斜め':[[.62,.12,1],[.05,3.0,0],17,'ref'],'正面':[[0,.02,1],[0,3.0,0],17,'ref'],'横':[[1,.02,0],[0,3.0,-.2],17,'ref'],'背面':[[0,.04,-1],[0,3.0,0],17,'ref'],'操縦席':[[.42,.16,1],[0,4.95,.1],4.2,'ref_body'],'上半身':[[-.50,.12,1],[0,4.4,0],9.4,'ref_body'],'荷物':[[-.45,.25,-1],[0,4.3,-1.0],8.6,'ref_body'],'右腕と銃':[[-1,.06,.55],[-1.45,2.9,.5],8.2,'ref_armr'],'クロー':[[.60,.06,1],[1.45,2.35,0],5.4,'ref_arml'],'左腕':[[1,.08,.42],[1.3,3.2,0],7.4,'ref_arml'],'腰の布':[[.12,.02,1],[0,2.4,.4],6.2,'ref_body'],'足もと':[[-.55,.22,1],[0,1.05,0],8.6,'ref_leg']};"""+s[j:]
i=s.index(" // 目の光：今の");j=s.index("  // 部屋を暗くする")
s=s[:i]+" window.__eye=()=>{};\n {"+s[j:].lstrip()
s=s.replace("if(n==='cl_L')m.getObjectByName('cl_R').visible=v;","")
i=s.index(" RD=m;");j=s.index('\n',i)
s=s[:i]+""" RD=m;
 // 操縦士の着がえ：布ごとの元の色から、選んだ色へかけ直す
 {const lin=a=>a,B={shirt:[.205,.170,.125],denim:[.036,.062,.110],hat:[.190,.130,.062],hat2:[.070,.038,.020],hair:[.045,.026,.016],skin:[.42,.235,.155]},
  W=[{},
   {shirt:'#80483c',denim:'#4b4a42',hat:'#4a3a2b',hat2:'#1f1712',hair:'#8a5a2a'},
   {shirt:'#c4bba6',denim:'#54402f',hat:'#b39c68',hat2:'#7c2a22',hair:'#6f6a64',skin:'#c99a7c'},
   {shirt:'#5c6a56',denim:'#2b2d33',hat:'#5d6147',hat2:'#2a2c22',hair:'#15110f',skin:'#8f5f40'},
   {shirt:'#a88f5a',denim:'#3f4f44',hat:'#7a5530',hat2:'#33412f',hair:'#a8763a',skin:'#dcae90'},
   {shirt:'#66778a',denim:'#6c614e',hat:'#33363b',hat2:'#a08a5c',hair:'#2b1c14',skin:'#b07f5c'}];
  const P={};for(const k in B){const o=m.getObjectByName('p_'+k),q=armor.clone();o.traverse(x=>{if(x.isMesh)x.material=q});P[k]=q}
  let w=0;window.__who=i=>{w=(i+W.length)%W.length;for(const k in B){const c=W[w][k];if(!c){P[k].color.setRGB(1,1,1);continue}const t=new T.Color(c);P[k].color.setRGB(t.r/B[k][0],t.g/B[k][1],t.b/B[k][2])}$('#who').textContent='操縦士 '+(w+1)+'/'+W.length};
  __who(0);$('#who').onclick=()=>{__who(w+1);spin(false);view('操縦席')}}
 // クロー：外の2本と内の1本を、つけ根の軸でひらいたり閉じたりする
 {const N=['cw_A_L','cw_B_L','cw_T_L'].map(n=>m.getObjectByName(n)),ON=0;let on=false,a=0,t=0,g=0;
  window.__claw=dt=>{g+=((on?1:0)-g)*Math.min(1,dt*3);if(on)t+=dt;a=g*(.14+.30*Math.sin(t*2.2-.5));N.forEach((o,i)=>o.rotation.z=i<2?a:a>0?-a*.12:-a);return a};
  $('#claw').onclick=e=>{on=!on;if(on)t=0;e.currentTarget.setAttribute('aria-pressed',on)}}"""+s[j:]
s=s.replace("if(RD){__eye(dt,ck.elapsedTime);","if(RD){__claw(dt);")
s=s.replace('@media(max-width:1000px){#views{','@media(max-width:1000px){.row{')
open('page.html','w').write(s)
