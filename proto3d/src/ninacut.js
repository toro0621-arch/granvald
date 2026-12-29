// ---- ゼクト・シュッツェ（ニーナ）：拳銃・狙撃銃・必殺技「一点狙撃」。絵は n_（newbattle/sposes.py）。味方なので左向き。2026-12-30 ----
const NN=(p,i)=>'n_'+p+String(i).padStart(2,0);
// 撃った瞬間：銃口の火・煙・輪・反動の土けむり
function ninablast(n,dx,z,pw,dy=0){const[x,y0]=pt(n,'tip',dx,z),y=y0+dy;for(let m=0;m<16*pw;m++){const t=Math.PI+gs()*.24,w=rnd(600,2600);P('spark',x,y,rnd(.12,.34),Math.cos(t)*w,Math.sin(t)*w,{w:pick([2,3,4]),c:pick(['#ffe27a','#ffc24a','#fff6cf'])});}
 for(let m=0;m<7*pw;m++)P('smoke',x-rnd(0,70),y+rnd(-12,12),rnd(.5,1),-rnd(60,360),-rnd(10,110),{r:rnd(22,50)*Math.sqrt(pw),dr:2.5,a:.5});P('ring',x-18,y,.28,0,0,{r:120+90*pw,c:'w'});}
const ninaflash=(n,dx,z,k,pw,dy=0)=>{if(k<=0)return;const[x,y0]=pt(n,'tip',dx,z),y=y0+dy;star(x-12,y,(110+110*pw)*k+20,k,8);spin(x-90*pw,y,(150+170*pw)*k+30,(18+16*pw)*k+4,k,Math.PI);glow(x-20,y,(170+130*pw)*k,'y',.85*k,(90+60*pw)*k);};
async function ninapistol(a,d,B){const hf=!!B.hit,HP_=hor(13.5,3.4,14.6,6)-HY,F=[.92,1.20,1.48],yn=i=>d.Q+'y'+String(i).padStart(2,0);talk(a,a.ln.mg);S.servo();
 // 1カットで：腰から抜く → 半身で片手撃ち3発
 await cut(1.95,e=>{const i=D2.at(F,e),t=i<0?9:e-F[i],k=t<.4?Math.exp(-t*13):0,f=e*24-3,n=i<0?NN('p',Math.max(1,Math.min(12,f|0))):t<.045?'n_pr':t<.13?'n_ps':'n_pa',z=wide?.96:.92,dx=(wide?40:60)+10*k+18*(1-slow(cl(e/.8)));wr(()=>bg(a.cx-1.5-.3*slow(cl(e/1.8)),0,2),['big',1.5,HP_]);shade([[400+dx,928,200*z,30]],.6);
  if(i<0&&f>3&&f<9)fig(NN('p',(f|0)-1),dx,0,z,.26);fig(n,dx,0,z);on('dr',.20,()=>S.cock());on('sw',.30,()=>{S.swing();S.servo();});on('st',.36,()=>{S.step();dust(330+dx,6);});on('ey',.62,S.eye);if(e>.60&&e<.90)redeye('n_pa',.8*(1-Math.abs(e-.75)/.15),dx,z,0,60);
  for(let j=0;j<3;j++)on('f'+j,F[j],()=>{S.rifle();S.tat();cur.h=cur.e;ninablast('n_pa',dx,z,.7);const[bx,by]=pt('n_pa','base',dx,z);P('deb',bx+10,by-14,1,rnd(120,300),-rnd(420,640),{g:1900,r:9,a0:rnd(0,6),w0:rnd(14,26),c:'#e1aa3c',fl:rnd(910,950)});});
  if(i>=0&&t<.2){const[x,y]=pt('n_pa','tip',dx,z),D_=60+t*5600;spin(x-D_,y,170,9,.95,Math.PI);}fxdraw();ninaflash('n_pa',dx,z,i>=0&&t<.11?1-t/.11:0,.7);},{v:e=>[1.02+.06*slow(cl(e/.9)),wide?400:360,470,cur.h!=null?11*Math.exp(-(e-cur.h)*11):0]});talk();
 if(!hf)return evade(d,2);
 const h0=d.hp,cy=d.cy||0,T=[.05,.21,.38];let spent=0;await cut(.60,e=>{const i=D2.at(T,e),t=i<0?9:e-T[i],ex=30-(i+1)*9+(t<.06?rnd(-6,6):0);bg(d.cx-e*.6,0,3);shade([[400+ex,925,190,28]],.5);fig(i<0?d.idle:yn(t<.09?1:3),ex);
  T.forEach((q,j)=>{const x=400+ex+[34,-46,10][j],y=[470,560,400][j]+cy*.6;if(e<q&&e>q-.1)spin(x+(q-e)*5200+80,y,210,9,.95,Math.PI);on('h'+j,q,()=>{S.hit();S.tat();cur.h=cur.e;cur.p=[x,y];P('boom',x,y,rnd(.3,.45),0,-40,{r:rnd(44,64)});P('ring',x,y,.3,0,0,{r:170,c:'w'});D2.spray(x,y,18,Math.PI,.9,.8);D2.bits(x,y,3);const s=Math.round(B.dmg*.16*(j+1));d.hp=Math.max(1,h0-s);spent=h0-d.hp;hp();});});
  fxdraw();if(cur.p&&t<.08)star(...cur.p,130*(1-t/.08)+20,1,30);},{v:e=>[1.06+.04*e,400,510,cur.h!=null?15*Math.exp(-(e-cur.h)*10):3]});
 await stagger(d,Math.max(0,B.dmg-spent),1,0,B.dmg);}
// 狙撃銃：背中の銃を取って肩に当てるまでを1カットで。撃つ所は gun()
async function ninasnipe(a,d,B){talk(a,a.ln.shot);S.servo();await ninadraw(a);await gun(a,d,B);}
const NHG=()=>hor(17,4.4,16,6)-HY;
async function ninadraw(a){const N=22,F0=2.5,FR=24;await cut((N+F0+6)/FR,e=>{const f=e*FR-F0,i=Math.max(0,Math.min(N-1,f|0)),dx=wide?60:110-40*slow(cl((f-8)/10));wr(()=>bg(a.cx-1.5-.25*slow(cl(e/1.2)),0,2),['big',1.5,NHG()]);shade([[430+dx,925,190,32]],.6);if(f>7&&f<18)fig(NN('r',i-1),dx,0,1,.26);fig(NN('r',i),dx);
  on('g',(7+F0)/FR,()=>S.cock());on('w',(8.5+F0)/FR,()=>{S.swing();noise(.25,350,1300,.3,'bandpass');});on('st',(14+F0)/FR,()=>{S.step();dust(380+dx,7);});on('k',(18+F0)/FR,()=>{S.load();cur.k=cur.e;});fxdraw();},{v:e=>[1.0+.05*slow(cl(e/1.2)),400,470,cur.k!=null?6*Math.exp(-(e-cur.k)*13):0]});}
// 照準器の中（カラドリウスのライフルと同じ照準器）：心音にあわせてゆれが小さくなり、止まった瞬間に弱い所をとらえる
async function ninascope(d,T_=1.75){const LK=T_-.42,RD=330,CY=503,[ex,ey]=pt(d.idle,'chest');
 await cut(T_,e=>{const w=1-slow(cl((e-.10)/(LK-.12))),L=cl((e-LK)/.07),z=1.02+.14*slow(cl(e/.7))+.34*(L*(2-L)),sx=(62*Math.sin(e*3.1+.6)+15*Math.sin(e*7.3))*w,sy=(40*Math.cos(e*2.7)+11*Math.sin(e*6.1))*w;
   g.save();g.translate(400+sx,CY+sy);g.scale(z,z);g.translate(-ex,-ey);bg(d.cx,0,3);shade([[430,925,190,30]],.5);fig(d.idle);g.restore();mul('#c9d6cf');
   // 筒の中の暗がり
   g.save();const m=g.createRadialGradient(400,CY,RD*.72,400,CY,RD);m.addColorStop(0,'rgba(4,8,10,0)');m.addColorStop(.8,'rgba(4,8,10,.55)');m.addColorStop(1,'#04080a');g.fillStyle=m;g.fillRect(400-RD-2,CY-RD-2,RD*2+4,RD*2+4);g.fillStyle='#04080a';g.beginPath();g.rect(XL-300,-400,XR-XL+600,1900);g.moveTo(400+RD-1,CY);g.arc(400,CY,RD-1,0,Math.PI*2,true);g.fill();
   g.strokeStyle='#2c3840';g.lineWidth=7;g.beginPath();g.arc(400,CY,RD+3,0,7);g.stroke();g.strokeStyle='#8fa4ae';g.globalAlpha=.35;g.lineWidth=3;g.beginPath();g.arc(400,CY,RD+9,3.6,4.9);g.stroke();g.globalAlpha=1;
   // 十字線と目盛り
   const c=L>0?'#ff5a3c':'#d9f2e0';g.strokeStyle=c;g.fillStyle=c;g.lineCap='butt';const ln=(x0,y0,x1,y1,b)=>{g.lineWidth=b;g.beginPath();g.moveTo(400+x0,CY+y0);g.lineTo(400+x1,CY+y1);g.stroke();};
   for(const[x,y]of[[1,0],[-1,0],[0,1],[0,-1]]){ln(x*26,y*26,x*(RD-14),y*(RD-14),2);ln(x*190,y*190,x*(RD-14),y*(RD-14),7);for(let i=1;i<5;i++){const r=30+i*32,h=i%2?7:12;ln(x*r-y*h,y*r-x*h,x*r+y*h,y*r+x*h,2);}}
   g.beginPath();g.arc(400,CY,4,0,7);g.fill();
   // 四すみのかぎ：せばまって止まる
   const b=78+150*(1-slow(cl((e-.12)/(LK-.12))))-16*L+(L<1&&L>0?0:0),k=34;g.lineWidth=5;for(const[x,y]of[[1,1],[1,-1],[-1,1],[-1,-1]]){g.beginPath();g.moveTo(400+x*(b-k),CY+y*b);g.lineTo(400+x*b,CY+y*b);g.lineTo(400+x*b,CY+y*(b-k));g.stroke();}
   if(L>0&&e<LK+.2){const q=(e-LK)/.2;g.globalAlpha=1-q;g.lineWidth=4;g.beginPath();g.arc(400,CY,40+150*q,0,7);g.stroke();}g.restore();g.globalAlpha=1;
   for(let j=0;j<3;j++)on('b'+j,.12+j*.44,()=>{tone(.16,62,38,.5);setTimeout(()=>tone(.14,54,34,.35),150/rate);});on('lk',LK,()=>{S.ping();S.shing();cur.lk=cur.e;});},
  {cine:1,v:e=>[1,400,500,0,e<.05?.5*(1-e/.05):e>T_-.05?.9:0]});}
// 必殺技「一点狙撃」：かまえる → 息を止める（寄り）→ 照準器 → ただ一発 → 弾が飛ぶ → 撃ちぬく → 銃を下ろした後ろで爆発
async function onepoint(a,d,B){const hf=!!B.hit,cy=d.cy||0,drain=D2.drainer(d,B),yn=i=>d.Q+'y'+String(i).padStart(2,0);
 await cutin(a,'一点狙撃');talk(a,a.ln.cross);S.servo();await ninadraw(a);
 // 息を止める。風の音が消えて、目だけが光る
 const HS_=hor(9.5,6,8.6,8.1)-HY;await cut(1.25,e=>{const z=(wide?.92:.96)+.10*slow(cl(e/1.2)),dx=wide?70:120,dy=wide?70:20,b=Math.sin(e*5.2)*4*(1-cl(e/.8));wr(()=>bg(a.cx-2+e*.4,0,0),['tilt',3,1.15],['big',1.9,wide?210:HS_]);mul('#8a9ab8');fig('n_sa',dx,dy+b,z);const[ex,ey]=pt('n_sa','sc',dx,z);on('w',0,()=>noise(.9,500,220,.16,'bandpass'));on('ey',.62,()=>{S.eye();S.charge();});
  if(e>.62){const f=Math.min(1,(e-.62)/.08)*(1-cl((e-1.0)/.2)*.5),[hx,hy]=pt('n_sa','head',dx,z);star(hx,hy+dy+b,110*f,.8*f);glow(hx,hy+dy+b,150*f,'r',f);}fxdraw();},{cine:1,v:e=>[1.02+.12*slow(cl(e/1.2)),330,380,0,e<.05?.4*(1-e/.05):e>1.2?.6:0]});talk();
 await ninascope(d);
 // 正面：銃口がまっすぐこっちを向く。レンズが光って、ただ一発
 S.charge();await ffire(a,{n0:'n_front',n1:'n_front',F:[9],T:.55,z:1.05,H:hor(11,5,13,7)-HY,bx:a.cx-3,mul:'#7f8cae',post:(e,n,dx)=>{const[x,y]=pt(n,'head',dx),f=Math.sin(cl((e-.12)/.4)*3.14);star(x,y,130*f+4,f,14);glow(x,y,150*f,'r',f);}});
 // ただ一発
 /*x1*/await cut(1.0,e=>{const F=e-.10,k=F>=0?Math.exp(-F*8):0,n=F<0?'n_aim':F<.05?'n_rec':F<.30?'n_rec':F<.48?'n_rec2':'n_aim',dx=(wide?90:110)+26*k,z=.98;wr(()=>bg(a.cx-1.8,0,2),['big',1.5,NHG()]);if(F<0)mul('#7f8cae');shade([[430+dx,925,190,32]],.6);if(F>=0&&F<.12)fig('n_aim',dx-18,0,z,.25);fig(n,dx,0,z);
  on('f',.10,()=>{S.rifle();S.boom(1.3);S.slam();cur.h=cur.fl=cur.e;ninablast('n_aim',dx,z,2.2);for(const s of[-1,1])for(let j=0;j<14;j++)P('smoke',430+dx+s*rnd(20,150),932,rnd(.7,1.3),s*rnd(200,1000),-rnd(20,260),{r:rnd(44,100),dr:2.4,sq:.7,c:1,a:.75});P('ring',430+dx,930,.5,0,0,{r:620,sq:.2,c:'w'});});
  if(F>=0&&F<.5){const[x,y]=pt('n_aim','tip',dx,z),l=Math.exp(-F*5);glow(x-700-WX,y,900+WX,'c',l*.9,34*l+6);glow(x-700-WX,y,900+WX,'w',l,12*l+2);}on('cs',.46,()=>{S.cock();const[x,y]=pt('n_aim','ej',dx,z);P('deb',x,y,1.2,rnd(140,220),-620,{g:1900,r:15,a0:1,w0:20,c:'#e1aa3c',fl:935});});on('pg',.92,()=>S.ping());
  fxdraw();ninaflash(F<.05?'n_aim':'n_rec',dx,z,F>=0?1-F/.24:0,2);if(cur.fl!=null&&e-cur.fl<.055)gray(1);},{v:e=>[1.04+(cur.h!=null?.07*Math.exp(-(e-cur.h)*4):0),wide?400:340,440,cur.h!=null?34*Math.exp(-(e-cur.h)*6):0,cur.fl!=null&&e-cur.fl<.034?.8:0]});
 // 正面：弾が回りながら、まっすぐこっちへ飛んでくる
 await slugfront(a.cx-8,120);
 // 弾を追う：景色が線になる
 S.fly();S.zipp();await cut(.62,e=>{const X=(wide?430:380)-30*e/.62-(e>.48?(900+WX)*((e-.48)/.14)**2:0)+(300+WX)*(1-slow(cl(e/.12))),Y=486+3*Math.sin(e*40),f=e*36|0,L=wide?250:205;wr(()=>bg(a.cx-6-e*70,3,2),['tilt',-2,1.1],['big',1.5,130]);mul('#93a2c4');speed(1,f);
  for(let j=0;j<4;j++){const u=(e*4.2+j/4)%1,x=X+60+u*620;add(()=>{g.strokeStyle=`rgba(205,232,255,${.55*(1-u)})`;g.lineWidth=5*(1-u)+1;g.beginPath();g.ellipse(x,Y,18+40*u,40+150*u,0,0,6.3);g.stroke();});}
  glow(X+L*1.6,Y,L*2.2,'c',.7,34);glow(X+L*1.1,Y,L*1.3,'w',.9,14);slug(e*60,X,Y,L);star(X-10,Y,70+30*Math.sin(e*70),.6,20);fxdraw();},{v:e=>[1.02+.05*e,400,500,6,e<.04?.4:e>.58?.7:0]});
 if(!hf)return evade(d,1);
 // 撃ちぬく。一瞬だけ時が止まり、光の線が体の向こうへ抜ける
 const X0=400,Y0=pt(d.idle,'chest',0,.98)[1];await cut(1.15,e=>{const T=.06,st=e>=T&&e<T+.24,af=Math.max(0,e-T-.24),q=slow(cl(af/.5)),ex=10+(st?rnd(-4,4):-70*q),l=e<T?0:st?1:Math.max(0,1-af/.55);bg(d.cx-af*1.2,st?0:.2*(1-q),3);if(st||af<.25)mul(st?'#5d6a8c':`rgb(${93+162*cl(af/.25)|0},${106+149*cl(af/.25)|0},${140+115*cl(af/.25)|0})`);shade([[400+ex,925,190,28]],.5);D2.foe(d,yn(e<T?0:st?1:af<.45?2:3),ex,0,st?-.03:-.10*q*(1-q)*2,.98);
  if(e<T)glow(X0+(T-e)*20000,Y0,500,'c',1,20);if(l>0){glow(400,Y0,1000+WX*2,'c',.9*l,40*l);glow(400,Y0,1000+WX*2,'w',l,13*l);glow(X0+ex,Y0,190*l,'w',l);}
  on('h',T,()=>{S.hit();S.shing();S.slam();cur.h=cur.fl=cur.e;P('ring',X0,Y0,.5,0,0,{r:520,c:'w'});D2.spray(X0-60,Y0,60,Math.PI,.28,1.5);drain(.45);});on('b',T+.24,()=>{S.boom(1.1);S.boom(.8);cur.h=cur.e;P('ring',X0-50,Y0,.55,0,0,{r:620,c:'o'});D2.spray(X0-70,Y0,70,Math.PI,.55,1.4);D2.bits(X0-60,Y0,14);for(let j=0;j<8;j++)P('boom',X0-60-rnd(0,170),Y0+rnd(-46,46),rnd(.4,.8),-rnd(200,700),-rnd(0,90),{r:rnd(46,96),dr:2});drain(.62);});
  fxr=st?.10:1;fxdraw();if(st){star(X0+ex,Y0,e<T+.05?420:170,1,10);if(e<T+.05)gray(1);}},{v:e=>[1.05+.10*slow(cl(e/.5)),400,480,cur.h!=null?26*Math.exp(-(e-cur.h)*6):0,cur.fl!=null&&e-cur.fl<.034?.7:e>1.1?.5:0]});
 // 銃を下ろす。遠くの後ろで、相手が光る
 const HZ=hor(14,2,15.4,5.6)-HY;S.servo();await cut(1.30,e=>{const k=Math.max(0,Math.min(6,(e-.22)/.62*7|0)),w=cl((e-.92)/.30),z=wide?.98:.80,dx=wide?80+WX*.12:70,ex=wide?170-WX*.35:130,ey=pt(d.Q+'y05','chest',ex-400,.42)[1]-190;wr(()=>bg(a.cx-1.8,0,1),['big',1.35,HZ]);mul('#b7bdd0');glow(ex,840,60+20*Math.sin(e*24)+260*w,'o',.55+w);glow(ex,840,26+140*w,'w',.6+w*.4);
  shade([[430+dx,928,200*z,32]],.6);fig('n_z'+k,dx,0,z);on('sv',.24,()=>S.servo());on('dn',.80,()=>{S.cock();S.step();});for(const[t,j]of[[.62,0],[.80,1],[.95,2]])on('p'+j,t,()=>{S.ping();gash(ex,836,8,rnd(0,6),2);});on('r',.90,()=>tone(.38,220,1200,.13,'sawtooth',0,1));fxdraw();},{cine:1,v:e=>[1.02+.05*e,440,500,w_(e),cl((e-1.18)/.12)]});
 await stagger(d,drain.left(),2,0,B.dmg,2);}
const w_=e=>e>.92?7*(e-.92)/.3:0;
