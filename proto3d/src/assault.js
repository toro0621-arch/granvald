// ---- カラドリウスの必殺技：盾の体当たり → 抜刀 → 三連斬り → 突き刺し → 引き抜き → 敵を飛び越えて、背後で爆発 ----
const N2=(p,a,b)=>[...Array(b-a+1)].map((_,i)=>p+String(a+i).padStart(2,0));
const AB=XS(['z03',5],['z04',3],['c00',2],['c02',2],['c04',2],['c06',2],['c08',2],['c10',1],['c11',1],['c12',2],['c13',1],['c15',1],['c17',1],['c19',2],['c22',11]);      // 当たった瞬間から
// 三連斬り（30コマ/秒）：1太刀ごとに足を出して踏みこみ、刃が敵の体に入ったコマで4コマ止める
const XT=N2('c_x',0,33),XL_=XS([0,1],[1,2],[2,2],[3,2],[4,1],[5,1],[6,5],[7,1],[8,1],[9,1],[10,3],[11,2],[12,1],[13,1],[14,1],[15,1],[16,5],[17,1],[18,1],[19,2],[20,2],[21,2],[22,1],[23,1],[24,1],[25,1],[26,1],[27,1],[28,5],[29,1],[30,1],[31,1],[32,2],[33,4]),AH=[6,16,28].map(k=>XL_.indexOf(k));
const FT=dx=>[[258+dx,922,120,20],[640+dx,940,130,22]];      // 右足・左足の真下の影
// バーニアをふかす：背中の噴射が地面に当たり、火の色に照らされた土けむりが後ろへふき上がる
function revup(n,dx,s,ig,pw=1){const[jx,jy]=pt(n,'jet',dx,s),k=(.4+1.7*ig)*pw,fl=.85+.3*Math.random(),gx=jx+190*pw*s;for(const[c,r,al]of[['o',430,.75],['y',250,.7],['w',130,.9]])add(()=>spr(GL[c],gx+90*ig,905,r*(.5+.7*ig)*fl*pw,r*.36*(.5+.6*ig)*pw,al*ig));flame(n,dx,0,s,k,.72,0,0);flame(n,dx,0,s,k*.75,.52,14,16);
 if((cur.rv=(cur.rv||0)+cur.dt)>.024){cur.rv=0;for(let m=0;m<1+2*ig;m++){P('smoke',gx+rnd(-90,140),945,rnd(.45,.95),rnd(250,1500)*(.4+ig),-rnd(40,520)*(.3+ig),{r:rnd(36,96)*(.6+.6*ig)*pw,dr:2,sq:.8,c:1,a:.75});}if(Math.random()<.7*ig)P('smoke',gx-rnd(80,300),950,rnd(.4,.8),-rnd(100,600),-rnd(10,120),{r:rnd(30,60)*pw,dr:2.2,sq:.6,c:1,a:.6});for(let m=0;m<3*ig;m++)P('spark',gx+rnd(-60,60),930,rnd(.2,.5),rnd(200,1500),-rnd(60,800),{g:900,w:pick([2,3]),c:pick(['#ffd98a','#fff2cf','#ffb45a'])});}}
// 正面から見たバーニア：体の後ろの両わきで噴射が光り、地面に当たった土けむりが左右へふき上がる
function revfront(n,dx,s,ig){const[jx,jy]=pt(n,'chest',dx,s);for(const q of[-1,1]){const f=.85+.3*Math.random();add(()=>{for(const[c,r,al]of[['o',330,.8],['y',200,.8],['w',110,1]])spr(GL[c],jx+q*150*s,jy+40,r*(.45+.65*ig)*f*s,r*(.45+.65*ig)*f*s,al*ig);spr(GL.o,jx+q*230*s,900,430*s*(.4+.7*ig)*f,140*s*(.5+.6*ig),.75*ig);spr(GL.y,jx+q*190*s,905,240*s*(.4+.7*ig)*f,80*s*(.5+.6*ig),.7*ig);});}
 if((cur.rv=(cur.rv||0)+cur.dt)>.024){cur.rv=0;for(const q of[-1,1]){for(let m=0;m<1+2*ig;m++)P('smoke',jx+q*rnd(120,300),950,rnd(.5,1),q*rnd(250,1400)*(.4+ig),-rnd(60,620)*(.3+ig),{r:rnd(40,100)*(.6+.6*ig),dr:2,sq:.85,c:1,a:.75});for(let m=0;m<2*ig;m++)P('spark',jx+q*rnd(130,240),920,rnd(.2,.5),q*rnd(200,1300),-rnd(60,800),{g:900,w:pick([2,3]),c:pick(['#ffd98a','#fff2cf','#ffb45a'])});}}}
// 投げ捨てた盾（c_O00〜21）：手をはなしたコマの場所・向き・大きさからそのまま飛びはじめる（1枚だけに見えるように、跳ばない）
function shieldfly(dx,mx,my,s,k){const n='c_O'+String(Math.min(21,k|0)).padStart(2,0),q=M.at[n],o=M.at.c_O00,z=1.25;if(!q)return;const cx=400*0+dx+(o[5]+o[3]/2)*z,cy=(o[6]+o[4]/2)*z;g.save();g.translate(cx+mx,cy+my);g.scale(s,s);g.translate(-cx,-cy);fig(n,dx);g.restore();}
// 爆発を背にした影絵：黒い影に、うしろからの光のふち
function rim(n,dx,z,hot,dy=0){for(const[c,k]of[['#ffb765','+'],['#0d0a0c','#']]){const m=n+k,q=M.at[n];if(!IM[m]?.width){const v=document.createElement('canvas');v.width=q[3];v.height=q[4];const x=v.getContext('2d');x.drawImage(IM[q[0]],q[1],q[2],q[3],q[4],0,0,q[3],q[4]);x.globalCompositeOperation='source-atop';x.globalAlpha=k=='#'?.86:1;x.fillStyle=c;x.fillRect(0,0,q[3],q[4]);IM[m]=v;M.at[m]=[m,0,0,q[3],q[4],q[5],q[6]];NOSH.push(m);if(NOSH.length>6){const o=NOSH.shift();IM[o].width=0;delete IM[o];}}}fig(n+'+',dx+5,dy-3,z,.9*hot);fig(n+'#',dx,dy,z);}
async function assault(a,d,B){const hf=!!B.hit,H7=hor(17,2.8,15.4,6.33)-HY,h0=d.hp,cy=d.cy||0;await cutin(a,'ファルケンシュトース');talk(a,a.ln.melee);S.servo();a.Q='c_';a.idle='c_talk';
 let spent=0;const drain=p=>{const v=Math.min(h0-1,Math.round(B.dmg*p));if(v>spent){d.hp=h0-v;spent=v;hp();}};
 const hitfx=(X,Y,n,dir=Math.PI)=>{for(let j=0;j<n;j++){const t=dir+gs()*.55,v=rnd(400,2300);P('spark',X,Y+rnd(-20,20),rnd(.2,.7),Math.cos(t)*v*pick([1,1,1,-.5]),Math.sin(t)*v-90,{g:900,dr:1.4,w:pick([2,3,4,6]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}P('ring',X,Y,.36,0,0,{r:360,c:'w'});P('glow',X,Y,.3,0,0,{r:420,c:'w'});};
 const plates=(X,Y,n)=>{for(let j=0;j<n;j++)P('deb',X,Y,rnd(.7,1.2),-rnd(-300,620),-rnd(160,800),{g:1700,r:rnd(7,20),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960)});};
 // CUT 1 背中に白い光がふくらみ、盾を前に出して一気に飛び出す
 const T1=29;
 await cut((T1+10)/24,e=>{const F=e*24,ig=cl((F-9)/14),t=Math.max(0,(F-T1)/24),q=cl(t/.24),n=t>0?'c_z0'+((F|0)%3):F<3?'c_ntalk':F<13?'c_a'+Math.min(5,(F-3)/1.7|0):'c_a'+(6+((F/2|0)%2)),tr=t>0?0:ig*2.6,z=wide?.88:.92,dx=60*(1-q)-(900+WX*1.6)*q**1.6,dy=t>0?-14:0;
   wr(()=>bg(a.cx+6-t*3,t>0?.6:0),['big',1.28,H7]);if(ig>0&&!t)mul(`rgb(${255-62*ig|0},${255-56*ig|0},${255-38*ig|0})`);if(q<1)shade([[400+dx,930,200,30]],.5);
   on('c',7/24,()=>S.charge());on('go',T1/24,()=>{S.boost();S.boom(.8);S.stomp();cur.h=cur.e;for(let j=0;j<30;j++)P('smoke',480+rnd(-60,80),930,rnd(.6,1.2),rnd(100,1500),-rnd(10,300),{r:rnd(60,150),dr:2.6,sq:.65,c:1,a:.8});rocks(450,935,12,.7);P('ring',450,930,.4,0,0,{r:430,sq:.2,c:'w'});});
   const[jx,jy]=[470+dx,430];if(ig>0&&!t)revup(n,dx+rnd(-tr,tr),z,ig);if(t>0){const w=ig*(1-cl((t-.12)/.22)),L=(240+760*cl(t/.1))*(1+.1*Math.random());add(()=>{spr(GL.w,jx+L*.5,jy+20,L*.9+90,(110+170*ig)*w+4,w);spr(GL.o,jx+L*.6,jy+30,L*1.2,(170+200*ig)*w+4,w*.7);});if(t>0)for(let j=0;j<7;j++){const r=sr(j+3),y=jy-90+r()*320,ln=(500+900*r())*q;spin(jx+80+ln*.5,y,ln,7+9*r(),(1-cl((t-.14)/.24))*.8,0,'w');}}
   if(q>0&&q<1)for(const k of[3,2,1])fig(n,dx+80*k*q,dy,z,.16);if(q<1)fig(n,dx+rnd(-tr,tr),dy+rnd(-tr,tr)*.5,z);on('ig',9/24,()=>{S.boost();noise((T1-9)/24+.1,110,900,.55,'lowpass');});fxdraw();},
  {yw:120,v:e=>{const F=e*24;return[1.02+.10*slow(cl((F-3)/24))-.09*cl((F-T1)/3),440,560,cur.h!=null?24*Math.exp(-(e-cur.h)*7):cl((F-9)/16)*8,F>=T1&&F<T1+1?.55:F>T1+8?.4:0];}});
 // CUT 1b 正面：盾を前に、噴射の光を背負ってこっちへ突っこんでくる
 S.fly();await frush(a,{N:['c_zf0','c_zf1','c_zf2','c_zf3'],T:.62,fps:18,H:hor(10,2.2,13.8,5.9)-HY,bx:a.cx+4,z0:.72,z1:2.3,fly:1,tilt:4,mul:'#c9d2e6',pre:(e,n,q)=>{const[x,y]=pt(n,'chest');for(const s of[-1,1]){const f=.85+.3*Math.random();glow(x+s*95,y-10,250*f,'c',.8);glow(x+s*95,y-10,130*f,'w',1);}shade([[400,950,200,24]],.45);},post:(e,n)=>{const[x,y]=pt(n,'head');glow(x,y,70,'y',.55);}});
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
 const LD=8,SW=XL_.length,WT=33,dxC=wide?215:225,cE=pt(d.idle,'chest',0,.94)[0],XE=205-cE,XA=[.98,-1.20,-.03];S.boost();      // XA＝刃が実際に走る向き（右下→左上、右上→左下、水平）
 await cut((LD+SW+WT)/30,e=>{const F=e*30,f=F|0,u_=cl(F-LD,0,SW-1)|0,k=XL_[u_],hit=u_>=AH[2]?2:u_>=AH[1]?1:u_>=AH[0]?0:-1,so=hit<0?99:F-LD-AH[hit],stop=so<4,W=Math.max(0,F-LD-SW),q=slow(cl((W-4)/15)),tu=Math.min(24,W*.88),n=W>0?'c_t'+String(tu<1?0:tu<2?0:tu>=23?24:tu|0).padStart(2,0):XT[k],in_=slow(cl(F/LD)),
   dx=dxC+90*(1-in_)-18*slow(cl((k-7)/6))-24*slow(cl((k-19)/6))-26*q+(stop?rnd(-1.5,1.5):0),out=cl((F-LD-AH[2]-4)/11)**1.3,push=[0,8,26,44][hit+1],lift=hit==0?-22*Math.sin(cl(so/14)*Math.PI):hit==1?8*Math.exp(-so/8):0,HX=XE-push;
   wr(()=>bg(25-F*.13-W*.08,F<LD?.7:.14,2),['big',1.28,H7]);if(F<LD+2)speed(.5,f);
   if(out<1){const ex=HX-(700+WX)*(1-in_)-(900+WX)*out+(stop?rnd(-6,6):0),en=hit<0?d.Q+'y03':stop?d.Q+['y01','y02','y01'][hit]:d.Q+(hit==0?(so<9?'y02':'y03'):hit==1?(so<9?'y03':'y04'):so<8?'y02':'y03');shade([[415+ex,925,175,26]],.5);fig(en,ex,lift,.94);}
   shade(FT(dx),.6);fxpart(true);const jt=F<LD+3?1.6:stop?.5:W>0?.45*Math.max(0,1-W/7):.45;flame(n,dx,0,1,jt*(.85+.15*Math.sin(e*60)),-.08,30,0);
   // 刃の光は、振っている間だけ刃のすぐ後ろに短くつく
   if(!W){const s_=k<11?[2,8]:k<22?[12,18]:[24,30];if(k>s_[0]&&k<=s_[1]){const fa=stop?Math.max(0,1-so/3):1;g.save();g.translate(dx,0);if(fa>0)trail(XT,k,Math.min(k-s_[0],2),fa,[[.66,'190,215,255',.28],[.86,'255,255,255',.85]]);g.restore();}}
   fig(n,dx);
   for(let j=0;j<3;j++)on('s'+j,(LD+AH[j]-3)/30,()=>S.swing()),on('h'+j,(LD+AH[j])/30,()=>{const X=cE+HX+[0,-6,0][j],Y=[430,545,505][j]+cy*.7;cur.p=[X,Y];cur.h=cur.e;S.hit();S.ping();if(j==2)S.boom(.6);
     const t0=[-2.17,1.93,Math.PI][j];for(let m=0;m<34+j*8;m++){const t=t0+gs()*.35,v=rnd(400,1900);P('spark',X+rnd(-20,20),Y+rnd(-20,20),rnd(.16,.5),Math.cos(t)*v,Math.sin(t)*v,{g:900,dr:1.4,w:pick([2,3,4]),c:pick(['#ffebbe','#ffc86e','#ffffff'])});}
     P('glow',X,Y,.12,0,0,{r:170,c:'w'});plates(X,Y,5);drain(.18+.12*(j+1));}),on('t'+j,(LD+[0,AH[0]+8,AH[1]+13][j])/30,()=>{S.step();if(j)for(let m=0;m<6;m++)P('smoke',258+dx+rnd(-60,60),940,rnd(.4,.8),rnd(-200,300),-rnd(20,140),{r:rnd(30,60),dr:2.4,sq:.6,c:1,a:.6});});
   // 切り口：刃の走った向きに、敵の体の上だけに残る
   if(hit>=0&&so<13&&W<1&&cur.p){const qa=1-cl((so-3)/10),L=[230,250,215][hit]*cl((so+1)/2),X=cur.p[0]-(900+WX)*out,Y=cur.p[1]+lift;g.save();g.translate(X,Y);g.rotate(XA[hit]);add(()=>spr(GL.o,0,0,L*1.05,40*qa+4,.8*qa));g.globalAlpha=qa;g.fillStyle='#fff6d8';g.beginPath();g.moveTo(-L,0);g.quadraticCurveTo(0,8*qa+1,L,0);g.quadraticCurveTo(0,-8*qa-1,-L,0);g.fill();g.restore();g.globalAlpha=1;}
   if(W>0){on('w',(LD+SW+2)/30,()=>S.servo());on('th',(LD+SW+9)/30,()=>{S.swing();S.zipp();});on('gp',(LD+SW+17)/30,()=>S.cock());on('dw',(LD+SW+22)/30,()=>S.swing());on('fl',(LD+SW+27)/30,()=>{S.stomp();S.slam();});
     // 投げ捨てた盾が、回りながら手前を横切って画面の外へ
     // 腕を外へ振った勢いのまま、手前へ大きくなりながら画面の右へ飛んでいく
     const ft=(tu-10)/12;if(ft>=0&&ft<1)shieldfly(...[dx,150*ft+(560+WX*1.25)*ft**1.6,-190*Math.sin(ft*2.4)+330*ft*ft,1+1.5*ft**1.3,1+ft*20]);const[jx,jy]=pt(n,'jet',dx);const u=1-Math.abs(tu-22.5)/3;if(u>0){const[x,y]=pt(n,'tip',dx);star(x,y,120*u,u,12);}}
   fxr=stop?.25:1;fxpart(false);},
  {yw:120,v:e=>{const F=e*30,W=F-LD-SW,h=cur.h!=null?Math.exp(-(e-cur.h)*9):0;return[1.03+.05*h+.07*slow(cl(W/21))+.02*cl(F/50),370,510,14*h+(W>0?2.5*cl(W/15):0),W>WT-1.5?.4:0];}});
 // CUT 4 カメラは正面：両手で剣を体の前に立てて腰を落とし、背中のバーニアを全開にする（ユーザーの希望：正面で構えて、カメラも正面へ）
 const HB2=hor(10.2,1.8,13.4,4.95)-HY,RT=1.25;/*xc*/S.charge();S.servo();
 await cut(RT,e=>{const F=e*12|0,ig=cl((e-.18)/.75),n='c_b'+(F<4?F:4+F%4),sh=ig*3,zz=wide?.80:.98,dx=(wide?0:-10)+rnd(-sh,sh);wr(()=>bg(a.cx-9,0,0),['big',1.42+.06*e,HB2]);mul(`rgb(${225-70*ig|0},${228-66*ig|0},${240-44*ig|0})`);
  if(ig>0)revfront(n,dx,zz,ig);shade([[330+dx,968,130,26],[520+dx,930,120,20]],.6);fig(n,dx,rnd(-sh,sh)*.6,zz);on('ig',.18,()=>{S.boost();cur.h=cur.e;noise(1.05,100,1300,.7,'lowpass');});on('i2',.66,()=>{S.boost();S.boom(.5);cur.h=cur.e;});if(e>.66&&(cur.rk=(cur.rk||0)+cur.dt)>.12){cur.rk=0;rocks(400+rnd(-260,260),950,3,.6);}
  // 刃を下から上へ光が走る
  const u=(e-.62)/.34;if(u>0&&u<1){const p=pt(n,'base',dx,zz),q=pt(n,'tip',dx,zz),x=p[0]+(q[0]-p[0])*u,y=p[1]+(q[1]-p[1])*u,k=Math.sin(u*3.14);spin(x,y,120*k+20,9*k+2,.9*k,Math.atan2(q[1]-p[1],q[0]-p[0]));star(x,y,130*k,k,20);}
  const[hx,hy]=pt(n,'head',dx,zz);glow(hx,hy,46+40*ig,'y',.35+.4*ig);fxdraw();},
  {cine:1,v:e=>[1.0+.10*slow(cl(e/RT)),410,wide?560:520,3+9*cl((e-.18)/.8)+(cur.h!=null?12*Math.exp(-(e-cur.h)*8):0),e<.04?.5:e>RT-.05?.4:0]});
 // CUT 5 目のアップ。光って、飛び出す
 await cut(.46,e=>{const n='c_B'+Math.min(2,e*7|0),q=cl(e/.46),f=Math.sin(cl((e-.08)/.30)*3.14),z=1.25+.12*q;wr(()=>bg(a.cx-12,.5,0),['tilt',5,1.16],['big',2.1,HB2]);mul('#7d87a6');speed(.55,e*30|0);const hot=.75+.25*Math.random();glow(840,560,330*hot,'o',.8);glow(900,560,190*hot,'w',.8);g.save();g.translate(400,480);g.scale(z,z);g.translate(-400,-480);const dx=rnd(-3,3);fig(n,dx,rnd(-3,3));const[x,y]=pt(n,'head',dx);glow(x,y,95*f+24,'y',.85);star(x,y,215*f+6,f*.95,6+20*q);g.restore();on('p',.10,()=>{S.ping();S.charge();});fxdraw();},{cine:1,v:e=>[1.01,400,500,6,e<.034?.5:e>.41?.9:0]});
 // CUT 6 一刀：画面の外から飛びこみ、横一文字に斬って、そのまま駆け抜ける
 const CT=9,SL=5,eX=wide?-10:-20;S.boost();S.fly();
 await cut(1.02,e=>{const F=e*30,f=F|0,i=F-CT,stop=i>=0&&i<SL,af=Math.max(0,i-SL),X=pt(d.idle,'chest',0,.94)[0]+eX,Y=555+cy*.6,run=i<0?(CT-F)/CT:0,dx=i<0?150+(1250+WX*1.4)*run**.8:stop?120-14*i:50-(1500+WX*1.5)*cl(af/7)**1.1,n='c_s'+(i<-3?'0'+((f>>1)%2):i<-2?'03':i<-1?'05':i<0?'06':stop?(i<1?'07':'08'):af<2?'09':'10'),black=i>=0&&i<SL+3?1-cl((i-SL)/3):0;
  wr(()=>bg(d.cx+2-F*.05,i<0?.9:.2*(1-cl(af/6)),2),['big',1.36,H7]);if(i<0)speed(.8,f);if(black>0){g.globalAlpha=.93*black;g.fillStyle='#07080c';g.fillRect(-1200,-600,3400,2300);g.globalAlpha=1;}
  shade([[415+eX,925,175,26]],.5);fig(d.Q+(i<0?'y03':stop?'y01':af<6?'y02':'y03'),eX+(stop?rnd(-7,7):af>3?rnd(-2,2):0),0,.94);
  if(dx>-1100-WX){shade(FT(dx),.55);flame(n,dx,0,1,i<0?2.6:1.6,-.08,30,0);if(i<0||af>0)for(const k of[3,2,1])fig(n,dx+90*k,0,1,.16);fig(n,dx);}
  if(i>=0){// 刃の通った跡：画面のはしからはしまで、少し左上がりの一本
    const q=cl((i+.6)/1.6),v=1-cl((i-SL+1)/11),L=1050+WX*1.3,th=(i<SL?120:120*v*v)+3;g.save();g.translate(X,Y);g.rotate(.10);const x0=L-(2*L)*q;add(()=>{spr(GL.o,(L+x0)/2,0,(L-x0)*.62,th*1.5,.55*v);});g.globalAlpha=Math.min(1,v*1.6);g.fillStyle='#fffdf4';g.beginPath();g.moveTo(L,-10);g.quadraticCurveTo(L*.1,-th*.95,x0,0);g.quadraticCurveTo(L*.1,th*.25,L,-10);g.fill();g.restore();g.globalAlpha=1;}
  on('hit',CT/30,()=>{S.hit();S.swing();S.zipp();S.slam();S.boom(1);cur.h=cur.e;for(let m=0;m<70;m++){const w=(m%3?Math.PI:0)+gs()*.32,v=rnd(500,2600);P('spark',X,Y+rnd(-16,16),rnd(.25,.75),Math.cos(w)*v,Math.sin(w)*v-60,{g:700,dr:1.3,w:pick([2,3,5]),c:pick(['#ffe88a','#ffd24a','#fffbe6'])});}plates(X,Y,12);drain(.80);});on('dt',(CT+SL)/30,()=>{for(let j=0;j<16;j++)P('smoke',420+rnd(-260,200),938,rnd(.5,1),rnd(-900,-100),-rnd(20,200),{r:rnd(50,110),dr:2.2,sq:.6,c:1,a:.7});});
  if(af>0&&(cur.a=(cur.a||0)+cur.dt)>.04){cur.a=0;for(let m=0;m<4;m++)P('spark',X+rnd(-90,90),Y+rnd(-8,8),rnd(.2,.5),rnd(-500,500),-rnd(-60,420),{g:1100,w:pick([2,3]),c:pick(['#ffe88a','#fffbe6'])});}
  fxr=stop?.15:1;fxdraw();if(i>=0&&i<1.2)gray(1);},
  {yw:120,v:e=>{const t=e-CT/30;return[1.05+(t>=0?.08*Math.exp(-Math.max(0,t-.16)*5):0),400,510,t<0?5:26*Math.exp(-Math.max(0,t-.16)*7)+2,t>=0&&t<.034?.9:e>.97?.6:0];}});
 // CUT 7 残心：斬り抜けて手前で止まる。はるか後ろの敵は、切り口から火花をふき――背中で大爆発
 const HM=hor(9.5,3.3,9.6,5.6),BT=1.22,ES=.52,EXx=wide?760:680,EYf=HM+(wide?205:235);S.grind();
 await cut(2.05,e=>{const q=slow(cl(e/.38)),b=e-BT,mi=Math.min(5,e*13|0),n='c_m'+mi,z=(wide?.92:1.02)+.04*slow(cl(e/2)),FY=wide?235:95,dx=(wide?-190:-35)+(1-q)*430,ex=EXx-400,cx_=EXx,cy_=EYf-420*ES+(cy*.3);
  wr(()=>bg(d.cx-6+1.2*(1-q),e<.3?.5*(1-q):0,0),['tilt',-3,1.12],['big',1.5,HM-HY]);
  if(b<.06){shade([[cx_,EYf,80,10]],.5);fig(d.Q+(b>-.25?'y02':'y03'),ex+(e>.4?rnd(-1.5,1.5):0),EYf-926,ES);const s_=cl((e-.35)/.8);if((cur.a=(cur.a||0)+cur.dt)>.03){cur.a=0;for(let m=0;m<2+6*s_;m++){const w=(m%2?0:Math.PI)+.1+gs()*.28,v=rnd(200,900)*(.5+s_);P('spark',cx_,cy_,rnd(.15,.45),Math.cos(w)*v,Math.sin(w)*v,{g:500,w:pick([1.5,2,3]),c:pick(['#fff27a','#ffe04a','#ffffff'])});}if(Math.random()<.4)P('smoke',cx_,cy_,.7,rnd(-20,60),-rnd(40,120),{r:rnd(14,30),c:2,a:.5});}glow(cx_,cy_,(40+90*s_)*(1+.3*Math.random()),'y',.8);glow(cx_,cy_,24+50*s_,'w',.9);if(b>-.16){const u=cl((b+.16)/.16);star(cx_,cy_,420*u,1,8);}}
  else{const u=cl((b-.05)/.55);g.globalAlpha=.55*(1-u*.5);g.fillStyle='#ffb45a';g.fillRect(-1200,-600,3400,2300);g.globalAlpha=1;for(const[c,r,al]of[['o',900,.9],['y',640,.9],['w',420*(1-u*.6),1]])glow(cx_,cy_,r*(.6+.6*slow(u)),c,al);}
  on('sl',0,()=>{cur.h=cur.e;S.stomp();for(let j=0;j<18;j++)P('smoke',rnd(-100,700),990,rnd(.5,1),rnd(200,1200),-rnd(20,260),{r:rnd(60,130),dr:2.4,sq:.65,c:1,a:.75});});on('ps',.62,()=>S.ping());
  on('bm',BT,()=>{S.boom(1.4);S.boom(1.1);S.slam();cur.h=cur.e;explode(cx_,cy_,1.1);explode(cx_+90,cy_-40,1.5);explode(cx_-60,cy_-90,1.4);explode(cx_+40,cy_+30,1.8);});for(let j=1;j<5;j++)on('b'+j,BT+j*.11,()=>{S.boom(.7);explode(cx_+rnd(-180,220),cy_+rnd(-160,90),1.1+j*.22);});
  fxr=1;if(b>0){fxdraw();rim(n,dx,z,Math.exp(-b*1.2),FY);}else{if(e<.28)for(const k of[2,1])fig(n,dx+80*k*(1-q),FY,z,.16);fig(n,dx,FY,z);const[x,y]=pt(n,'head',dx,z);glow(x,y+FY,60,'y',.5);fxdraw();}},
  {cine:1,v:e=>{const b=e-BT;return[1.02+.05*cl(e/BT)+(b>0?.05*Math.exp(-b*4):0),430,500,(cur.h!=null?(b>0?30:12)*Math.exp(-(e-cur.h)*(b>0?3.2:8)):0)+1,e<.034?.5:b>0&&b<.07?.95:e>1.93?(e-1.93)/.12:0];}});
 // CUT 8 爆炎の中でよろける敵
 await stagger(d,Math.max(0,B.dmg-spent),3,0,B.dmg,3);}
