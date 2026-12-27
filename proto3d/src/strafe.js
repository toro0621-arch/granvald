// ---- カラドリウスのマシンガン：盾を地面に突き立てて手を離す → 左手で前の握りをにぎって両手で構える → 全身で2回に分けて撃つ → 下からあおる寄りで一気に撃つ → 着弾 ----
const MGF=XS([0,13],[1,2],[2,5],[3,1],[4,1],[5,7],[6,2],[7,2],[8,2],[9,11]).map(k=>'c_p0'+k),MGP=MGF.indexOf('c_p05');
// 撃つ時刻（秒）：全身で ダダダダダ・ダダダダダ → 寄りで一気に16発
const MGT=(a,n)=>[...Array(n)].map((_,j)=>a+j*.058),MGB=MGT(.08,5).concat(MGT(.50,5)),MGC=MGT(.05,16);
// 弾の光：先のとがった細長い形
function spin(x,y,L,h,a,rot=0,c='y'){if(a<=0)return;g.save();g.translate(x,y);g.rotate(rot);add(()=>{spr(GL.o,0,0,L*.62,h*2.6,a*.8);spr(GL[c],0,0,L*.55,h*1.5,a);});g.globalAlpha=Math.min(1,a);for(const[q,w]of c=='w'?[['#fffbe8',.7]]:[['#ffd92e',.95],['#fff7c2',.42]]){g.fillStyle=q;g.beginPath();g.moveTo(-L*.5*(w>.9?1:.8),0);g.quadraticCurveTo(L*.05,-h*w,L*.5*(w>.9?1:.7),0);g.quadraticCurveTo(L*.05,h*w,-L*.5*(w>.9?1:.8),0);g.fill();}g.restore();g.globalAlpha=1;}
// 煙などを、機体の後ろと前に分けて描く（b＝後ろの分）
const fxpart=b=>{const all=fx.splice(0);fx.push(...all.filter(p=>!!p.bk===b));fxdraw();fx.length=0;fx.push(...all);};
const gray=a=>{if(a<=0)return;g.save();g.globalCompositeOperation='saturation';g.globalAlpha=Math.min(1,a);g.fillStyle='#808080';g.fillRect(XL-300,-300,XR-XL+600,1600);g.restore();g.globalAlpha=1;};
async function strafe(a,d,B){const E=d.D,hf=!!B.hit;talk(a,a.ln.mg||a.ln.shot);S.servo();
 // CUT A 盾を振り上げて、地面へ突き立てる。手を離して、両手で構える（ここから寄りまで、機体も盾も同じ場所）
 const HB=hor(15,2.2,14.2,5.5)-HY,sB=wide?.95:.93,dB=wide?40:-20,SX_=pt('c_p05','base',dB,sB)[0]+(wide?560:520)*sB;
 await cut(MGF.length/30,e=>{const F=e*30,f=Math.min(MGF.length-1,F|0),n=MGF[f];wr(()=>bg(a.cx-7,0,2),['big',1.22,HB]);fxpart(true);if(f>=MGP-2&&f<MGP+2)fig(MGF[f-1],dB,0,sB,.22);fig(n,dB,0,sB);
   on('up',13/30,()=>S.servo());on('dn',(MGP-3)/30,()=>S.swing());on('pl',MGP/30,()=>{S.stomp();S.boom(.45);S.cock();cur.h=cur.e;for(let j=0;j<16;j++)P('smoke',SX_+rnd(-60,60),936,rnd(.5,1),rnd(-420,420),-rnd(20,240),{r:rnd(30,74),dr:2.6,sq:.7,c:1,a:.8});rocks(SX_,934,9,.7);P('ring',SX_,934,.35,0,0,{r:300,sq:.2,c:'w'});});on('gr',(MGP+11)/30,()=>S.cock());
   if(f>=MGP+14){const q=1-Math.abs(F-MGP-18)/4,[x,y]=pt(n,'head',dB,sB);if(q>0)star(x-10,y,62*q+6,q*.85,-10);}fxpart(false);},
  {yw:112,v:e=>[1.03+.05*slow(cl((e-MGP/30)/.6)),420,560,cur.h!=null?20*Math.exp(-(e-cur.h)*9):0,0]});talk();
 // 撃つ所。L＝撃つ時刻、fr＝コマの名前、k＝大きさ（炎・弾・薬きょう）
 const fire=(L,fr,m,dx0,s,k0,e,bk)=>{let i=-1;while(i<L.length-1&&L[i+1]<=e)i++;const ph=i<0?9:(e-L[i])/.058,k=ph<1.6?Math.exp(-ph*2.2):0,n=fr+(i<0||ph>1.7?1:(i*2+(ph>.5?1:0))%m),dx=dx0+6*k*k0;bk(dx);fxpart(true);fig(n,dx,0,s);
   const[tx,ty]=pt(n,'tip',dx,s),[bx,by]=pt(n,'base',dx,s),an=Math.atan2(ty-by,tx-bx),ax=Math.cos(an),ay=Math.sin(an);      // an＝絵の銃身の向き。弾・火花・光はこの延長線にそろえる
   for(let j=(cur.sh??-1)+1;j<=i;j++){(j==L.length-1||L[j+1]-L[j]>.1?S.mgend:S.mg)();for(let q=0;q<7;q++){const t=an+gs()*.22,v=rnd(700,2100)*k0;P('spark',tx,ty,rnd(.07,.2),Math.cos(t)*v,Math.sin(t)*v,{w:pick([2,3,4]),c:pick(['#ffe27a','#ffc24a','#fff6cf'])});}
     P('smoke',tx+ax*14,ty+ay*14,rnd(.35,.6),ax*rnd(60,260)+rnd(20,140),-rnd(40,150),{r:rnd(22,42)*k0,dr:2.2,a:.36});P('deb',bx+20,by-10,1.1,rnd(120,620),-rnd(380,800),{g:1900,r:rnd(7,10)*(k0>1?1.5:1),a0:rnd(0,6),w0:rnd(14,28),c:'#e1aa3c',fl:k0>1?1400:rnd(915,960)});
     if(k0<=1&&j%2==0)P('smoke',500+dx+rnd(-60,60),930,rnd(.4,.8),rnd(60,420),-rnd(20,110),{r:rnd(24,50),dr:2,sq:.6,c:1,a:.55,bk:1});}
   cur.sh=i;for(let j=Math.max(0,i-5);j<=i;j++){const u=e-L[j],r=sr(j*7+1),W_=(130+70*r())*k0,D_=60+u*(4600+500*r())*k0+W_*.5,o=(r()-.5)*8;if(tx+ax*D_>XL-W_)spin(tx+ax*D_-ay*o,ty+ay*D_+ax*o,W_,(5+2*r())*k0,.95,an);}
   fxpart(false);
   if(k>.12){const R=sr(i*3+2);star(tx+ax*10,ty+ay*10,((90+60*R())*k+10)*k0,k,R()*80);{const q=(80+46*k)*k0;spin(tx+ax*q,ty+ay*q,((180+80*R())*k+20)*k0,((23+9*R())*k+4)*k0,k,an);}for(const o of[-.6,.6])spin(tx+40*k0*Math.cos(an+o),ty+40*k0*Math.sin(an+o),(90+60*R())*k*k0,10*k*k0,k*.9,an+o);glow(tx+ax*20,ty+ay*20,190*k0,'y',.6*k,110*k0);}
   if(ph>1.8&&i==L.length-1&&(cur.w=(cur.w||0)+cur.dt)>.04){cur.w=0;P('smoke',tx+rnd(0,8),ty-6,rnd(.5,.8),rnd(10,50),-rnd(70,150),{r:rnd(10,20)*k0,a:.4});}
   return ph;};
 const kick=(L,e)=>{let i=-1;while(i<L.length-1&&L[i+1]<=e)i++;const ph=i<0?9:(e-L[i])/.058;return ph<1.6?Math.exp(-ph*2.2):0;};
 // CUT B 全身：腰を据えて撃つ
 await cut(MGB[9]+.17,e=>fire(MGB,'c_g2',6,dB,sB,1,e,()=>wr(()=>bg(a.cx-7,0,2),['big',1.22,HB])),{yw:112,v:e=>[1.08+.03*slow(cl(e)),420,560,6*kick(MGB,e),0]});
 // CUT B2 下からあおる寄り：炎と薬きょうを散らして一気に撃つ
 const HC=hor(9.2,2.6,8.6,7.4)-HY,sC=wide?1.16:.96,dC=wide?120:175;
 await cut(MGC[15]+.26,e=>{fire(MGC,'c_r',4,dC,sC,1.7,e,()=>{wr(()=>bg(a.cx-9+e*.6,0,3),['tilt',5,1.14],['big',1.5,Math.min(HC,300)]);speed(.12,e*30|0);});},{yw:110,v:e=>[1.02+.08*slow(cl(e/1.1)),380,430,10*kick(MGC,e)+1,e<.034?.5:0]});
 if(!hf)return evade(d,2);
 // CUT C 敵側：同じ刻みで弾が届く。足もと → 盾にした腕 → 胴。火花が中心で、煙は小さく
 const h0=d.hp,sum=Math.round(B.dmg*.6),dxE=E<0?30:-30,cy=d.cy||0,TD=.12,HT=MGT(TD,5).concat(MGT(TD+.36,5),MGT(TD+.74,14)),HN_=HT.length,HP_=HT.map((t,j)=>{const r=sr(j*13+5);return j<5?[330-j*4+r()*150,915,1]:j<10?[400+(r()-.5)*170,430+r()*130+cy*.7,0]:[400+(r()-.5)*160,410+r()*260+cy*.7,0];});let spent=0,hn=-1;
 await cut(HT[23]+.16,e=>{let i=-1;while(i<HN_-1&&HT[i+1]<=e)i++;const ph=i<0?9:(e-HT[i])/.058,k=ph<3?Math.exp(-ph*1.8):0,b=i<5?0:i<10?1:2,push=b?-(b==1?8:14+2.2*(i-10)):0,n=b==0?d.idle:d.Q+'y0'+(b==1?(ph<2?1:3):ph<2?[1,2,1,3][(i>>1)%4]:3),jx=b&&k>.1?rnd(-1,1)*(3+b):0;
   bg(d.cx-e*.15,0,E<0?undefined:3);shade([[400+dxE+push,925,190,28]],.5);
   fig(n,dxE+push+jx,0);
   for(let j=0;j<HN_;j++){const u=HT[j]-e;if(u>0&&u<.22){const[x,y]=HP_[j],r=sr(j+40),sl=(j<5?.10:-.02)+.03*r(),L=130+70*r(),X=x+dxE+u*4300+L*.5;if(X<XR+300)spin(X,y-(X-x)*sl,L,6+2*r(),.95,-sl);}}
   for(let j=hn+1;j<=i;j++){const[hx,y,gd]=HP_[j],x=hx+dxE+push,z=Math.max(0,j-4)/19;cur.p=[x,y,gd];S.ping();if(j%3==0)S.tat();d.hp=Math.max(1,h0-Math.round(sum*z));spent=h0-d.hp;hp();
     if(gd){for(let m=0;m<4;m++)P('smoke',x+rnd(-16,16),936,rnd(.4,.8),rnd(-120,60),-rnd(140,460),{r:rnd(20,44),dr:2.6,c:1,a:.75});rocks(x,932,2,.55);}
     else{P('boom',x,y,rnd(.24,.40),-20,-40,{r:rnd(22,38)+22*z});P('smoke',x,y,rnd(.4,.8),-rnd(20,140),-rnd(40,140),{r:rnd(18,38),dr:2,a:.45,c:2});for(let m=0;m<11;m++){const w=pick([Math.PI,-.5,-1.1])+gs()*.7,v=rnd(250,1100);P('spark',x,y,rnd(.12,.4),Math.cos(w)*v,Math.sin(w)*v-140,{g:1200,w:pick([2,3])});}if(j%3==0)P('deb',x,y,.9,rnd(-420,220),-rnd(180,520),{g:1500,r:rnd(4,9),a0:rnd(0,6),w0:rnd(-16,16),fl:rnd(910,955)});}}
   hn=i;fxdraw();if(cur.p&&!cur.p[2]&&k>.1)star(cur.p[0],cur.p[1],70*k+10,k,30);
   on('b2',HT[5],()=>S.hit());on('b3',HT[10],()=>{S.hit();S.step();});},
  {v:e=>{let i=-1;while(i<HN_-1&&HT[i+1]<=e)i++;const ph=i<0?9:(e-HT[i])/.058;return[1.02+.05*slow(cl(e/1.6)),400,520,i>=5&&ph<2?6*Math.exp(-ph*1.5):0,0];}});
 await stagger(d,Math.max(0,B.dmg-spent),3,0,B.dmg,0);}
