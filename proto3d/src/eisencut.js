// ---- アイゼンヴァハト（ディートリヒ）：老練の騎士団長。斧槍・マスケット砲・鉄壁の構え（武器は index.html の eisenwacht、セリフは本編と戦闘ボイス台本のもの）。2026-12-29 ----
const EI=(p,...L)=>L.map(i=>'i_'+p+(p=='u'||p=='b'?i:String(i).padStart(2,0))),ET=(p,n)=>[...Array(n)].map((_,i)=>'i_t'+p+String(i).padStart(2,0)),EC=[[.0,'150,170,200',.14],[.40,'215,228,245',.30],[.80,'255,253,245',.62]];
const eieye=(n,f,dx=0,z=1,dy=0,r=130)=>{if(f<=0)return;const[x,y]=pt(n,'head',dx,z);star(x,y+dy,r*.5*f+6,f*.7);glow(x,y+dy,r*1.25*f,'o',f*.85);};
// 宙に浮いた機体は、絵に入っている地面の影を消した絵を使う（1回作ったら使い回す）
const NOSH=[],nosh=n=>{const k=n+'~',q=M.at[n];if(IM[k]?.width)return k;if(!q||!IM[q[0]])return n;const c=document.createElement('canvas');c.width=q[3];c.height=q[4];const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(IM[q[0]],q[1],q[2],q[3],q[4],0,0,q[3],q[4]);const d=x.getImageData(0,0,q[3],q[4]),p=d.data;for(let i=0;i<p.length;i+=4)if(p[i+3]<215&&Math.max(p[i],p[i+1],p[i+2])<46)p[i+3]=0;x.putImageData(d,0,0);IM[k]=c;M.at[k]=[k,0,0,q[3],q[4],q[5],q[6]];NOSH.push(k);if(NOSH.length>6){const o=NOSH.shift();IM[o].width=0;delete IM[o];}return k;};
// 敵の機体（右側の味方）を、傾けて描く
const EF=(d,n,ox,dy,t=0,s=.86)=>{if(dy<-90)n=nosh(n);const c=pt(d.idle,'chest',0,s),X=c[0]+ox,Y=c[1]+dy;g.save();g.translate(X,Y);g.rotate(t);g.translate(-X,-Y);fig(n,ox,dy,s);g.restore();};
const EV_=(d,z,h,t,k)=>(hor(d,z,h,t)-600)/k+600-HY;
async function halberd(a,d,B){const hf=!!B.hit,cy=d.cy||0;talk(a,a.ln.melee);S.servo();
 // CUT1 石突きで、どんと地面を打つ
 const HK=hor(11,3.6,14.6,7.4)-HY;await cut(1.0,e=>{const n=e<.16?'i_k0':e<.40?'i_k1':'i_k2',dx=wide?-60:-10,q=e<.40?0:1;wr(()=>bg(a.cx-19,0,0),['tilt',2,1.1],['big',1.5,HK]);fig(n,dx,wide?70:30);if(e>=.40&&e<.46)fig('i_k1',dx,wide?70:30,1,.3);
  on('g',.40,()=>{S.stomp();S.slam();S.ping();cur.h=cur.e;for(let j=0;j<16;j++)P('smoke',300+dx+rnd(-60,90),1000,rnd(.6,1.1),rnd(-700,700),-rnd(40,320),{r:rnd(50,110),dr:2.4,sq:.7,c:1,a:.8});P('ring',300+dx,990,.45,0,0,{r:560,sq:.22,c:'w'});});
  on('ey',.58,S.eye);if(e>.56)eieye(n,1-Math.abs(e-.74)/.18,dx,1,wide?70:30,110);fxdraw();},{cine:1,v:e=>[1.02+.07*slow(cl(e/.95)),420,400,cur.h!=null?16*Math.exp(-(e-cur.h)*9):0,cl((e-.93)/.07)*.5]});talk();
 // CUT2 盾を前に、重い足どりで突っこむ
 const ST=.35,T0=.42,HS=hor(13,2.4,16.8,6)-HY;await cut(ST*3.0,e=>{const t=T0+e/ST,k=(t%2)*10|0,z=(wide?.94:.98)+.05*(t-T0),w=WWG(t);cur.sx=cur.w!=null&&cur.dt?-(w-cur.w)*217/(cur.dt*30):0;cur.w=w;const dx=-40+pushin(e);wr(()=>bg(-3.4+(WWG(t)-WWG(T0))*2.4*z,0),['big',1.5,HS]);speed(.32,e*30|0);
  for(let j=1;j<=4;j++)on('s'+j,(j+.05-T0)*ST,()=>{S.stomp();S.step();cur.h=cur.e;dust(430+dx+(j&1?80:20),14);});shade([[420+dx,925,190*z,32]],.6);const n='i_s'+String(k).padStart(2,0);fig(n,dx,0,z);fxdraw();},{v:e=>[1.02,400,560,cur.h!=null?14*Math.exp(-(e-cur.h)*11):0]});
 // CUT3 両手で、右上から振りおろす。刃が当たった所で一瞬止める
 const XF=EI('f',1,1,1,2,3,4,5,6,7,8,9,10,11,12,13,13,13,13,13,13,13,13,13),TF=ET('F',25),V=EV_(13.5,2.4,19.2,6.6,1.16),HF=8,SP=hf?5:0,NP=wide?0:35,X0=616-NP,Y0=410+cy;S.servo();
 await cut((XF.length+SP-(hf?4:0))/24,e=>{let f=e*24;const stop=hf&&f>=HF&&f<HF+SP;if(f>=HF)f=Math.max(HF,f-SP);const i=Math.min(XF.length-1,f|0),n=XF[i],af=Math.max(0,f-HF),in_=slow(cl(f/6)),dx=-72-120*(1-in_)-NP+16*slow(cl(af/6));
  wr(()=>bg(4+in_*.8,f<HF?.6:0,4),['tilt',-5,1.16],['big',1.34,V]);if(f<HF)speed(.35,i);const q=slow(cl((f-3.5)/5)),en=hf?(f<HF?d.idle:d.Q+(af<7?'y01':af<11?'y02':'y03')):f<3.5?d.idle:d.Q+'ev';
  wtilt(5,()=>{const ox=-NP+(hf?212+(f>=HF?18+34*slow(cl(af/7)):0):212+240*q);shade([[415+ox,905,150,24]],.5);EF(d,en,ox+(stop?rnd(-7,7):0),-56,hf&&f>=HF&&!stop?.07*Math.exp(-af*.2):0);});if(!hf)on('ms',3.5/24,S.hop);
  on('sw',4.5/24,()=>{S.swing();noise(.35,280,1500,.6,'bandpass');});shade([[270+dx,912,170,30],[520+dx,925,150,28]]);if(f>5&&f<13&&!stop)fig(XF[Math.max(0,i-1)],dx,0,1,.26);fig(n,dx,stop?rnd(-2,2):0);
  if(f>=5&&f<17){const u=Math.min(23.9,(f-5)*4),fa=(1-cl((f-11)/5))**1.3;if(fa>0){g.save();g.translate(dx,0);trail(TF,u,Math.min(u,9),fa,EC);g.restore();}}
  if(hf)on('hit',HF/24,()=>{S.hit();S.slam();S.boom(.8);cur.h=cur.e;gash(X0,Y0,120,1.2,.7);P('ring',X0,Y0,.42,0,0,{r:480,c:'w'});P('glow',X0,Y0,.10,0,0,{r:300,c:'w'});D2.bits(X0,Y0,9);});on('gr',(HF+SP+2)/24,()=>{S.stomp();dust(520+dx,12);rocks(540+dx,930,7,.7);});
  fxr=stop?.12:1;if(stop){star(X0,Y0,e*24<HF+1.4?300:110,1,25);if(e*24<HF+1.4)gray(1);}fxdraw();if(!hf)big('MISS',(f-6)/24,190);},{v:e=>{const h=HF/24,t=e-h;return[1.0+(hf&&t>=0?.10*Math.exp(-t*3.6):.02),500,520,!hf||t<0?4:28*Math.exp(-Math.max(0,t-.16)*6),hf&&t>=0&&t<.034?.7:hf?cl((e*24-XF.length-SP+4+3)/3)**2*.9:0];}});
 if(hf)await stagger(d,B.dmg,1,1);else await evadeEnd(d);}
// マスケット砲：斧槍を地面に立て、背中の銃を取る
async function musket(a,d,B){talk(a,a.ln.shot);S.servo();
 await drawgun(a,'i_r',28,[6,14,18,24],190);
 await gun(a,d,B);}
// ---- 鉄壁の構え：盾を立てて踏んばる → 撃たれても止まらずに歩いて間をつめる → 盾ではねとばす → 斧槍を水平に、体ごと回って二度なぎ払う → 盾を立て直して「一歩も、通さん！」 ----
async function ironguard(a,d,B){const hf=!!B.hit,cy=d.cy||0,drain=D2.drainer(d,B),yn=i=>d.Q+'y'+String(i).padStart(2,0);
 await cutin(a,'鉄壁の構え');talk(a,a.ln.cross);S.servo();
 // CUT1 盾を立て、足をどんと開く。地面が沈む
 const HH=hor(11.5,2.6,13.6,5.7)-HY;await cut(1.15,e=>{const n='i_h'+(e<.20?0:e<.30?1:2),dx=wide?-70:-20,dy=wide?60:20;wr(()=>bg(a.cx-20,0,0),['tilt',-3,1.12],['big',1.5,HH]);shade([[330+dx,925+dy,230,36]],.6);if(e>=.2&&e<.36)fig('i_h'+(e<.30?0:1),dx,dy,1,.28);fig(n,dx,dy);
  on('g',.30,()=>{S.stomp();S.slam();S.boom(.9);cur.h=cur.e;for(const s of[-1,1])for(let j=0;j<16;j++)P('smoke',400+dx+s*rnd(40,160),935+dy,rnd(.7,1.4),s*rnd(200,1300),-rnd(20,360),{r:rnd(56,130),dr:2.4,sq:.7,c:1,a:.85});rocks(400+dx,935+dy,22,1);P('ring',400+dx,930+dy,.5,0,0,{r:880,sq:.2,c:'w'});});
  on('sh',.62,S.shing);if(e>.60&&e<.95){const[x,y]=pt(n,'sh',dx),u=(e-.60)/.35;star(x-60+110*u,y+dy-90+170*u,40+110*Math.sin(u*3.14),.95,20);}fxdraw();},{cine:1,v:e=>[1.02+.08*slow(cl(e/1.1)),430,430,cur.h!=null?26*Math.exp(-(e-cur.h)*7):0,e>1.1?.5:0]});talk();
 // CUT2 顔の寄り
 S.charge();await cut(.62,e=>{const z=(wide?.92:1)+.08*e,dx=wide?-60:-40,dy=wide?90:40;wr(()=>bg(a.cx-19+e,0,0),['tilt',-5,1.2],['big',1.8,250]);mul('#8a6a52');speed(.4,e*30|0);fig('i_m0',dx+rnd(-1,1)*2*cl(e/.5),dy,z);on('ey',.14,()=>S.eye());if(e>.14)eieye('i_m0',Math.min(1,(e-.14)/.08)*(1-cl((e-.45)/.2)*.4),dx,z,dy,190);},{cine:1,v:e=>[1.02+.12*slow(cl(e/.6)),430,400,4*cl(e/.6),e>.58?.7:0]});
 // CUT3 盾の陰に入ったまま歩く。撃たれても、盾ではじいて止まらない
 const SA=.40,TA=.30,HA=hor(13,2.6,15.6,5.9)-HY,NG=d.k=='lance'||d.k=='acker'&&0;S.servo();
 await cut(SA*3.9,e=>{const t=TA+e/SA,k=(t%2)*10|0,z=(wide?.93:.92)+.035*e,w=WWG(t),n='i_a'+String(k).padStart(2,0),dx=(wide?-90:-60)-(300+WX)*(1-slow(cl(e/.22)))+30*slow(cl(e/1.4)),[sx,sy]=pt(n,'sh',dx,z),X=sx+34*z,Y=sy;cur.sx=cur.w!=null&&cur.dt?-(w-cur.w)*226/(cur.dt*30):0;cur.w=w;wr(()=>bg(-3+(w-WWG(TA))*2.4*z,0),['big',1.5,HA]);
  shade([[420+dx,925,190*z,32]],.6);for(let j=1;j<=5;j++)on('s'+j,(j+.05-TA)*SA,()=>{S.stomp();S.boom(.25);cur.h=cur.e;dust(430+dx+(j&1?80:20),14);rocks(430+dx,932,3,.4);});
  if(!NG)for(let j=0;j<13;j++){const T_=.26+j*.092,r=sr(j*7+2),oy=(r()-.5)*230*z,ox=(r()-.5)*24,u=(T_-e)/.10;if(u>0&&u<1.6){const x=X+ox+u*900;glow(x+110,Y+oy-u*8,230,'o',1,12);glow(x+50,Y+oy-u*8,130,'y',1.3,7);}
   on('p'+j,T_,()=>{S.ping();if(j%2)S.tat();const x=X+ox,y=Y+oy,q=r()*2-1;cur.p=[x,y];cur.pt=cur.e;for(let m=0;m<11;m++){const w=-1.57+q*.9+gs()*.5,v=rnd(400,1500);P('spark',x,y,rnd(.12,.34),Math.cos(w)*v+160,Math.sin(w)*v,{g:900,w:pick([2,3,4]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}P('smoke',x,y,.4,rnd(20,140),-rnd(30,120),{r:rnd(16,34),dr:2,a:.4});cur.rx=[x,y,-1.57+q*.8];});}
  fig(n,dx,0,z);if(cur.p&&e-cur.pt<.07){const k_=1-(e-cur.pt)/.07;star(cur.p[0],cur.p[1],130*k_+20,k_,40);const[x,y,w]=cur.rx,D_=(e-cur.pt)*5200+60;glow(x+Math.cos(w)*D_,y+Math.sin(w)*D_,70,'y',.9*k_,70);}
  if(e>1.0)eieye(n,.8*(1-Math.abs(e-1.22)/.22),dx,z,0,120);fxdraw();},{v:e=>[1.03+.05*e,430,520,(cur.h!=null?15*Math.exp(-(e-cur.h)*10):0)+(cur.pt!=null?4*Math.exp(-(e-cur.pt)*20):0),e>SA*3.9-.05?.5:0]});
 // CUT4 盾ごと突っこんで、はねとばす
 const NP=wide?0:35,BX=['i_b0','i_b0','i_b0','i_b1','i_b2','i_b3','i_b4','i_b5','i_b6','i_b7','i_b8','i_b8','i_b8','i_b8'],HB=5,SB=hf?5:0,VB=EV_(14,2.4,18.4,6.4,1.14),X1=628-NP,Y1=470+cy*.8;S.servo();
 await cut((BX.length+SB-(hf?0:-3))/24,e=>{let f=e*24;const stop=hf&&f>=HB&&f<HB+SB;if(f>=HB)f=Math.max(HB,f-SB);const i=Math.min(BX.length-1,f|0),n=BX[i],af=Math.max(0,f-HB),in_=slow(cl(f/5)),dx=14-NP*1.2-(430+WX)*(1-in_)+(hf?7*Math.min(af,7):0);
  wr(()=>bg(4+in_*1.4,f<HB?1.5:0,4),['tilt',-4,1.14],['big',1.34,VB]);if(f<HB+1)speed(.8,i);const q=slow(cl((f-2)/5)),kb=slow(cl(af/8)),en=hf?(f<HB?d.idle:yn(af<3?1:af<6?2:3)):f<2?d.idle:d.Q+'ev';
  wtilt(4,()=>{const ox=-NP+(hf?222+(stop?rnd(-8,8):0)+(150+WX*.1)*kb:222+240*q);shade([[415+ox,905,150,24]],.5);EF(d,en,ox,-56,hf&&f>=HB&&!stop?.12*Math.exp(-af*.18):0);});if(!hf)on('ms',2/24,S.hop);
  shade([[270+dx,912,170,30],[520+dx,925,150,28]]);if(f<HB)for(const k of[2,1])fig(n,dx-46*k,0,1,.15);fig(n,dx,stop?rnd(-2,2):0);if(f<HB+1&&(cur.z=(cur.z||0)+cur.dt)>.02){cur.z=0;P('smoke',260+dx+rnd(-60,60),930,rnd(.5,.9),-rnd(300,1100),-rnd(20,220),{r:rnd(40,90),dr:2,sq:.7,c:1,a:.7});}
  if(hf)on('hit',HB/24,()=>{S.hit();S.slam();S.stomp();S.boom(1);cur.h=cur.e;P('ring',X1,Y1,.4,0,0,{r:560,c:'w'});P('ring',X1,Y1,.55,0,0,{r:340,c:'o'});P('glow',X1,Y1,.10,0,0,{r:320,c:'w'});D2.spray(X1,Y1,70,0,1.1,1);D2.bits(X1,Y1,8);dust(600,14);drain(.20);});
  fxr=stop?.12:1;fxdraw();if(stop){star(X1,Y1,e*24<HB+1.4?320:120,1,10);if(e*24<HB+1.4)gray(1);}if(!hf)big('MISS',(f-5)/24,190);},{v:e=>{const h=HB/24,t=e-h;return[1.0+(hf&&t>=0?.09*Math.exp(-t*3.6):.02),520,500,!hf||t<0?7:30*Math.exp(-Math.max(0,t-.18)*6),hf&&t>=0&&t<.034?.7:hf&&e*24>BX.length+SB-1.2?.3:0];}});
 if(!hf)return evadeEnd(d);
 // CUT4b 盾でたたみかける：踏みこんで横から振りぬき → 沈みこんで下から突き上げ、敵を浮かせる
 S.servo();const QL=['q0','q0','q1','q2',...Array(6).fill('q3'),'q4','q5','q6','q7','q8','e0','e0','e1','e2',...Array(7).fill('e3'),'e4','e5','e6','e7','e7','e7'],Qh=4,Eh=QL.indexOf('e3'),QC=[pt('i_q3','sh',14-NP*1.2),pt('i_e3','sh',34-NP*1.2)];
 await cut(QL.length/24,e=>{const F=e*24,i=Math.min(QL.length-1,F|0),n='i_'+QL[i],s1=F>=Qh&&F<Qh+5,s2=F>=Eh&&F<Eh+6,stop=s1||s2,a1=Math.max(0,F-Qh-5),a2=Math.max(0,F-Eh-6),in_=slow(cl(F/4)),st2=slow(cl((F-Qh-9)/4)),dx=14-NP*1.2-90*(1-in_)+20*st2;
  wr(()=>bg(6.2+.8*in_+.7*st2,F<Qh?.8:0,4),['tilt',-4,1.14],['big',1.36,VB]);if(F<Qh)speed(.5,i);
  const kb=slow(cl(a1/5)),up=a2>0?1-(1-cl(a2/9))**2:0;wtilt(4,()=>{const ox=-NP+232+(F<Qh?20*(1-in_):0)+(stop?rnd(-8,8):0)+34*kb*(1-.6*st2)+46*up,en=yn(F<Qh?2:s1?1:F<Eh?(a1<5?2:3):s2?1:2);shade([[415+ox,905,150*(1-up*.4),24]],.5*(1-up*.6));EF(d,en,ox,-56-210*up-(s2?12:0),s1?.05:s2?-.06:up?-.30*up:F<Eh?.09*Math.exp(-a1*.2):0);});
  shade([[270+dx,912,170,30],[520+dx,925,150,28]]);if(i&&!stop&&QL[i]!=QL[i-1])fig('i_'+QL[i-1],dx-8,0,1,.26);fig(n,dx,stop?rnd(-2,2):0);
  on('w1',2/24,()=>{S.swing();S.step();dust(300+dx,10);});on('w2',(Eh-2)/24,()=>{S.swing();S.servo();});on('st',(Qh+11)/24,()=>{S.stomp();dust(520+dx,12);rocks(500+dx,932,5,.5);});
  [[Qh,.32,1],[Eh,.40,1.25]].forEach(([h,p,k],j)=>on('h'+j,h/24,()=>{const[X,Y]=QC[j];S.hit();S.slam();S.stomp();S.boom(.9+.3*j);cur.h=cur.fl=cur.e;cur.k=k;cur.p=[X+38,Y-(j?20:0)];const[x,y]=cur.p;P('ring',x,y,.4,0,0,{r:520*k,c:'w'});P('ring',x,y,.55,0,0,{r:320*k,c:'o'});P('glow',x,y,.10,0,0,{r:320*k,c:'w'});D2.spray(x,y,60*k,j?-1.1:0,.9,1.1);D2.bits(x,y,8);drain(p);}));
  if(up>0&&(cur.z=(cur.z||0)+cur.dt)>.03){cur.z=0;P('smoke',QC[1][0]+90+rnd(-40,60),700-200*up,rnd(.4,.8),rnd(-60,120),rnd(30,160),{r:rnd(30,60),c:1,a:.5});}
  fxr=stop?.12:1;fxdraw();if(stop&&cur.p){const v=e-cur.fl;star(...cur.p,v<.06?330*cur.k:120,1,10+30*cur.k);if(v<.055)gray(1);}},{v:e=>{const h=cur.h!=null?Math.exp(-Math.max(0,e-cur.h-.12)*7):0;return[1.03+.07*h,520,500-40*cl((e*24-Eh-6)/6),(cur.h!=null?28*(cur.k||1)*h:4),cur.fl!=null&&e-cur.fl<.034?.7:e*24>QL.length-1.3?.5:0];}});
 // CUT4c 正面：盾ごと、画面へ体当たり
 const HF_=hor(9.5,3.4,12,6.3)-HY;S.boost();S.servo();await cut(.52,e=>{const F=e*24,k=F<4?0:Math.min(4,1+(F-4)*.8|0),n='i_c'+k,q=cl((F-3)/9),z=.92+.10*cl(F/4)+1.9*q**2.6,[sx,sy]=pt(n,'sh');wr(()=>bg(a.cx-17,0,0),['tilt',4,1.16],['big',1.6+.5*q,HF_]);mul('#c9b8a6');radial(.35+.65*q,e*30|0,400,440);
  g.save();g.translate(sx+(400-sx)*q,sy+(480-sy)*q);g.scale(z,z);g.translate(-sx,-sy);if(k&&F>4)fig('i_c'+(k-1),0,6,.97,.25);fig(n,rnd(-2,2)*q,rnd(-2,2)*q);if(F<10)eieye(n,.8*(1-cl((F-6)/4)),0,1,0,110);if(F>2&&F<8){const u=(F-2)/6;star(sx-90+180*u,sy-100+180*u,130*Math.sin(u*3.14),.95,20);}g.restore();on('st',4/24,()=>{S.stomp();S.swing();cur.h=cur.e;noise(.4,200,1500,.6,'bandpass');});fxdraw();},{cine:1,v:e=>[1,400,500,(cur.h!=null?16*Math.exp(-(e-cur.h)*9):0)+8*cl(e/.5),cl((e-.44)/.07)]});
 // CUT4d まともに受けた敵が、吹き飛んで地面をすべる
 await cut(.86,e=>{const T_=.13,st=e<T_,t=Math.max(0,e-T_),q=slow(cl(t/.55)),X=390,Y=470+cy*.8,ex=-60+(st?rnd(-10,10):130*q),ey=st?-90:-90+90*cl(t/.26)**2;bg(d.cx+(st?0:t*(5-3.2*q)),st?0:1.4*(1-q),3);if(!st&&q<.9)speed(.6*(1-q),e*30|0);shade([[400+ex,925,190,28]],.5);D2.foe(d,yn(st?1:t<.30?2:3),ex,ey,st?.12:.20*(1-q),1);
  on('h',0,()=>{cur.h=cur.e;S.hit();S.hit();S.slam();S.boom(1.3);P('ring',X,Y,.45,0,0,{r:760,c:'w'});P('ring',X,Y,.6,0,0,{r:460,c:'o'});D2.spray(X,Y,110,0,1.4,1.2);D2.bits(X,Y,14);drain(.52);});on('ld',T_+.26,()=>{S.stomp();S.boom(.6);cur.h=cur.e-.05;dust(400+ex,18);rocks(400+ex,932,9,.8);S.grind();});
  if(t>.26&&t<.62&&(cur.z=(cur.z||0)+cur.dt)>.02){cur.z=0;for(const x of[340,470])P('smoke',x+ex+rnd(-30,30),936,rnd(.5,.9),-rnd(100,700)*(1-q)-40,-rnd(30,220),{r:rnd(34,74),dr:2.4,sq:.7,c:1,a:.75});P('spark',360+ex,936,.3,-rnd(200,900),-rnd(60,420),{g:1200,w:2});}
  fxr=st?.15:1;fxdraw();if(st){star(X,Y,e<.06?440:150,1,8);if(e<.055)gray(1);}},{v:e=>[1.06+.05*Math.exp(-e*5),400,500,cur.h!=null?34*Math.exp(-(e-cur.h)*6):2,e<.034?.8:e>.83?.4:0]});
 // CUT5 斧槍を寝かせて引き、体ごと回って、横なぎを二度
 const NU=12,UT=[...Array(48*3)].map((_,i)=>'i_tU'+String(i%48).padStart(2,0)),VU=EV_(13.5,2.4,19.2,6.6,1.12),X2=640-NP,Y2=545+cy*.6,SQ=[];
 {const add_=(n,t)=>SQ.push([n,t]);for(let i=0;i<6;i++)add_('i_w'+i,i<2?1:1.2);SQ[5][1]=5;for(const i of[1,2,3,4])add_('i_u'+String(i).padStart(2,0),i==1?1.2:.9);add_('H1',0);for(const i of[5,6,7,8,9,10,11,0,1,2])add_('i_u'+String(i).padStart(2,0),.85);add_('i_j00',.8);add_('H2',0);for(const i of[1,2,3,4,5,6])add_('i_j0'+i,i<3?.9:1.5);add_('i_j06',10);}
 const Q=[];let q_=0,H1=0,H2=0;for(const[n,t]of SQ){if(n=='H1'){H1=q_;continue;}if(n=='H2'){H2=q_+.5;continue;}Q.push([q_,n]);q_+=t;}
 const SU=5,SV=7,at_=f=>{let i=0;while(i<Q.length-1&&Q[i+1][0]<=f)i++;return i;},ROT=n=>{const m=/^i_u(\d+)/.exec(n);return m?+m[1]*4:/^i_j/.test(n)?12+4*Math.min(2,+n.slice(3)):0;};S.servo();
 await cut((q_+SU+SV)/24,e=>{let f=e*24,stop=0;if(f>=H1&&f<H1+SU){f=H1;stop=1;}else if(f>=H1+SU)f-=SU;if(f>=H2&&f<H2+SV&&e*24>=H2+SU){if(e*24<H2+SU+SV){f=H2;stop=2;}}if(e*24>=H2+SU+SV)f=e*24-SU-SV;
  const i=at_(f),n=Q[i][1],a1=Math.max(0,f-H1),a2=Math.max(0,f-H2),in_=slow(cl(f/6)),dx=-78-NP-50*(1-in_)+22*slow(cl((f-10)/18)),hit2=e*24>=H2+SU,fl=hit2&&!stop?slow(cl(a2/12)):0;
  wr(()=>bg(5+.5*in_+(hit2&&!stop?.10*a2:0),hit2&&!stop?1.2*(1-cl(a2/10)):0,4),['tilt',3,1.12],['big',1.34,VU]);if(f>10&&f<H2+4)speed(.45,i);
  const foe=()=>wtilt(-3,()=>{const ox=-NP+216+(stop?rnd(-9,9):0)+(f>=H1?26*slow(cl(a1/6)):0)+(hit2&&!stop?a2*62:0),up=fl?150*Math.sin(cl(a2/13)*Math.PI*.8):0,en=f<H1?yn(3):stop?yn(1):hit2?yn(2):yn(a1<4?1:2);shade([[415+ox,905,150,24]],.5*(1-up/300));EF(d,en,ox,-50-up,hit2&&!stop?.07*a2:f>=H1?.10*Math.exp(-a1*.2):0);});
  // 刃が相手より手前を通るので、相手を先に描く。光の道すじは、奥を通る間は機体の後ろ、手前を通る間は前
  foe();shade([[270+dx,912,190,32],[520+dx,925,150,28]]);const rot=/^i_[uj]/.test(n),R=ROT(n)+(rot&&i<Q.length-1?4*cl((f-Q[i][0])/(Q[i+1][0]-Q[i][0]))*(/^i_j0[2-6]/.test(n)?0:1):0),near=R%48<24,tr_=()=>{if(!rot)return;const fa=hit2&&!stop?(1-cl(a2/5)):1,u=48+R%48;if(fa>0){g.save();g.translate(dx,0);trail(UT,u,Math.min(15,f-10>0?(f-10)*4:0),fa*.9,EC);g.restore();}};
  if(!near)tr_();if(rot&&!stop&&f<H2+2)fig(Q[i-1][1],dx,0,1,.28);fig(n,dx,stop?rnd(-2,2):0);if(near)tr_();
  on('gd',4/24,()=>{S.stomp();cur.h=cur.e;dust(300+dx,12);});on('sh',7/24,S.shing);if(f>6&&f<11){const[x,y]=pt(n,'bl',dx);star(x,y,110*Math.sin(cl((f-6)/5)*3.14),.95,20);}
  on('sw',(Q[6][0])/24,()=>{S.swing();noise(.4,260,1700,.65,'bandpass');});on('sw2',(H1+SU+4)/24,()=>{S.swing();noise(.45,300,2100,.7,'bandpass');S.boost();});if(rot&&f<H2&&(cur.z=(cur.z||0)+cur.dt)>.03){cur.z=0;P('smoke',400+dx+rnd(-140,140),930,rnd(.5,.9),rnd(-500,500),-rnd(20,160),{r:rnd(36,80),dr:2.2,sq:.6,c:1,a:.6});}
  on('h1',H1/24,()=>{S.hit();S.slam();S.boom(.8);cur.h=cur.fl=cur.e;P('ring',X2,Y2,.42,0,0,{r:480,c:'w'});gash(X2,Y2,130,.12,.6);D2.spray(X2,Y2,40,.1,.7,1);D2.bits(X2,Y2,8);drain(.64);});
  on('h2',(H2+SU)/24,()=>{S.hit();S.hit();S.slam();S.boom(1.3);cur.h=cur.fl=cur.e;cur.b0=1;P('ring',X2+20,Y2,.45,0,0,{r:700,c:'w'});P('ring',X2+20,Y2,.6,0,0,{r:440,c:'o'});P('glow',X2+20,Y2,.12,0,0,{r:380,c:'w'});gash(X2+20,Y2,190,.10,.8);D2.spray(X2+20,Y2,90,0,.5,1.3);D2.bits(X2+20,Y2,14);drain(.84);});
  on('go',(H2+SU+SV+1)/24,()=>{S.zipp();S.boom(.8);for(let j=0;j<18;j++)P('smoke',X2+rnd(-60,160),925,rnd(.6,1.2),rnd(100,1100),-rnd(40,420),{r:rnd(44,100),dr:2.3,c:1,a:.8});});on('ld',(H2+SU+SV+13)/24,()=>{S.stomp();S.boom(1.2);cur.h=cur.e;});
  fxr=stop?.12:1;fxdraw();if(stop){star(X2+(stop==2?20:0),Y2,cur.fl!=null&&e-cur.fl<.06?(stop==2?460:320):120,1,8);if(cur.fl!=null&&e-cur.fl<.06)gray(1);}},
  {v:e=>{const F=e*24,h=cur.h!=null?Math.exp(-(e-cur.h)*(cur.b0?6:8)):0,z2=F>=H2+SU?.12*Math.exp(-Math.max(0,F-H2-SU-SV)*.12):0;return[1.02+z2+.05*h,500+40*cl((F-H1)/6),500,(cur.b0?34:22)*h+2,cur.fl!=null&&e-cur.fl<.034?.7:F>q_+SU+SV-2?.5:0];}});
 // CUT6 盾を立て直し、斧槍をどんと突き立てる
 talk(a,'一歩も、通さん！');S.servo();
 await cut(1.15,e=>{const f=e*24,k=f<4?0:Math.min(8,(f-4)*.9|0),n='i_v'+k,dx=wide?-70:-20,dy=wide?60:20;wr(()=>bg(a.cx-20,0,0),['tilt',-3,1.12],['big',1.5,HH]);shade([[330+dx,925+dy,230,36]],.6);if(k>2&&k<8&&f<14)fig('i_v'+(k-1),dx,dy,1,.26);fig(n,dx,dy);
  on('g',(4+6/.9)/24,()=>{S.stomp();S.slam();S.ping();S.boom(.9);cur.h=cur.e;for(const s of[-1,1])for(let j=0;j<14;j++)P('smoke',330+dx+s*rnd(20,120),935+dy,rnd(.7,1.3),s*rnd(200,1200),-rnd(20,320),{r:rnd(50,120),dr:2.4,sq:.7,c:1,a:.85});rocks(330+dx,935+dy,16,.9);P('ring',330+dx,930+dy,.5,0,0,{r:820,sq:.2,c:'w'});});
  on('ey',.62,S.eye);if(e>.60)eieye(n,Math.min(1,(e-.60)/.1)*(1-cl((e-.95)/.2)*.5),dx,1,dy,150);fxdraw();},{cine:1,v:e=>[1.02+.07*slow(cl(e/1.1)),430,430,cur.h!=null?24*Math.exp(-(e-cur.h)*8):0,e>1.11?.5:e<.04?.5:0]});talk();
 await stagger(d,drain.left(),3,0,B.dmg,3);}
