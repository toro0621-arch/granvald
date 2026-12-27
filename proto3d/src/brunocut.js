// ---- ブルーノの必殺技「ドタマかち割り」。q_ の絵は左向きに撮ってあるので裏返さない ----
// 肩にかつぐ → 突っこむ → 踏みこんで上段 → 頭に当たって止まる → 体重をかけて食いこませる → 断ち切る → 斧を立てて残心。敵と同じ距離・同じ大きさのまま見せる
const BKX_=(b)=>XS(['k00',7],['k01',2],['k02',2],['k03',2],['k04',8],['k05',1],['k06',1],['k07',1],['k08',b?6:1],['k09',b?5:1],['k10',b?5:1],['k11',1],['k12',b?12:20],['k14',2],['k15',2],['k16',17]).map(n=>'q_'+n),BKS=['k04','k05','k06','k07','k08','k09','k10','k11','k12'].map(n=>'q_'+n);
const BKE={q_k08:468,q_k09:592,q_k10:716};      // 斧の刃の高さ（いちばん下）
async function skullsplit(a,d,B){const hf=!!B.hit,h0=d.hp,cy=d.cy||0;let spent=0;const drain=p=>{const v=Math.min(h0-1,Math.round(B.dmg*p));if(v>spent){d.hp=h0-v;spent=v;hp();}};
 await cutin(a,'ドタマかち割り');talk(a,a.ln.cross);S.servo();
 // CUT1 斧を肩にかつぐ
 await cut(1.05,e=>{const n='q_a'+(e<.26?0:e<.33?1:e<.40?2:3),z=(wide?1.28:1.08)+.05*e,dx=wide?24:16;wr(()=>bg(a.cx+9-e*1.2,0,3));fig(n,dx,0,z);on('g',.36,()=>{S.cock();S.step();cur.h=cur.e;});on('ey',.60,()=>S.eye());if(e>.58)redeye(n,(1-Math.abs(e-.76)/.2)*.55,dx,z,0,110);},{cine:1,v:e=>[1.03+.05*slow(cl(e)),420,380,cur.h!=null?7*Math.exp(-(e-cur.h)*10):0,0]});talk();
 // CUT2 斧を後ろへ引いて、地面すれすれを突っこむ
 const HG=hor(14,2,15.8,5.3)-HY;S.boost();await cut(.70,e=>{const n='q_d'+(e*24|0)%4,z=(wide?.92:.80)+.05*e,dx=(wide?85:80)-60*slow(cl(e/.7))+pushR(e,.14),dy=Math.sin(e*46)*3;wr(()=>bg(a.cx+24-46*e,1.7,2),['tilt',-2,1.08],['big',1.4,HG]);speed(.7,e*30|0);shade([[420+dx,930,230*z,26]],.5);for(const q of[2,1])fig(n,dx+46*q,dy,z,.13);{const[x,y]=pt(n,'chest',dx,z);for(const o of[0,34]){glow(x+190+o,y+dy+30+o,210*(.8+.3*Math.random()),'o',.8,38);glow(x+150+o,y+dy+30+o,110,'w',.85,18);}}fig(n,dx,dy,z);
  if((cur.z=(cur.z||0)+cur.dt)>.025){cur.z=0;P('smoke',470+dx+rnd(-90,120),938,rnd(.5,.9),rnd(600,1500),-rnd(30,200),{r:rnd(38,80),dr:2,sq:.6,c:1,a:.6});}fxdraw();},{v:e=>[1.02+.04*e,400,540,5,0]});
 // CUT3 踏みこんで、脳天から足もとまで一気に断ち切る（ここは切り替えずに1カットで見せる）
 const BKX=BKX_(hf),HK=(hor(13,2.2,17.6,6.4)-HY),DX=wide?165:205,late=pt(d.idle,'head',0,.94)[1]>470?1:0,I0=BKX.indexOf('q_k08'),HF=I0+(late?6:0),EX=DX-62+10-pt(d.idle,'head',0,.94)[0],HX=DX-52,TOP=pt(d.idle,'head',0,.94)[1]-34,RIP=BKX.indexOf('q_k11'),BOT=BKX.indexOf('q_k12'),UP_=BKX.indexOf('q_k14');talk(a,'ドタマ、もらったぁ！');
 // 斧の通ったところに残る、赤く焼けた切り口（y1 まで）
 const hd0=pt(d.idle,'head',0,.94),ch0=pt(d.idle,'chest',0,.94),scar=(ex,ey,y1,w,al,en)=>{if(al<=0||y1<TOP+6)return;g.save();if(en){const h=pt(en,'head',ex,.94),c=pt(en,'chest',ex,.94),t=Math.atan2(c[1]-h[1],c[0]-h[0])-Math.atan2(ch0[1]-hd0[1],ch0[0]-hd0[0]);g.translate(h[0]+4,h[1]+ey);g.rotate(cl(t,-.5,.5));g.translate(0,-hd0[1]);}else g.translate(HX+ex-EX,ey);add(()=>{spr(GL.o,0,(TOP+y1)/2,66*w+20,(y1-TOP)*1.05,.75*al);});for(const[c,k]of[['#ff8a30',1],['#fff0c0',.45]]){g.globalAlpha=al;g.fillStyle=c;g.beginPath();g.moveTo(-1,TOP);g.lineTo(9*w*k+1,TOP+(y1-TOP)*.3);g.lineTo(6*w*k+1,y1-8);g.lineTo(0,y1);g.lineTo(-7*w*k-1,y1-10);g.lineTo(-8*w*k-1,TOP+(y1-TOP)*.35);g.fill();}g.globalAlpha=1;g.restore();};
 await cut(hf?BKX.length/30:(BKX.indexOf('q_k12')+17)/30,e=>{const F=e*30,f=Math.min(BKX.length-1,F|0),n=BKX[f],in_=slow(cl(F/7)),dx=DX+(1-in_)*(520+WX*.9),hit=hf&&f>=HF,stop=hit&&f<HF+5,bite=hit&&f<RIP,rip=hf&&f>=RIP,rt=Math.max(0,(F-RIP)/30);
  wr(()=>bg(d.cx+3-(1-in_)*2.4,F<6?.6:0,2),['big',1.36,HK]);if(F<7)speed(.5*(1-F/7),f);
  // 敵：刃に押されて沈む → 断ち切られて、後ろへよろめく
  const back=rip?slow(cl(rt/.45)):0,ex=EX+(stop?rnd(-5,5):bite?rnd(-2.5,2.5):0)-(wide?34:6)*back-(!hf?210*slow(cl((F-I0+5)/7)):0),ey=bite?(f<HF+6?6:12):0,en=!hf?(F>I0-5?d.Q+'ev':d.idle):rip?d.Q+(rt<.10?'y02':rt<.30?'y03':'y0'+(4+Math.min(3,(rt-.3)/.16|0))):d.idle;shade([[400+ex,925,175,26]],.5);fig(en,ex,ey,.94);if(!hf)on('ms',(I0-5)/30,S.hop);
  if(rip)scar(ex,ey,660,.75*(1-cl(rt/.5)*.7),1-cl((rt-.10)/.42),en);
  // 斧の光は振り下ろすときと断ち切るときだけ
  const tr=(u,l,al)=>{g.save();g.translate(dx,0);trail(BKS,u,l,al,[[.55,'255,214,160',.30],[.80,'255,248,232',.75]]);g.restore();};
  shade([[300+dx,930,130,22],[560+dx,925,130,22]],.55*in_);if(F<7)for(const q of[2,1])fig(n,dx+40*q*(1-in_)+8*q,0,1,.15);
  if(f>=I0-3&&f<I0+(hf?3:5))tr(Math.min(hf?4:8,f-(I0-3)+1),2.6,hf?1-cl((F-I0)/3):1);if(hf&&f>=RIP&&f<RIP+5)tr(Math.min(8,7+(F-RIP)),2.4,1-cl((F-RIP-1)/4));
  if(bite)scar(ex,ey,BKE[n]-20,.55,.9);fig(n,dx,stop?rnd(-2,2):0);
  // 刃は敵の中へ：刃の下のふちだけ、敵の体で隠す
  if(bite){const y=BKE[n]-(stop?10:16);g.save();g.beginPath();g.rect(HX-150,y,250,2000);g.clip();fig(en,ex,ey,.94);g.restore();const w=stop?1:.75;glow(HX,y,70*w,'o',.8,60);glow(HX,y,38*w,'w',.9,16);if((cur.a=(cur.a||0)+cur.dt)>.03){cur.a=0;for(let j=0;j<(stop?9:7);j++){const sd=pick([-1,1]),t=-Math.PI/2+sd*(.55+.55*Math.random()),v=rnd(300,1300);P('spark',HX+sd*rnd(0,50),y,rnd(.18,.5),Math.cos(t)*v,Math.sin(t)*v,{g:1500,w:pick([2,3,4]),c:pick(['#ffebbe','#ffc86e','#ff9a4a'])});}if(!stop&&Math.random()<.5)P('deb',HX+rnd(-50,50),y,rnd(.7,1.1),rnd(-420,420),-rnd(200,560),{g:1700,r:rnd(5,12),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960)});}}
  on('st',5/30,()=>{S.stomp();dust(300+dx,10);});on('up',8/30,()=>S.servo());on('gr',14/30,()=>S.cock());on('sw',(I0-3)/30,()=>S.swing());
  if(f>=16&&f<I0-3){const q=1-Math.abs(F-18.5)/3,[x,y]=pt(n,'tip',dx);if(q>0)star(x,y,80*q,q*.8,15);}
  if(hf){on('hit',HF/30,()=>{cur.h=cur.e;S.hit();S.slam();S.boom(.5);P('glow',HX,BKE[n]-20,.16,0,0,{r:230,c:'w'});for(let j=0;j<5;j++)P('deb',HX+rnd(-40,40),TOP+30,rnd(.8,1.2),rnd(-500,500),-rnd(260,800),{g:1700,r:rnd(7,15),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960)});drain(.35);});
   for(const[j,t]of[[0,HF+6],[1,HF+10]])on('g'+j,t/30,()=>{S.grind();cur.h2=cur.e;drain(.45+.08*j);});
   on('rip',RIP/30,()=>{talk();S.swing();S.hit();S.zipp();drain(.72);cur.h=cur.e;for(let j=0;j<34;j++){const y=rnd(TOP+80,840),sd=pick([-1,1]),v=rnd(300,1500);P('spark',HX,y,rnd(.2,.6),sd*v,rnd(-500,500),{g:900,w:pick([2,3,4]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}for(let j=0;j<8;j++)P('deb',HX,rnd(TOP+100,760),rnd(.7,1.2),rnd(-620,420),-rnd(120,620),{g:1700,r:rnd(6,16),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960)});});}
  on('bot',(BOT+.2)/30,()=>{S.stomp();S.boom(.45);cur.h=cur.e;const x=HX+60;rocks(x,935,9,.7);for(let j=0;j<14;j++)P('smoke',x+rnd(-70,70),942,rnd(.5,1),rnd(-360,360),-rnd(20,240),{r:rnd(36,80),dr:2.6,sq:.7,c:1,a:.8});});
  if(rip&&rt>.25&&(cur.b=(cur.b||0)+cur.dt)>.07){cur.b=0;P('smoke',HX+ex-EX,rnd(TOP+60,620),rnd(.7,1.1),-rnd(10,60),-rnd(80,190),{r:rnd(22,46),c:2,a:.5});if(Math.random()<.5)P('spark',HX+ex-EX,rnd(TOP+80,700),.35,rnd(-300,300),-rnd(40,300),{g:1100,w:2});}
  on('cr',(UP_+3)/30,()=>S.cock());fxr=stop?.35:1;fxdraw();if(!hf)big('MISS',(F-I0-1)/30,190);},
  {v:e=>{const F=e*30,q=slow(cl((F-HF)/9)),b=cl((F-RIP)/10),t=cur.h!=null?e-cur.h:9;return[1.0+(hf?.10*q*(1-b)+.03*b:0),HX+130,480,(F<7?4:0)+(hf&&F>=HF&&F<RIP?3:0)+(cur.h!=null?20*Math.exp(-t*9):0),hf&&cur.h!=null&&t<.034?.22:0];}});talk();
 if(!hf)return evadeEnd(d);
 await stagger(d,Math.max(0,B.dmg-spent),2,0,B.dmg,0);}
