// ---- ブルーノの必殺技「ドライシュラーク」（ドイツ語で三連打。2026-12-28 コンボに組み直し）。q_ の絵は左向きに撮ってあるので裏返さない ----
// 撃ちながら突っこむ → 袈裟斬り → 下から斬り上げて敵を浮かせる → ドアップで上段 → 落ちてくる敵の脳天に当てて、そのまま地面へ叩き伏せる → 大爆発
const QF=(...a)=>XS(...a).map(n=>'q_'+n);
const BSX=QF(['s00',7],['s01',1],['s02',1],['s03',6],['s04',1],['s05',4],['s08',2],['s09',6],['s10',1],['s11',2],['s12',2],['s13',6]),BSL=[0,1,2,3,4,5,8,9,10,11,12,13].map(i=>'q_s'+String(i).padStart(2,0)),BSH=[BSX.indexOf('q_s03'),BSX.indexOf('q_s09')];
const BKX=QF(['k04',4],['k05',1],['k06',1],['k07',1],['k08',8],['k09',3],['k10',2],['k11',1],['k12',22],['k14',2],['k15',3],['k16',16]),BKS=['k04','k05','k06','k07','k08','k09','k10','k11','k12'].map(n=>'q_'+n),BKH=BKX.indexOf('q_k08'),BKR=BKX.indexOf('q_k11'),BKB=BKX.indexOf('q_k12');
const BKE={q_k08:481,q_k09:597,q_k10:731};      // 斧の刃の高さ（いちばん下）
const BCOL=[[.55,'255,190,120',.34],[.80,'255,248,232',.85]];
async function skullsplit(a,d,B){const hf=!!B.hit,h0=d.hp,cy=d.cy||0;let spent=0;const drain=p=>{const v=Math.min(h0-1,Math.round(B.dmg*p));if(v>spent){d.hp=h0-v;spent=v;hp();}};
 const HC_=pt(d.idle,'head',0,.94),CC_=pt(d.idle,'chest',0,.94),yn=i=>d.Q+'y'+String(i).padStart(2,0);
 // 敵を傾けて描く（t＝角度、胸のあたりを中心に回す）
 const foe=(n,ex,ey,t=0,al=1)=>{if(ey<-40)n=nosh(n);if(!t)return fig(n,ex,ey,.94,al);g.save();g.translate(CC_[0]+ex,CC_[1]+ey);g.rotate(t);g.translate(-CC_[0]-ex,-CC_[1]-ey);fig(n,ex,ey,.94,al);g.restore();};
 const spray=(x,y,n,dir,sp=.5,pw=1)=>{for(let j=0;j<n;j++){const t=dir+gs()*sp,v=rnd(400,2300)*pw;P('spark',x+rnd(-14,14),y+rnd(-14,14),rnd(.18,.6),Math.cos(t)*v,Math.sin(t)*v,{g:1000,dr:1.3,w:pick([2,3,4,6]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}};
 const bits=(x,y,n)=>{for(let j=0;j<n;j++)P('deb',x+rnd(-40,40),y+rnd(-40,40),rnd(.8,1.3),rnd(-640,420),-rnd(200,900),{g:1700,r:rnd(7,18),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960)});};
 await cutin(a,'ドライシュラーク');talk(a,a.ln.cross);S.boost();
 // CUT0 正面：撃ちながらこっちへ飛んでくる
 S.boost();await ffire(a,{n0:'q_v1',n1:'q_v0',F:[.10,.17,.24,.31,.38,.45,.52],T:.60,pw:1.2,z:1.08,ox:wide?0:20,H:hor(11,4,13,6)-HY,bx:a.cx+6,sp:.8,mul:'#d8c4b2',aim:2.7,spr:2.2,post:(e,n,dx)=>redeye(n,.45,dx,1,0,70)});
 // CUT1 銃を撃ちまくりながら突っこむ
 const HR=hor(14,2,15.8,5.6)-HY,RT=[...Array(12)].map((_,j)=>.12+j*.07);
 await cut(1.05,e=>{let i=-1;while(i<11&&RT[i+1]<=e)i++;const ph=i<0?9:(e-RT[i])/.07,k=ph<1.4?Math.exp(-ph*2.2):0,n='q_r'+(i<0?3:(i*2+(ph>.5?1:0))%4),z=(wide?1.0:.86)+.06*e,dx=(wide?110:140)-70*slow(cl(e/.9))+pushR(e,.14)+7*k,dy=Math.sin(e*44)*3;
  wr(()=>bg(a.cx+30-46*e,1.8,2),['tilt',-3,1.10],['big',1.4,HR]);speed(.8,e*30|0);shade([[420+dx,930,230*z,26]],.5);fig(n,dx+40,dy,z,.14);
  {const[x,y]=pt(n,'chest',dx,z);for(const o of[0,34]){glow(x+190+o,y+dy+20+o,240*(.8+.4*Math.random()),'o',.85,40);glow(x+150+o,y+dy+20+o,120,'w',.9,20);}}fig(n,dx,dy,z);
  const[tx,ty0]=pt(n,'tip',dx,z),[bx,by]=pt(n,'base',dx,z),ty=ty0+dy,an=Math.atan2(ty0-by,tx-bx),ax=Math.cos(an),ay=Math.sin(an);
  for(let j=(cur.sh??-1)+1;j<=i;j++){(j==11?S.mgend:S.mg)();spray(tx,ty,7,an,.2,.8);P('deb',bx+20,by+dy,1,rnd(500,1100),-rnd(300,640),{g:1900,r:rnd(7,10),a0:rnd(0,6),w0:rnd(14,28),c:'#e1aa3c'});}cur.sh=i;
  for(let j=Math.max(0,i-4);j<=i;j++){const u=e-RT[j],r=sr(j*5+2),L=150+80*r(),D_=60+u*4600+L*.5;if(tx+ax*D_>XL-L)spin(tx+ax*D_,ty+ay*D_,L,6+2*r(),.95,an);}
  if((cur.z=(cur.z||0)+cur.dt)>.02){cur.z=0;P('smoke',470+dx+rnd(-90,120),938,rnd(.5,.9),rnd(700,1600),-rnd(30,220),{r:rnd(40,90),dr:2,sq:.6,c:1,a:.65});}fxdraw();
  if(k>.12){const R=sr(i+4);star(tx+ax*10,ty+ay*10,(110+60*R())*k+10,k,R()*80);spin(tx+ax*110,ty+ay*110,(210+90*R())*k+20,26*k+4,k,an);glow(tx,ty,200,'y',.6*k,110);}},
  {v:e=>[1.02+.06*e,400,540,5+7*(1-cl(e/1.05)*.3),0]});talk();
 // CUT2 敵が撃たれて、ひるむ
 if(hf)await cut(.42,e=>{const i=e/.06|0,ph=(e%.06)/.06;bg(d.cx-e*.6,.15,3);shade([[430,925,190,28]],.5);const dx=30-26*slow(cl(e/.4));fig(yn(ph<.6?[1,2][i%2]:3),dx+rnd(-1,1)*5,0);
   for(let j=(cur.i??-1)+1;j<=i&&j<7;j++){const x=400+dx+rnd(-80,80),y=rnd(400,680)+cy*.7;S.ping();if(j%2==0)S.tat();P('boom',x,y,rnd(.24,.4),-20,-40,{r:rnd(26,48)});spray(x,y,10,Math.PI,.8,.7);cur.p=[x,y];}cur.i=i;on('d',.2,()=>drain(.10));for(let j=0;j<5;j++){const u=(e*3+j*.23)%1;spin(XR+200-u*(WX+700),420+j*62+cy*.5,190,7,.9,0);}fxdraw();if(cur.p)star(...cur.p,80*(1-ph)+10,1-ph,30);},{v:e=>[1.06+.05*e,400,520,8,0]});
 // CUT3 踏みこんで二連斬り：右上から袈裟斬り → 返す刃で下から斬り上げて、敵を宙に浮かせる
 let HX,EX;const at_=x=>{HX=DX+x;EX=HX-HC_[0];},QZ=wide?1:.78,HK=926+(hor(13,2.2,17.6,6.4)-926)*QZ-HY,BG_=wide?1.36:1.16,DX=wide?235:272,TOP=HC_[1]-34,qx=x=>400+(x-400)*QZ,qy=y=>926+(y-926)*QZ,pull=()=>{g.save();g.translate(400,926);g.scale(QZ,QZ);g.translate(-400,-926);};at_(-130);S.fly();      // pull＝縦画面では少し引いて、2機とも入れる
 await cut(hf?BSX.length/30:1.05,e=>{const F=e*30,f=Math.min(BSX.length-1,F|0),n=BSX[f],k=BSL.indexOf(n),in_=slow(cl(F/7)),dx=DX+(1-in_)*(620+WX),hit=!hf?-1:f>=BSH[1]?1:f>=BSH[0]?0:-1,so=hit<0?99:F-BSH[hit],stop=so<5,air=hit==1&&so>=5?(so-5)/30:0;
  wr(()=>bg(d.cx+4-(1-in_)*3,F<6?.8:0,2),['big',BG_,HK]);pull();if(F<8)speed(.7*(1-F/8),f);
  const up=air?330*(1-(1-cl(air/.42))**2):0,ex=EX+(stop?rnd(-8,8):0)-(hit==0?18*slow(cl(so/12)):hit==1?18+30*cl(air/.4):0)-(!hf?230*slow(cl((F-BSH[0]+5)/7)):0),t=air?-.42*slow(cl(air/.45)):hit==0&&!stop?.05:0,en=!hf?(F>BSH[0]-5?d.Q+'ev':d.idle):hit<0?yn(3):hit==0?yn(so<9?2:3):yn(so<5?1:2);
  shade([[400+ex,925,175*(1-up/900),26]],.5*(1-up/700));foe(en,ex,-up,t);if(!hf)on('ms',(BSH[0]-5)/30,S.hop);
  shade([[300+dx,930,130,22],[560+dx,925,130,22]],.55*in_);if(F<8)for(const q of[2,1])fig(n,dx+70*q*(1-in_)+10*q,0,1,.15);
  const tr=(u,l,al)=>{if(al<=0)return;g.save();g.translate(dx,0);trail(BSL,u,l,al,BCOL);g.restore();};
  if(k>=1&&k<=5)tr(Math.min(5,k+(stop?0:.4)),Math.min(k,2.6),hit==0?1-cl((so-3)/6):1);if(k>=6&&k<=9)tr(k,Math.min(k-5.6,2.4),hit==1?1-cl((so-3)/7):1);
  fig(n,dx,stop?rnd(-2,2):0);
  on('st',5/30,()=>{S.stomp();dust(300+dx,12);});for(const j of[0,1]){on('s'+j,(BSH[j]-3)/30,()=>S.swing());if(hf)on('h'+j,BSH[j]/30,()=>{const X=HX+[6,-2][j],Y=[440,565][j]+cy*.6;cur.p=[X,Y];cur.h=cur.e;S.hit();S.slam();S.boom(.6+.2*j);S.ping();P('glow',X,Y,.08,0,0,{r:200,c:'w'});P('ring',X,Y,.34,0,0,{r:380,c:'w'});spray(X,Y,70,[2.5,-1.9][j],.45);bits(X,Y,7);drain([.26,.44][j]);});}
  if(hf)on('lf',(BSH[1]+5)/30,()=>{S.boom(.8);S.stomp();for(let j=0;j<14;j++)P('smoke',HX+rnd(-70,70),936,rnd(.5,1),rnd(-300,300),-rnd(80,520),{r:rnd(36,80),dr:2.4,c:1,a:.75});explode(HX-10,560+cy*.5,.6);});
  if(air&&(cur.b=(cur.b||0)+cur.dt)>.03){cur.b=0;P('smoke',HX+rnd(-40,40),620-up,rnd(.5,.9),rnd(-40,40),rnd(20,120),{r:rnd(26,54),c:2,a:.5});}
  fxr=stop?.15:1;fxdraw();if(stop){star(...cur.p,so<1.5?300:110-14*so,so<1.5?1:.8,8);if(so<2)gray(1);}g.restore();if(!hf)big('MISS',(F-BSH[0])/30,190);},
  {v:e=>{const F=e*30,h=cur.h!=null?Math.exp(-(e-cur.h)*8):0,b=hf&&F>BSH[1]+5?slow(cl((F-BSH[1]-5)/12)):0;return[1.06+.10*h*(hf?1:0),qx(HX+140),qy(500-110*b),24*h+(F<7?5:0),cur.h!=null&&e-cur.h<.034?.5:0];}});
 if(!hf)return evadeEnd(d);
 // CUT4 ドアップで上段に構える。刃から光が走る
 talk(a,'もらったぁ！');S.servo();const CC=['b_w0','b_w1','b_w2','b_w3','b_w4'];
 await cut(.95,e=>{const i=e*30|0,k=Math.min(4,i>>1),n=CC[k],h=cl((e-.30)/.42),z=(wide?1.10:1.0)+.10*e;wr(()=>bg(a.cx+20-e*30,1,0),['tilt',-10,1.25],['big',1.55,260]);mul('#8a5650');speed(.8,i);glow(430,420,620,'r',.34);
  if(k&&i<10)fig(CC[k-1],0,30,z,.3);fig(n,rnd(-1,1)*(1+3*h),30+rnd(-1,1)*3*h,z);on('g',.14,()=>{S.cock();S.stomp();cur.h=cur.e;});on('ey',.28,()=>{S.eye();});on('sh',.46,()=>{S.shing();S.charge();});
  if(e>.28)redeye(n,Math.min(1,(e-.28)/.08)*(1-cl((e-.75)/.2)*.4),0,z,30,190);const b=pt(n,'base',0,z),t=pt(n,'tip',0,z);if(h>0){const u=Math.min(1.05,h*1.2),x=b[0]+(t[0]-b[0])*u,y=b[1]+(t[1]-b[1])*u+30;star(x,y,90+170*h,1,20*h);glow(x,y,150*h,'o',.7);}
  if((cur.q=(cur.q||0)+cur.dt)>.04){cur.q=0;P('spark',rnd(XL,XR),1000,rnd(.5,.9),rnd(-80,80),-rnd(700,1500),{w:pick([2,3,4])});}fxdraw();},{cine:1,v:e=>{const h=cl((e-.30)/.6);return[1.02+.16*h*h,430,340,2+7*h+(cur.h!=null?14*Math.exp(-(e-cur.h)*11):0),e>.91?.6:0];}});
 // CUT5 落ちてくる敵の脳天に、全体重をかけて叩きこむ。そのまま地面へめりこませる
 const scar=(ex,ey,y1,w,al)=>{if(al<=0||y1<TOP+6)return;g.save();g.translate(HX+ex-EX,ey);add(()=>spr(GL.o,0,(TOP+y1)/2,66*w+20,(y1-TOP)*1.05,.75*al));for(const[c,k]of[['#ff8a30',1],['#fff0c0',.45]]){g.globalAlpha=al;g.fillStyle=c;g.beginPath();g.moveTo(-1,TOP);g.lineTo(9*w*k+1,TOP+(y1-TOP)*.3);g.lineTo(6*w*k+1,y1-8);g.lineTo(0,y1);g.lineTo(-7*w*k-1,y1-10);g.lineTo(-8*w*k-1,TOP+(y1-TOP)*.35);g.fill();}g.globalAlpha=1;g.restore();};
at_(-175); S.swing();
 await cut(BKX.length/30,e=>{const F=e*30,f=Math.min(BKX.length-1,F|0),n=BKX[f],hit=f>=BKH,stop=hit&&f<BKH+7,bite=hit&&f<BKR,rip=f>=BKR,rt=Math.max(0,(F-BKB)/30),edge=BKE[n],
   ey=!hit?-300*(1-cl(F/BKH))**1.4-26:stop?-26:n=='q_k09'?40:n=='q_k10'?80:rip?96:-26,ex=EX+(stop?rnd(-9,9):bite?rnd(-4,4):rip&&rt<.5?rnd(-3,3):0),t=!hit?-.30*(1-cl(F/BKH)):rip?.05:0,en=!hit?yn(2):bite?yn(1):yn(rt<.2?7:8);
  wr(()=>bg(d.cx+4,0,2),['big',BG_,HK]);pull();const dk=rip?1-cl((F-BKR)/10):.9;if(dk>0)mul(`rgb(${255-110*dk|0},${255-122*dk|0},${255-112*dk|0})`);if(!hit)speed(.6,f);
  shade([[HX,928,rip?230:150,rip?34:22]],.6);
  // めりこんだ足もとは、地面の線で切る
  const body=()=>{g.save();g.beginPath();g.rect(XL-400,-900,XR-XL+800,900+(rip?934:n=='q_k09'||n=='q_k10'?938:1400));g.clip();foe(en,ex,ey,t);if(bite)scar(ex,ey,edge-ey-20,.7,.95);else if(rip)scar(ex,ey,640,.8*(1-cl(rt/.5)*.7),1-cl(rt/.45));g.restore();};body();
  const dx=DX,tr=(u,l,al)=>{if(al<=0)return;g.save();g.translate(dx,0);trail(BKS,u,l,al,BCOL);g.restore();};shade([[300+dx,930,130,22],[560+dx,925,130,22]],.55);
  if(f>=BKH-3&&f<BKH+5)tr(Math.min(4,f-(BKH-3)+1),3,1-cl((F-BKH-1)/4));if(f>=BKR&&f<BKR+6)tr(Math.min(8,7+(F-BKR)),2.8,1-cl((F-BKR-1)/5));
  fig(n,dx,stop?rnd(-3,3):0);
  if(bite){const y=edge-14;g.save();g.beginPath();g.rect(HX-160,y,270,2000);g.clip();body();g.restore();glow(HX,y,90,'o',.8,60);glow(HX,y,44,'w',.9,16);if((cur.a=(cur.a||0)+cur.dt)>.02){cur.a=0;for(let j=0;j<12;j++){const sd=pick([-1,1]),w=-Math.PI/2+sd*(.4+.7*Math.random()),v=rnd(500,2000);P('spark',HX+sd*rnd(0,50),y,rnd(.2,.55),Math.cos(w)*v,Math.sin(w)*v,{g:1500,w:pick([2,3,4,6]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}}}
  on('hit',BKH/30,()=>{talk();cur.h=cur.fl=cur.e;S.hit();S.hit();S.slam();S.boom(1.1);P('glow',HX,edge-20,.10,0,0,{r:260,c:'w'});P('ring',HX,edge-20,.4,0,0,{r:560,c:'w'});bits(HX,TOP+40,12);drain(.62);});on('gr',(BKH+7)/30,()=>{S.grind();cur.h=cur.e;drain(.72);});
  on('bot',BKB/30,()=>{cur.h=cur.fl=cur.e;cur.b0=1;S.stomp();S.slam();S.boom(1.3);S.boom(1);S.zipp();drain(.82);rocks(HX,930,34,1.35);bits(HX,700,14);for(const s of[-1,1])for(let j=0;j<20;j++)P('smoke',HX+s*rnd(0,120),938,rnd(.8,1.6),s*rnd(200,1700),-rnd(20,420),{r:rnd(60,150),dr:2.4,sq:.7,c:1,a:.85});for(let j=0;j<12;j++)P('smoke',HX+rnd(-120,120),930,rnd(.8,1.5),rnd(-160,160),-rnd(400,1300),{r:rnd(50,110),dr:2.2,c:1,a:.8});P('ring',HX,930,.55,0,0,{r:1000,sq:.2,c:'w'});P('ring',HX,930,.75,0,0,{r:700,sq:.2,c:'o'});});
  for(const[j,T_,y]of[[1,.46,640],[2,.62,500],[3,.80,780]])on('q'+j,BKB/30+T_,()=>{S.boom(.7);S.tat();cur.h=cur.e-.12;explode(HX+rnd(-60,60),y+cy*.5,.7);drain(.82+.03*j);});
  on('cr',(BKX.indexOf('q_k14')+3)/30,()=>S.cock());fxr=stop?.18:1;fxdraw();if(stop){const q=F-BKH;star(HX,edge-20,q<2?460:130-8*q,q<2?1:.75,8+q*3);if(q<3)gray(1);}g.restore();},
  {v:e=>{const F=e*30,q=slow(cl((F-BKH+2)/3)),b=cl((F-BKR)/5),h=cur.h!=null?Math.exp(-(e-cur.h)*(cur.b0?5:8)):0;return[1.04+(wide?.40:.26)*q*(1-b)+.05*h*b,qx(HX+90),qy(450+90*b),(cur.b0?40:26)*h+(F>=BKH&&F<BKR?6:0),cur.fl!=null&&e-cur.fl<.034?.6:F>BKX.length-2?.5:0];}});talk();
 await stagger(d,Math.max(0,B.dmg-spent),3,0,B.dmg,3);}
