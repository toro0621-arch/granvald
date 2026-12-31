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
 await cut(1.35,e=>{const q=e/1.35,i=Math.min((FN[k]||1)-1,q/.5*(FN[k]||1)|0),nm=(cal?'c_':'F_')+k+i,c=G?[.4,.3]:1?M.pt[nm].head:FR[k][i],ex=c[0]*800,ey=c[1]*1000,z0=1.06+.05*q,pw=wide?980:800,ph=pw*1.25,pt_=wide?-235:0;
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
# ---- 絵コンテ CUT01・02（剣）。タイムシート：[絵, コマ数]。1コマ＝1/24秒 ----
r("const dustOnce=","""const XS=(...a)=>{const o=[];for(const[n,k]of a)for(let i=0;i<k;i++)o.push(n);return o;};
const KX=XS(['k00',6],['k02',2],['k04',2],['k06',1],['k07',1],['k08',1],['k09',1],['k10',3],['k12',2],['k14',2],['k15',1],['k16',1],['k17',1],['k18',1],['k19',1],['k20',1],['k21',1],['k22',1],['k24',2],['k27',3],['k30',3],['k33',3],['k36',4],['k37',1],['k38',1],['k39',1],['k40',1],['k41',1]),KL=KX.length,K_D=24,K_S=30,K_G=43;
const QX=XS(['q00',2],['q02',2],['q04',1],['q05',1],['q06',1],['q07',1],['q08',1],['q09',1],['q10',2],['q12',2],['q14',3],['q17',3],['q20',2],['q22',2],['q24',2],['q26',2],['q28',2],['q30',2],['q33',9]),QH=8,QT=['q04','q05','q06','q07','q08','q09','q10','q12'].map(n=>'c_'+n);
// ブーストの炎：背中から、体の後ろへ
function flame(n,dx,dy,s,k,ang,ox=0,oy=0){if(k<=0)return;const[a,b]=['jet','jet2'].map(w=>{const[x,y]=pt(n,w,dx,s);return[x+ox,y+dy+oy];}),u=ang??Math.atan2(b[1]-a[1],b[0]-a[0]);for(const o of[-26,26]){const L=(200+90*Math.random())*k*s,x=a[0]-Math.sin(u)*o*.55*s,y=a[1]+Math.cos(u)*o*.55*s;g.save();g.translate(x,y);g.rotate(u);add(()=>{spr(GL.o,L*.62,0,L*.95,46*s*k+10,.95);spr(GL.y,L*.40,0,L*.62,28*s*k+6,1);spr(GL.w,L*.22,0,L*.36,17*s+4,1);});g.restore();glow(x,y,95*s*k,'o',.8);}}
async function slash(a,d,B){const E=d.D,hf=B.hit?1:0;talk(a,a.ln.melee);S.servo();a.Q='c_';a.idle='c_talk';
 // CUT01 抜刀 → 沈んで溜める → ブースト加速
 await cut((KL+17)/24,e=>{const f=e*24|0,n='c_'+(f<KL?KX[f]:'l'+(f-KL)%6),go=cl((f-K_G)/5),c=cl((f-K_S)/12),t=Math.max(0,e-K_G/24),v=go*2.3,z=(1+.04*c+.16*cl((f-K_G)/21)**1.3)*(wide?.86:1),dx=go?-34*cl(t/.2)+26*cl((t-.2)/.7):0,dy=go?-10*go+Math.sin(e*41)*5*go:0;
   wr(()=>bg(a.cx+7-t*t*20-t*26*go,v),['tilt',-3-3*go,1.12],['big',1.35,HD]);if(go)speed(.85*go,f);
   on('g',10/24,()=>S.cock());on('d',(K_D-4)/24,()=>{S.zipp();S.swing();});on('c',K_S/24,()=>S.charge());on('go',K_G/24,()=>{S.boost();S.boom(.5);S.stomp();cur.h=cur.e;for(let j=0;j<30;j++)P('smoke',470+rnd(-60,60),930,rnd(.6,1.2),rnd(60,1100),-rnd(10,260),{r:rnd(60,140),dr:2.6,sq:.65,c:1,a:.8});rocks(450,935,12,.7);P('ring',450,930,.4,0,0,{r:420,sq:.2,c:'w'});});
   if(!go){shade([[420,925,220,34]],.45);if(c>0&&(cur.a=(cur.a||0)+cur.dt)>.05){cur.a=0;P('smoke',480+rnd(-60,90),930,.7,rnd(80,420),-rnd(20,120),{r:rnd(40,80),sq:.6,c:1,a:.5*c});}}
   if(go&&(cur.b=(cur.b||0)+cur.dt)>.03){cur.b=0;P('smoke',430+rnd(-60,60),935,.5,rnd(800,1500),-rnd(30,170),{r:rnd(50,110),sq:.6,c:1});}
   flame(n,dx,dy,z,go?2.1:c*.6*(.7+.3*Math.sin(e*50)),-.16,120*z,35*z);if(go)for(const q of[2,1])fig(n,dx+30*q,dy-6*q,z,.16);fig(n,dx,dy,z);
   if(f>K_D+1&&f<K_D+7){const[x,y]=pt(n,'tip',dx,z);star(x,y,130*(1-Math.abs(f-K_D-4)/4),1,20);}if(f>=K_S+3&&f<K_S+10){const q=1-Math.abs(f-K_S-6.5)/3.5,[x,y]=pt(n,'head',dx,z);star(x-6,y,80*q+8,q*.9,-10);}fxdraw();},
  {v:e=>{const f=e*24,g_=cl((f-K_G)/4);return[1.05+.09*slow(cl((f-K_S)/10))-.10*g_,410,520,cur.h!=null?24*Math.exp(-(e-cur.h)*7)+4:cl((f-K_S)/12)*2.5,f>=K_G&&f<K_G+1?.5:f>KL+15?.5:0];}});talk();
 // CUT02 高速ですれ違いざまに斬る → 滑って止まる
 const PX_=[[0,1000+WX],[4,760],[6,570],[7,465],[8,365],[9,150],[10,-60],[12,-330],[14,-450],[17,-520],[22,-545],[60,-552]],dxf=f=>{let i=0;while(i<PX_.length-2&&PX_[i+1][0]<=f)i++;const[p,q]=[PX_[i],PX_[i+1]];return p[1]+(q[1]-p[1])*cl((f-p[0])/(q[0]-p[0]));},HS=hf?6:0,ed=-70*-E*-1;S.boost();
 await cut((QX.length+HS)/24,e=>{let f=e*24;const stop=f>=QH&&f<QH+HS;if(f>=QH)f=Math.max(QH,f-HS);const i=Math.min(QX.length-1,f|0),n='c_'+QX[i],dx=dxf(f),fast=f<13,af=Math.max(0,f-QH);
   wr(()=>bg(26-Math.min(f,14)*.10,f<8?.8:0,2),['big',1.3,HD]);if(fast)speed(f<QH?.8:.45,i);mul(f<QH+2?'#8793b4':`rgb(${[135,147,180].map(c=>Math.round(c+(255-c)*cl((af-2)/12))).join()})`);
   // 敵
   const eo=45,en=!hf?(f<5?d.idle:d.Q+'ev'):af<=0&&!stop?d.idle:stop?d.Q+'y01':d.Q+'y01',mv=!hf?-E*(150*slow(cl((f-5)/6))):E*-1*(stop?rnd(-6,6):10+14*slow(cl(af/8))+rnd(-1.5,1.5)*cl(af/20));shade([[400+eo+mv,915,180,28]],.5);fig(en,eo+mv,-14,.94);if(!hf)on('ms',5/24,S.hop);
   if(!fast||f>=QH)shade([[250+dx,918,120,20],[660+dx,942,130,22]],.6);
   on('sw',4/24,()=>S.swing());
   if(hf)on('hit',QH/24,()=>{S.hit();S.hit();S.ping();const X=465,Y=520+(d.cy||0)*.45;for(let j=0;j<130;j++){const t=Math.PI+gs()*.42,v=rnd(500,2600);P('spark',X,Y+rnd(-20,20),rnd(.2,.8),Math.cos(t)*v*pick([1,1,1,-.6]),Math.sin(t)*v-90,{g:900,dr:1.4,w:pick([2,3,4,6]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}P('ring',X,Y,.4,0,0,{r:430});P('glow',X,Y,.35,0,0,{r:480,c:'w'});});
   fxr=stop?.10:1;
   flame(n,dx,0,1,f<QH+1?1.1:Math.max(0,.9-af*.14));if(fast)for(const q of[3,2,1])fig(n,dx+q*(f<QH?46:24),0,1,.13);fig(n,dx);
   if(f>=5&&f<17){const u=Math.min(QT.length-1,f<=10?f-4+(f-(f|0)):6+(f-10)/2);g.save();g.translate(dx,0);trail(QT,Math.max(.01,u),Math.min(u,2.6),(1-cl((f-11)/6))**1.3,NVC);g.restore();}
   if(f>=9&&f<24&&(cur.a=(cur.a||0)+cur.dt)>.03){cur.a=0;for(let j=0;j<2;j++)P('smoke',400+dx+rnd(-120,170),940,rnd(.6,1.1),rnd(-240,420),-rnd(20,190),{r:rnd(45,105),dr:2.6,sq:.6,c:1,a:.7});if(f<18)P('spark',400+dx-120,938,.3,rnd(100,700),-rnd(60,420),{g:1200,w:2});}on('sk',(9+HS)/24,()=>S.stomp());
   if(hf&&af>0){const X=400+eo+mv,Y=522+(d.cy||0)*.45,q=1-cl((af-1)/12);g.save();g.translate(X,Y);g.rotate(-.05);add(()=>spr(GL.o,0,0,300,40*q+4,q));g.globalAlpha=q;g.fillStyle='#fffaeb';g.beginPath();g.moveTo(-250,0);g.lineTo(0,9*q+1);g.lineTo(250,0);g.lineTo(0,-9*q-1);g.fill();g.restore();g.globalAlpha=1;if(af>21)glow(X,Y,360*cl((af-21)/6),'w',cl((af-21)/6));}
   if(stop)star(465,520+(d.cy||0)*.45,320,1,10);fxdraw();if(!hf)big('MISS',(f-7)/24,190);
   if(f>26&&f<33){const q=1-Math.abs(f-29.5)/3.5,[x,y]=pt(n,'tip',dx);star(x,y,110*q+8,q,20);}},
  {yw:120,v:e=>{const f=e*24,h=QH/24,t=e-h;return[1.02+(hf&&t>=0?.10*Math.exp(-t*3.2):0)+(f>14?.03*cl((f-14)/18):0),430-130*cl((f-9)/12),500,!hf?5*cl(1-f/14):t<0?5:t<HS/24?24:15*Math.exp(-(t-HS/24)*5),hf&&t>=0&&t<.042?.8:hf?.9*cl((f-HS-QX.length+3)/3)**2:0];}});
 if(hf)await stagger(d,B.dmg,1,1);else await evadeEnd(d);}
const dustOnce=""")
r("async function attack(q){orient(q);const a=q.k=='cal'?AL:FO,d=q.k=='cal'?FO:AL;await(","async function attack(q){orient(q);const a=q.k=='cal'?AL:FO,d=q.k=='cal'?FO:AL;await(a==U.cal&&q.w=='melee'&&a.Q!='c_'?slash:")
# ---- 読み込む絵 ----
r("melee:['c_base','c_sword'],cross:['c_base','c_sword','c_cross'],shot:['c_gun','c_baseg'],mg:['c_mg','c_basem']}[c]);","melee:['c_n','c_sla','c_slb','c_base','c_fin'],cross:['c_n','c_draw','c_base','c_sword','c_cross','c_fin'],shot:['c_gun','c_baseg'],mg:['c_mg','c_basem']}[c]);")
r("const ATL=['c_base',","const WIDE={hound:['h_wide'],golm:['g_wide'],truck:['t_wide'],graywolf:['w_wide'],cannon:['k_gun']};\nconst ATL=[...Object.values(WIDE).flat(),'c_n','c_draw','c_sla','c_slb','c_fin','c_base',")
r(" for(const k of ATL)if(IM[k]"," for(const u of[AL,FO])for(const k of WIDE[u.k]||[])K_.add(k);\n for(const k of ATL)if(IM[k]")
r("const SH=['c_base','c_gun','c_sword',","const SH=['c_n','c_sla','c_slb','c_base','c_gun',")
r("'cut_golm','b_basea'","'cut_golm','c_fin','c_draw','c_sword','h_wide','g_wide','t_wide','b_basea'")
r("graywolf:['w_base','w_run'","graywolf:['w_base','w_wide','w_run'")
r("cla:['k_base','k_gun'","cla:['k_base','k_gun'")
r("window.__ok=1;requestAnimationFrame(loop);","size();window.__ok=1;requestAnimationFrame(loop);")
r("window.__t={tick:step,","window.__t={size,get V(){return[VW,VH,wide];},tick:step,")
r("Object.assign(u,{hp:m[k].hp,max:m[k].max});await prep(m);","Object.assign(u,{hp:m[k].hp,max:m[k].max});size();await prep(m);")
# ---- 絵コンテ CUT03・04（マシンガン）は src/strafe.js ----
import os
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'strafe.js')).read()+"const dustOnce=")
r("&&a.Q!='c_'?slash:","&&a.Q!='c_'?slash:a==U.cal&&q.w=='mg'?strafe:")
r("mg:['c_mg','c_basem']}[c]);","mg:['c_mg','c_mgb','c_basem']}[c]);")
r("'c_mg','c_basem','c_cross','z_base'","'c_mg','c_mgb','c_basem','c_cross','z_base'")
r("'c_mg','c_basem','c_cross','cut_cal'","'c_mg','c_mgb','c_basem','c_cross','cut_cal'")
# ---- 絵コンテ CUT05・06（ライフル）は src/snipecal.js ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'snipecal.js')).read()+"const dustOnce=")
r("a==U.cal&&q.w=='mg'?strafe:","a==U.cal&&q.w=='mg'?strafe:a==U.cal&&q.w=='shot'?kneelshot:")
r("shot:['c_gun','c_baseg']","shot:['c_gun','c_gunb','c_baseg']")
r("if(cutLine&&e<.7)","if(cutLine==1&&e<.7)")
s=s.replace("'c_gun',","'c_gun','c_gunb',").replace("'c_gun','c_gunb','c_gunb',","'c_gun','c_gunb',")
# ---- ライフルの弾（src/ammo3 の立体モデル） ----
r("shot:['c_gun','c_gunb','c_baseg']","shot:['c_gun','c_gunb','c_baseg','c_ammo','c_load']")
r("'c_n','c_draw','c_sla'","'c_ammo','c_load','c_n','c_draw','c_sla'")
r("'cut_golm','c_fin'","'cut_golm','c_ammo','c_load','c_fin'")
# ---- 飛び散る破片（src/shard3 の立体モデル）：裂けた鉄板6種・石3種を12コマで回す。塗装の色は、やられた機体の色を重ねる ----
r("['sky','fx','star',","['sky','deb','case','fx','star',")
r("function fxdraw(){","""const DBC={cal:'#4f5a74',zekt:'#a8694a',hound:'#d3a238',golm:'#96352f',graywolf:'#7b8796',truck:'#74745c',cannon:'#5a667e'},DBT={};let DBK='zekt';
function debimg(k){if(DBT[k])return DBT[k];const im=IM.deb,W_=im.naturalWidth||im.width,H_=960,m=canv(W_,H_),c=canv(W_,H_),x=m.getContext('2d'),y=c.getContext('2d');x.drawImage(im,0,1440,W_,H_,0,0,W_,H_);x.globalCompositeOperation='source-in';x.fillStyle=DBC[k]||'#8a8a88';x.fillRect(0,0,W_,H_);y.drawImage(im,0,0,W_,H_,0,0,W_,H_);y.globalCompositeOperation='multiply';y.drawImage(m,0,0);y.globalCompositeOperation='destination-in';y.drawImage(im,0,0,W_,H_,0,0,W_,H_);return DBT[k]=c;}
function shard(p,x,y,r,e){const a=p.a0+p.t*p.w0,n=(p.v??=Math.random()*60|0),f=((a/6.2832*12|0)%12+12)%12,st=p.st,w=r*(st?2.7:5.4),i=st?6+n%3:n%6;if(!st&&e<.3)glow(x,y,w*.34,'o',.55*(1-e/.3));g.save();g.translate(x,y);g.rotate(n+a*.22);g.drawImage(st?IM.deb:debimg(DBK),f*160,i*160,160,160,-w/2,-w/2,w,w);g.restore();}
// マシンガンの空薬莢（src/case3 の立体モデル。24コマ）。小さく描いて、機体や顔を隠さない
function mgcase(p,x,y,r){const f=(((p.a0+p.t*p.w0)/6.2832*24|0)%24+24)%24,L=r*2.5,w=L*300/254;g.save();g.translate(x,y);g.rotate((p.v??=Math.random()*6.28));g.drawImage(IM.case,f%8*150,(f/8|0)*150,150,150,-w/2,-w/2,w,w);g.restore();}
function fxdraw(){""")
r("else if(p.k=='deb'){const a=","else if(p.k=='deb')p.c=='#e1aa3c'?mgcase(p,x,y,r):shard(p,x,y,r,e);\n else if(p.k=='_deb'){const a=")
r("c:pick(['#6b5636','#4f4230','#7d6a45'])","st:1")
r("async function attack(q){orient(q);const a=q.k=='cal'?AL:FO,d=q.k=='cal'?FO:AL;","async function attack(q){orient(q);const a=q.k=='cal'?AL:FO,d=q.k=='cal'?FO:AL;DBK=d.k=='zekt'&&d==AL?'cannon':d.k;")
r("P('ring',x,y,.45,0,0,{r:430*R});P('ring',x,y,.6","if(R>.9)for(let i=0;i<6;i++){const a=rnd(-2.75,-.4),v=rnd(420,900);P('deb',x+rnd(-40,40),y+rnd(-40,40),rnd(1.1,1.7),Math.cos(a)*v,Math.sin(a)*v,{g:1350,r:rnd(20,34)*Math.min(1.25,R),a0:rnd(0,6),w0:rnd(-9,9),fl:rnd(905,955)});}P('ring',x,y,.45,0,0,{r:430*R});P('ring',x,y,.6")
# ---- 続けて戦闘すると止まるのを防ぐ：次の絵を読むあいだは、前の画面を描かない ----
r("async function battle(m){","let BID=0;\nasync function battle(m){const id=++BID;live=false;")
r("await new Promise(r=>setTimeout(r,450));live=false;}","await new Promise(r=>setTimeout(r,450));if(id==BID)live=false;}")
# ---- 必殺技は src/assault.js ----
r("st_=n_>5?100:132,fs=n_>5?112:138;","st_=n_>7?(wide?84:70):n_>5?100:132,fs=n_>7?(wide?96:80):n_>5?112:138,sd=n_>7?.05:.075;")
r("e-.34-k*.075","e-.34-k*sd")
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'assault.js')).read()+"const dustOnce=")
r("a==U.cal&&q.w=='shot'?kneelshot:","a==U.cal&&q.w=='shot'?kneelshot:a==U.cal&&q.w=='cross'?assault:")
r("cross:['c_n','c_draw','c_base','c_sword','c_cross','c_fin']","cross:['c_n','c_as1','c_as2','c_base','c_fin']")
r("'c_n','c_draw','c_sla'","'c_n','c_as1','c_as2','c_draw','c_sla'")
r("'c_fin','c_draw','c_sword'","'c_fin','c_as1','c_as2'")
# ---- グラウヴォルフ（新しいモデル）は src/wolfcut.js ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'wolfcut.js')).read()+"const dustOnce=")
r("(q.w=='melee'?cleave:q.w=='cross'?wolf:mgun)","(q.w=='melee'?cleaver:q.w=='cross'?fangcut:mgun)")
r("'w_cleave','w_fang','k_base'","'w_cleave','w_fang','w_fangb','k_base'")
r("cross:['w_cleave','w_fang']","cross:['w_fang','w_fangb']")
r("'w_gun','w_fang','cut_gert'","'w_gun','w_fang','w_fangb','cut_gert'")
r("GT?[15,3,17.2,5.9]","GT?[15,3,16.6,5.9]")
# ---- 第3話・第4話の敵：ゼクト・エーレ（ヨハン）とアッカー（農民兵）は src/knightcut.js ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'knightcut.js')).read()+"const dustOnce=")
r("a.k=='graywolf'?(q.w=='melee'","a.k=='ehre'?(q.w=='melee'?knightslash:q.w=='cross'?honor:knightgun):a.k=='acker'?peasantgun:a.k=='graywolf'?(q.w=='melee'")
r("u.k=='golm'||u.k=='graywolf'){u.Q=u.P","u.k=='golm'||u.k=='graywolf'||u.k=='ehre'||u.k=='acker'){u.Q=u.P")
r("\nlet FO=U.zekt","""\n// 第3話・第4話の敵（セリフは本編のもの）
U.ehre={k:'ehre',P:'e_',D:1,cx:24,who:'ヨハン',f:'johann',idle:'e_idle',ln:{melee:'平民どもが！',cross:'ブルクハルトの名にかけて！',shot:'叔父上に、手柄を！'},g:'r'};U.acker={k:'acker',P:'a_',D:1,cx:24,who:'農民兵',f:'peasant',idle:'a_idle',ln:{shot:'ご、ごめんなさい！'},dn:'うわああっ……！',g:'y'};
let FO=U.zekt""")
r("GW=a.k=='graywolf',im=IM[C?'cut_cal':","GW=a.k=='graywolf',EH=a.k=='ehre',im=IM[C?'cut_cal':EH?'cut_johann':")
r("GW?['#12060a','#5d1420','#c9b8b4']:","EH?['#2a0610','#8c1f34','#f0c869']:GW?['#12060a','#5d1420','#c9b8b4']:")
r("truck:'#74745c',cannon:","truck:'#74745c',ehre:'#a02a3c',acker:'#5f7f6c',cannon:")
r("FO==U.golm||FO==U.graywolf?'gm'","FO==U.golm||FO==U.graywolf||FO==U.ehre||FO==U.acker?'gm'")
r("await front(k,1,'',FO)","await front(k,FO==U.acker?0:1,'',FO)")
r("g.restore();if(f>0){const X_=400","g.restore();if(f>0&&u.k!='acker'){const X_=400")
r("if(q>0){for(let k=0;k<14;k++){const w=r()*6.28,l=(1-(e*2.4+r())%1)*230;","if(q>0&&!AC_){for(let k=0;k<14;k++){const w=r()*6.28,l=(1-(e*2.4+r())%1)*230;")
# gun()：エーレは剣を立ててから・アッカーは、ふるえて撃つ
r("F=p+'front';talk(a,a.ln.shot);S.servo();","F=p+'front',EK=a.k=='ehre',AC_=a.k=='acker';if(!EK){talk(a,a.ln.shot);S.servo();}")
r("await cut(1.45,e=>{bg(a.cx+(D<0?7:-.5));","await cut(EK?.55:AC_?.9:1.45,e=>{bg(a.cx+(D<0?7:-.5));")
r("fig(p+'talkg',D<0?30:-10);},{v:","fig(p+'talkg',(D<0?30:-10)+(AC_?Math.sin(e*61)*2.5:0));},{v:")
r("fig(A,-D*e*8);}","fig(A,-D*e*8+(AC_?Math.sin(e*61)*3:0),AC_?Math.sin(e*47)*3:0);}")
r("mul('#a8b6cc');fig(F);const[x,y]=pt(F),q=cl((e-.25)/.65)","mul('#a8b6cc');fig(F,AC_?Math.sin(e*61)*2.5:0,AC_?Math.sin(e*47)*2:0);const[x,y]=pt(F),q=cl((e-.25)/.65)")
r("if(e>.3&&e<.58){const f=1-Math.abs(e-.44)/.14","if(!AC_&&e>.3&&e<.58){const f=1-Math.abs(e-.44)/.14")
r("fig(f0>.03?R:A,-D*20*Math.exp(-f0*7))","fig(AC_&&f0>.17?p+'rec2':f0>.03?R:A,-D*(AC_?46:20)*Math.exp(-f0*7))")
r("'k_base','k_gun','k_basem','k_mg'];","'k_base','k_gun','k_basem','k_mg','e_base','e_cleave','e_gun','e_fang','e_fangb','a_base','a_gun','a_wide'];")
r("m.foe?.m=='graywolf'?['w_base'","m.foe?.m=='ehre'?['e_base',...({melee:['e_cleave'],cross:['e_fang','e_fangb']}[e]||['e_gun','e_draw'])]:m.foe?.m=='acker'?['a_base','a_gun','a_wide']:m.foe?.m=='graywolf'?['w_base'")
r("if(m.foe?.m=='graywolf'&&e=='cross'&&!IM.cut_gert)","if(m.foe?.m=='ehre'&&e=='cross'&&!IM.cut_johann)IM.cut_johann=await raw('cut_johann');if(m.foe?.m=='graywolf'&&e=='cross'&&!IM.cut_gert)")
# ---- 整備車両（新しいモデル）は src/truckcut.js ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'truckcut.js')).read()+"const dustOnce=")
r("talk(a,a.ln.mg||a.ln.shot);S.servo();\n await cut(1.3,","if(a.k=='truck')await truckgun(a,d,B);else{talk(a,a.ln.mg||a.ln.shot);S.servo();\n await cut(1.3,")
r("\n if(!B.hit)return evade(d,2);\n // 着弾：小さい火花","}\n if(!B.hit)return evade(d,2);\n // 着弾：小さい火花")
r("a.k=='truck'?[[430,930,330,34]]:","")
r("async function evade(d,shot){","async function evade(d,shot){if(d.k=='truck')return truckevade(d,shot);")
r("on('s1',.38-off,()=>{dust(400+ox);S.step();});on('s2',.66-off,()=>{dust(400+ox);S.step();});","const thud=()=>{if(d.k!='truck')return S.step();noise(.22,420,110,.4);tone(.24,95,46,.3);};on('s1',.38-off,()=>{dust(400+ox);thud();});on('s2',.66-off,()=>{dust(400+ox);thud();});")
r("G=D<0?1:undefined;S.step();","G=D<0?1:undefined;if(d.k!='truck')S.step();")
r("else if(k=='gw'){const tk=AL.k=='truck',z=(tk?1.05:AL.k=='cannon'","else if(k=='gw'&&AL.k=='truck'){const i=Math.min(6,q/.55*7|0),n='t_win'+(i||''),z=(wide?.98:.74)*(1+.05*q),dy=wide?-10:-30;fig(n,wide?20:14,dy,z);const[x,y]=pt(n,'tip',wide?20:14,z);on('sv',.05,S.servo);if((cur.a=(cur.a||0)+cur.dt)>.07){cur.a=0;P('smoke',x,y+dy,rnd(.7,1.1),rnd(-20,30),-rnd(70,150),{r:rnd(16,32),a:.5});}fxdraw();}else if(k=='gw'){const tk=0,z=(tk?1.05:AL.k=='cannon'")
r("fn:()=>{if(!/melee|cross/.test(m.turns[0].w)){","fn:()=>{if(b.k=='truck')tkstart(b);else if(!/melee|cross/.test(m.turns[0].w)){")
r("truck:['t_wide'],","")
r("al=='mat'?['t_all']","al=='mat'?['t_base','t_ev','t_win',...(w('cal')?['t_drive','t_gun']:[])]")
print([s[m.start()-60:m.end()+30] for m in __import__('re').finditer("'t_all'",s)]);s=s.replace("'t_all'","'t_base','t_ev','t_drive','t_gun','t_win'")
# ---- ゼクト・ランス（レオ・第3話から）は src/lancecut.js ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lancecut.js')).read()+"const dustOnce=")
r("a.k=='ehre'?(q.w=='melee'?knightslash","a.k=='lance'?(q.w=='cross'?lancecharge:q.w=='shot'?lancethrow:lancestab):a.k=='ehre'?(q.w=='melee'?knightslash")
r("u.k=='ehre'||u.k=='acker'){u.Q=u.P","u.k=='ehre'||u.k=='acker'||u.k=='lance'){u.Q=u.P")
r("let FO=U.zekt,AL=U.cal;","U.lan={k:'lance',ally:1,f:'leo',P:'l_',D:-1,cx:1,who:'レオ',idle:'l_idle',ln:{melee:'槍で聞くぜ！',cross:'まっすぐ行って、ぶち抜く！',shot:'こいつを食らいな！'},dn:U.leo.dn,g:'r'};let FO=U.zekt,AL=U.cal;")
r("leo:'レオのゼクト'};","leo:'レオのゼクト',lan:'ゼクト・ランス'};")
r("EH=a.k=='ehre',im=IM[C?'cut_cal':","EH=a.k=='ehre',LA=a.k=='lance',im=IM[C?'cut_cal':LA?'cut_leo':")
r("gc=C?['#0b1a44','#24499c','#7fb2ff']:","gc=C?['#0b1a44','#24499c','#7fb2ff']:LA?['#0c1626','#3a5a86','#f0c84a']:")
r("ehre:'#a02a3c',","ehre:'#a02a3c',lance:'#66788f',")
r("else if(k=='gw'&&AL.k=='truck'){","else if(k=='gw'&&AL.k=='lance'){const z=(wide?1.14:1.02)+.07*q;g.save();g.translate(400-400*z,(wide?345:380)-330*z);g.scale(z,z);fig('l_win');g.restore();}else if(k=='gw'&&AL.k=='truck'){")
r("al=='cla'?(c=='mg'","al=='lan'?['l_base',...(w('cal')?(c=='cross'?['l_chg','l_run','l_cut6']:c=='shot'?['l_throw','l_spear','l_pull','l_carry']:['l_run','l_stab']):[])]:al=='cla'?(c=='mg'")
r("if(m.foe?.m=='ehre'&&e=='cross'&&!IM.cut_johann)","if(m.ally=='lan'&&c=='cross'&&!IM.cut_leo)IM.cut_leo=await raw('cut_leo');if(m.foe?.m=='ehre'&&e=='cross'&&!IM.cut_johann)")
r("'a_base','a_gun','a_wide'];","'a_base','a_gun','a_wide','l_base','l_run','l_stab','l_chg','l_cut6','l_throw','l_spear','l_pull'];")
r("if(c=='cross'&&!IM.cut_cal)","if(c=='cross'&&m.ally!='lan'&&!IM.cut_cal)")
r("b.k=='cannon'&&m.turns[0].w=='mg'?b.idle:b.P+'talkg'","b.k=='lance'||b.k=='cannon'&&m.turns[0].w=='mg'?b.idle:b.P+'talkg'")
r("if(m.solo&&AL.hp>0&&FO.hp>0){}else if(AL.hp>0){","if(AL.k=='lance'&&AL.hp>0&&FO.hp<=0&&m.turns.findLast(q=>q.k=='cal')?.w=='shot')await lancepull(FO);if(m.solo&&AL.hp>0&&FO.hp>0){}else if(AL.hp>0){")
# ---- ブルーノの必殺技「ドライシュラーク」は src/brunocut.js（絵は q_。zekt3/map/zposes.py の B） ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'brunocut.js')).read()+"const dustOnce=")
r("a.k=='lance'?(q.w=='cross'?lancecharge","a==U.bru&&q.w=='cross'?skullsplit:a.k=='lance'?(q.w=='cross'?lancecharge")
r("U.lan={k:'lance'","U.bru.ln.cross='へへっ……いくぜぇ！';U.lan={k:'lance'")
r("LA=a.k=='lance',im=IM[C?'cut_cal':","LA=a.k=='lance',BR=a==U.bru,im=IM[C?'cut_cal':BR?'cut_bru':")
r("gc=C?['#0b1a44','#24499c','#7fb2ff']:","gc=C?['#0b1a44','#24499c','#7fb2ff']:BR?['#1c0a06','#8a3414','#ffb23a']:")
r("(c=='mg'?['k_basem','k_mg']:['k_base','k_gun']):c=='melee'?","(c=='mg'?['k_basem','k_mg']:['k_base','k_gun']):al=='bru'&&c=='cross'?['b_base','b_basea','b_axe','q_b','q_c']:c=='melee'?")
r("if(m.ally=='lan'&&c=='cross'&&!IM.cut_leo)","if(m.ally=='bru'&&c=='cross'&&!IM.cut_bru)IM.cut_bru=await raw('cut_bru');if(m.ally=='lan'&&c=='cross'&&!IM.cut_leo)")
r("if(c=='cross'&&m.ally!='lan'&&!IM.cut_cal)","if(c=='cross'&&m.ally!='lan'&&m.ally!='bru'&&!IM.cut_cal)")
r("'l_throw','l_spear','l_pull'];","'l_throw','l_spear','l_pull','q_b','q_c'];")
r("MIR=AL.k=='zekt'&&q.k=='cal';","MIR=AL.k=='zekt'&&q.k=='cal'&&!(AL==U.bru&&q.w=='cross');")
# ---- オットー「アイゼンハーゲル」とクラーラ「シュテルンレーゲン」は src/duocut.js（絵は q_o・q_c の q_r・k_stern） ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'duocut.js')).read()+"const dustOnce=")
r("a==U.bru&&q.w=='cross'?skullsplit:","a==U.bru&&q.w=='cross'?skullsplit:a==U.otto&&q.w=='cross'?ironhail:a==U.cla&&q.w=='cross'?starrain:")
r("U.bru.ln.cross='へへっ……いくぜぇ！';","U.bru.ln.cross='へへっ……いくぜぇ！';U.otto.ln.cross='こ、来ないでください……！';U.cla.ln.cross='全弾、装填。……撃ち上げます。';")
r("BR=a==U.bru,im=IM[C?'cut_cal':BR?'cut_bru':","BR=a==U.bru,OT=a==U.otto,CL=a==U.cla,im=IM[C?'cut_cal':BR?'cut_bru':OT?'cut_otto':CL?'cut_clara':")
r("BR?['#1c0a06','#8a3414','#ffb23a']:","BR?['#1c0a06','#8a3414','#ffb23a']:OT?['#08161a','#1f5a5e','#9fe0c8']:CL?['#120a26','#4a2f86','#c9a8ff']:")
r("al=='cla'?(c=='mg'?","al=='cla'?(c=='cross'?['k_base','k_gun','k_stern']:c=='mg'?")
r("al=='bru'&&c=='cross'?[","al=='otto'&&c=='cross'?['b_base','b_gun','q_c','q_o']:al=='bru'&&c=='cross'?[")
r("if(m.ally=='bru'&&c=='cross'&&!IM.cut_bru)","if(m.ally=='otto'&&c=='cross'&&!IM.cut_otto)IM.cut_otto=await raw('cut_otto');if(m.ally=='cla'&&c=='cross'&&!IM.cut_clara)IM.cut_clara=await raw('cut_clara');if(m.ally=='bru'&&c=='cross'&&!IM.cut_bru)")
r("m.ally!='bru'&&!IM.cut_cal)","m.ally!='bru'&&m.ally!='otto'&&m.ally!='cla'&&!IM.cut_cal)")
r("'q_b','q_c'];","'q_b','q_c','q_o','k_stern'];")
r("&&!(AL==U.bru&&q.w=='cross')","&&!((AL==U.bru||AL==U.otto)&&q.w=='cross')")
# ---- 第3話・第5話のボス：アイゼンヴァハト（ディートリヒ）は src/eisencut.js（絵は i_。newbattle/iposes.py） ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'eisencut.js')).read()+"const dustOnce=")
r("a.k=='ehre'?(q.w=='melee'?knightslash","a.k=='eisen'?(q.w=='melee'?halberd:q.w=='cross'?ironguard:musket):a.k=='ehre'?(q.w=='melee'?knightslash")
r("u.k=='acker'||u.k=='lance'){u.Q=u.P","u.k=='acker'||u.k=='lance'||u.k=='eisen'){u.Q=u.P")
r("U.acker={k:'acker'","U.eisen={k:'eisen',P:'i_',D:1,cx:24,who:'ディートリヒ',f:'dietrich',idle:'i_idle',ln:{melee:'参る！',cross:'私の後ろには、守るべき者がいる。',shot:'足を止めてもらおう。'},dn:'ぐっ……ここまでか。',g:'o'};U.acker={k:'acker'")
r("CL=a==U.cla,im=IM[C?'cut_cal':","CL=a==U.cla,EN=a.k=='eisen',im=IM[C?'cut_cal':EN?'cut_dietrich':")
r("EH?['#2a0610','#8c1f34','#f0c869']:","EN?['#14100c','#6a2a22','#e0a860']:EH?['#2a0610','#8c1f34','#f0c869']:")
r("lance:'#66788f',","lance:'#66788f',eisen:'#6d6a62',")
r("FO==U.ehre||FO==U.acker?'gm'","FO==U.ehre||FO==U.eisen||FO==U.acker?'gm'")
r("glow(X_,Y_,190*f,'r',f);}}else if(k=='gw'&&AL.k=='lance')","glow(X_,Y_,190*f,u.k=='eisen'?'o':'r',f);}}else if(k=='gw'&&AL.k=='lance')")
r("EK=a.k=='ehre',AC_=","EK=a.k=='ehre'||a.k=='eisen',AC_=")
r("if(D>0)glow(hx,hy,90*f,'r',f);","if(D>0)glow(hx,hy,90*f,a.k=='eisen'?'o':'r',f);")
r("K_.add(k);}for(const k of m.foe?.m=='ehre'?","K_.add(k);}for(const k of m.foe?.m=='eisen'?['i_base',...({melee:['i_run','i_cleave'],cross:['i_guard','i_march','i_spin']}[e]||['i_gun','i_draw'])]:m.foe?.m=='ehre'?") if "K_.add(k);}for(const k of m.foe?.m=='ehre'?" in s else r("for(const k of m.foe?.m=='ehre'?","for(const k of m.foe?.m=='eisen'?['i_base',...({melee:['i_run','i_cleave'],cross:['i_guard','i_march','i_spin']}[e]||['i_gun','i_draw'])]:m.foe?.m=='ehre'?")
r("if(m.foe?.m=='ehre'&&e=='cross'&&!IM.cut_johann)","if(m.foe?.m=='eisen'&&e=='cross'&&!IM.cut_dietrich)IM.cut_dietrich=await raw('cut_dietrich');if(m.foe?.m=='ehre'&&e=='cross'&&!IM.cut_johann)")
r("'q_o','k_stern'];","'q_o','k_stern','i_base','i_run','i_cleave','i_gun','i_draw','i_guard','i_march','i_spin','l_carry','e_draw'];")
# ---- 破片を細かく：大きい1枚を「小さめの本体＋細かいかけら」に分ける。細かいほど速く飛び出し、空気ですぐ減速してぱらぱら落ちる。最後は消えぎわをぼかす ----
r("const P=(k,x,y,d,vx=0,vy=0,o={})=>fx.push({k,x,y,d,vx,vy,t:0,sd:Math.random()*99|0,...o});","""const P=(k,x,y,d,vx=0,vy=0,o={})=>{if(k=='deb'&&o.c!='#e1aa3c')return debris(x,y,d,vx,vy,o);fx.push({k,x,y,d,vx,vy,t:0,sd:Math.random()*99|0,...o});};
function debris(x,y,d,vx,vy,o){const R=Math.random,st=o.st,r=o.r||10,add_=(k,q)=>fx.push({k:'deb',x,y,d,vx,vy,t:0,sd:R()*99|0,...o,...q});add_('deb',{r:Math.min(r*(st?.68:.60),st?14:16)*(.85+.3*R())});
 if(fx.length>400)return;const n=st?2:Math.min(7,3+r/6|0),v=Math.hypot(vx,vy),a=Math.atan2(vy,vx);for(let j=0;j<n;j++){const u=R(),q=Math.max(st?2.4:1.9,Math.min(r,26)*(.12+.30*u*u)),l=1-Math.min(1,q/8),b=a+(R()+R()-1)*.75,w=v*(.85+R()*(.6+.6*l))+R()*160;
  add_('deb',{x:x+(R()-.5)*r*2.2,y:y+(R()-.5)*r*2.2,vx:Math.cos(b)*w,vy:Math.sin(b)*w,r:q,d:d*(.8+.5*R()),dr:(o.dr||0)+.25+.95*l,g:(o.g||1500)*(1-.35*l),a0:R()*6.28,w0:(R()-.5)*(26+16*l),fl:o.fl?o.fl+(R()-.5)*26:undefined,t:(o.t||0)-R()*.03,v:R()*60|0});}}""")
r("function shard(p,x,y,r,e){","""const DBM=new Map();function debmip(im,w){if(w>=70)return[im,1];const k=w>=34?2:w>=16?4:8;let q=DBM.get(im);if(!q)DBM.set(im,q={});if(!q[k]){const W_=im.naturalWidth||im.width,H_=im.naturalHeight||im.height;let c=im;for(let j=2;j<=k;j*=2){const m=canv(W_/j,H_/j),x=m.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(c,0,0,W_/j,H_/j);c=m;}q[k]=c;}return[q[k],k];}
function shard(p,x,y,r,e){""")
r("if(!st&&e<.3)glow(x,y,w*.34,'o',.55*(1-e/.3));g.save();g.translate(x,y);g.rotate(n+a*.22);g.drawImage(st?IM.deb:debimg(DBK),f*160,i*160,160,160,-w/2,-w/2,w,w);g.restore();","if(!st&&e<.3&&(r>5||p.sd%3==0))glow(x,y,Math.max(5,w*.34),'o',.55*(1-e/.3));const[im,k]=debmip(st?IM.deb:debimg(DBK),w),c=160/k;g.save();g.globalAlpha=Math.min(1,(1-e)*6);g.translate(x,y);g.rotate(n+a*.22);g.drawImage(im,f*c,i*c,c,c,-w/2,-w/2,w,w);g.restore();")
# ---- 地面：画面の下のはしより先は、絵の最後の1行を引きのばさず、折り返して続ける（寄りの画面で縦じまに見えた） ----
r("for(let y=Math.max(y0,HY+4);y<1000;){const st=y<HY+40?2:4,","for(let y=Math.max(y0,HY+4);y<1170;){const st=y<HY+40?2:y<996?4:6,ys=y<996?y:1992-y,")
r("h=Math.min(st+1,1000-y),hh=y>=1000-st?90:h;","h=st+1,hh=h;")
s=s.replace("(y-y0)*q,(b-a)*s,h*q","(ys-y0)*q,(b-a)*s,h*q")
# ---- 整備車両の画面だけ、家や木を大きくする（車は機体の半分くらいの背なので、機体用の家のままだと車のほうが大きく見える）。目印は、整備車両の立ち位置 cx=525 ----
r("const lvl=b=>","const TKS=2.6,tkbg=(k,cx,v)=>{const y1=M.bg[k][1];g.save();g.translate(400*(1-TKS),y1*(1-TKS));g.scale(TKS,TKS);tile(LV[k][lvl(v*FP/DZ[k])],...M.bg[k],1600+(cx-525)*FP/DZ[k]/TKS);g.restore();};\nconst lvl=b=>")
r("for(const k of['e','d','c','b','a'])t(k);}","for(const k of['e','d','c','b','a'])cx>400?tkbg(k,cx,v):t(k);}")
r("f:'mat',P:'t_',D:-1,cx:1","f:'mat',P:'t_',D:-1,cx:525,_:1")
r("b.k=='lance'||b.k=='cannon'&&m.turns[0].w=='mg'?b.idle","b.k=='lance'||b.k=='ehre'||b.k=='eisen'||b.k=='cannon'&&m.turns[0].w=='mg'?b.idle")
# ---- エーレとアイゼンは、銃を取って構えるまでを1カットで動かす（knightgun・musket）ので、gun() の最初の2カットは飛ばす ----
r("await cut(EK?.55:AC_?.9:1.45,e=>{bg(","if(!EK)await cut(AC_?.9:1.45,e=>{bg(")
r("talk();S.cock();\n await cut(.55,e=>{wr(()=>bg(a.cx+D*1.4)","talk();S.cock();\n if(!EK)await cut(.55,e=>{wr(()=>bg(a.cx+D*1.4)")
# ---- 第4〜8話の味方：ゼクト・シュッツェ（ニーナ）は src/ninacut.js（絵は n_。newbattle/sposes.py） ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ninacut.js')).read()+"const dustOnce=")
r("a.k=='lance'?(q.w=='cross'?lancecharge","a.k=='schutze'?(q.w=='cross'?onepoint:q.w=='mg'?ninapistol:ninasnipe):a.k=='lance'?(q.w=='cross'?lancecharge")
r("u.k=='lance'||u.k=='eisen'){u.Q=u.P","u.k=='lance'||u.k=='eisen'||u.k=='schutze'){u.Q=u.P")
r("U.lan={k:'lance'","U.nin={k:'schutze',ally:1,f:'nina',P:'n_',D:-1,cx:1,who:'ニーナ',idle:'n_idle',ln:{mg:'近い。……でも、外しません。',shot:'距離よし。撃ちます。',cross:'風、なし。……息を、止めて。'},dn:'……数え、まちがえました……。',g:'c'};U.lan={k:'lance'")
r("lan:'ゼクト・ランス'};","lan:'ゼクト・ランス',nin:'ゼクト・シュッツェ'};")
r("LA=a.k=='lance',BR=","LA=a.k=='lance',NI=a.k=='schutze',BR=");r("LA?'cut_leo':","NI?'cut_nina':LA?'cut_leo':");r("LA?['#0c1626','#3a5a86','#f0c84a']:","NI?['#0c1410','#3d5340','#d8e2b0']:LA?['#0c1626','#3a5a86','#f0c84a']:")
r("lance:'#66788f',","lance:'#66788f',schutze:'#5c6675',")
r("else if(k=='gw'&&AL.k=='lance'){","else if(k=='gw'&&AL.k=='schutze'){const z=(wide?1.20:1.05)+.07*q;g.save();g.translate(400-400*z,(wide?330:370)-330*z);g.scale(z,z);fig('n_win');g.restore();}else if(k=='gw'&&AL.k=='lance'){")
r("al=='lan'?['l_base'","al=='nin'?['n_base',...(w('cal')?(c=='cross'?['n_gun','n_draw','n_sp']:c=='mg'?['n_pist']:['n_gun','n_draw']):[])]:al=='lan'?['l_base'")
r("if(m.ally=='lan'&&c=='cross'&&!IM.cut_leo)","if(m.ally=='nin'&&c=='cross'&&!IM.cut_nina)IM.cut_nina=await raw('cut_nina');if(m.ally=='lan'&&c=='cross'&&!IM.cut_leo)")
r("if(c=='cross'&&m.ally!='lan'&&","if(c=='cross'&&m.ally!='nin'&&m.ally!='lan'&&")
r("'l_carry','e_draw'];","'l_carry','e_draw','n_base','n_gun','n_draw','n_sp','n_pist'];")
r("a.k=='ehre'||a.k=='eisen',AC_=","a.k=='ehre'||a.k=='eisen'||a.k=='schutze',AC_=")
r("b.k=='ehre'||b.k=='eisen'||b.k=='cannon'","b.k=='ehre'||b.k=='eisen'||b.k=='schutze'||b.k=='cannon'")
r("K_.add(k);}for(const k of m.foe?.m=='eisen'","K_.add(k);}if(al=='nin'&&c=='cross')K_.add('c_ammo');for(const k of m.foe?.m=='eisen'")
# ---- 防御（味方全員）は src/guardcut.js（絵は x_guard） ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'guardcut.js')).read()+"const dustOnce=")
r("DBK=d.k=='zekt'&&d==AL?'cannon':d.k;await(","DBK=d.k=='zekt'&&d==AL?'cannon':d.k;GDU=null;if(q.guard&&d==AL)await guardup(d);await(")
r("(a,d,q);if(d.hp<=0)await down(d);","(a,d,q);GDU=null;if(d.hp<=0)await down(d);")
r("if(al=='nin'&&c=='cross')K_.add('c_ammo');","if(al=='nin'&&c=='cross')K_.add('c_ammo');if(!/^(nin|mat)$/.test(al)&&m.turns.some(q=>q.guard))K_.add('x_guard');")
r("if(live)console.error('絵がない',n)","if(live)console.error('絵がない',n)") if 0 else None
r("'n_sp','n_pist'];","'n_sp','n_pist','x_guard'];")
r("function explode(x,y,R=1){","function explode(x,y,R=1){if(GDU){R*=.62;x+=GDU.D<0?-50:50;y+=50;}")
# ---- 正面のカット（必殺技全般）は src/frontcut.js（絵は c_fr・w_fangc・e_fangc・i_bash・q_b・q_o の v/w・c_nose） ----
r("const dustOnce=",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'frontcut.js')).read()+"const dustOnce=")
r("'n_pist','x_guard'];","'n_pist','x_guard','c_fr','c_as3','c_as4','c_as5','w_fangc','e_fangc','i_bash','c_nose'];")
r("cross:['c_n','c_as1','c_as2',","cross:['c_n','c_fr','c_as1','c_as2','c_as3','c_as4','c_as5',");r("cross:['e_fang','e_fangb']","cross:['e_fang','e_fangc','e_fangb']");r("cross:['w_fang','w_fangb']","cross:['w_fang','w_fangc','w_fangb']");r("cross:['i_guard','i_march','i_spin']","cross:['i_guard','i_march','i_bash','i_spin']")
r("if(al=='nin'&&c=='cross')K_.add('c_ammo');","if(al=='nin'&&c=='cross')K_.add('c_ammo');if((al=='nin'||al=='cla')&&c=='cross')K_.add('c_nose');")
# ---- 次の戦闘の絵を読みこんでいる間に前の画面を描いても止まらないように、絵がなければ飛ばす（戦闘中なら記録に残す） ----
r("function fig(n,dx=0,dy=0,s=1,a=1){const q=M.at[n],z=s/.8;","function fig(n,dx=0,dy=0,s=1,a=1){const q=M.at[n],z=s/.8;if(!q||!IM[q[0]]){if(live)console.error('絵がない',n);return;}")
r("function fig(n,dx=0,dy=0,s=1,a=1){const q=","function fig(n,dx=0,dy=0,s=1,a=1){if(GDU)n=gdm(n,dx,dy,s);const q=")
# ---- ニーナの一点狙撃：三連射とリロード（絵は n_load・薬室は c_load） ----
r("'i_bash','c_nose'];","'i_bash','c_nose','n_load'];");r("if(al=='nin'&&c=='cross')K_.add('c_ammo');","if(al=='nin'&&c=='cross')for(const k of['c_ammo','c_load','n_load'])K_.add(k);")
# ---- 背景の磨き直し（bg3_*・sky3。左右がつながる絵なので、反転せずにくり返す） ----
i=s.index("function tile(im"); s=s[:i]+"function tile(im,y0,y1,off){for(let n=Math.floor((off+XL)/4000);n*4000<off+XR;n++)g.drawImage(im,n*4000-off,y0,4000,y1-y0);}"+s[s.index("\n",i):]
i=s.index("{const o=-350-cx*.05;"); j=s.index("t('f');",i); s=s[:i]+"{const o=-350-cx*.05;for(let n=Math.floor((XL-o)/3000);o+n*3000<XR;n++)g.drawImage(IM.sky,o+n*3000,-20,3001,820);}"+s[j:]
i=s.index("for(let n=",s.index(",ys=y<996?")); j=s.index("y+=st;",i); s=s[:i]+"for(let n=Math.floor((off+XL)/4000);n*4000<off+XR;n++){const a=Math.max(0,off+XL-n*4000),b=Math.min(4000,off+XR-n*4000);if(b>a)g.drawImage(im,a*s,(ys-y0)*q,(b-a)*s,h*q,n*4000-off+a,y,b-a,hh);}"+s[j:]
r("`bg2_${k}.webp`).then(i=>{LV[k]=levels(i);})","`bg3_${k}.webp`).then(i=>{LV[k]=levels(i);delete IM['bg_'+k];})"); r("...['sky','deb'","load('sky','sky3.webp'),...['deb'"); i=s.index("for(let n=Math.floor((XL-x)/pw)"); j=s.index("g.restore();}\n  if(fire)",i); s=s[:i]+"g.drawImage(IM.plate,0,0,3000,1250,x-pw,pt_,pw*3,ph);"+s[j:]
r("g.fillStyle='#7f9a63'","g.fillStyle='#6f8156'")
s=s.replace('../battle/','')   # 前の戦闘画面（battle/）はなくした。front.json と plate.jpg は battle2/ にある
open(sys.argv[2],'w').write(s)
