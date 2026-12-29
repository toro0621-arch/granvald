// ---- オットーの必殺技「アイゼンハーゲル」（鉄の雹）と、クラーラの必殺技「シュテルンレーゲン」（星の雨）。2026-12-28 ----
// 2人とも銃・砲の技。銃口と弾はいつも同じ線にのせる。弾は1発ずつ見せる
const D2={foe(d,n,ex,ey,t=0,s=.94){const c=pt(d.idle,'chest',0,s);if(!t)return fig(n,ex,ey,s);g.save();g.translate(c[0]+ex,c[1]+ey);g.rotate(t);g.translate(-c[0]-ex,-c[1]-ey);fig(n,ex,ey,s);g.restore();},
 spray(x,y,n,dir,sp=.5,pw=1){for(let j=0;j<n;j++){const t=dir+gs()*sp,v=rnd(400,2300)*pw;P('spark',x+rnd(-14,14),y+rnd(-14,14),rnd(.18,.6),Math.cos(t)*v,Math.sin(t)*v,{g:1000,dr:1.3,w:pick([2,3,4,6]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}},
 bits(x,y,n){for(let j=0;j<n;j++)P('deb',x+rnd(-40,40),y+rnd(-40,40),rnd(.8,1.3),rnd(-640,420),-rnd(200,900),{g:1700,r:rnd(7,18),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960)});},
 drainer(d,B){const h0=d.hp;let sp=0;const f=p=>{const v=Math.min(h0-1,Math.round(B.dmg*p));if(v>sp){d.hp=h0-v;sp=v;hp();}};f.left=()=>Math.max(0,B.dmg-sp);return f;},
 // 銃を撃つ：L＝撃つ時刻、gap＝間隔。絵の銃身の向きを読んで、炎・弾・薬きょうをそろえる
 at(L,e){let i=-1;while(i<L.length-1&&L[i+1]<=e)i++;return i;},
 fire(L,gap,n,dx,dy,s,e,i,k,z=1,vx=0){const[tx,ty0]=pt(n,'tip',dx,s),[bx,by]=pt(n,'base',dx,s),ty=ty0+dy,an=Math.atan2(ty0-by,tx-bx),ax=Math.cos(an),ay=Math.sin(an);
  for(let j=(cur.sh??-1)+1;j<=i;j++){(j==L.length-1?S.mgend:S.mg)();D2.spray(tx,ty,7,an,.2,.8*z);P('smoke',tx+ax*14,ty+ay*14,rnd(.35,.6),ax*rnd(60,240)+vx*.3,-rnd(40,150),{r:rnd(22,40)*z,dr:2.2,a:.34});P('deb',bx+20,by+dy,1,vx+rnd(160,560),-rnd(320,700),{g:1900,r:rnd(7,10),a0:rnd(0,6),w0:rnd(14,28),c:'#e1aa3c'});}cur.sh=i;
  for(let j=Math.max(0,i-5);j<=i;j++){const u=e-L[j],r=sr(j*5+2),W_=(150+80*r())*z,D_=60+u*4700*z+W_*.5;if(tx+ax*D_>XL-W_)spin(tx+ax*D_,ty+ay*D_,W_,(6+2*r())*z,.95,an);}
  if(k>.12){const R=sr(i+4);star(tx+ax*10,ty+ay*10,((110+60*R())*k+10)*z,k,R()*80);spin(tx+ax*110*z,ty+ay*110*z,((210+90*R())*k+20)*z,(26*k+4)*z,k,an);glow(tx,ty,200*z,'y',.6*k,110*z);}}};
async function ironhail(a,d,B){const hf=!!B.hit,cy=d.cy||0,drain=D2.drainer(d,B),yn=i=>d.Q+'y'+String(i).padStart(2,0);
 await cutin(a,'アイゼンハーゲル');talk(a,a.ln.cross);S.boost();
 // CUT1 横っ飛びに走りこみながら連射
 const HR=hor(14,2,15.8,5.6)-HY,R1=[...Array(8)].map((_,j)=>.10+j*.07);
 await cut(.74,e=>{const i=D2.at(R1,e),ph=i<0?9:(e-R1[i])/.07,k=ph<1.4?Math.exp(-ph*2.2):0,n='q_r'+(i<0?3:(i*2+(ph>.5?1:0))%4),z=(wide?.98:.84)+.05*e,dx=(wide?110:150)-60*slow(cl(e/.7))+pushR(e,.14)+7*k,dy=Math.sin(e*44)*3;
  wr(()=>bg(a.cx+28-40*e,1.6,2),['tilt',-2,1.08],['big',1.4,HR]);speed(.7,e*30|0);shade([[420+dx,930,230*z,26]],.5);fig(n,dx+38,dy,z,.14);{const[x,y]=pt(n,'chest',dx,z);glow(x+200,y+dy+30,230*(.8+.4*Math.random()),'o',.8,38);glow(x+160,y+dy+30,110,'w',.85,18);}fig(n,dx,dy,z);D2.fire(R1,.07,n,dx,dy,z,e,i,k,1,500);
  if((cur.z=(cur.z||0)+cur.dt)>.025){cur.z=0;P('smoke',470+dx+rnd(-90,120),938,rnd(.5,.9),rnd(700,1500),-rnd(30,200),{r:rnd(38,80),dr:2,sq:.6,c:1,a:.6});}fxdraw();},{v:e=>[1.02+.05*e,400,540,6,0]});
 // CUT2 地面をけって、大きく跳びさがる。空中でも撃ちつづける
 const HJ=hor(14,6.4,18.5,7.4)-HY,R2=[...Array(13)].map((_,j)=>.12+j*.062);
 await cut(1.02,e=>{const i=D2.at(R2,e),ph=i<0?9:(e-R2[i])/.062,k=ph<1.4?Math.exp(-ph*2.2):0,n='q_j'+(i<0?3:(i*2+(ph>.5?1:0))%4),q=cl(e/1.0),z=wide?.96:.90,dx=(wide?-40:30)+(wide?230:150)*slow(q)+5*k,up=Math.sin(q*Math.PI*.86+.06),dy=(wide?170:120)-(wide?165:230)*up,E_=e*30;
  wr(()=>bg(a.cx+2+26*slow(q),.9*(1-q*.6),2),['tilt',4,1.12],['big',1.45,HJ+50*up]);speed(.35,E_|0);shade([[440+dx,934,150*(1-.5*up),20]],.5*(1-.6*up));
  on('jp',.02,()=>{S.stomp();S.hop();S.boom(.5);cur.h=cur.e;for(let j=0;j<22;j++)P('smoke',380+dx+rnd(-80,80),936,rnd(.6,1.1),rnd(-1100,300),-rnd(20,320),{r:rnd(40,96),dr:2.4,sq:.7,c:1,a:.8});rocks(400+dx,934,8,.7);});
  for(const w of[2,1])fig(n,dx-26*w,dy+(q<.5?16:-12)*w,z,.12);fig(n,dx,dy,z);D2.fire(R2,.062,n,dx,dy,z,e,i,k,1.1,-120);fxdraw();},{v:e=>[1.04,400,480,(cur.h!=null?14*Math.exp(-(e-cur.h)*8):0)+3,e>.99?.4:0]});talk();
 // CUT3 弾幕が敵をしばりつける
 if(hf)await cut(.72,e=>{const i=e/.055|0,ph=(e%.055)/.055;bg(d.cx-e*.5,.1,3);shade([[430,925,190,28]],.5);const dx=30-30*slow(cl(e/.6));fig(yn(ph<.6?[1,2,1,3][i%4]:3),dx+rnd(-1,1)*6,0);
   for(let j=(cur.i??-1)+1;j<=i&&j<13;j++){const x=400+dx+rnd(-90,90),y=rnd(370,700)+cy*.7;S.ping();if(j%2==0)S.tat();P('boom',x,y,rnd(.24,.42),-20,-40,{r:rnd(28,56)});P('smoke',x,y,rnd(.4,.8),-rnd(20,140),-rnd(40,140),{r:rnd(20,44),dr:2,a:.45,c:2});D2.spray(x,y,10,Math.PI,.8,.7);cur.p=[x,y];if(j%3==0)D2.bits(x,y,1);}cur.i=i;on('d1',.2,()=>drain(.10));on('d2',.5,()=>drain(.20));
   for(let j=0;j<6;j++){const u=(e*3.2+j*.19)%1;if(e<.62)spin(XR+200-u*(WX+700),400+j*56+cy*.5,190,7,.9,0);}fxdraw();if(cur.p)star(...cur.p,90*(1-ph)+10,1-ph,30);},{v:e=>[1.05+.07*e,400,520,8,0]});
 // CUT4 着地して滑り、踏んばって銃を肩へ
 const HB=hor(14,4.6,16.2,5.9)-HY,zB=wide?.98:.86,dB=wide?70:125,FTB=dx=>[[330+dx,934,140*zB,24],[600+dx,905,110*zB,18]];
 await cut(.72,e=>{const q=slow(cl(e/.42)),dx=dB-(wide?200:150)*(1-q),n=e<.40?'q_n0':e<.48?'q_n1':'q_h0';wr(()=>bg(a.cx+4*q,.7*(1-q),2),['big',1.55,HB]);shade(FTB(dx),.55);if(e<.34)for(const w of[2,1])fig(n,dx-34*w*(1-q),0,zB,.14);fig(n,dx,0,zB);
   on('ld',.01,()=>{S.stomp();S.boom(.4);cur.h=cur.e;});on('ck',.44,()=>{S.cock();S.load();});if(e<.40&&(cur.z=(cur.z||0)+cur.dt)>.016){cur.z=0;for(const x of[320,600])P('smoke',x+dx+rnd(-30,30),936,rnd(.5,1),-rnd(100,700)*(1-q)-60,-rnd(30,280),{r:rnd(34,78),dr:2.4,sq:.7,c:1,a:.75});P('spark',320+dx,936,.3,-rnd(200,800),-rnd(60,420),{g:1200,w:2});}fxdraw();},{v:e=>[1.03+.05*slow(cl((e-.35)/.3)),400,540,cur.h!=null?16*Math.exp(-(e-cur.h)*8):0,0]});
 // CUT5 寄り：もう逃げない。目が光る
 talk(a,'……外しません！');S.servo();
 await cut(.95,e=>{const h=cl((e-.30)/.5),z=(wide?.96:.80)+.06*e,dx=wide?120:190;wr(()=>bg(a.cx-9+e*1.5,0,3),['tilt',-5,1.18],['big',1.6,280]);mul('#8193b6');speed(.45,e*30|0);fig('q_c0',dx+rnd(-1,1)*1.5*h,rnd(-1,1)*1.5*h,z);on('ey',.24,()=>S.eye());on('ch',.42,()=>S.charge());if(e>.24)redeye('q_c0',Math.min(1,(e-.24)/.08)*(1-cl((e-.7)/.2)*.4)*.8,dx,z,0,150);},{cine:1,v:e=>[1.02+.13*slow(cl(e/.95)),430,420,1+3*cl((e-.4)/.5),e>.91?.6:0]});
 // CUT5b 正面：銃口がまっすぐこっちを向いて、火をふく
 await ffire(a,{n0:'q_w1',n1:'q_w0',F:[.30],T:.44,r:.10,k:14,pw:2.4,z:1.12,H:hor(11,4,13,6)-HY,bx:a.cx-8,mul:'#8ea3a8',snd:()=>{S.gun();S.boom(.9);S.rifle();},aim:1.2,spr:0,sk:24,end:.8,post:(e,n,dx)=>redeye(n,.6*cl(e/.15),dx,1,0,80)});
 // CUT6 重い3発。撃つ → 当たる、を3回。1発ごとに大きくする
 const HE=[[-60,-120],[50,110],[0,-20]],ST=hf?3:1;
 for(let q=0;q<ST;q++){const last=q==2,F_=1+.35*q;
  await cut(last?.42:.30,e=>{const n=e<.04?'q_h0':e<.15?'q_h1':e<.26?'q_h2':'q_h0',bk=(26+16*q)*Math.exp(-e*9),dx=dB+bk;wr(()=>bg(a.cx+4+.3*q,0,2),['big',1.55,HB]);mul(e<.10?'#c9b49a':'#e6e2e0');shade(FTB(dx),.55);fig(n,dx,0,zB);const[x,y]=pt('q_h0','tip',dB,zB),[bx,by]=pt('q_h0','base',dB,zB),an=Math.atan2(y-by,x-bx),ax=Math.cos(an),ay=Math.sin(an);
   on('f',0,()=>{S.gun();S.boom(.8+.2*q);S.rifle();cur.h=cur.e;D2.spray(x,y,40+20*q,an,.35,1);for(let j=0;j<14+6*q;j++){const t=an+rnd(-.8,.8),v=rnd(150,1000);P('smoke',x,y,rnd(.6,1.2),Math.cos(t)*v,Math.sin(t)*v*.8,{r:rnd(46,104)*F_,dr:3,a:.7});}for(let j=0;j<12;j++)P('smoke',450+dx+rnd(-200,200),930,rnd(.6,1.1),rnd(-500,500),-rnd(10,150),{r:rnd(44,96),dr:2.8,sq:.55,c:1,a:.7});P('ring',x+ax*20,y+ay*20,.36,0,0,{r:260*F_,sq:1.2});P('deb',bx+30,by,1.2,rnd(260,420),-rnd(480,640),{g:1700,r:13,a0:0,w0:16,c:'#e1aa3c',fl:930});});
   const l=60+e*6200;if(x+ax*l>XL-500){spin(x+ax*l,y+ay*l,420*F_,15*F_,1,an);glow(x+ax*l,y+ay*l,150*F_,'y',1,50);}fxdraw();const f=1-e/.17;if(f>0){star(x+ax*16,y+ay*16,(300+90*q)*(.6+.6*f),f,(e*30|0)*9);spin(x+ax*170*F_,y+ay*170*F_,(360*f+40)*F_,46*f*F_,f,an);glow(x,y,340*F_,'y',f,170);}},{v:e=>[1.05+.03*q,380,500,(24+8*q)*Math.exp(-e*7),e<.034?.55:0]});if(q==0)talk();
  if(!hf){return evade(d,1);}
  await cut(last?.62:.36,e=>{const X0=[30,4,-20][q],stop=e<.13,af=Math.max(0,e-.13),ex=X0+(stop?rnd(-9,9):-(last?60:26)*slow(cl(af/.25))),t=stop?0:-(last?.22:.05)*slow(cl(af/.25)),[hx,hy]=HE[q],X=400+X0+hx,Y=520+hy*(d.cy?.6:1)+cy*.8;bg(d.cx-(stop?0:af*2.4*(1+q)),stop?0:.3,3);shade([[400+ex,925,190,28]],.5);D2.foe(d,yn(stop?1:last?2:[2,3][q]),ex,last&&!stop?-20*Math.sin(cl(af/.4)*Math.PI):0,t,1);
   on('h',0,()=>{cur.h=cur.e;S.hit();S.slam();S.boom(.7+.25*q);P('ring',X,Y,.4,0,0,{r:360*F_,c:'w'});D2.spray(X,Y,60+30*q,Math.PI,.6,1);D2.bits(X,Y,6+4*q);drain([.36,.52,.74][q]);});on('x',.13,()=>{explode(X,Y,[.6,.75,1.15][q]);S.tat();if(last){S.boom(1.2);for(let j=0;j<14;j++)P('smoke',X+rnd(-80,80),Y+rnd(-60,60),rnd(.8,1.5),-rnd(100,900),rnd(-260,200),{r:rnd(40,90),dr:2.2,a:.45,t:-rnd(.05,.2)});for(let j=0;j<8;j++)P('boom',X-rnd(60,360),Y+rnd(-70,70),rnd(.4,.7),-rnd(200,700),-40,{r:rnd(40,90),dr:2,t:-rnd(0,.1)});}});
   fxr=stop?.2:1;fxdraw();if(stop){star(X,Y,e<.05?(300+100*q):120,e<.05?1:.8,8+20*q);if(e<.07)gray(1);}if(last)for(const s of[1]){const f=1-cl(e/.3);if(f>0){add(()=>spr(GL.y,X-500,Y,1100,40*f+4,f));}}},{v:e=>[1.06+.05*q+.05*Math.exp(-e*8),400,500,(22+8*q)*Math.exp(-e*6),e<.034?.5:last&&e>.58?.5:0]});}
 await stagger(d,drain.left(),3,0,B.dmg,3);}

// 空を大きく見せる背景（地面は画面の下のほうに少しだけ）
const skyBg=(cx,sy)=>{g.save();g.translate(400,sy);g.scale(2.7,2.7);g.translate(-400,-HY);bg(cx,0);g.restore();};
// 砲弾：黒い弾体と、あとに残る煙の尾
const shell=(x,y,an,s=1,tail=1)=>{g.save();g.translate(x,y);g.rotate(an);add(()=>{spr(GL.o,-150*s*tail,0,420*s*tail,34*s,.8);spr(GL.y,-70*s*tail,0,220*s*tail,18*s,1);});g.restore();noseon(0,x,y,12.5*s,70,an);glow(x-Math.cos(an)*28*s,y-Math.sin(an)*28*s,60*s,'w',.9);};
async function starrain(a,d,B){const hf=!!B.hit,cy=d.cy||0,drain=D2.drainer(d,B),yn=i=>d.Q+'y'+String(i).padStart(2,0);
 await cutin(a,'シュテルンレーゲン');talk(a,a.ln.cross);S.servo();
 const HA=hor(17,3,19.5,7.3)-HY,zA=wide?.98:.92,dA=wide?50:60,FTA=dx=>[[330+dx,928,130,22],[560+dx,900,120,18]];
 // CUT1 足を開いて踏んばり、砲を空へ上げる
 await cut(1.15,e=>{const k=e<.30?0:e<.42?1:e<.54?2:3;wr(()=>bg(a.cx+6,0,2),['big',1.3,HA]);shade(FTA(dA),.5);if(k&&e<.62)fig('k_s'+(k-1),dA,0,zA,.25);fig('k_s'+k,dA,0,zA);on('st',.10,()=>{S.stomp();cur.h=cur.e;dust(400+dA,12);});on('sv',.30,()=>S.servo());on('ld',.62,()=>{S.load();cur.h=cur.e;P('smoke',560+dA,360,.7,80,-90,{r:54,a:.5});});on('l2',.86,()=>S.load());fxdraw();},{v:e=>[1.03+.05*slow(cl(e/1.1)),400,480,cur.h!=null?8*Math.exp(-(e-cur.h)*9):0,0]});talk();
 // CUT2 寄り：目が光る
 S.charge();await cut(.62,e=>{const z=(wide?1.08:.98)+.07*e,dx=wide?90:70;wr(()=>bg(a.cx-9+e,0,3),['tilt',4,1.16],['big',1.6,300]);mul('#8fa0c0');speed(.3,e*30|0);fig('k_s6',dx,wide?40:0,z);if(e>.16)redeye('k_s6',(1-Math.abs(e-.36)/.22),dx,z,wide?40:0,140);const[x,y]=pt('k_s6','tip',dx,z),q=cl((e-.2)/.4);glow(x,y+(wide?40:0),60+130*q,'o',q);glow(x,y+(wide?40:0),30+60*q,'w',q);},{cine:1,v:e=>[1.02+.10*slow(cl(e/.6)),410,420,3*cl(e/.6),e>.58?.7:0]});
 // CUT3 空へ向けて、立てつづけに撃ち上げる
 const V=[0,.20,.40,.58,.74,.88,1.0],HV=[...V];
 await cut(1.34,e=>{const i=D2.at(V,e),t=i<0?9:e-V[i],n=t<.07?'k_s4':t<.13?'k_s5':'k_s3',bk=14*Math.exp(-t*9),dx=dA+bk,dy=12*Math.exp(-t*10);wr(()=>bg(a.cx+6,0,2),['big',1.3,HA]);if(t<.04)mul('#f0dfca');shade(FTA(dx),.5);fig(n,dx,dy,zA);const[x,y]=pt('k_s3','tip',dA,zA),[bx,by]=pt('k_s3','base',dA,zA),an=Math.atan2(y-by,x-bx),ax=Math.cos(an),ay=Math.sin(an);
  for(let j=(cur.sh??-1)+1;j<=i;j++){S.gun();S.boom(1);cur.h=cur.e;D2.spray(x,y,34,an,.35,1);for(let m=0;m<12;m++){const w=an+rnd(-.7,.7),v=rnd(150,900);P('smoke',x,y,rnd(.7,1.3),Math.cos(w)*v,Math.sin(w)*v,{r:rnd(48,104),dr:3,a:.7});}for(let m=0;m<9;m++)P('smoke',420+dA+rnd(-220,220),932,rnd(.6,1.1),rnd(-620,620),-rnd(10,160),{r:rnd(44,96),dr:2.8,sq:.55,c:1,a:.7});P('ring',x+ax*20,y+ay*20,.36,0,0,{r:300});P('ring',430+dA,932,.4,0,0,{r:460,sq:.2,c:'w'});P('deb',590+dA,400,1.3,rnd(200,420),-rnd(420,640),{g:1700,r:15,a0:0,w0:15,c:'#e1aa3c',fl:930});if(j%2)rocks(430+dA,934,4,.5);}cur.sh=i;
  for(let j=0;j<=i;j++){const u=e-V[j],l=70+u*2900;if(l<1700)shell(x+ax*l,y+ay*l,an,1.25,1);}fxdraw();const f=1-t/.15;if(f>0){star(x+ax*18,y+ay*18,330*(.6+.6*f),f,i*17);spin(x+ax*150,y+ay*150,330*f+40,50*f,f,an);glow(x,y,330,'y',f,200);}},
  {v:e=>[1.03+.03*e,400,470,cur.h!=null?20*Math.exp(-(e-cur.h)*7):0,cur.h!=null&&e-cur.h<.03?.28:e>1.31?.6:0]});
 // CUT4 正面：空の向こうから、砲弾の群れが手前へ飛んでくる。最後の1発が画面をおおって、そのまま着弾へ
 await shellfront(a.cx-13);
 // CUT5 砲弾の雨。空と同じ向きのまま、敵とそのまわりへばらばらに降りそそぐ
 const N=14,DR=[0,1,0,1,1,0,1,1,0,1,1,0,1,1],DN=DR.map((v,j)=>DR.slice(0,j+1).reduce((a,b)=>a+b,0)),RT=[.16,.30,.36,.46,.55,.60,.70,.78,.84,.93,1.01,1.06,1.15,1.24],GXR=[190,0,650,0,0,110,0,0,720,0,0,250,0,0],
  RX=[...Array(N)].map((_,j)=>{const r=sr(j*11+3);return hf?DR[j]?400+(r()-.5)*230:GXR[j]+(r()-.5)*50+(GXR[j]<400?-1:1)*WX*.45*r():330+(r()-.5)*(620+WX);}),RY=j=>!DR[j]||!hf?930:[640,430,560,700,380,520,600,450,540][DN[j]-1]+cy*.7,FT_=.24;
 await cut(hf?1.95:1.75,e=>{const i=D2.at(RT,e),t=i<0?9:e-RT[i],on_=hf&&i>=1,ex=30-(on_?10+3*i:0)+(on_&&t<.08?rnd(-8,8):0)-(hf?0:200*slow(cl((e-.62)/.3)));bg(d.cx-e*.2,0,3);shade([[400+ex,925,190,28]],.5);D2.foe(d,!hf?(e>.62?d.Q+'ev':d.idle):!on_?d.idle:yn(t<.07?[1,2][i%2]:3),ex,0,on_?-.03:0,1);if(!hf)on('ms',.62,S.hop);
  for(let j=(cur.sh??-1)+1;j<=i;j++){const x=RX[j],y=RY(j),gd=y==930;cur.h=cur.e;S.boom(j%3==0?1.1:.7);if(j%2)S.tat();P('ring',x,gd?925:y,.4,0,0,gd?{r:420,sq:.22,c:'w'}:{r:300,c:'w'});explode(x,gd?880:y,gd?.62:.58);if(gd){for(let m=0;m<12;m++)P('smoke',x+rnd(-50,50),932,rnd(.7,1.4),rnd(-260,260),-rnd(200,1250),{r:rnd(40,96),dr:2.3,c:1,a:.85});rocks(x,932,9,1);}else{D2.spray(x,y,30,-1.2,.9,1);D2.bits(x,y,3);S.hit();drain(.06*DN[j]);}}cur.sh=i;fxdraw();
  for(let j=0;j<N;j++){const u=(RT[j]-e)/FT_;if(u>0&&u<1.3){const L=u*1150,an=1.98;shell(RX[j]-Math.cos(an)*L,RY(j)-Math.sin(an)*L,an,1.35,1.2);}}
  if(on_&&t<.06)star(RX[i],RY(i),190,1,i*21);if(!hf)big('MISS',e-1.0);},{v:e=>[1.04+(hf?.05*slow(cl((e-.9)/.8)):0),400,520,cur.h!=null?20*Math.exp(-(e-cur.h)*7)+3:2,cur.h!=null&&e-cur.h<.03?.22:0]});
 if(!hf)return evadeEnd(d);
 // CUT6 砲を水平に戻して、とどめの一発
 talk(a,'これで、終わりです！');S.servo();const HD=hor(15,4.2,15.4,6.3)-HY,zD=wide?1.0:.94,dD=wide?80:130,FTD=dx=>[[340+dx,930,140,24],[580+dx,900,120,20]];
 await cut(.85,e=>{const q=cl((e-.25)/.5);wr(()=>bg(a.cx+3,0,2),['big',1.5,HD]);mul(q>0?`rgb(${255-60*q|0},${255-50*q|0},${255-30*q|0})`:'#fff');shade(FTD(dD),.55);fig('k_s7',dD+rnd(-1,1)*2*q,0,zD);on('ld',.06,()=>{S.load();S.cock();});on('ch',.22,()=>S.charge());const[x,y]=pt('k_s7','tip',dD,zD),r=sr(e*30|0);if(q>0){for(let k=0;k<12;k++){const w=r()*6.28,l=(1-(e*2.4+r())%1)*220+20;glow(x+Math.cos(w)*l,y+Math.sin(w)*l,12,'y',q);}glow(x,y,70+170*q,'o',q);glow(x,y,30+80*q,'w',q);}if(e>.2)redeye('k_s7',(1-Math.abs(e-.42)/.2)*.7,dD,zD,0,110);},{v:e=>[1.03+.09*slow(cl(e/.8)),390,430,4*cl((e-.3)/.5),e>.82?.6:0]});talk();
 await ffire(a,{n0:'k_front',n1:'k_front',F:[.42],T:.50,pw:3,z:1.15,H:hor(11,4,13,6)-HY,bx:a.cx+2,mul:'#93a0c2',snd:()=>{S.gun();S.boom(1);},aim:1.2,spr:0,sk:26,end:.8,post:(e,n,dx)=>{const[x,y]=pt(n,'tip',dx),q=cl(e/.4);glow(x,y,60+150*q,'o',q*.9);glow(x,y,26+70*q,'w',q);redeye(n,.5*q,dx,1,0,70);}});
 await cut(.50,e=>{const n=e<.03?'k_s7':e<.22?'k_s8':'k_s9',dx=dD+40*Math.exp(-e*6);wr(()=>bg(a.cx+3+.4*(1-Math.exp(-e*6)),0,2),['big',1.5,HD]);if(e<.12)mul('#d6b896');shade(FTD(dx),.55);fig(n,dx,0,zD);const[x,y]=pt('k_s7','tip',dD,zD),[bx,by]=pt('k_s7','base',dD,zD),an=Math.atan2(y-by,x-bx),ax=Math.cos(an),ay=Math.sin(an);
  on('f',0,()=>{S.gun();S.boom(1.3);S.slam();noise(1.3,1200,60,.6);D2.spray(x,y,90,an,.4,1.1);for(let j=0;j<34;j++){const t=an+rnd(-.8,.8),v=rnd(150,1300);P('smoke',x,y,rnd(.8,1.6),Math.cos(t)*v,Math.sin(t)*v*.8,{r:rnd(70,150),dr:3,a:.8});}for(let j=0;j<28;j++)P('smoke',460+dx+rnd(-280,240),928,rnd(.8,1.5),rnd(-900,900),-rnd(10,220),{r:rnd(64,140),dr:2.8,sq:.55,c:1,a:.8});rocks(470+dx,934,16,.8);P('ring',x,y,.45,0,0,{r:560,sq:1.15});P('ring',460+dx,930,.5,0,0,{r:640,sq:.2,c:'w'});});
  const l=80+e*5600;if(x+ax*l>XL-500){shell(x+ax*l,y+ay*l,an,2.1,1.4);}fxdraw();const f=1-e/.24;if(f>0){star(x+ax*20,y+ay*20,520*(.6+.6*f),f,(e*30|0)*7);spin(x+ax*240,y+ay*240,560*f+40,80*f,f,an);glow(x,y,520,'y',f,260);}},{v:e=>[1.05,400,480,38*Math.exp(-e*6),e<.034?.8:0]});
 await cut(.70,e=>{const stop=e>.08&&e<.24,af=Math.max(0,e-.24),X=395,Y=500+cy*.8,ex=-20+(stop?rnd(-11,11):-80*slow(cl(af/.3)));bg(d.cx-af*4,af?.4:0,3);shade([[400+ex,925,190,28]],.5);D2.foe(d,yn(e<.08?3:stop?1:2),ex,-46*Math.sin(cl(af/.42)*Math.PI),-.26*slow(cl(af/.3)),1);if(e<.08)shell(X+(.08-e)*9000,Y,Math.PI,2.1,1.4);
  on('h',.08,()=>{cur.h=cur.e;S.hit();S.slam();S.boom(1.2);P('ring',X,Y,.45,0,0,{r:620,c:'w'});D2.spray(X,Y,120,Math.PI,.8,1.1);D2.bits(X,Y,14);drain(.80);});on('x',.24,()=>{S.boom(1.3);explode(X,Y,1.35);for(let j=0;j<14;j++)P('smoke',X,Y,rnd(.8,1.5),-rnd(100,1100),rnd(-300,240),{r:rnd(46,100),dr:2.2,a:.45,t:-rnd(.05,.2)});for(let j=0;j<10;j++)P('boom',X-rnd(40,420),Y+rnd(-90,90),rnd(.45,.8),-rnd(200,800),-40,{r:rnd(50,110),dr:2,t:-rnd(0,.12)});});fxr=stop?.2:1;fxdraw();if(stop){star(X,Y,e<.14?460:150,1,e*90);if(e<.15)gray(1);}},{v:e=>[1.08+.05*cl(e/.2),400,500,cur.h!=null?34*Math.exp(-(e-cur.h)*5):2,cur.h!=null&&e-cur.h<.034?.7:e>.66?.5:0]});
 await stagger(d,drain.left(),3,0,B.dmg,3);}
