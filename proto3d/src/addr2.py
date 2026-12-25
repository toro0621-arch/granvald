s=open('/home/claude/proto/bt_index_bak.html').read()
def r(a,b,n=1):
    global s; assert a in s,a[:90]; s=s.replace(a,b,n)
r("const hold=(u,w)=>{if(u.k=='truck')","const hold=(u,w)=>{if(u.k=='cannon'){const m=w=='mg';u.Q=m?'k_m':'k_';u.idle=m?'k_mtalk':'k_idle';return;}if(u.k=='truck')")
r("if(u.k=='hound'||u.k=='golm')","if(u.k=='hound'||u.k=='golm'||u.k=='graywolf')")
r("U.cal.ally=1;","""U.cal.ally=1;
// 第2話の3人（セリフは本編のもの）
U.graywolf={k:'graywolf',P:'w_',D:1,cx:24,who:'ゲルト',f:'gert',idle:'w_idle',ln:{get melee(){return AL==U.cal?'来い、貴族！':'捨て駒の意地を見せてやる！';},cross:'捨て駒の意地を見せてやる！',shot:'軍で習わなかったか？'},dn:'ぐっ……。腕も、口だけじゃなかったか……。',g:'r'};
U.cla={k:'cannon',ally:1,f:'clara',P:'k_',D:-1,cx:1,who:'クラーラ',idle:'k_idle',ln:{shot:'照準よし。撃ちます！',mg:'そこ、狙えます。'},g:'r'};U.leo={...ZA('レオ','leo','まっすぐ行って、ぶっ飛ばす！','借りは返すぜ！'),dn:'くそっ……ここまで、かよ……！'};""")
r("mat:'整備車両'};","mat:'整備車両',cla:'ゼクト・キャノン',leo:'レオのゼクト'};")
# マシンガン／ガトリング
r("async function mgun(a,d,B){const D=a.D,C=a.k=='cal',p=a.P+(C?'m':''),E=d.D,T=p+(C?'talk':'talkg'),A=p+'aim',R=p+'rec',F=p+'front',","async function mgun(a,d,B){const D=a.D,C=a.k=='cal',CN=a.k=='cannon',GT=a.k=='graywolf',MGR=GT?18:13,p=a.P+(C||CN?'m':''),E=d.D,T=p+(C||CN?'talk':'talkg'),sp=n=>GT?p+n+((cur.e*26|0)%3):p+n,")
r("CZ=C?[15,3.4,14.6,5.6]:[15,3.2,14,5.2];talk(a,C?a.ln.mg:a.ln.shot)","CZ=C?[15,3.4,14.6,5.6]:CN?[15,3.2,15.4,5.6]:GT?[15,3,17.2,5.9]:[15,3.2,14,5.2];talk(a,a.ln.mg||a.ln.shot)")
r("const MGR=13;   // 1秒に撃つ数\n","")
r("bg(a.cx-D*(8-e*1.1)*(C?1:.2),0,GX);shade([[X(470)","bg(a.cx-D*(8-e*1.1)*(C||CN?1:.2),0,GX);shade([[X(CN?420:GT?430:470)")
r(" talk();S.load();S.load();\n"," talk();S.load();S.load();if(GT)S.drill(1.3,70,420,.06);\n")
r("await cut(1.15,e=>{wr(()=>bg(a.cx-2-e*.6,0,-2-e*.6)","await cut(1.15,e=>{const F=sp('front');wr(()=>bg(a.cx-2-e*.6,0,-2-e*.6)")
r("on('eye',.10,S.eye);if(e>.06&&e<.34){const g_=1-Math.abs(e-.20)/.14,[hx,hy]=pt(F,'head');star(hx,hy+(C?10:0),(C?60:90)*g_+15,g_*.8);}\n  for(let j=0;j<11;j++)","on('eye',.10,S.eye);if(e>.06&&e<.34){const g_=1-Math.abs(e-.20)/.14,[hx,hy]=pt(F,'head');star(hx,hy+(C?10:0),(C?60:90)*g_+15,g_*.8);if(GT||CN)glow(hx,hy,120*g_,'r',g_);}\n  for(let j=0;j<(GT?14:11);j++)")
r("await cut(n/MGR+.16,e=>{wr(","await cut(n/MGR+.16,e=>{const A=sp('aim'),R=sp('rec');wr(")
r("const n=B.hit?13:11;","const n=GT?(B.hit?20:15):B.hit?13:11;")
r("shade(a.k=='truck'?","shade(GT?[[285,925,150,32],[400,830,100,24]]:CN?[[500,915,130,28],[645,850,100,22]]:a.k=='truck'?")
r("glow(Z-D*170,Y,230,C?'o':'b',1,15)","glow(Z-D*170,Y,230,C||GT||CN?'o':'b',1,15)")
r("c:C?undefined:pick(['#ffcd78','#bfe6ff','#ffffff'])","c:C||GT||CN?undefined:pick(['#ffcd78','#bfe6ff','#ffffff'])")
r("glow(x+D*70*k,y,190,C?'y':'c',k,62)","glow(x+D*70*k,y,190,C||GT||CN?'y':'c',k,62)")
r("sum=Math.round(B.dmg*.55),N=11,","sum=Math.round(B.dmg*.55),N=GT?16:11,")
new=r'''// ---- グラウヴォルフ：大鉈 ----
const NTF=[0,1,2,3,4,5,6].map(i=>'w_f'+i),NTG=[0,1,2,3,4,5,6].map(i=>'w_g'+i),NTC=[[.02,'255,50,40',.28],[.40,'255,150,110',.42],[.80,'255,245,235',.75]];
// 刃の軌道が通ったあとに残る、牙の形の傷。p＝1本目・2本目の伸び
function fang(x,y,s,a,p1=1,p2=1){if(a<=0)return;for(const[m,p]of[[-1,p1],[1,p2]]){if(p<=0)continue;const n=22,O=[],I=[];for(let i=0;i<=n;i++){const t=i/n*p,q=-1+2*t,w=Math.sin(Math.min(1,t*1.12)*Math.PI)**.8*.15*(1-t*.35),cx_=m*(.52-.40*t-.20*Math.sin(t*Math.PI))*-1*-1,yy=q*.95;O.push([x+(cx_-w*m*.2)*s,y+yy*s]);I.push([x+(cx_+w*m)*s,y+yy*s]);}
  const path=()=>{g.beginPath();O.forEach((v,i)=>i?g.lineTo(...v):g.moveTo(...v));I.reverse().forEach(v=>g.lineTo(...v));g.closePath();I.reverse();};add(()=>{for(const[w,c,k]of[[s*.20,'255,40,25',.25],[s*.10,'255,120,60',.45],[s*.035,'255,225,190',.8]]){path();g.strokeStyle=`rgba(${c},${Math.min(1,k*a)})`;g.lineWidth=w;g.lineJoin='round';g.stroke();}});g.globalAlpha=Math.min(1,a);path();g.fillStyle='#fffaf0';g.fill();g.globalAlpha=1;}}
const gash=(x,y,n,a0,sp)=>{for(let j=0;j<n;j++){const t=a0+gs()*sp,v=rnd(300,2000)*pick([1,1,-1]);P('spark',x,y,rnd(.25,.8),Math.cos(t)*v,Math.sin(t)*v,{g:700,dr:1.5,w:pick([2,3,4,6]),c:pick(['#ffebbe','#ffc86e','#ff7a4a'])});}};
// ひと振り。N＝コマ、k0＝牙の何本目か（0＝ふつうの斬撃）
async function chopN(a,d,B,N,Q,ht,k0,X0,Y0,A0){Y0+=(d.cy||0)*.85;const hf=B.hit?1:0,E=d.D,V=(hor(11.5,2,19.5,6.4)-600)/1.16+600-HY;S.swing();noise(.35,300,1700,.5,'bandpass');
 await cut(k0==1?(hf?.44:.40):hf?.86:.85,e=>{const i=e*30|0,k=Q[Math.min(Q.length-1,i)],stop=hf&&i>=ht&&i<ht+4,te=Math.max(0,e-(ht+4)/30);wr(()=>bg(4+e*1.5,0,4),['tilt',k0==2?7:-6,1.16],['big',1.34,V]);mul(k0?'#6a4a50':'#7c6a66');
  const rot=(k0==2?-7:6)*Math.PI/180,q=slow(cl((e-(ht-3)/30)/.22)),ox=215+(hf?(i>=ht?16+te*70:0):225*q)+(k0==2&&hf?16:0),y=hf?(i<ht?(k0==2?3:-1):stop?1:Math.min(4,1+yi(te))):-2;g.save();g.translate(400,600);g.rotate(rot);g.translate(-400,-600);fig(y==-1?d.idle:y==-2?(k0!=2&&i<ht-3?d.idle:d.Q+'ev'):d.Q+'y'+String(y).padStart(2,0),ox+(stop?rnd(-6,6):0),-56,.86);g.restore();if(!hf&&k0!=2)on('ms',(ht-3)/30,S.hop);
  shade([[320,910,170,32],[90,850,130,26]]);if(k0&&hf&&i>=(k0==1?ht:0))fang(X0,Y0,230,1,k0==1?cl((e-ht/30)/.07):1,k0==2?cl((e-ht/30)/.07):0);
  if(k>0&&i<ht+3)fig(N[k-1],0,0,1,.28);fig(N[k]);const ag=cl((e-.36)/.3);if(k>0&&ag<1)trail(N,k,Math.min(k,2.6),(1-ag)**1.2,NTC);
  if(hf)on('hit',ht/30,()=>{S.hit();S.boom(.6);gash(X0,Y0,100,A0,.8);P('ring',X0,Y0,.45,0,0,{r:450});P('glow',X0,Y0,.4,0,0,{r:480,c:k0?'r':'w'});rocks(X0,Y0,8,.8);});if(hf&&!k0)on('ex',(ht+4)/30,()=>{S.boom(.8);explode(660,440,1.2);});
  fxr=stop?.12:1;if(hf&&i>=ht&&i<ht+2)star(X0,Y0,360,1,25);fxdraw();if(!hf&&k0!=1)big('MISS',e-ht/30,190);},{v:e=>{const h=ht/30;return[1+(!hf||e<h?.03:.08*Math.exp(-(e-h)*3.6)),520,520,!hf||e<h?4:e<h+.13?27:19*Math.exp(-(e-h-.13)*4.8),hf&&e>=h&&e<h+.034?.8:0];}});}
async function cleave(a,d,B){talk(a,a.ln.melee);const HS=hor(13,2.4,17.2,6)-HY,ST=.36,T0=.42,WG=t=>{const k=Math.floor(t/2),u=(t-k*2)*20,n=u|0;return k*2+M.WW[n]+(M.WW[n+1]-M.WW[n])*(u-n);};
 await cut(ST*3.95,e=>{const t=T0+e/ST,k=(t%2)*10|0,z=.82+.035*(t-T0),w=WG(t);cur.sx=cur.w!=null&&cur.dt?-(w-cur.w)*150/(cur.dt*30):0;cur.w=w;wr(()=>bg(-3.4+(WG(t)-WG(T0))*1.72,0),['big',1.5,HS]);speed(.18,e*30|0);
  for(let j=1;j<=4;j++)on('s'+j,(j+.05-T0)*ST,()=>{S.stomp();cur.h=cur.e;const x=430+(j&1?100:20);dust(x,13);rocks(x,935,6,.5);P('ring',x,930,.4,0,0,{r:300,sq:.22,c:'w'});});
  shade([[430,925,200*z,34]],.6);fig('w_s'+String(k).padStart(2,0),30,0,z);fxdraw();},{v:e=>[1.02,400,560,cur.h!=null?17*Math.exp(-(e-cur.h)*12):0]});
 talk();S.servo();
 await cut(.72,e=>{const i=e*30|0,w=e<.08?0:e<.16?1:e<.26?2:3,h=cl((e-.24)/.45),n='w_w'+w;wr(()=>bg(a.cx-18,0,0),['tilt',7,1.25],['big',1.6,300]);mul('#8a5f58');speed(.5,i);glow(430,400,560,'r',.28);if(w&&e<.34)fig('w_w'+(w-1),0,0,1,.3);fig(n,rnd(-2,2)*h,rnd(-2,2)*h);
  const b=pt(n,'base'),t=pt(n);on('sh',.18,S.shing);if(e>.18){const u=cl((e-.18)/.24),x=b[0]+(t[0]-b[0])*u,y=b[1]+(t[1]-b[1])*u;star(x,y,90+90*h,.95,30);const r=sr(i);for(let j=0;j<8;j++){const f=r()*u;glow(b[0]+(t[0]-b[0])*f+r()*50-25,b[1]+(t[1]-b[1])*f-r()*50,8+r()*9,'o',.9);}}
  on('ey',.20,S.eye);if(e>.20&&e<.46){const f=1-Math.abs(e-.33)/.13,[hx,hy]=pt(n,'head');star(hx,hy,80*f+10,f*.8);glow(hx,hy,150*f,'r',f);}},{cine:1,v:e=>{const h=cl((e-.24)/.45);return[1.03+.09*h*h,430,330,2+4*h,e>.67?.4:0];}});
 await chopN(a,d,B,NTF,[0,1,2,3,3,3,3,3,4,5,6],3,0,650,440,.6);if(B.hit)await stagger(d,B.dmg,1,1);else await evadeEnd(d);}
// ---- 狼牙断ち：獣のように伏せ、飛びかかって、二本の牙を打ち込む ----
async function wolf(a,d,B){const hf=B.hit?1:0;await cutin(a,'狼牙断ち');talk(a,a.ln.cross);tone(1.0,58,92,.3,'sawtooth');noise(1.0,180,420,.35,'bandpass');
 await cut(1.05,e=>{const i=e*30|0,q=cl(e/.9),r=sr(i);wr(()=>bg(a.cx-20,0,0),['big',1.7,220]);mul('#7a4a4a');glow(400,520,620,'r',.22+.16*q);shade([[330,905,260,40]],.6);fig('w_low',-10+rnd(-2,2)*q,10+8*q);const[hx,hy]=pt('w_low','head');
   if((cur.a=(cur.a||0)+cur.dt)>.07){cur.a=0;P('smoke',rnd(100,700),930,.9,rnd(-60,60),-rnd(60,200),{r:rnd(50,90),sq:.6,c:1,a:.5});}fxdraw();for(let j=0;j<10;j++){const w=r()*6.28,l=(1-(e*2+r())%1)*260+20;glow(hx+Math.cos(w)*l,hy+Math.sin(w)*l,9,'r',q);}
   on('ey',.30,()=>{S.eye();S.shing();});if(e>.28&&e<.72){const f=1-Math.abs(e-.50)/.22;star(hx,hy,150*f+10,f);glow(hx,hy,240*f,'r',f);}},{cine:1,v:e=>[1.04+.16*slow(cl(e/1.05)),500,390,1+4*cl(e/.9)]});
 talk();S.stomp();S.boost();
 await cut(.62,e=>{const q=cl(e/.62),z=.62+.62*q**1.7,i=e*30|0,dx=-150*(1-q),dy=150*(1-q)-70*Math.sin(q*Math.PI);wr(()=>bg(a.cx-14-e*22,1,0),['tilt',8,1.25],['big',1.6,330]);mul('#7a4a4a');speed(.75,i);glow(400+dx,420+dy,560*z,'r',.32);on('d',0,()=>{dust(240,20);rocks(240,935,16,.9);});
  for(const n of[2,1])fig('w_leap',dx-46*n*z,dy+44*n*z,z,.2);fig('w_leap',dx,dy,z);fxdraw();const[x0,y0]=pt('w_leap'),x=x0*z+400*(1-z)+dx,y=y0*z+926*(1-z)+dy;on('sh',.24,S.shing);if(e>.22){const f=cl((e-.22)/.14);star(cl(x,40,740),y,(150+90*q)*f,.95,i*7);}},{cine:1,v:e=>{const q=e/.62;return[1.03+.05*q,430,380,4+9*q*q,cl((e-.56)/.06)*.6];}});
 await chopN(a,d,B,NTF,[1,2,3,3,3,3,3,4,5,6],2,1,655,430,.5);await chopN(a,d,B,NTG,[0,1,2,2,2,2,2,3,4,5,6],2,2,655,430,-.6);if(!hf)return evadeEnd(d);
 // 斬り抜けたあとの一拍。敵に残った牙の跡が燃え上がる
 const HZ=hor(11,2.2,20,6.4)-HY,ex=645,ey=470+(d.cy||0)*.8;S.step();
 await cut(1.25,e=>{const q=slow(cl(e/.35)),w=cl((e-.92)/.3);wr(()=>bg(d.cx+2,0,1),['big',1.15,HZ]);mul('#a07c78');shade([[ex,900,120,20]],.5);fig(d.Q+'y05',245+(e>.7?rnd(-2,2)*(1+w*2):0),-26,.76);const pu=.6+.12*Math.sin(e*26);fang(ex,ey,175+70*w,pu+w*.6);if(w)glow(ex,ey,440*w,'r',w*1.2);
  for(const[t,k]of[[.60,0],[.76,1],[.88,2]])on('s'+k,t,()=>{S.ping();gash(ex,ey,14,rnd(0,6),2);});on('r',.85,()=>tone(.4,220,1200,.13,'sawtooth',0,1));
  const dx=-120-200*(1-q)+e*10;shade([[400+dx-30,950,230,34]],.6);if(e<.2)for(const k of[2,1])fig('w_zan',dx-70*k,8,.98,.18);fig('w_zan',dx,8,.98);const[tx,ty]=pt('w_zan','tip',dx,.98),[hx,hy]=pt('w_zan','head',dx,.98);on('g',.36,S.shing);if(e>.32&&e<.72){const f=1-Math.abs(e-.52)/.2;star(cl(tx,60,760),ty,130*f+10,f,20);glow(hx,hy+8,120*f,'r',f);}on('du',.05,()=>dust(400+dx,14));fxdraw();},{cine:1,v:e=>[1.02+.06*e,500,480,e>.88?6*(e-.88)/.4:0,cl((e-1.13)/.12)]});
 await stagger(d,B.dmg,1,0,B.dmg,2);}
// ---- ゼクト・キャノン：片ひざをつき、盾を立てて、肩の砲を撃つ ----
async function snipe(a,d,B){const hf=B.hit?1:0,GZ=hor(15,3.2,15.4,5.6)-HY,FT=[[600,925,120,26],[760,880,90,22]];talk(a,a.ln.shot);S.servo();
 await cut(1.2,e=>{bg(a.cx+8-e*1.1);shade([[440,925,170,30]],.5);fig('k_talkg',10);},{v:e=>[1+.03*e,400,520]});talk();
 await cut(.95,e=>{const k=e<.10?0:e<.22?1:e<.42?2:3,n=['k_k0','k_k1','k_k2','k_aim'][k];wr(()=>bg(a.cx-e*.7,0,1),['big',1.45,GZ]);shade(FT);on('k1',.02,S.servo);on('k2',.22,()=>{S.stomp();cur.h=cur.e;dust(640,14);rocks(640,935,6,.45);P('ring',620,930,.4,0,0,{r:260,sq:.22,c:'w'});});on('k3',.42,()=>{S.servo();S.load();});on('k4',.66,S.load);
   if(k&&e<.50)fig(['k_k0','k_k1','k_k2'][k-1],0,0,1,.3);fig(n);fxdraw();on('ey',.60,S.eye);if(e>.58&&e<.84){const f=1-Math.abs(e-.71)/.13,[hx,hy]=pt('k_aim','head');star(hx-8,hy,70*f,f);glow(hx-8,hy,120*f,'r',f);}},{v:e=>[1.03+.14*slow(cl((e-.3)/.6)),470,480,cur.h!=null?11*Math.exp(-(e-cur.h)*10):0]});
 S.charge();const F='k_front',[fx0,fy0]=pt(F);
 await cut(1.05,e=>{const i=e*30|0,q=cl((e-.2)/.7),r=sr(i);wr(()=>bg(a.cx-2-e*.6,0,-2-e*.6),['tilt',-5,1.12],['big',1.5,150]);mul('#a8b6cc');fig(F);
   if(q>0){for(let k=0;k<16;k++){const w=r()*6.28,l=(1-(e*2.4+r())%1)*260+30;glow(fx0+Math.cos(w)*l,fy0+Math.sin(w)*l,13,'y',q);}glow(fx0,fy0,90+190*q,'o',q);glow(fx0,fy0,60+120*q,'y',q*1.1);add(()=>spr(CORE,fx0,fy0,18+66*q,18+66*q,q));}if(e>.95)star(fx0,fy0,340+460*(e-.95)/.1,1,i*9);},{cine:1,v:e=>[1.24-.10*slow(cl(e/.35))+.06*e,300,380,4*cl((e-.2)/.7),e>.95?.65*(e-.95)/.1:0]});
 await cut(.8,e=>{wr(()=>bg(a.cx-1.4,0,1.4),['big',1.45,GZ]);shade(FT);const[x,y]=pt('k_aim'),n=e<.034?'k_aim':e<.30?'k_rec':e<.48?'k_rec2':'k_aim',bk=34*Math.exp(-e*5.5);
   on('f',0,()=>{S.gun();S.boom(1.1);noise(1.3,1200,60,.6);for(let j=0;j<26;j++){const t=Math.PI+rnd(-.75,.75),v=rnd(150,1000);P('smoke',x,y,rnd(.8,1.6),Math.cos(t)*v,Math.sin(t)*v*.8,{r:rnd(65,140),dr:3,a:.8});}for(let j=0;j<60;j++){const t=Math.PI+gs()*.5,v=rnd(600,2200);P('spark',x,y,rnd(.15,.5),Math.cos(t)*v,Math.sin(t)*v,{w:pick([3,4,6])});}for(let j=0;j<24;j++)P('smoke',600+rnd(-260,200),925,rnd(.8,1.4),rnd(-560,560),-rnd(10,170),{r:rnd(60,130),dr:2.8,sq:.55,c:1,a:.75});rocks(620,935,12,.6);P('ring',x-20,y,.45,0,0,{r:420,sq:1.15});P('ring',600,930,.5,0,0,{r:480,sq:.2,c:'w'});});
   on('ca',.42,()=>{S.load();P('deb',650,430,1.3,320,-520,{g:1700,r:17,a0:0,w0:15,c:'#e1aa3c',fl:930});P('smoke',650,430,.8,90,-120,{r:60,a:.5});});
   const l=e*4600;if(l<900){glow(x-l+130,y-l*.12,360,'o',1,46);glow(x-l,y-l*.12,150,'y',1.3,40);add(()=>spr(CORE,x-l,y-l*.12,46,24,1));}
   fig(n,bk,0);fxdraw();const f=1-e/.24;if(f>0){star(x-20,y,420*(.6+.6*f),f,(e*30|0)*7);glow(x-170*f,y,400,'y',f,110);}},{v:e=>[1.03,460,500,34*Math.exp(-e*6),e<.034?.75:0]});
 S.fly();noise(.9,3200,500,.3,'bandpass');
 // 砲弾は弧をえがいて飛ぶ：空へ昇って、敵の上から落ちてくる
 await cut(.75,e=>{const i=e*30|0,q=e/.75,an=-.30+.62*q,x=360-60*q,y=430+30*Math.sin(e*24);g.save();g.translate(400,500);g.rotate(-an);g.scale(1.3,1.3);g.translate(-400,-500);bg(-10-e*150,5);g.restore();mul('#d6d6d6');g.save();g.translate(x,y);g.rotate(-an);
   for(let k=0;k<4;k++){const u=(e*3.0+k/4)%1;add(()=>spr(RING.w,40+u*420,0,(50+u*170)*.34,(50+u*170)*1.1,(1-u)*.85));}for(let k=0;k<9;k++){const u=(e*4.2+k/9)%1;g.globalAlpha=.5*(1-u);g.drawImage(IM.fx,(k%3)*160,640,160,160,60+u*560-60,-60-u*26,120+u*70,120+u*52);g.globalAlpha=1;}glow(230,0,330,'o',1,58);glow(120,0,170,'y',1.2,34);
   g.fillStyle='#23262d';g.strokeStyle='#0b0c10';g.lineWidth=4;g.beginPath();g.moveTo(-92,0);g.quadraticCurveTo(-62,-30,-14,-31);g.lineTo(58,-31);g.lineTo(58,31);g.lineTo(-14,31);g.quadraticCurveTo(-62,30,-92,0);g.fill();g.stroke();g.fillStyle='#4d5463';g.beginPath();g.moveTo(-80,-7);g.quadraticCurveTo(-56,-24,-14,-25);g.lineTo(54,-25);g.lineTo(54,-15);g.lineTo(-20,-14);g.fill();g.fillStyle='#b98a2f';g.fillRect(30,-31,10,62);g.fillStyle='#e8c56a';g.fillRect(30,-25,10,11);glow(-92,0,70,'y',.9,60);g.restore();},{v:()=>[1,400,500,7]});
 await cut(.34,e=>{const q=e/.34,E=d.D,x=960-(560+(hf?0:-40))*q,y=60+(hf?430:800)*q*q+80*q+(d.cy||0)*q;bg(d.cx,0,3);shade([[370,925,190,28]],.5);fig(hf||q<.55?d.idle:d.Q+'ev',-30-(hf?0:90*cl((q-.55)/.45)));glow(x+110,y-90,190,'o',1,190);glow(x+40,y-34,110,'y',1.2);add(()=>spr(CORE,x,y,38,30,1));},{v:e=>[1.02,400,500,8*e/.34]});
 if(!hf){S.boom(1.1);const D=d.D;await cut(1.15,e=>{const dx=-D*(90+110*slow(cl(e/.3))-160*slow(cl((e-.7)/.35)));bg(d.cx,0,3);on('x',0,()=>{explode(520,900,1.15);rocks(520,930,26,1);for(let j=0;j<20;j++)P('smoke',520,920,rnd(.9,1.5),rnd(-600,600),-rnd(40,420),{r:rnd(70,140),dr:2.4,c:1,a:.8});P('ring',520,925,.5,0,0,{r:520,sq:.22,c:'w'});});shade([[400+dx,925,180,28]],.5);fig(e<.72?d.Q+'ev':d.idle,dx);fxdraw();big('MISS',e-.12);},{v:e=>[1,400,560,26*Math.exp(-e*5),cl(.5-e*9)]});return;}
 await stagger(d,B.dmg,1,0,B.dmg,3);}
'''
r("async function evade(d,shot)",new+"async function evade(d,shot)")
r("if(huge&&D>0&&e<.5)xmark(","if(huge==2&&e<.5)fang(HX,480,330+200*e,1-e/.5);if(huge==1&&D>0&&e<.5)xmark(")
r("const C=a.k=='cal',im=IM[C?'cut_cal':'cut_golm'],gc=C?['#0b1a44','#24499c','#7fb2ff']:","const C=a.k=='cal',GW=a.k=='graywolf',im=IM[C?'cut_cal':GW?'cut_gert':'cut_golm'],gc=C?['#0b1a44','#24499c','#7fb2ff']:GW?['#12060a','#5d1420','#c9b8b4']:")
r("const z=1.08+.05*e,x=150","const z=(GW?.94:1.08)+.05*e,x=150"); r("x-w/2+20,-H_*.52,w,H_)","x-w/2+20,-H_*(GW?.42:.52),w,H_)")
r("if(!d.ally||d.k=='cal')talk(d,d.k=='golm'?","if(d.dn||!d.ally||d.k=='cal')talk(d,d.dn?d.dn:d.k=='golm'?")
r("fig('g_win');const[hx,hy]=pt('g_win','head')","fig(u.P+'win');const[hx,hy]=pt(u.P+'win','head')")
r("AL.k=='zekt'?[420-400*z,330-330*z]:","AL.k=='zekt'?[420-400*z,330-330*z]:AL.k=='cannon'?[470-400*z,360-330*z]:"); r("z=(tk?1.05:1.62)+.1*q","z=(tk?1.05:AL.k=='cannon'?1.35:1.62)+.1*q")
r("await(a.k=='golm'?","await(a.k=='graywolf'?(q.w=='melee'?cleave:q.w=='cross'?wolf:mgun):a.k=='cannon'?(q.w=='mg'?mgun:snipe):a.k=='golm'?")
r("k=FO==U.golm?'gm'","k=FO==U.golm||FO==U.graywolf?'gm'")
r("fig(b.k=='cal'||b.k=='truck'?b.idle","fig(b.k=='cal'||b.k=='truck'||b.k=='cannon'&&m.turns[0].w=='mg'?b.idle")
r("'b_basea','t_all'];\nasync","'b_basea','t_all','w_base','w_gun','w_run','w_cleave','w_fang','k_base','k_gun','k_basem','k_mg'];\nasync")
r("if(al!='cal'){K_.clear();for(const k of al=='mat'?['t_all']:","if(al!='cal'){K_.clear();for(const k of al=='mat'?['t_all']:al=='cla'?(c=='mg'?['k_basem','k_mg']:['k_base','k_gun']):")
r("for(const k of m.foe?.m=='golm'?","for(const k of m.foe?.m=='graywolf'?['w_base',...({melee:['w_run','w_cleave'],cross:['w_cleave','w_fang']}[e]||['w_gun'])]:m.foe?.m=='golm'?")
r("window.__lz=LZ","if(m.foe?.m=='graywolf'&&e=='cross'&&!IM.cut_gert)IM.cut_gert=await raw('cut_gert');}\n// 第2話の機体の絵は、使いそうになったときに先読みする\nconst PRE={graywolf:['w_base','w_run','w_cleave','w_gun','w_fang','cut_gert'],cla:['k_base','k_gun','k_basem','k_mg']},pre=k=>{const f={graywolf:'gert',cla:'clara',leo:'leo'}[k];if(f)new Image().src=`face_${f}.webp`;for(const q of PRE[k]||[])raw(q).catch(()=>{});};window.__lz=LZ;")
s=s.replace("IM.cut_golm=await raw('cut_golm');}if(m.foe?.m=='graywolf'","IM.cut_golm=await raw('cut_golm');if(m.foe?.m=='graywolf'",1)
r("addEventListener('message',e=>{","addEventListener('message',e=>{if(e.source==parent&&e.data?.t=='pre')pre(e.data.k);")
r("g.rect(-600,-h-190*q,1200,h*2+190*q)","g.rect(-600,-h-(GW?0:190)*q,1200,h*2+(GW?0:190)*q)")
open('/home/claude/proto/e2page/battle2/index.html','w').write(s)
