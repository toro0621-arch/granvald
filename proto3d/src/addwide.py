"""戦闘ページを横長に広げ、新しいカラドリウスの絵に入れかえる。python3 addwide.py 元のindex.html 出力"""
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c>=1 and(n==0 or c==n),(c,a[:90]);s=s.replace(a,b)
# ---- 見た目 ----
r("</style></head>","""body.w #stage{width:100vw;height:100vh;height:100dvh;aspect-ratio:auto}body.w .hp{width:min(33%,340px);top:max(8px,env(safe-area-inset-top))}body.w .hp.e{left:max(10px,env(safe-area-inset-left))}body.w .hp.a{right:max(10px,env(safe-area-inset-right))}
body.w #msg{position:absolute;left:0;bottom:5vh;width:min(50vw,520px);height:auto;min-height:76px;padding:11px 30px 12px 150px;border:0;border-bottom:2px solid var(--gd);background:linear-gradient(90deg,#101b34f2 60%,#101b3400);opacity:0;transition:opacity .18s}body.w #msg.on{opacity:1}body.w #msg::before{content:none}body.w #face{height:138px;left:6px}
</style></head>""")
# ---- 見える範囲（世界の座標は前と同じ 800×1000。横長のときは左右に広く見せる） ----
r("let K=1,M,","let VW=800,VH=1000,WX=0,XL=-200,XR=1000,wide=false,KF=1;\nfunction size(){const e=$('stage'),cw=innerWidth,ch=innerHeight;wide=cw>ch*1.15;document.body.classList.toggle('w',wide);VH=wide?850:1000;VW=wide?Math.round(VH*Math.min(2.4,cw/ch)):800;WX=(VW-800)/2;XL=Math.min(-200,-WX-240);XR=800-XL;K=KF*(wide?Math.max(.8,Math.min(1.15,ch*Math.min(devicePixelRatio||1,3)/VH)):1);const w=Math.round(VW*K),h=Math.round(VH*K);if(cv.width!=w||cv.height!=h){cv.width=w;cv.height=h;}}\nlet K=1,M,")
r("// ---- カットの進行 ----","addEventListener('resize',()=>{size();if(cur&&live)draw();});\n// ---- カットの進行 ----")
r("K=K==1?.75:.55;cv.width=800*K;cv.height=1000*K;","KF=KF==1?.75:.55;size();")
r("&&K>.55)","&&KF>.55)")
r("n*4000<off+1000;n++){if(n&1)","n*4000<off+XR;n++){if(n&1)")
r("function tile(im,y0,y1,off){for(let n=Math.floor((off-200)/4000)","function tile(im,y0,y1,off){for(let n=Math.floor((off+XL)/4000)")
r("for(let n=Math.floor((off-200)/4000);n*4000<off+1000;n++){const a=Math.max(0,off-200-n*4000),b=Math.min(4000,off+1000-n*4000)","for(let n=Math.floor((off+XL)/4000);n*4000<off+XR;n++){const a=Math.max(0,off+XL-n*4000),b=Math.min(4000,off+XR-n*4000)")
r("g.drawImage(IM.sky,-350-cx*.05,-20,1500,820);","{const o=-350-cx*.05;for(let n=Math.floor((XL-o)/1500);o+n*1500<XR;n++){if(n&1){g.save();g.translate(o+(n+1)*1500,0);g.scale(-1,1);g.drawImage(IM.sky,14,0,1097,615,0,-20,1501,820);g.restore();}else g.drawImage(IM.sky,14,0,1097,615,o+n*1500,-20,1501,820);}}")
r("g.fillRect(-200,HY+2,1200,460)","g.fillRect(XL,HY+2,XR-XL,460)")
r("g.fillRect(-300,-300,1400,1600)","g.fillRect(XL-300,-300,XR-XL+600,1600)")
r("for(let k=0;k<46*a;k++){const y=r()*H,x=-300+r()*1100,","for(let k=0;k<46*a*VW/800;k++){const y=r()*H,x=XL-100+r()*(XR-XL),")
# 画面へ描くところ
r("g.setTransform(K,0,0,K,0,0);if(MIR){","const vy=wide?(c.yw??(c.cine?80:125)):0,vx=WX+(wide?(c.xw||0)*(MIR?-1:1):0);g.setTransform(K,0,0,K,vx*K,-vy*K);if(MIR){")
r("g.setTransform(K,0,0,K,0,0);if(w>0){g.globalAlpha=Math.min(1,w);g.fillStyle='#fff';g.fillRect(0,0,W,H);","g.setTransform(K,0,0,K,0,0);if(w>0){g.globalAlpha=Math.min(1,w);g.fillStyle='#fff';g.fillRect(0,0,VW,VH);")
# 弾は画面のはしから入ってくるように
r("x=X(1050-q*670)","x=X(1050+WX-q*(670+WX))")
r("Z>-500&&Z<1300","Z>-500-WX&&Z<1300+WX")
r("x=E>0?1100-u*1500:-300+u*1500","x=E>0?1100+WX-u*(1500+WX):-300-WX+u*(1500+WX)")
r("if(l<900)","if(l<900+WX)",0)
# カットイン
r("g.rect(-600,-h,1200,h*2);g.save()","g.rect(-600-WX*1.1,-h,1200+WX*2.2,h*2);g.save()")
r("g.fillRect(-600,-300,1200,600)","g.fillRect(-600-WX*1.1,-300,1200+WX*2.2,600)")
r("for(let k=0;k<44;k++){const y=-280+r()*560,sp=1400+r()*2600,L=180+r()*520,x=((r()*1900+e*sp)%1900)-950;","for(let k=0;k<44*VW/800;k++){const y=-280+r()*560,sp=1400+r()*2600,L=180+r()*520,x=((r()*(1900+WX*2)+e*sp)%(1900+WX*2))-950-WX;")
r("g.fillRect(-600,s*h-3,1200,6)","g.fillRect(-600-WX*1.1,s*h-3,1200+WX*2.2,6)")
r("g.fillRect(-600,s*(h+9)-3,1200,6)","g.fillRect(-600-WX*1.1,s*(h+9)-3,1200+WX*2.2,6)")
r("g.rect(-600,-h-(GW?0:190)*q,1200,","g.rect(-600-WX*1.1,-h-(GW?0:190)*q,1200+WX*2.2,")
r("x=150-46*e+","x=150+WX*.42-46*e+")
r("x=(n_>5?88:118)+k*st_-o*o*700","x=(n_>5?88:118)-WX*.62+k*st_*(1+WX/2200)-o*o*700")
# ---- 締めの正面カット ----
a=s.index("let FR;\nasync function front(");b=s.index("async function attack(q)")
s=s[:a]+"""let FR;
async function front(k,fire,line,u){MIR=false;const cal=k=='wn'||k=='kn',G=k=='gw'||k=='gm',grp=cal?'c_fin':'f_'+k;if(!IM.plate||!G&&!IM[grp])return;if(line)talk(u,line);k=='kn'?S.step():S.swing();
 await cut(1.35,e=>{const q=e/1.35,i=Math.min((FN[k]||1)-1,q/.5*(FN[k]||1)|0),nm=(cal?'c_':'F_')+k+i,c=G?[.4,.3]:cal||k[0]=='z'?M.pt[nm].head:FR[k][i],ex=c[0]*800,ey=c[1]*1000,z0=1.06+.05*q,pw=wide?980:800,ph=pw*1.25,pt_=wide?-235:0;
  {const x=400-pw/2;g.save();g.translate(ex*(1-z0),ey*(1-z0));g.scale(z0,z0);for(let n=Math.floor((XL-x)/pw);x+n*pw<XR;n++){if(n&1){g.save();g.translate(x+(n+1)*pw,0);g.scale(-1,1);g.drawImage(IM.plate,0,0,1000,1250,0,pt_,pw+1,ph);g.restore();}else g.drawImage(IM.plate,0,0,1000,1250,x+n*pw,pt_,pw+1,ph);}g.restore();}
  if(fire){const f=g.createLinearGradient(0,200,0,1000);f.addColorStop(0,'rgba(60,18,8,.55)');f.addColorStop(1,'rgba(255,120,30,.7)');g.fillStyle=f;g.fillRect(XL,-50,XR-XL,1100);if((cur.a=(cur.a||0)+cur.dt)>.05){cur.a=0;const rx=()=>rnd(-WX,800+WX);for(let n=0;n<VW/800;n++){P('boom',rx(),rnd(820,1000),1.1,0,-190,{r:rnd(80,150)});P('smoke',rx(),rnd(700,900),1.4,rnd(-30,30),-220,{r:rnd(90,160),c:2});P('spark',rx(),1000,1.2,rnd(-60,60),-rnd(300,700),{w:3});}}fxdraw();}
  if(k=='gm'){const z=1.18+.08*q;g.save();g.translate(400-400*z,330-330*z);g.scale(z,z);fig(u.P+'win');const[hx,hy]=pt(u.P+'win','head'),f=Math.sin(cl((q-.2)/.4)*Math.PI);g.restore();if(f>0){const X_=400+(hx-400)*z,Y_=330+(hy-330)*z;star(X_,Y_,110*f,f);glow(X_,Y_,190*f,'r',f);}}else if(k=='gw'){const tk=AL.k=='truck',z=(tk?1.05:AL.k=='cannon'?1.35:1.62)+.1*q;g.save();g.translate(...(tk?[400-400*z,640-700*z]:AL.k=='zekt'?[420-400*z,330-330*z]:AL.k=='cannon'?[470-400*z,360-330*z]:[300-330*z,330-300*z]));g.scale(z,z);fig(AL.idle);g.restore();}else{const z=1+.07*q;g.save();g.translate(ex*(1-z),ey*(1-z));g.scale(z,z);fig(nm);g.restore();}const f=k=='za'?Math.sin(cl((q-.2)/.4)*Math.PI):0;if(f>0){star(ex,ey,70*f,f);glow(ex,ey,140*f,'r',f);}},{cine:1,yw:k=='wn'?55:k=='kn'?120:k=='gw'?80:85,v:e=>[1,400,500,0,cl(.5-e*4)]});talk();}
"""+s[b:]
r("AL!=U.cal||AL.idle!='c_talk'?'gw'","AL!=U.cal||!/^c_n?talk$/.test(AL.idle)?'gw'")
r("if(k!='gm'&&!IM[k])await load(k,`../battle/front_${k}.webp`).catch(()=>{});","if(k!='gm'&&!IM['f_'+k])await load('f_'+k,`f_${k}.webp`).catch(()=>{});")
r("load('plate','../battle/plate.jpg').then(()=>Promise.all(['wn','kn','za'].map(k=>load(k,`../battle/front_${k}.webp`)))).catch(()=>{});","load('plate','../battle/plate.jpg').then(()=>load('f_za','f_za.webp')).catch(()=>{});")
# ---- カラドリウス：剣は盾の裏。最初の一太刀の前に引き抜く ----
r("let c_=0;","",0) if "let c_=0;" in s else None
r("u.Q=u.P+(c?(w=='shot'?'g':''):(w=='melee'?'a':''));u.idle=c?(w=='shot'?'c_talkg':'c_talk')","u.Q=u.P+(c?(w=='shot'?'g':'n'):(w=='melee'?'a':''));u.idle=c?(w=='shot'?'c_talkg':'c_ntalk')")
r("idle:'c_talk',ln:{melee:'確実に","idle:'c_ntalk',ln:{melee:'確実に")
r(" talk();S.servo();const WN=C?",""" if(C&&a.Q!='c_'){talk();S.servo();
  await cut(.92,e=>{const k=e<.13?0:e<.34?1:e<.38?2:e<.42?3:4,h=cl((e-.42)/.3);wr(()=>bg(a.cx+20-e*6,0),['tilt',-D*6,1.2],['big',1.55,260]);mul(X2?'#7a7390':'#6b7a9e');speed(e<.34?.12:.5,e*30|0);glow(X(450),430,560,X2?'y':'n',X2?.32:.5);
   on('gr',.13,()=>S.cock());on('dr',.34,()=>{S.zipp();S.swing();cur.h=cur.e;});if(k>1&&e<.52)fig(p+'d'+(k-1),0,0,1,.3);const n=p+'d'+k;fig(n);
   const b=pt(n,'base'),t=pt(n);if(e>.36){const f=1-cl((e-.36)/.3);add(()=>{g.globalAlpha=f*.8;g.strokeStyle=X2?'#ffe9a8':'#cfe4ff';g.lineWidth=16*f+2;g.beginPath();g.moveTo(...b);g.lineTo(...t);g.stroke();});g.globalAlpha=1;const x=b[0]+(t[0]-b[0])*(1-h)*.8,y=b[1]+(t[1]-b[1])*(1-h)*.8;star(x,y,150*(1-Math.abs(h-.4)*.9),.95,20);if(e<.44)for(let j=0;j<4;j++)P('spark',t[0],t[1],rnd(.15,.4),rnd(-700,200),rnd(-600,200),{w:pick([2,3]),g:900});}
   if(e>.14&&e<.34){const f=1-Math.abs(e-.24)/.10,[hx,hy]=pt(n,'head');star(hx-8,hy,85*f,f*.9,-10);}fxdraw();},{cine:1,v:e=>[1.04+.10*slow(cl(e/.34))-.08*slow(cl((e-.34)/.08))+.05*cl((e-.42)/.5),X(420),380,cur.h!=null?16*Math.exp(-(e-cur.h)*12):1.5,cur.h!=null&&e<cur.h+.034?.45:0]});
  a.Q='c_';a.idle='c_talk';}
 talk();S.servo();const WN=C?""")
# 剣の光は、新しい刃の軌道に合わせて描く
r("  ring('back');if(","  if(")
r("if(C&&k>=4)ring('front');","if(C&&k>=1&&age<1)trail(SWF,k,Math.min(k,3.4),(1-age)**1.3,X2?GDC:NVC);")
r("const AXF=","const SWF=[0,1,2,3,4,5,6,7,8,9].map(i=>'c_f'+i),NVC=[[-.05,'60,140,255',.35],[.38,'140,195,255',.55],[.78,'240,248,255',.95]];\nconst AXF=")
r("ex=655,ey=480;S.step();","ex=655+WX*.42,ey=480;S.step();")
r("fig(d.Q+'y05',255+(e>.7?","fig(d.Q+'y05',255+WX*.42+(e>.7?")
r("dx=-115+230*(1-q)-e*12","dx=-115-WX*.22+230*(1-q)-e*12")
r("star(cl(tx,60,760),ty+10","star(tx,ty+10")
r("ex=645,ey=470+(d.cy||0)*.8;S.step();","ex=645+WX*.42,ey=470+(d.cy||0)*.8;S.step();")
r("fig(d.Q+'y05',245+(e>.7?","fig(d.Q+'y05',245+WX*.42+(e>.7?")
r("dx=-120-200*(1-q)+e*10","dx=-120-WX*.22-200*(1-q)+e*10")
r("star(cl(tx,60,760),ty,130*f+10","star(tx,ty,130*f+10")
r("g.strokeText(s,x,y-30*slow(q));","if(wide)y+=50;g.strokeText(s,x,y-30*slow(q));")
r("s=.90+.22*e**1.6;if((cur.a","s=(.90+.22*e**1.6)*(wide?(C?.90:.81):1);if((cur.a")
r("s=.92+.20*e**1.6;wr(","s=(.92+.20*e**1.6)*(wide?.92:1);wr(")
r("return[1.26-.10*slow(cl(e/.3))+.05*e,X(330),420,9*k,.13*k];}}","return[(wide?1.08:1.26)-.10*slow(cl(e/.3))+.05*e,X(330),420,9*k,.13*k];},yw:C?170:CN?120:100}")
# ---- ゼクト：斧は背中。最初の一撃の前に左手で抜いて、両手で頭の上に掲げる ----
r("u.idle=c?(w=='shot'?'c_talkg':'c_ntalk'):u.P+(w=='melee'?'aidle':'idle');","u.idle=c?(w=='shot'?'c_talkg':'c_ntalk'):u.P+'idle';if(!c)u.Q=u.P;")
r("const WN=C?['w0','w1','w2','w3','w4']:['w1','w1','w2','w3','w4'];","const WN=['w0','w1','w2','w3','w4'];")
r(" talk();S.servo();const WN=",""" if(!C&&a.Q==p){talk();S.servo();
  await cut(.86,e=>{const k=e<.24?0:e<.36?1:e<.46?2:3,h=cl((e-.46)/.3);wr(()=>bg(a.cx+20+D*e*6,0),['tilt',D*6,1.2],['big',1.5,250]);mul('#9a6a62');speed(e<.24?.1:.45,e*30|0);glow(X(430),430,560,'r',.24);
   on('gr',.06,()=>S.cock());on('dr',.24,()=>{S.zipp();S.swing();cur.h=cur.e;});on('st',.46,()=>{S.stomp();cur.h=cur.e;dust(400,10);});if(k&&e<.58)fig(p+'x'+(k-1),0,0,1,.3);const n=p+'x'+k;fig(n);
   if(e>.08&&e<.30){const f=1-Math.abs(e-.19)/.11,[hx,hy]=pt(n,'head');star(hx,hy,95*f+10,f*.9);glow(hx,hy,140*f,'r',f);}
   if(k==3){const t=pt(n);star(t[0],t[1],(130+60*h)*(1-Math.abs(h-.5)*.6),.95,20);}fxdraw();},{cine:1,v:e=>[1.02+.08*slow(cl(e/.24))-.09*slow(cl((e-.24)/.2))+.05*cl((e-.46)/.4),400,430,cur.h!=null?15*Math.exp(-(e-cur.h)*11):1.5],yw:5});
  a.Q=p+'a';a.idle=p+'aidle';}
 talk();S.servo();const WN=""")
r("zekt:[0,0,1,2,3,3,3,3,4,5,6]}","zekt:[0,0,1,2,3,3,3,3,4,5,6,7]}")
r("c=='melee'?['b_basea','b_axe']","c=='melee'?['b_base','b_basea','b_axe']")
r("e=='melee'?['z_basea','z_axe']","e=='melee'?['z_base','z_basea','z_axe']")
# ---- 読み込む絵 ----
r("melee:['c_base','c_sword'],cross:['c_base','c_sword','c_cross'],shot:['c_gun','c_baseg'],mg:['c_mg','c_basem']}[c]);","melee:['c_n','c_draw','c_base','c_sword','c_fin'],cross:['c_n','c_draw','c_base','c_sword','c_cross','c_fin'],shot:['c_gun','c_baseg'],mg:['c_mg','c_basem']}[c]);")
r("const ATL=['c_base',","const WIDE={hound:['h_wide'],golm:['g_wide'],truck:['t_wide'],graywolf:['w_wide'],cannon:['k_wide']};\nconst ATL=[...Object.values(WIDE).flat(),'c_n','c_draw','c_fin','c_base',")
r(" for(const k of ATL)if(IM[k]"," for(const u of[AL,FO])for(const k of WIDE[u.k]||[])K_.add(k);\n for(const k of ATL)if(IM[k]")
r("const SH=['c_base','c_gun','c_sword',","const SH=['c_n','c_draw','c_base','c_gun','c_sword',")
r("'cut_golm','b_basea'","'cut_golm','c_fin','h_wide','g_wide','t_wide','b_basea'")
r("graywolf:['w_base','w_run'","graywolf:['w_base','w_wide','w_run'")
r("cla:['k_base','k_gun'","cla:['k_base','k_wide','k_gun'")
r("window.__ok=1;requestAnimationFrame(loop);","size();window.__ok=1;requestAnimationFrame(loop);")
r("window.__t={tick:step,","window.__t={size,get V(){return[VW,VH,wide];},tick:step,")
r("Object.assign(u,{hp:m[k].hp,max:m[k].max});await prep(m);","Object.assign(u,{hp:m[k].hp,max:m[k].max});size();await prep(m);")
open(sys.argv[2],'w').write(s)
