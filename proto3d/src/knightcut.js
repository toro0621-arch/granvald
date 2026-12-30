// ---- ゼクト・エーレ（ヨハン）：見栄っぱりの騎士。長剣・ライフル・名誉の突撃。1コマ＝1/24秒 ----
const E2=(p,...L)=>L.map(i=>'e_'+p+String(i).padStart(2,0)),NTE=[[.02,'255,190,60',.28],[.42,'255,225,150',.5],[.80,'255,253,240',.95]];
// 背中の下の噴射口2つから、噴射口の向きに炎を出す
const jetfl=(n,dx,z,f=1,dy=0)=>{if(f<=0)return;for(const k of['pk','pq']){const[x,y]=pt(n,k,dx,z),[u,v]=pt(n,k+'d',dx,z);g.save();g.translate(x,y+dy);g.rotate(Math.atan2(v-y,u-x));glow(64*z*f,0,130*z*f,'o',.9,36*z);glow(40*z*f,0,78*z*f,'w',.95,19*z);g.restore();}};
const pushin=(e,d=.16)=>-(330+WX)*(1-slow(cl(e/d)));
const X_E=[1,1,1,3,4,5,6,7,8,9,10,11,12,13,13,13,13,13,13,13,13,13].map(i=>'e_f'+String(i).padStart(2,0)),X_T=E2('f',4,5,6,7,8,9,10,11);
async function knightslash(a,d,B){const hf=!!B.hit,cy=d.cy||0;talk(a,a.ln.melee);S.servo();
 // 剣を顔の前に立てる騎士の礼。刃を光が走り、ふり下ろす
 await cut(1.08,e=>{const f=e*24,k=f<2?0:f<6?1+(f-2|0):f<18?5:Math.min(8,6+(f-18|0)),n='e_k'+k,i=e*30|0,dy=36;wr(()=>bg(a.cx-19,0,0),['tilt',4,1.18],['big',1.6,270]);mul('#a88f86');glow(400,360,560,'y',.16);g.save();if(wide){g.translate(40,96);g.scale(.90,.90);}fig(n,-20,dy);
  if(f>=18&&f<22)fig('e_k'+Math.max(5,k-1),-20,dy,1,.28);if(f>7&&f<18){const u=cl((f-7)/8),b=pt(n,'base',-20),t=pt(n,'tip',-20),x=b[0]+(t[0]-b[0])*u,y=b[1]+(t[1]-b[1])*u+dy;star(x,y,60+90*Math.sin(u*3.14),.95,30);}
  on('sh',.30,S.shing);on('ey',.42,S.eye);if(e>.42&&e<.70){const[x,y]=pt(n,'head',-20);redeye(n,1-Math.abs(e-.56)/.14,-20,1,dy,90);}g.restore();on('sw',.75,()=>{S.swing();noise(.25,400,1700,.35,'bandpass');});},{cine:1,v:e=>[1.0+.07*slow(cl(e/1.0)),430,340,e>.75&&e<.9?6:0,cl((e-1.0)/.08)*.6]});
 talk();
 // 盾を前に、突っ走る
 const ST=.31,T0=.42,HS=hor(13,2.4,15.6,5.6)-HY;await cut(ST*3.2,e=>{const t=T0+e/ST,k=(t%2)*10|0,z=(wide?.92:.98)+.05*(t-T0),w=WWG(t);cur.sx=cur.w!=null&&cur.dt?-(w-cur.w)*217/(cur.dt*30):0;cur.w=w;const dx=pushin(e);wr(()=>bg(-3.4+(WWG(t)-WWG(T0))*2.56*z,0),['big',1.5,HS]);speed(.32,e*30|0);
  for(let j=1;j<=4;j++)on('s'+j,(j+.05-T0)*ST,()=>{S.step();cur.h=cur.e;const x=430+(j&1?80:20);dust(x,9);});shade([[420+dx,925,180*z,32]],.6);const n='e_s'+String(k).padStart(2,0);fig(n,dx,0,z);fxdraw();},{v:e=>[1.02,400,560,cur.h!=null?9*Math.exp(-(e-cur.h)*12):0]});
 // 袈裟斬り
 const V=(hor(12.5,2.3,17.6,6.3)-600)/1.16+600-HY,H_=8,SP=hf?4:0,NP=wide?0:45,X0=640-NP,Y0=500+cy*.7;
 await cut((X_E.length+SP-(hf?4:0))/24,e=>{let f=e*24;const stop=hf&&f>=H_&&f<H_+SP;if(f>=H_)f=Math.max(H_,f-SP);const i=Math.min(X_E.length-1,f|0),n=X_E[i],af=Math.max(0,f-H_),in_=slow(cl(f/6)),dx=-20-100*(1-in_)-NP;
  wr(()=>bg(4+in_*.8,f<H_?.6:0,4),['tilt',-6,1.16],['big',1.34,V]);mul('#a08c84');if(f<H_)speed(.35,i);
  const q=slow(cl((f-3.5)/5)),en=hf?(f<H_?d.idle:d.Q+'y01'):f<3.5?d.idle:d.Q+'ev';wtilt(6,()=>{const ox=-NP+(hf?210+(f>=H_?16+af*2.4:0):210+240*q);shade([[415+ox,905,150,24]],.5);fig(en,ox+(stop?rnd(-6,6):0),-56,.86);});if(!hf)on('ms',3/24,S.hop);
  on('sw',4/24,()=>{S.swing();noise(.3,400,2100,.45,'bandpass');});shade([[270+dx,912,170,30],[520+dx,925,150,28]]);if(f>4&&f<12&&!stop)fig(X_E[Math.max(0,i-1)],dx,0,1,.26);fig(n,dx);
  if(f>=4&&f<16){const u=Math.min(6.9,f-3.4),fa=(1-cl((f-10)/5))**1.3;if(fa>0){g.save();g.translate(dx,0);trail(X_T,u,Math.min(u,2.4),fa,NTE);g.restore();}}
  if(hf)on('hit',H_/24,()=>{S.hit();S.boom(.5);cur.h=cur.e;gash(X0,Y0,110,.9,.8);P('ring',X0,Y0,.45,0,0,{r:420});P('glow',X0,Y0,.4,0,0,{r:460,c:'w'});for(let j=0;j<6;j++)P('deb',X0+rnd(-90,90),Y0+rnd(-110,110),rnd(.7,1.2),rnd(-200,600),-rnd(160,800),{g:1700,r:rnd(8,18),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960),t:-.035});});
  fxr=stop?.12:1;if(stop)star(X0,Y0,320,1,25);fxdraw();if(!hf)big('MISS',(f-6)/24,190);},{v:e=>{const h=H_/24,t=e-h;return[1.0+(hf&&t>=0?.08*Math.exp(-t*3.6):.02),500,520,!hf||t<0?4:24*Math.exp(-Math.max(0,t-.16)*6),hf&&t>=0&&t<.042?.85:hf?cl((e*24-X_E.length-SP+4+3)/3)**2*.9:0];}});
 if(hf)await stagger(d,B.dmg,1,1);else await evadeEnd(d);}
// 武器を地面に立てて、背中の銃を取り、構えるまで。T＝突き立てる・つかむ・前へ回す・構え終わる（コマ）。絵は1コマずつ。最後の絵は、撃つときの絵（aim）と同じ姿・同じカメラ
async function drawgun(a,P_,N,T,px){const HG_=hor(15,a.k=='eisen'?4.6:3.2,a.k=='eisen'?16.4:15.4,a.k=='eisen'?6:5.6)-HY,F0=2.5,FR=25,N_=i=>P_+String(Math.max(0,Math.min(N-1,i|0))).padStart(2,0);
 await cut((N+F0+5)/FR,e=>{const f=e*FR-F0,i=Math.max(0,Math.min(N-1,f|0)),dx=wide?-20:-50*slow(cl((f-T[1])/8));wr(()=>bg(a.cx-19+.25*slow(cl(e/1.3)),0,0),['big',1.5,HG_]);shade([[330+dx,925,190,32]],.6);
  if(f>T[0]-2&&f<T[0]+1||f>T[2]-1&&f<T[3]-1)fig(N_(i-1),dx,0,1,.26);fig(N_(i),dx);
  on('t',(T[0]+F0)/FR,()=>{S.stomp();S.ping();cur.h=cur.e;dust(px+dx,12);rocks(px+dx,930,8,.6);P('ring',px+dx,925,.35,0,0,{r:230,sq:.24,c:'w'});});on('v',(T[0]+4+F0)/FR,S.servo);on('g',(T[1]+F0)/FR,()=>{S.cock();});on('w',(T[1]+2+F0)/FR,()=>{S.swing();noise(.25,350,1300,.3,'bandpass');});on('k',(T[3]+F0)/FR,()=>{S.load();cur.k=cur.e;});fxdraw();},
  {v:e=>[1.0+.05*slow(cl(e/1.2)),400,480,(cur.h!=null?14*Math.exp(-(e-cur.h)*11):0)+(cur.k!=null?5*Math.exp(-(e-cur.k)*14):0)]});}
// ライフル：剣を地面に突き立ててから、背中の銃を取る
async function knightgun(a,d,B){talk(a,a.ln.shot);S.servo();
 // 1カットで：剣を突き立てる → 手をはなして背中へ → 銃をつかんで前へ回す → 肩の高さにかまえる
 await drawgun(a,'e_r',28,[6,14,18,24],235);
 await gun(a,d,B);}
// ---- 名誉の突撃：盾をかまえて突進 → 盾で打ちはらう → 突き → 突き抜けて剣を払う → 後ろで爆発 ----
async function honor(a,d,B){const hf=!!B.hit,cy=d.cy||0,h0=d.hp;let spent=0;const drain=p=>{const v=Math.min(h0-1,Math.round(B.dmg*p));if(v>spent){d.hp=h0-v;spent=v;hp();}};
 await cutin(a,'名誉の突撃');talk(a,a.ln.cross);S.servo();
 // CUT1 盾をどんと構え、剣を水平に
 await cut(1.0,e=>{const f=e*24,n='e_h'+(f<3?0:f<6?1:2),q=cl(e/.9),i=e*30|0,dx=-40-(wide?0:40);wr(()=>bg(a.cx-20,0,0),['tilt',-4,1.15],['big',1.6,250]);mul('#8f5a52');glow(400,520,600,'o',.14+.14*q);g.save();if(wide){g.translate(40,112);g.scale(.90,.90);}shade([[330,925,230,36]],.6);fig(n,dx);
  on('g',6/24,()=>{S.stomp();S.boom(.35);cur.h=cur.e;dust(380,16);rocks(420,930,10,.6);P('ring',400,925,.4,0,0,{r:360,sq:.22,c:'w'});});
  if(f>8&&f<20){const u=cl((f-8)/9),b=pt(n,'base',dx),t=pt(n,'tip',dx);star(b[0]+(t[0]-b[0])*u,b[1]+(t[1]-b[1])*u,60+100*Math.sin(u*3.14),.95,20);}on('sh',9/24,S.shing);if(e>.62)redeye(n,.8*(1-Math.abs(e-.78)/.18),dx,1,0,90);on('b',.72,S.boost);if(e>.70)jetfl(n,dx,1,cl((e-.70)/.2)*(.9+.3*Math.random()));
  if(e>.72&&(cur.a=(cur.a||0)+cur.dt)>.03){cur.a=0;P('smoke',240,900,.7,-rnd(200,700),-rnd(10,120),{r:rnd(50,100),sq:.6,c:1,a:.6});}fxdraw();g.restore();},{cine:1,v:e=>[1.03+.09*slow(cl(e/1.0)),430,430,(cur.h!=null?12*Math.exp(-(e-cur.h)*10):0)+(e>.72?4:0),e>.95?.5:0]});
 talk();
 // CUT1b 正面：盾を構え、剣を水平にして、こっちへ突進してくる
 S.fly();await frush(a,{N:[...Array(8)].map((_,i)=>'e_c0'+i),T:.74,fps:16.7,st:.24,s0:.3,H:hor(11,2,13.2,5.7)-HY,bx:a.cx-17,z0:.85,z1:2.1,tilt:-4,mul:'#d6b6a6',pre:(e,n)=>{const[x,y]=pt(n,'chest');glow(x,y-20,330,'o',.7);},post:(e,n)=>{redeye(n,.6,0,1,0,70);if(e>.12&&e<.45){const u=(e-.12)/.33,[x,y]=pt(n,'sh');star(x-50+100*u,y-120+230*u,110*Math.sin(u*3.14),.9,20);}}});
 S.boost();
 // CUT2 突進。盾の前で空気が割れる
 const SD=.24,TD=.30,DN=3.9,HD_=hor(14,2.4,16.4,5.7)-HY;await cut(SD*DN,e=>{const t=TD+e/SD,k=(t%2)*8|0,z=(wide?.92:.98)+.10*e,w=WWG(t),n='e_d'+String(k).padStart(2,0);cur.sx=cur.w!=null&&cur.dt?-(w-cur.w)*216/(cur.dt*30):0;cur.w=w;const dx=-40-(wide?0:50)+70*slow(cl(e/.9))+pushin(e);wr(()=>bg(-6+(WWG(t)-WWG(TD))*2.51*z,1.6),['big',1.5,HD_]);mul('#d8bcae');speed(.8,e*30|0);
  for(let j=1;j<=4;j++)on('s'+j,(j+.05-TD)*SD,()=>{S.step();cur.h=cur.e;dust(430+dx+(j&1?70:0),10);});on('f',0,S.fly);on('f2',.45,S.boost);
  shade([[420+dx,925,185*z,32]],.6);jetfl(n,dx,z,.95+.35*Math.random());for(const q of[2,1])fig(n,dx-40*q,0,z,.13);fig(n,dx,0,z);
  {const[cx_,cy_]=pt(n,'sh',dx,z),X=cx_+60*z,Y=cy_;add(()=>{for(let j=0;j<4;j++){const u=(e*5+j/4)%1;g.strokeStyle=`rgba(255,${225-60*u|0},${170-90*u|0},${.55*(1-u)})`;g.lineWidth=5*(1-u)+1.5;g.beginPath();g.ellipse(X-150*u*z,Y,(46+70*u)*z,(150+190*u)*z,0,-1.35,1.35);g.stroke();}});glow(X,Y,240*z,'o',.35);}
  if((cur.z=(cur.z||0)+cur.dt)>.02){cur.z=0;const[x,y]=pt(n,'pk',dx,z);P('smoke',x-60,y+30,.5,-rnd(400,1000),rnd(-40,60),{r:rnd(26,55),a:.4});P('spark',x-60,y+10,rnd(.15,.35),-rnd(700,1600),rnd(-120,120),{w:pick([2,3])});}
  redeye(n,.4,dx,z,0,60);fxdraw();},{v:e=>[1.02+.06*e,430,540,5+(cur.h!=null?7*Math.exp(-(e-cur.h)*12):0),e>SD*DN-.05?.6:0]});
 // CUT3 盾で打ちはらう
 const NP=wide?0:50,BX=['e_b0','e_b0','e_b1','e_b2','e_b3','e_b4','e_b5','e_b6','e_b7','e_b8','e_b8','e_b8','e_b8'],HB=4,SP=hf?4:0,V=(hor(13,2.4,17,6)-600)/1.14+600-HY,X0=640-NP,Y0=470+cy*.8;
 await cut((BX.length+SP-(hf?0:-3))/24,e=>{let f=e*24;const stop=hf&&f>=HB&&f<HB+SP;if(f>=HB)f=Math.max(HB,f-SP);const i=Math.min(BX.length-1,f|0),n=BX[i],af=Math.max(0,f-HB),in_=slow(cl(f/4)),dx=-20-NP*1.2-(400+WX)*(1-in_)+(hf?8*Math.min(af,6):0);
  wr(()=>bg(4+in_*1.2,f<HB?1.4:0,4),['tilt',-4,1.14],['big',1.34,V]);mul('#a88c80');if(f<HB+1)speed(.7,i);const q=slow(cl((f-1.5)/5)),kb=slow(cl(af/8)),en=hf?(f<HB?d.idle:d.Q+(af<3?'y01':af<6?'y02':'y03')):f<1.5?d.idle:d.Q+'ev';
  wtilt(4,()=>{const ox=-NP+(hf?222+(stop?rnd(-7,7):0)+(150+WX*.1)*kb:222+240*q);shade([[415+ox,905,150,24]],.5);fig(en,ox,-56,.86);});if(!hf)on('ms',1.5/24,S.hop);
  shade([[270+dx,912,170,30],[520+dx,925,150,28]]);jetfl(n,dx,1,f<HB?1.1:Math.max(.0,1-af/4));if(f>1&&f<6&&!stop)fig(BX[Math.max(0,i-1)],dx-24,0,1,.26);fig(n,dx);
  if(hf)on('hit',HB/24,()=>{S.hit();S.slam();S.boom(.6);cur.h=cur.e;P('ring',X0,Y0,.4,0,0,{r:480,c:'w'});P('ring',X0,Y0,.5,0,0,{r:300,c:'o'});P('glow',X0,Y0,.35,0,0,{r:520,c:'w'});for(let j=0;j<40;j++){const w=rnd(-1.2,1.2),v=rnd(400,1700);P('spark',X0,Y0,rnd(.15,.45),Math.cos(w)*v,Math.sin(w)*v,{g:900,w:pick([2,3,5])});}for(let j=0;j<7;j++)P('deb',X0+rnd(-60,60),Y0+rnd(-110,110),rnd(.7,1.2),rnd(100,800),-rnd(160,800),{g:1700,r:rnd(8,18),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960),t:-.035});dust(600,12);drain(.25);});
  fxr=stop?.12:1;if(stop)star(X0,Y0,350,1,10);fxdraw();if(!hf)big('MISS',(f-4)/24,190);},{v:e=>{const h=HB/24,t=e-h;return[1.0+(hf&&t>=0?.08*Math.exp(-t*3.6):.02),520,500,!hf||t<0?6:26*Math.exp(-Math.max(0,t-.16)*6),hf&&t>=0&&t<.042?.85:hf&&e*24>BX.length+SP-1.6?.5:0];}});
 if(!hf)return evadeEnd(d);
 // CUT4 引きしぼって、まっすぐ突く。相手は剣の手前に描いて、切っ先が向こうへ抜けて見えるようにする
 const NX=['e_n00','e_n00','e_n00','e_n00','e_n00','e_n04','e_n05','e_n06','e_n07','e_n08','e_n09',...Array(9).fill('e_n10')],HN=6,SN=5,VN=(hor(13,2.4,17,5.9)-600)/1.14+600-HY,Xn=655-NP,Yn=(()=>{const b=pt('e_n05','base',-30-NP*1.1),t=pt('e_n05','tip',-30-NP*1.1);return b[1]+(t[1]-b[1])*cl((Xn-b[0])/(t[0]-b[0]));})();S.boost();
 await cut((NX.length+SN)/24,e=>{let f=e*24;const stop=f>=HN&&f<HN+SN;if(f>=HN)f=Math.max(HN,f-SN);const i=Math.min(NX.length-1,f|0),n=NX[i],af=Math.max(0,f-HN),dx=f<5?-150-NP-14*f:(f<HN?-60:-30)-NP*1.1+3*Math.min(af,5);
  wr(()=>bg(5+(f<5?0:.8*cl((f-5)/2)),f>4&&f<HN+1?2:0,4),['tilt',4,1.14],['big',1.34,VN]);mul(af>0?'#a8705c':'#7a5a56');speed(f<HN+1?.8:.25,i);shade([[270+dx,912,170,30],[520+dx,925,150,28]]);
  if(f<HN+1)jetfl(n,dx,1,f<5?.4+f*.14:1.4);if(f>=5&&f<9&&!stop)fig(NX[Math.max(0,i-1)],dx-60,0,1,.28);fig(n,dx);if(f<5){const[x,y]=pt(n,'tip',dx);redeye(n,.6*cl(f/3),dx,1,0,70);}
  const ox=250-NP+(af?8+3*Math.min(af,6):0)+(stop?rnd(-6,6):af?rnd(-3,3):0);wtilt(-4,()=>{shade([[415+ox,905,150,24]],.5);fig(af>0?d.Q+'y01':d.Q+'y05',ox,-40,.86);});
  on('sw',4.4/24,()=>{S.swing();noise(.35,500,2600,.5,'bandpass');});if(f>=5&&f<12){const[tx,ty]=pt(n,'tip',dx),l=1-cl((f-6)/5);glow(tx-240,ty-8,560,'y',l,26);glow(tx-160,ty-8,420,'w',l,10);}
  if(af>0){const k=.75+.25*Math.random();glow(Xn-30,Yn,230*k,'o',1);glow(Xn-30,Yn,110*k,'w',1);if((cur.z=(cur.z||0)+cur.dt)>.02){cur.z=0;for(let j=0;j<7;j++){const w=Math.PI+rnd(-.8,.8),v=rnd(400,1500);P('spark',Xn-40,Yn,rnd(.15,.45),Math.cos(w)*v,Math.sin(w)*v-120,{g:1100,w:pick([2,3,4])});}}}
  on('hit',HN/24,()=>{S.hit();S.boom(.8);S.grind();cur.h=cur.e;P('ring',Xn,Yn,.4,0,0,{r:460,c:'w'});P('glow',Xn,Yn,.35,0,0,{r:560,c:'w'});for(let j=0;j<26;j++){const w=rnd(-.35,.35),v=rnd(700,2200);P('spark',Xn+110,Yn,rnd(.2,.5),Math.cos(w)*v,Math.sin(w)*v,{g:600,w:pick([3,4,6])});}for(let j=0;j<8;j++)P('deb',Xn+90,Yn+rnd(-40,40),rnd(.7,1.2),rnd(200,1000),-rnd(100,700),{g:1700,r:rnd(8,18),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960),t:-.035});drain(.55);});
  fxr=stop?.12:1;if(stop)star(Xn-20,Yn,380,1,5);fxdraw();},{v:e=>{const h=HN/24,t=e-h;return[1.02+(t>=0?.12*slow(cl(t/.7)):0),560,480,t<0?4:t<.2?24:6,t>=0&&t<.042?.9:cl((e*24-NX.length-SN+2.5)/2.5)**2];}});
 // CUT5 突き抜けて、すべって止まる。剣を払うと、後ろで爆発
 S.zipp();const HZ=hor(14,1.7,14.6,5)-HY,ex=(wide?185-WX*.42:175),ey=pt(d.Q+'y05','chest',ex-400,.74)[1]-10;
 await cut(1.25,e=>{const q=slow(cl(e/.45)),w=cl((e-.92)/.3),f=e*24,k=f<9?0:Math.min(3,1+(f-9)/1.4|0),n='e_z'+k,z=wide?1:.88,dx=(wide?110+WX*.30:105)-(420+WX)*(1-slow(cl(e/.14)))*1+(-60*(1-q));wr(()=>bg(d.cx+4+2.2*q,.9*(1-q),1),['big',1.15,HZ]);mul('#b0988c');
  shade([[ex,900,120,20]],.5);fig(d.Q+'y05',ex-400+(e>.8?rnd(-2,2)*(1+w*2):0),-26,.74);
  {const l=1-cl((e-.10)/.9);add(()=>{});if(l>0){glow(ex+160,ey,560,'y',l,20);glow(ex+90,ey,420,'w',l,8);}const pu=.55+.15*Math.sin(e*26)+w;glow(ex,ey,120+330*w,'o',pu);glow(ex,ey,50+150*w,'w',pu);}
  if(e<.40&&(cur.a=(cur.a||0)+cur.dt)>.022){cur.a=0;P('smoke',360+dx+rnd(-140,120),925,rnd(.6,1.0),-rnd(100,600),-rnd(10,110),{r:rnd(50,100),sq:.55,c:1,a:.7});rocks(400+dx,930,1,.4);}on('sl',0,()=>{S.grind();S.step();});
  shade([[400+dx,930,220*z,34]],.6);if(k>0&&k<3)fig('e_z'+(k-1),dx,0,z,.25);fig(n,dx,0,z);on('sw',9/24,()=>{S.swing();noise(.28,500,1900,.38,'bandpass');});
  if(e>.56&&e<.84){const u=(1-Math.abs(e-.70)/.14)*.7;redeye(n,u,dx,z,0,80);}on('ey',.56,S.shing);for(const[t,j]of[[.70,0],[.84,1],[.95,2]])on('p'+j,t,()=>{S.ping();gash(ex,ey,12,rnd(0,6),2);});on('r',.90,()=>tone(.4,220,1200,.13,'sawtooth',0,1));fxdraw();},{cine:1,v:e=>[1.02+.05*e,480,500,e<.35?6*(1-e/.35):e>.92?7*(e-.92)/.3:0,cl((e-1.13)/.12)]});
 await stagger(d,Math.max(0,B.dmg-spent),2,0,B.dmg,1);}
// ---- アッカー（農民兵）：おびえながら、くくり付けた猟銃を撃つ ----
async function peasantgun(a,d,B){talk(a,'こ、来ないで……！');S.servo();
 await cut(1.25,e=>{const n='a_cp'+(e>.75?1:0),i=e*30|0,sh=2.2+2.5*cl(e/1.2);bg(a.cx-15,0,3);wr(()=>bg(a.cx-15,0,0),['big',2.1,-60]);fig(n,20+Math.sin(e*61)*sh,Math.sin(e*47)*sh*.7+(e>.75?8:0));on('c',.75,()=>{S.cock();});},{cine:1,v:e=>[1.04+.05*e,420,520,0,cl((e-1.17)/.08)*.5]});
 await gun(a,d,B);}
