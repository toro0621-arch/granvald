// ---- カラドリウスの必殺技：盾の体当たり → 抜刀 → 三連斬り → 突き刺し → 引き抜き → 敵を飛び越えて、背後で爆発 ----
const N2=(p,a,b)=>[...Array(b-a+1)].map((_,i)=>p+String(a+i).padStart(2,0));
const AB=XS(['z03',5],['z04',3],['c00',2],['c02',2],['c04',2],['c06',2],['c08',2],['c10',1],['c11',1],['c12',2],['c13',1],['c15',1],['c17',1],['c19',2],['c22',11]);      // 当たった瞬間から
const XT=N2('c_x',0,26),AH=[4,12,22],AS=3;      // 三連斬りの当たるコマと、止めるコマ数
const FT=dx=>[[258+dx,922,120,20],[640+dx,940,130,22]];      // 右足・左足の真下の影
async function assault(a,d,B){const hf=!!B.hit,H7=hor(17,2.8,15.4,6.33)-HY,h0=d.hp,cy=d.cy||0;await cutin(a,'ファルケンシュトース');talk(a,a.ln.melee);S.servo();a.Q='c_';a.idle='c_talk';
 let spent=0;const drain=p=>{const v=Math.min(h0-1,Math.round(B.dmg*p));if(v>spent){d.hp=h0-v;spent=v;hp();}};
 const hitfx=(X,Y,n,dir=Math.PI)=>{for(let j=0;j<n;j++){const t=dir+gs()*.55,v=rnd(400,2300);P('spark',X,Y+rnd(-20,20),rnd(.2,.7),Math.cos(t)*v*pick([1,1,1,-.5]),Math.sin(t)*v-90,{g:900,dr:1.4,w:pick([2,3,4,6]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}P('ring',X,Y,.36,0,0,{r:360,c:'w'});P('glow',X,Y,.3,0,0,{r:420,c:'w'});};
 const plates=(X,Y,n)=>{for(let j=0;j<n;j++)P('deb',X,Y,rnd(.7,1.2),-rnd(-300,620),-rnd(160,800),{g:1700,r:rnd(7,20),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960)});};
 // CUT 1 背中に白い光がふくらみ、盾を前に出して一気に飛び出す
 const T1=17;
 await cut(27/24,e=>{const F=e*24,ig=cl((F-9)/7),t=Math.max(0,(F-T1)/24),q=cl(t/.24),n=t>0?'c_z0'+((F|0)%3):'c_ntalk',z=wide?.88:.92,dx=60*(1-q)-(900+WX*1.6)*q**1.6,dy=t>0?-14:0;
   wr(()=>bg(a.cx+6-t*3,t>0?.6:0),['big',1.28,H7]);if(q<1)shade([[400+dx,930,200,30]],.5);
   on('c',7/24,()=>S.charge());on('go',T1/24,()=>{S.boost();S.boom(.8);S.stomp();cur.h=cur.e;for(let j=0;j<30;j++)P('smoke',480+rnd(-60,80),930,rnd(.6,1.2),rnd(100,1500),-rnd(10,300),{r:rnd(60,150),dr:2.6,sq:.65,c:1,a:.8});rocks(450,935,12,.7);P('ring',450,930,.4,0,0,{r:430,sq:.2,c:'w'});});
   const[jx,jy]=[470+dx,430];if(ig>0){const w=ig*(1-cl((t-.12)/.22)),L=(240+760*cl(t/.1))*(1+.1*Math.random());add(()=>{spr(GL.w,jx+L*.5,jy+20,L*.9+90,(110+170*ig)*w+4,w);spr(GL.o,jx+L*.6,jy+30,L*1.2,(170+200*ig)*w+4,w*.7);});if(t>0)for(let j=0;j<7;j++){const r=sr(j+3),y=jy-90+r()*320,ln=(500+900*r())*q;spin(jx+80+ln*.5,y,ln,7+9*r(),(1-cl((t-.14)/.24))*.8,0,'w');}}
   if(q>0&&q<1)for(const k of[3,2,1])fig(n,dx+80*k*q,dy,z,.16);if(q<1)fig(n,dx,dy,z);fxdraw();},
  {yw:120,v:e=>{const F=e*24;return[1.02+.07*slow(cl((F-3)/12))-.06*cl((F-T1)/3),420,520,cur.h!=null?24*Math.exp(-(e-cur.h)*7):cl((F-9)/8)*2.5,F>=T1&&F<T1+1?.55:F>25?.4:0];}});
 // CUT 2 敵側：静けさ → 盾ごとぶつかって弾き飛ばす → そのまま滑りながら、盾の裏から剣を抜いて後ろに構える
 const bh=11,xE=-70;S.fly();
 if(!hf){await cut(8/24,e=>{bg(d.cx,0,3);shade([[400+xE,925,180,28]],.5);fig(d.idle,xE,0,.94);const x=1500+WX-e*3*(1100+WX);fig('c_z01',x-400,-10);flame('c_z01',x-400,-10,1,2,-.1,40,0);},{yw:120,v:e=>[1,400,500,3]});talk();return evade(d,0);}
 await cut((bh+AB.length)/24,e=>{const F=e*24,f=F|0,i=f-bh,stop=i>=0&&i<4,af=Math.max(0,F-bh-4),fly=F<bh?(bh-F)/3:0,dx=F<bh?395+fly*(560+WX*.8):395-300*slow(cl(af/16)),n=F<bh?'c_z0'+f%3:'c_'+AB[Math.min(AB.length-1,i)],X=400+xE+70,Y=440+cy*.7;
   wr(()=>bg(26-(F<bh?0:2.2*slow(cl(af/9))+af*.10),af>0&&af<9?.9:af?.12:0,2),['big',1.28,H7]);if(af>0&&af<9)speed(.7*(1-af/9),f);
   const ex=xE+(stop?rnd(-7,7):0)-(1500+WX)*cl(af/13)**1.15,en=F<bh?d.idle:d.Q+'y'+String(stop?0:Math.min(3,af/3|0)).padStart(2,0);if(af<13){shade([[400+ex,925,180,28]],.5);fig(en,ex,-60*Math.sin(cl(af/13)*2),.94);}
   if(fly<2.5){shade(FT(dx),.6);fxpart(true);flame(n,dx,F<bh?-10:0,1,F<bh+4?2.0:Math.max(0,1.1-af*.10),-.1,30,0);if(F<bh)for(const k of[3,2,1])fig(n,dx+70*k,-10,1,.15);else if(af>0&&af<7)for(const k of[2,1])fig(n,dx+34*k*(1-af/7),0,1,.15);fig(n,dx,F<bh?-10:0);}else fxpart(true);
   on('hit',bh/24,()=>{S.stomp();S.hit();S.boom(.9);cur.h=cur.e;hitfx(X,Y,90);plates(X,Y,8);drain(.18);});
   if(af>0&&af<15&&(cur.a=(cur.a||0)+cur.dt)>.03){cur.a=0;P('smoke',330+dx+rnd(-60,260),938,rnd(.5,1),rnd(100,700),-rnd(20,190),{r:rnd(40,95),dr:2.4,sq:.6,c:1,a:.7});P('spark',300+dx,936,.3,rnd(200,800),-rnd(60,420),{g:1200,w:2});}
   on('gr',(bh+13)/24,()=>S.cock());on('dr',(bh+20)/24,()=>{S.zipp();S.swing();});on('rd',(bh+27)/24,()=>S.swing());
   if(i>=17&&i<22){const[x,y]=pt(n,'tip',dx);star(x,y,120*(1-Math.abs(i-19)/4),1,20);}if(i>=27&&i<34){const q=1-Math.abs(F-bh-30)/4,[x,y]=pt(n,'tip',dx);if(q>0)star(x,y,130*q,q,10);}
   fxr=stop?.12:1;fxpart(false);if(stop){star(X,Y,340,1,4);if(i<2)gray(1);}},
  {yw:120,v:e=>{const t=e-bh/24;return[1.02+(t>=0?.10*Math.exp(-t*4):0)+.05*slow(cl((t-.7)/.5)),400,520,t<0?3:28*Math.exp(-Math.max(0,t-.16)*6),t>=0&&t<.042?.85:0];}});talk();
 // CUT 3 踏みこんで三連斬り：斬り上げ → 斬り下ろし → 横なぎ。敵を画面の外へ弾き、剣を引いて切っ先を向ける
 const LD=7,SW=27+AS*3,WT=20,dxC=225,cE=pt(d.idle,'chest',0,.94)[0],XE=205-cE;S.boost();
 const fx_=F=>{let k=F-LD;if(k<0)return[0,-1];let hit=-1;for(let j=0;j<3;j++){if(k>=AH[j]){hit=j;const o=k-AH[j];k=o<AS?AH[j]:k-AS;if(o<AS)return[AH[j],j,1];}}return[Math.min(26.99,k),hit];};
 await cut((LD+SW+WT)/24,e=>{const F=e*24,f=F|0,[k,hit,stop]=fx_(F),W=Math.max(0,F-LD-SW),q=slow(cl((W-3)/12)),n=W>0?'c_e'+(W<4?'00':W<5.5?'02':W<7?'04':W<8.5?'06':'08'):'c_'+'x'+String(k|0).padStart(2,0),in_=slow(cl(F/LD)),dx=dxC+90*(1-in_)-[0,10,34,60][hit+1]-26*q+(stop?rnd(-2,2):0),out=cl((F-LD-SW+4)/9)**1.4,HX=XE+[0,-8,-30,-54][hit+1];
   wr(()=>bg(25-F*.16-W*.10,F<LD?.7:.16,2),['big',1.28,H7]);if(F<LD+2)speed(.5,f);
   if(out<1){const ex=HX-(700+WX)*(1-in_)-(900+WX)*out+(stop?rnd(-7,7):0),en=hit<0?d.Q+'y03':d.Q+'y0'+(stop?0:[1,2,1][hit]+(hit==2&&out>0?1:0));shade([[415+ex,925,175,26]],.5);fig(en,ex,0,.94);}
   shade(FT(dx),.6);fxpart(true);const jt=F<LD+3?1.6:stop?.5:W>0?.5+1.6*q:.45;flame(n,dx,0,1,jt*(.85+.15*Math.sin(e*60)),-.08,30,0);if(!W&&k>1&&!stop)for(const j of[2,1])fig(XT[Math.max(0,(k|0)-j)],dx+10*j,0,1,.16);fig(n,dx);
   if(!W&&k>1.2){const s_=k<9?[2,8]:k<16?[9.5,14.5]:[19,25],u=Math.min(k,s_[1]),fa=1-cl((k-AH[k<9?0:k<16?1:2]-1)/2.4);if(k>s_[0]&&fa>0){g.save();g.translate(dx,0);trail(XT,u,Math.min(u-s_[0]+.6,3)*(.25+.75*fa),fa**1.4,NVC);g.restore();}}
   for(let j=0;j<3;j++)on('s'+j,(LD+AH[j]+AS*j-2)/24,()=>S.swing()),on('h'+j,(LD+AH[j]+AS*j)/24,()=>{const Y=[470,450,440][j]+cy*.7,X=cE+XE+20;cur.p=[X,Y];cur.h=cur.e;S.hit();S.ping();if(j==2)S.boom(.6);hitfx(X,Y,60+j*20,[-2.2,2.4,Math.PI][j]);plates(X,Y,5);drain(.18+.12*(j+1));});
   if(hit>=0&&W<1){const o=k-AH[hit],qa=stop?1:1-cl(o/4.5),[X,Y]=cur.p||[0,0],r=[-1.25,1.05,-.04][hit];if(qa>0){g.save();g.translate(X,Y);g.rotate(r);add(()=>spr(GL.y,0,0,330,46*qa+4,qa));g.globalAlpha=qa;g.fillStyle='#fffdf0';g.beginPath();g.moveTo(-290,0);g.lineTo(0,11*qa+1);g.lineTo(290,0);g.lineTo(0,-11*qa-1);g.fill();g.restore();g.globalAlpha=1;}}
   if(W>0){on('w',(LD+SW+5)/24,()=>{S.servo();S.charge();});const[jx,jy]=pt(n,'jet',dx);add(()=>spr(GL.w,jx+110*q,jy+10,(150+140*q)*(1+.08*Math.random()),70*q+4,.9*q));if((cur.a=(cur.a||0)+cur.dt)>.05){cur.a=0;P('smoke',520+dx+rnd(-60,90),934,.6,rnd(200,700),-rnd(20,120),{r:rnd(40,80),sq:.6,c:1,a:.55*q});}if(W>10&&W<18){const u=1-Math.abs(W-14)/4,[x,y]=pt(n,'head',dx);star(x-6,y,85*u+8,u*.9,-10);}}
   fxr=stop?.15:1;fxpart(false);if(stop&&cur.p)star(...cur.p,230,1,F*7);},
  {yw:120,v:e=>{const F=e*24,W=F-LD-SW,h=cur.h!=null?Math.exp(-(e-cur.h)*9):0;return[1.02+.05*h+.07*slow(cl(W/17))+.02*cl(F/40),400,510,20*h+(W>0?2.5*cl(W/12):0),h>.75&&e-cur.h<.03?.35:W>18.5?.6:0];}});
 // CUT 4 寄り：画面の外から飛びこんで、深く突き刺す。火花を散らして押しこむ
 const Z=wide?1.42:1.22,IN=6,GR=26,[bx0]=pt('c_e20','base'),[tx0,ty0]=pt('c_e20','tip'),eX=wide?-60:-95,EN=pt(d.idle,'chest',0,.94)[0]+eX+(d.k=='zekt'?62:84),dP=EN+18-bx0;S.boost();
 await cut((IN+GR)/24,e=>{const F=e*24,f=F|0,t=F-IN,on_=t>=0,p=cl(t/GR),dx=on_?dP+rnd(-2,2):dP+(IN-F)/2.2*(420+WX*.6),n=F<IN-2?'c_e16':F<IN?'c_e17':'c_e'+(20+(f>>1)%4),ex=eX+(on_?rnd(-3,3)*(1+p):0),Y=ty0+5;
   wr(()=>bg(25.5-(on_?0:0)-F*.10,on_?.28:.8,2),['big',1.5,H7]);if(!on_)speed(.8,f);else speed(.16+.2*p,f>>1);
   const en=on_?d.Q+'y0'+[1,2,1,2][(f>>2)%4]:d.idle;shade([[415+ex,925,175,26]],.5);shade(FT(dx),.6);
   // 剣は敵の後ろへ抜ける：機体 → 敵 → 刺さった所より手前だけ機体を重ねる
   flame(n,dx,0,1,on_?1.5+.5*Math.sin(e*50):2.2,-.08,30,0);if(!on_)for(const k of[3,2,1])fig(n,dx+80*k,0,1,.16);fig(n,dx);fig(en,ex,0,.94);if(on_){g.save();g.beginPath();g.rect(EN,-400,3000,1900);g.clip();fig(n,dx);g.restore();}else fig(n,dx);
   if(on_){on('hit',IN/24,()=>{S.hit();S.hit();S.boom(1);S.stomp();cur.h=cur.e;hitfx(EN,Y,120,0);plates(EN,Y,10);});
     if((cur.a=(cur.a||0)+cur.dt)>.03){cur.a=0;for(let m=0;m<9;m++){const w=pick([-.35,.35,.1])+gs()*.45,v=rnd(400,1900);P('spark',EN,Y,rnd(.15,.5),Math.cos(w)*v,Math.sin(w)*v-60,{g:900,w:pick([2,3,4]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}const w=Math.PI+gs()*.3,v=rnd(400,1500);P('spark',tx0+dP+60,Y,.3,Math.cos(w)*v,Math.sin(w)*v,{g:700,w:3});if(Math.random()<.4)P('smoke',EN,Y,.6,rnd(60,240),-rnd(60,220),{r:rnd(26,54),c:2,a:.5});P('smoke',300+dx+rnd(0,260),938,.6,rnd(200,700),-rnd(20,140),{r:rnd(36,80),sq:.6,c:1,a:.6});}
     for(let j=0;j<4;j++)on('g'+j,(IN+3+j*6)/24,()=>{S.grind();S.tat();P('boom',EN+rnd(-90,10),Y+rnd(-70,70),rnd(.35,.6),0,-60,{r:rnd(40,70)});drain(.54+.07*(j+1));});
     glow(EN,Y,(150+130*p)*(1+.15*Math.random()),'y',.8,110+70*p);glow(EN,Y,90+60*p,'w',.9);if(t<5)star(EN,Y,360*(1-t/6),1,6);}
   fxr=on_&&t<4?.2:1;fxdraw();if(on_&&t<2)gray(1);},
  {yw:wide?95:110,v:e=>{const t=e-IN/24;return[Z+(t>=0?.05*slow(cl(t/1))+.10*Math.exp(-t*7):0),wide?330:300,480,t<0?6:7+4*cl(t)+26*Math.exp(-t*7),t>=0&&t<.042?.9:0];}});
 // CUT 5 引き抜いて離れる → 残心 → 噴射して、敵の頭の上を飛び越える
 const YK=7,HO=17,J1=30;
 await cut(47/24,e=>{const F=e*24,f=F|0,q=1-(1-cl(F/YK))**2.4,ju=cl((F-J1)/9),n='c_'+(F<2?'e32':F<4?'e34':F<YK?'e37':F<HO+3?'e40':F<J1-6?'h03':F<J1-3?'h06':F<J1?'h09':F<J1+1?'h10':F<J1+2?'h11':'h13'),dx=dP+20+((wide?350:215)-dP-20)*q-(1250+WX*1.2)*ju**1.25,dy=-560*ju**1.05-(ju>0?20:0),ex=XE-10-(wide?70:65)*q,X=cE+ex+30,Y=470+cy*.7,on_=ju<1;
   wr(()=>bg(25-q*1.2,F<YK?.8:0,2),['big',1.28,H7]);if(F<YK)speed(.6*(1-F/YK),f);
   shade([[415+ex,925,175,26]],.5);if(on_)shade(ju>0?[[420+dx,936,200*(1-ju*.4),26]]:FT(dx),.6*(1-ju*.6));fig(d.Q+'y0'+(F<4?2:F<9?3:F<30?3:2),ex+(F>9?rnd(-2,2):0),0,.94);
   on('y',0,()=>{S.zipp();S.swing();S.boom(.5);cur.h=0;hitfx(X,Y,80,0);plates(X,Y,8);});on('st',YK/24,()=>S.stomp());on('ch',(J1-7)/24,()=>S.charge());on('j',J1/24,()=>{S.boost();S.boom(.8);cur.j=cur.e;for(let j=0;j<26;j++)P('smoke',440+230+rnd(-90,90),934,rnd(.6,1.1),rnd(-300,1000),-rnd(20,300),{r:rnd(50,120),dr:2.4,sq:.65,c:1,a:.8});P('ring',640,932,.4,0,0,{r:420,sq:.2,c:'w'});});
   if((cur.a=(cur.a||0)+cur.dt)>.05){cur.a=0;for(let m=0;m<4;m++)P('spark',X,Y,rnd(.2,.5),rnd(-100,700),-rnd(-60,420),{g:1100,w:pick([2,3])});P('smoke',X,Y,rnd(.6,1),rnd(-30,90),-rnd(90,220),{r:rnd(26,54),c:2,a:.55});if(F<YK)P('smoke',430+dx,936,.6,rnd(-300,200),-rnd(20,150),{r:rnd(40,80),sq:.6,c:1,a:.7});}
   if(on_){const jt=F>=J1?2.6:F>J1-7?cl((F-J1+7)/7)*1.1:0;if(F>J1-7&&F<J1+4){const[jx,jy]=pt(n,'jet',dx);add(()=>spr(GL.w,jx+90,jy+dy+30,210,150,.9*cl((F-J1+7)/6)));}flame(n,dx,dy,1,jt,F>=J1?.45:.1,30,0);if(F<YK)for(const k of[2,1])fig(n,dx-60*k*(1-q),dy,1,.18);if(ju>0)for(const k of[3,2,1])fig(n,dx+66*k,dy+34*k,1,.16);fig(n,dx,dy);if(F>=10&&F<17){const u=1-Math.abs(F-13.5)/3.5,[x,y]=pt(n,'tip',dx);star(x,y,120*u,u,15);}}
   const gl=.35+.5*cl((F-34)/12)+.12*Math.sin(e*38);glow(X,Y,110+170*cl((F-34)/12),'o',gl);glow(X,Y,60+90*cl((F-34)/12),'w',gl);fxdraw();},
  {yw:120,v:e=>{const F=e*24;return[1.03+.05*Math.exp(-e*6)+.05*cl((F-38)/9),F>38?400-70*cl((F-38)/9):400,500,20*Math.exp(-e*7)+(cur.j!=null?16*Math.exp(-(e-cur.j)*7):0),e<.04?.6:F>45.5?.6:0];}});
 // CUT 6 一拍おいて、大爆発
 await stagger(d,Math.max(0,B.dmg-spent),3,0,B.dmg,3);}
