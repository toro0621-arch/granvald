// 整備車両の走り（index.html から呼ぶ）。G＝ページ側の道具
window.TRUCK=G=>{const{turn,sleep,wx,wy,cells,key,hAt,flat,dust,leaves,TY}=G;
// ---- 車両の走り。車輪のコマは進んだ距離に合わせる（1マス＝12コマ＝1.5回転）----
function engine(){if(!G.snd||!G.AC)return{set(){},stop(){}};const t=G.AC.currentTime,o=G.AC.createOscillator(),o2=G.AC.createOscillator(),f=G.AC.createBiquadFilter(),a=G.AC.createGain(),n=G.AC.sampleRate*2|0,b=G.AC.createBuffer(1,n,G.AC.sampleRate),c=b.getChannelData(0),s=G.AC.createBufferSource(),nf=G.AC.createBiquadFilter(),na=G.AC.createGain();
 for(let i=0;i<n;i++)c[i]=(Math.random()*2-1)*(.6+.4*Math.sin(i*.0021)*Math.sin(i*.00037));o.type='sawtooth';o2.type='square';o.frequency.value=48;o2.frequency.value=24.3;f.type='lowpass';f.frequency.value=300;a.gain.setValueAtTime(.0001,t);a.gain.linearRampToValueAtTime(.13,t+.10);o.connect(f);o2.connect(f);f.connect(a).connect(G.AC.destination);
 s.buffer=b;s.loop=true;nf.type='bandpass';nf.frequency.value=420;nf.Q.value=.6;na.gain.value=.0001;s.connect(nf).connect(na).connect(G.AC.destination);for(const q of[o,o2,s])q.start(t);
 return{set(v,up){const t=G.AC.currentTime;o.frequency.setTargetAtTime(46+52*v+(up?16:0),t,.07);o2.frequency.setTargetAtTime(23+26*v+(up?8:0),t,.07);f.frequency.setTargetAtTime(280+430*v+(up?240:0),t,.07);na.gain.setTargetAtTime(.17*v,t,.06);},
  stop(){const t=G.AC.currentTime;a.gain.cancelScheduledValues(t);a.gain.setTargetAtTime(.0001,t,.12);na.gain.setTargetAtTime(.0001,t,.04);for(const q of[o,o2,s])q.stop(t+.8);}};}
const hiss=()=>{if(!G.snd||!G.AC)return;const d=.42,n=G.AC.sampleRate*d|0,b=G.AC.createBuffer(1,n,G.AC.sampleRate),c=b.getChannelData(0);for(let i=0;i<n;i++)c[i]=Math.random()*2-1;const s=G.AC.createBufferSource(),f=G.AC.createBiquadFilter(),a=G.AC.createGain(),t=G.AC.currentTime+.05;s.buffer=b;f.type='highpass';f.frequency.value=2600;a.gain.setValueAtTime(.0001,t);a.gain.linearRampToValueAtTime(.13,t+.012);a.gain.exponentialRampToValueAtTime(.001,t+d);s.connect(f).connect(a).connect(G.AC.destination);s.start(t);};
async function drive(u,path){const E=engine(),V=2.9,A=6.2,B=7.5;let k=0;
 while(k<path.length){const d=path[k].d;let e=k;while(e+1<path.length&&path[e+1].d==d)e++;const L=e-k+1;if(u.d!=d){E.set(.12);await turn(u,d);await sleep(40);}
  const P=[{i:u.i,j:u.j,x:u.x,y:u.y,h:u.h},...path.slice(k,e+1).map(n=>({i:n.i,j:n.j,x:wx(n.i,n.j),y:wy(n.i,n.j),h:cells.get(key(n.i,n.j))}))],ln=Math.hypot(P[1].x-P[0].x,P[1].y-P[0].y),ex=(P[1].x-P[0].x)/ln,ey=(P[1].y-P[0].y)/ln;
  E.set(.05,1);u.fr='b'+d+'_00';await sleep(130);
  const v=Math.min(V,Math.sqrt(2*L*A*B/(A+B))),ta=v/A,tb=v/B,tc=(L-v*ta/2-v*tb/2)/v,TT=ta+tc+tb,p0=u.ph||0,t0=performance.now();let ld=-1;
  await new Promise(r=>{const f=t=>{const q=Math.min(TT,Math.max(0,(t-t0)/1000)),D=Math.min(L,q<ta?A*q*q/2:q<ta+tc?v*ta/2+v*(q-ta):L-B*(TT-q)**2/2),s=Math.min(L-1,D|0),z=D-s,a=P[s],b=P[s+1],w=Math.min(1,Math.max(0,(z-.3)/.3));
   u.x=a.x+(b.x-a.x)*z;u.y=a.y+(b.y-a.y)*z;u.h=hAt(u.x,u.y,a.h+(b.h-a.h)*w*w*(3-2*w),flat(a.i,a.j)||flat(b.i,b.j));u.ky=Math.min(a.y,b.y);u.fr='w'+d+'_0'+((p0+(D*12|0))%8);E.set((q<ta?q/ta:q<ta+tc?1:(TT-q)/tb),q<ta);
   const n=D*4|0;if(n!=ld){ld=n;dust({x:u.x-ex*3.6,y:u.y-ey*3.6,h:u.h});if(n%4==2&&TY.get(key(b.i,b.j))=='F')leaves(u);}q<TT?requestAnimationFrame(f):r();};requestAnimationFrame(f);});
  const z=P[L];u.ph=(p0+L*12)%8;u.i=z.i;u.j=z.j;u.x=z.x;u.y=z.y;u.h=z.h;u.ky=z.y;k=e+1;if(k==path.length)hiss();u.fr='b'+d+'_01';E.set(0);await sleep(130);u.fr='b'+d+'_02';await sleep(110);u.fr='i'+d+'_00';if(k<path.length)await sleep(30);}
 E.stop();}
return drive;};
